# Changelog

All big changes to too-much-checker are listed here.

## 2.1.0 - 2026-12-03

Auto-split. The tool can now split a file for you, only when you ask.

Added:
- `--split` : `python -m too_much_checker --split myfile.py` moves whole functions into `helpers.py` in a new folder `myfile_split/`, and keeps the first few functions in `myfile.py`. The original file is never changed.
- `--dry-run` : with `--split`, shows the plan only and writes nothing.
- New file `too_much_checker/splitter.py` (100 lines, passes its own check).
- New example `examples/split_me.py` (7 small functions, 121 lines) and 3 new tests in `tests/test_splitter.py`. Total tests now 8, all pass.

Limits, in plain words:
- It only moves whole top-level functions. It never cuts one function in half.
- It will not split a file with a class, with the same function name twice, or where the moved functions call the kept ones or use a top-level variable.
- If a kept function is still over 30 lines, it says so. That one you still split by hand.
- It only imports the moved functions that the main file really uses, so the new files pass the unused-import check.
- If the split folder already exists, it stops and asks you to delete it first.

## 2.0.1 - 2026-12-03

CI fix. No new checks.

Fixed:
- Removed Python 3.9 from CI. It is not available on the new Ubuntu runner, so that job could not run. CI now tests Python 3.10, 3.11 and 3.12. Minimum Python is now 3.10 in pyproject.toml and README.
- Fixed the examples step in CI. The examples folder has long.py and messy.py on purpose, so the tool exits with code 1 there. CI now expects that: it fails only if examples pass. The tool itself must still pass its own check with exit code 0.

## 2.0.0 - 2026-12-03

Professional version. The tool is now a real package, not one file.

Added:
- 8 checks, up from 3. New: very long lines, unused imports, too many imports, deep nesting, duplicate function names, long file with no functions.
- Command line options: --recursive, --exclude, --json, --quiet, --max-lines, --max-function-lines, --max-functions, --max-line-length, --max-imports, --max-depth, --version.
- JSON output for other tools and for GitHub Actions.
- Tests in tests/test_checker.py. Run with python -m unittest discover -s tests.
- GitHub Actions CI in .github/workflows/ci.yml. It tests Python 3.9, 3.10, 3.11 and 3.12.
- Install file pyproject.toml. Install with pip install . and run with too-much-checker.
- CONTRIBUTING.md and this CHANGELOG.md.
- The code is split into small files, so the tool passes its own check.

Changed:
- The code moved from one main.py file to the too_much_checker package. main.py is now a thin wrapper, so old use still works: python main.py examples.
- Default limits are the same as v1: 100 lines per file, 30 lines per function, 5 functions per file.

## 1.0.0 - 2026-12-03

First version. One file, main.py, with 3 checks: file too long, function too long, too many functions. Tested on examples/short.py and examples/long.py.
