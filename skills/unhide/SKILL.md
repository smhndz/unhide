---
name: unhide
description: Keeps error handling honest, so a failure is never turned into a normal-looking value. Use when writing or changing try/except or try/catch, fixing a linter warning about a bare or broad except, adding a fallback or default for something that can fail, making CI green, or when the user says errors are hidden, swallowed or silent.
---

# unhide

A failed payment that returns `0` looks like a free order. When something breaks, whoever called the code has to find out.

## Before you write a handler

1. Read what the function promises: its docstring, its `@throws`, its callers, its tests.
2. Ask what the caller would do with your fallback. If it cannot tell the fallback from a real result, do not return it.
3. Then pick:
   - **The caller must know:** do not catch, or raise a clearer error that keeps the original (`raise PriceError(path) from e`).
   - **You can really recover:** catch the narrow error, recover, and leave a trace in the log.
   - **Failure is a normal answer**, such as "is this a number?": catch the narrow error and return that answer.

## Fixing a linter warning

"Bare except" and "broad except" warnings go away when you name the exception. The bug does not. If the function promises `ValueError` on bad input, `except ValueError: return 0` is as wrong as `except: return 0`. Remove the handler or let the error through.

## When a fallback is wanted

If the user asked for it, or the documentation says so, keep it and write why inside the handler:

```python
except OSError:  # ignore: the cache is optional, the next call rebuilds it
    return None
```

Tell the user about each one. Do not use this to quiet the check.

## Before you say you are done

Run `scripts/unhide.py check <files you changed>` from this skill's folder with `python3`, or `python` or `py` on Windows. It reads Python, JavaScript, TypeScript, Java and C#. It finds the common shapes only, so also read your handlers once with the three questions above.
