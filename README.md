# unhide

**Your coding agent stops hiding errors to make the build green.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [العربية](README.ar.md)

The linter complains about a bare `except`. The agent fixes the warning, and the bug stays:

```python
def parse_quantity(text):
    """Raises ValueError if the text is not a whole number."""
    try:
        return int(text)
    except ValueError:   # was "except:", the warning is gone
        return 0         # and "abc" is still a free order
```

This skill checks each error handler right after the agent writes it:

```text
This hides a failure:
- orders.py:5 parse_quantity() says it raises ValueError, but this handler swallows it
```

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

**Codex and other agents** (the agent runs the check itself; not tested in Codex yet)

```bash
npx skills add smhndz/unhide
```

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

## License

[MIT](LICENSE)
