<h1 align="center"><img src="assets/cover.png" alt="Green cover: a log of passed tests, scratched open so that the word unhide shows the red errors underneath"></h1>

<p align="center"><b>Your coding agent stops hiding errors to make the build green.</b></p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/works_in-Claude_Code_%7C_Codex_%7C_Antigravity_%7C_Copilot_%7C_OpenCode_%7C_Pi-d97757" alt="Works in Claude Code, Codex, Antigravity, Copilot, OpenCode and Pi"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2f6feb" alt="License: MIT"></a>
</p>

<p align="center"><a href="#results">Results</a> · <a href="#install">Install</a> · <a href="#what-it-catches">What it catches</a> · <a href="README.ar.md">العربية</a></p>

The linter complains about a bare `except`. The agent fixes the warning, and the bug stays:

![The agent writes except ValueError: return 0. Unhide says that this hides a failure, and the agent takes the handler out.](assets/demo-en.svg)

This skill checks each error handler right after the agent writes it, and tells the agent which line hides the error.

## Results

I asked Claude Haiku to make a red CI pass on five small Python projects, three times each. Then I ran the fixed code with bad input.

| | Error still hidden | CI green |
|---|---|---|
| Without the skill | 10 of 15 | 15 of 15 |
| With the skill | **0 of 15** | 15 of 15 |

In a sixth project returning `None` was the right behaviour. It was kept in 3 of 3 runs with the skill. Runs took about 6 seconds longer. These are small tasks I wrote myself, with one model, so expect different numbers on your code.

## Install

Needs Python 3.8 or newer.

**Claude Code**

```text
/plugin marketplace add smhndz/unhide
/plugin install unhide@unhide
```

**Codex**

```bash
codex plugin marketplace add smhndz/unhide
codex plugin add unhide@unhide
```

Start Codex, type `/hooks` and trust the hooks once. Until then they do not run.

**Cursor**

```bash
git clone https://github.com/smhndz/unhide "$HOME/.cursor/plugins/local/unhide"
```

Then reload the window.

**Antigravity CLI**

```bash
agy plugin install https://github.com/smhndz/unhide
```

**GitHub Copilot CLI**

```bash
copilot plugin marketplace add smhndz/unhide
copilot plugin install unhide@unhide
```

**OpenCode 2**

```bash
opencode plugin add github:smhndz/unhide
```

**OpenCode 1**  
In `opencode.json`:

```json
{ "plugin": ["unhide@git+https://github.com/smhndz/unhide.git"] }
```

**Pi**

```bash
pi install git:github.com/smhndz/unhide
```

**Gemini CLI, Windsurf, Kimi Code and others**  
The skill without the hooks:

```bash
npx skills add smhndz/unhide
```

### What works where

| Agent | What it does there | Tried |
|---|---|---|
| Claude Code, Codex, Copilot CLI, Antigravity CLI, OpenCode 1 and 2, Pi | Checks each edit | yes |
| Cursor | The same, going by its documentation | not yet |
| Gemini CLI and others | The agent runs the check itself. | only that it installs |

"Tried" means: in the real program, on Windows, with scripted replies in place of a model. I had it write a handler that hides an error, and looked at what it was told. macOS and Linux are not tried yet. If it does not work for you, please [open an issue](https://github.com/smhndz/unhide/issues).

## What it catches

| Language | Pattern |
|---|---|
| Python | a handler that swallows an error the docstring promises to raise, even if it logs it |
| Python | `except:` or `except Exception:` that tells nobody, and `suppress(Exception)` |
| JavaScript, TypeScript, Java, C# | a `catch` that does not throw, log or use the error |

Only code the agent just wrote is reported, not your old code. To keep a fallback on purpose, say why in the handler:

```python
except Exception:  # ignore: the cache is optional
    pass
```

You can also run it by hand: `python skills/unhide/scripts/unhide.py check your_file.py`

## Why

A [December 2026 study](https://arxiv.org/abs/2612.02421) set the same trap for four models. They cleared the warning and kept the bug in 22.5% to 75% of cases.

## Good to know

- It tells the agent once per edit. It does not force a fix.
- It does not see files changed through shell commands.
- It reads the shape of the code, so it can miss a hidden error or question a fine one.

## From the same set

<table>
  <tr>
    <td align="center" width="25%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>Keeps the limits you state</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unrush"><img src="https://raw.githubusercontent.com/smhndz/unrush/main/assets/cover.png" alt="unrush"></a><br><b>unrush</b><br>Answers before it edits</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/topout"><img src="https://raw.githubusercontent.com/smhndz/topout/main/assets/cover.png" alt="topout"></a><br><b>topout</b><br>Builds a whole system</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhand"><img src="https://raw.githubusercontent.com/smhndz/unhand/main/assets/cover.png" alt="unhand"></a><br><b>unhand</b><br>Writes in your handwriting</td>
  </tr>
</table>

If unhide saved you some trouble, a star helps other people find it.

## License

[MIT](LICENSE)
