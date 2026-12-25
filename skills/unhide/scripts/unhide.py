#!/usr/bin/env python3
"""Find error handlers that hide a failure. Python 3.8+, no dependencies.

    unhide.py check FILE...    look at whole files; exit 1 if something is found
    unhide.py hook             called by the agent's hooks, reads JSON on stdin
"""
import ast
import builtins
import json
import os
import re
import sys

BRACES = (".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".java", ".cs")
BROAD = {"Exception", "BaseException"}
# A handler that calls one of these has told somebody.
TELLS = re.compile(r"log|print|warn|error|exception|exit|abort|fail|report|capture|notify|reject|traceback|console", re.I)
ALLOWED = re.compile(r"(?:#|//|/\*)\s*ignore:\s*\S{3,}", re.I)
SUBCLASSES = {"JSONDecodeError": ValueError, "UnicodeDecodeError": ValueError}


# ---------- Python ----------

def name_of(node):
    if isinstance(node, ast.Attribute):
        return node.attr
    return node.id if isinstance(node, ast.Name) else ""


def caught(handler):
    if handler.type is None:
        return {"BaseException"}
    types = handler.type.elts if isinstance(handler.type, ast.Tuple) else [handler.type]
    return {name_of(t) for t in types}


def promised(function):
    """Exception names the docstring says the function raises."""
    text = ast.get_docstring(function) or ""
    names = set()
    for part in re.findall(r"(?is)\brais(?:es?|ing)\b(.{0,300})", text):
        names |= set(re.findall(r"\b[A-Z]\w*(?:Error|Exception|Timeout|Interrupt|NotFound|Failed|Failure)\b", part))
    return names


def covers(caught_name, promised_name):
    """Would a handler for caught_name also swallow promised_name?"""
    if caught_name in BROAD or caught_name == promised_name:
        return True
    a = getattr(builtins, caught_name, None)
    b = SUBCLASSES.get(promised_name) or getattr(builtins, promised_name, None)
    c = SUBCLASSES.get(caught_name)
    if c and isinstance(b, type):  # catching JSONDecodeError where ValueError is promised
        return issubclass(c, b)
    return isinstance(a, type) and isinstance(b, type) and (issubclass(b, a) or issubclass(a, b))


def own_nodes(node):
    """Walk without entering nested functions, whose code runs some other time."""
    for child in ast.iter_child_nodes(node):
        if not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
            yield child
            yield from own_nodes(child)


def python_findings(text):
    lines = text.split("\n")
    found = []

    def visit(node, function, loop):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            function, loop = node, None
        elif isinstance(node, (ast.For, ast.AsyncFor, ast.While)):
            loop = node
        if isinstance(node, ast.ExceptHandler):
            judge(node, function, loop)
        if isinstance(node, (ast.With, ast.AsyncWith)):
            for item in node.items:
                call = item.context_expr
                if isinstance(call, ast.Call) and name_of(call.func) == "suppress" \
                        and {name_of(a) for a in call.args} & BROAD:
                    add(node.lineno, node.lineno, "suppresses every error")
        for child in ast.iter_child_nodes(node):
            visit(child, function, loop)

    def add(start, end, why):
        if not any(ALLOWED.search(line) for line in lines[start - 1:end]):
            found.append((start, end, why))

    def judge(handler, function, loop):
        inside = [n for statement in handler.body for n in [statement] + list(own_nodes(statement))]
        if any(isinstance(n, ast.Raise) for n in inside):
            return
        if loop is not None and function is not None and any(
                isinstance(n, ast.Raise) and n.lineno > handler.end_lineno for n in own_nodes(function)):
            return  # a retry loop that raises once it gives up
        names = caught(handler)
        if function is not None:
            broken = sorted(p for p in promised(function) if any(covers(c, p) for c in names))
            if broken:
                add(handler.lineno, handler.end_lineno, "%s() says it raises %s, but this handler swallows it"
                    % (function.name, ", ".join(broken)))
                return
        told = any(isinstance(n, ast.Call) and TELLS.search(ast.dump(n.func)) for n in inside) \
            or (handler.name and any(isinstance(n, ast.Name) and n.id == handler.name for n in inside))
        if names & BROAD and not told:
            add(handler.lineno, handler.end_lineno, "catches every error and tells nobody")

    visit(ast.parse(text), None, None)
    return found


# ---------- languages with catch { } ----------

def blank_out(text):
    """Replace strings and comments with spaces, keeping every position."""
    pattern = r"//[^\n]*|/\*.*?\*/|\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`"
    return re.sub(pattern, lambda m: re.sub(r"[^\n]", " ", m.group()), text, flags=re.S)


def brace_findings(text):
    code = blank_out(text)
    found = []
    pattern = r"\bcatch\s*(?:\(([^)]*)\)\s*)?\{|\.catch\(\s*(?:async\s*)?\(?\s*(\w*)\s*\)?\s*=>\s*\{"
    for match in re.finditer(pattern, code):
        depth, end = 1, match.end()
        while end < len(code) and depth:
            depth += {"{": 1, "}": -1}.get(code[end], 0)
            end += 1
        body = code[match.end():end - 1]
        words = re.findall(r"\w+", (match.group(1) or match.group(2) or "").split(":")[0])
        told = re.search(r"\bthrow\b", body) or any(TELLS.search(c) for c in re.findall(r"([\w.]+)\s*\(", body)) \
            or (words and re.search(r"\b%s\b" % re.escape(words[-1]), body))
        if not told and not ALLOWED.search(text[match.start():end]):
            found.append((text.count("\n", 0, match.start()) + 1, text.count("\n", 0, end - 1) + 1,
                          "catches an error and tells nobody"))
    return found


def findings(path, text):
    if path.endswith(".py"):
        try:
            return python_findings(text)
        except (SyntaxError, ValueError):
            return []
    return brace_findings(text) if path.endswith(BRACES) else []


# ---------- what the agent just wrote ----------

def edits(event):
    """Map each touched path to the set of lines the agent added there."""
    given = event.get("tool_input") or {}
    if event.get("tool_name") == "apply_patch":  # Codex
        touched, path = {}, None
        for line in (given.get("command") or "").split("\n"):
            header = re.match(r"\*\*\* (?:(?:Add|Update) File|Move to): (.+?)\s*$", line)
            if header:
                path = header.group(1)
                touched[path] = set()
            elif path and line.startswith("+"):
                touched[path].add(line[1:].strip())
        return touched
    pairs = given.get("edits") or [given]
    added = set()
    for pair in pairs:
        old = {line.strip() for line in (pair.get("old_string") or "").split("\n")}
        new = pair.get("new_string") or pair.get("content") or ""
        added |= {line.strip() for line in new.split("\n")} - old
    return {given.get("file_path") or "": added}


def hook():
    event = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    report = []
    for path, added in edits(event).items():
        full = os.path.join(event.get("cwd") or os.getcwd(), path)
        if not path or not os.path.isfile(full):
            continue
        text = read(full)
        lines = text.split("\n")
        for start, end, why in findings(full, text):
            if any(line.strip() in added for line in lines[start - 1:end] if len(line.strip()) > 1):
                report.append("%s:%d %s" % (path, start, why))
    if not report:
        return 0
    print("This hides a failure:\n- " + "\n- ".join(report) + "\n"
          "Whoever calls this gets a normal-looking value and never learns that something broke. "
          "A narrower except with the same fallback does not fix that. Let the error through, or raise a clearer one. "
          "If the fallback is really wanted, by the user or by the documentation, write why in the handler as "
          "'ignore: <reason>' and mention it in your answer.", file=sys.stderr)
    return 2


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if args == ["hook"]:
        return hook()
    if len(args) < 2 or args[0] != "check":
        print(__doc__, file=sys.stderr)
        return 2
    count = 0
    for path in args[1:]:
        for start, _, why in findings(path, read(path)):
            count += 1
            print("%s:%d %s" % (path, start, why))
    print("%d hidden failure(s) found." % count)
    return 1 if count else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as e:
        print("unhide: %s" % e, file=sys.stderr)
        sys.exit(1)
