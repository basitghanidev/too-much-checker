# too-much-checker

I made this while learning Python. I kept putting everything in one file, and then I could not read it later. This tool just points that out.

Run it on a folder. It tells you which files do too much, and gives one idea for splitting them. By default it does not change your code. Only `--split` writes new files, and it never touches the original.

## Use it

You need Python 3.10 or newer.

```bash
python -m too_much_checker examples
```

Or the old way:

```bash
python main.py examples
```

Install it if you want to use it anywhere:

```bash
pip install .
too-much-checker examples
```

## Split a file for real

```bash
python -m too_much_checker --split examples/split_me.py --dry-run
python -m too_much_checker --split examples/split_me.py
```

That makes a new folder `examples/split_me_split/` with two files: `split_me.py` (59 lines, OK) and `helpers.py` (65 lines, OK). The original `split_me.py` is not changed, and the new files print the same output as the old one.

It only moves whole functions. It will not split one function in half, and it will not split a file with a class, or where the functions call each other across the split. If a kept function is still too long, it tells you to split that one by hand. `long.py` is an example of that: its big function is 112 lines, so splitting only moves the small helpers out.

## What you get

```text
Checking 3 Python file(s) in: examples

long.py - 134 lines - TOO MUCH
  - long.py has 134 lines. Idea: split it. Put maths in one file and printing in another.
  - long.py has 7 functions. Idea: move some functions to helpers.py and import them.
  - In long.py, 'do_everything' has 112 lines. Idea: split it into two smaller functions.

messy.py - 26 lines - TOO MUCH
  - messy.py has 1 very long line(s), first at line 26. Idea: break a long line into two short lines.
  - messy.py imports 'os' but never uses it. Idea: delete that import line.
  - messy.py defines 'helper' more than once. Idea: give each function a different, clear name.
  - In messy.py, 'big' is nested too deep. Idea: move the inner part into a helper function.

short.py - 8 lines - OK

2 of 3 file(s) do too much. Split them, then run this tool again.
```

## Checks

- File over 100 lines
- Function over 30 lines
- More than 5 functions in one file
- Line over 100 characters
- Unused import
- More than 15 imports
- Nested more than 3 levels deep
- Same function name used twice
- Long file with no functions (over 50 lines)

## Options

```bash
too-much-checker my_project --recursive
too-much-checker my_project --max-lines 200
too-much-checker my_project --json > report.json
too-much-checker my_project --exclude tests --exclude venv
```

Full list: `--recursive`, `--max-lines`, `--max-function-lines`, `--max-functions`, `--max-line-length`, `--max-imports`, `--max-depth`, `--exclude`, `--json`, `--quiet`, `--split`, `--dry-run`, `--version`, `--help`.

Exit codes: 0 is OK, 1 means some files do too much, 2 means the folder was not found.

## How it works

It finds the `.py` files, counts lines, functions, imports and nesting with `ast`, then compares them with the limits above. Nothing is uploaded anywhere.

## Files

- `too_much_checker/` - the code: `cli.py`, `checks.py`, `functions.py`, `report.py`, `splitter.py`
- `main.py` - old entry point, still works
- `tests/test_checker.py` - 5 tests, `tests/test_splitter.py` - 3 tests
- `examples/` - `short.py` (OK), `long.py` and `messy.py` (TOO MUCH on purpose), `split_me.py` (made to be split)
- `pyproject.toml` - install file
- `.github/workflows/ci.yml` - runs the tests on Python 3.10, 3.11 and 3.12
- `CHANGELOG.md`, `CONTRIBUTING.md`, `PLAN.md`, `LICENSE`

## Test it

```bash
python -m unittest discover -s tests -v
python -m too_much_checker examples
python -m too_much_checker too_much_checker
```

That last one should say OK. If the tool fails its own check, something is wrong.

## Changes

See `CHANGELOG.md`. Current version is 2.1.0.

## License

MIT. See `LICENSE`.
