# too-much-checker

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![CI](https://github.com/basitghanidev/too-much-checker/actions/workflows/ci.yml/badge.svg)](https://github.com/basitghanidev/too-much-checker/actions/workflows/ci.yml)

A small tool for Python beginners. It tells you in plain words when one file does too much, and it gives you an idea to split it. It never changes your code.

## The problem

A beginner often puts everything in one file. Input, maths, and printing all live together. The file gets long. It is hard to read. It is hard to fix.

Other tools give hard errors. This tool gives a plain message, like a teacher would.

## Quick start

You need Python 3.10 or newer. No other install. No internet. No login.

```bash
python -m too_much_checker examples
```

Or use the old file, it still works:

```bash
python main.py examples
```

Install it once, then use it anywhere:

```bash
pip install .
too-much-checker examples
```

## Example report

```text
Checking 3 Python file(s) in: examples

long.py - 134 lines - TOO MUCH
  - long.py has 134 lines. Idea: split it. Put maths in one file and printing in another.
  - long.py has 7 functions. Idea: move some functions to helpers.py and import them.
  - In long.py, 'do_everything' has 112 lines. Idea: split it into two smaller functions.

messy.py - 29 lines - TOO MUCH
  - messy.py imports 'os' but never uses it. Idea: delete that import line.
  - messy.py defines 'helper' more than once. Idea: give each function a different, clear name.
  - In messy.py, 'big' is nested too deep. Idea: move the inner part into a helper function.
  - messy.py has 1 very long line(s), first at line 29. Idea: break a long line into two short lines.

short.py - 8 lines - OK

2 of 3 file(s) do too much. Split them, then run this tool again.
```

## What it checks

| # | Check | Limit | Idea it gives |
|---|-------|-------|---------------|
| 1 | File too long | 100 lines | Split the file by job |
| 2 | Function too long | 30 lines | Split it into two smaller functions |
| 3 | Too many functions | 5 in one file | Move some to helpers.py |
| 4 | Very long line | 100 characters | Break the line into two short lines |
| 5 | Unused import | 1 unused import | Delete that import line |
| 6 | Too many imports | 15 imports | Keep only the imports you really use |
| 7 | Deep nesting | More than 3 levels deep | Move the inner part into a helper |
| 8 | Duplicate function name | Same name twice | Give each function a different name |
| 9 | Long file, no functions | More than 50 lines, no function | Put the main work into a function called main |

## All options

| Option | What it does | Default |
|--------|--------------|---------|
| `folder` | Folder to check | Current folder |
| `--recursive` | Check subfolders too | Off |
| `--max-lines N` | Change the file limit | 100 |
| `--max-function-lines N` | Change the function limit | 30 |
| `--max-functions N` | Change the function count limit | 5 |
| `--max-line-length N` | Change the long line limit | 100 |
| `--max-imports N` | Change the import limit | 15 |
| `--max-depth N` | Change the nesting limit | 3 |
| `--exclude NAME` | Skip a file or folder, can be used many times | None |
| `--json` | Print JSON, for other tools | Off |
| `--quiet` | Print problems only | Off |
| `--version` | Show the version | - |
| `--help` | Show all options | - |

Examples:

```bash
too-much-checker my_project --recursive
too-much-checker my_project --max-lines 200
too-much-checker my_project --json > report.json
too-much-checker my_project --exclude tests --exclude venv
```

Exit codes: 0 means all files are OK, 1 means some files do too much, 2 means the folder was not found. This is useful in GitHub Actions.

## JSON output

```bash
python -m too_much_checker examples --json
```

```json
{
  "files": [
    {
      "file": "examples/short.py",
      "lines": 8,
      "problems": []
    }
  ],
  "bad_files": 0
}
```

## How it works, in plain words

1. Find all `.py` files in the folder. Skip `.git`, `__pycache__`, `.venv` and `venv`.
2. Read each file. Count lines, functions, imports and nesting with Python's own `ast` module.
3. Compare each count with the limit.
4. Print a plain message for each problem, with one idea to fix it.

No code is changed. No file is sent anywhere. Everything runs on your computer.

## Files in this repo

| File | What it is |
|------|------------|
| `too_much_checker/cli.py` | Command line options, find files, run the tool |
| `too_much_checker/checks.py` | File checks: length, long lines, imports |
| `too_much_checker/functions.py` | Function checks: length, count, nesting, duplicates |
| `too_much_checker/report.py` | Human report and JSON report |
| `too_much_checker/__init__.py` | Version number, 2.0.1 |
| `too_much_checker/__main__.py` | Lets you run `python -m too_much_checker` |
| `main.py` | Thin wrapper, so `python main.py` still works |
| `tests/test_checker.py` | 5 tests, run with `python -m unittest discover -s tests` |
| `examples/short.py` | Small test file, should say OK |
| `examples/long.py` | Long test file, should say TOO MUCH |
| `examples/messy.py` | Messy test file, should say TOO MUCH for many reasons |
| `pyproject.toml` | Install file, makes the `too-much-checker` command |
| `.github/workflows/ci.yml` | Tests the tool on Python 3.10, 3.11 and 3.12 |
| `CHANGELOG.md` | What changed in each version |
| `CONTRIBUTING.md` | How to help, how to add a new check |
| `PLAN.md` | The plan used to build it |
| `LICENSE` | MIT license |

## Test it

```bash
python -m unittest discover -s tests -v
python -m too_much_checker examples
python -m too_much_checker too_much_checker
```

The last command must say OK. The tool must pass its own check.

## Contributing

Read `CONTRIBUTING.md`. The rules are simple: no outside libraries, each file less than 100 lines, each function less than 30 lines, each file 5 functions or less, and messages in plain English.

## Changelog

See `CHANGELOG.md`. Version 2.0.1 fixed the CI: Python 3.9 was removed, and the examples check now expects TOO MUCH. Version 2.0.0 added 6 new checks, JSON output, recursive search, tests, CI and a real package. Version 1.0.0 had only 3 checks in one file.

## License

MIT. Anyone can use it and share it. See `LICENSE`.
