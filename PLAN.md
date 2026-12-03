# Plan used to build too-much-checker, version 2.1.0

## Version 1, in short

One file, main.py, with 3 checks: file too long, function too long, too many functions. Tested on examples/short.py and examples/long.py.

## Version 2, professional version

The goal was simple: make it like professional people do it, add more checks, and keep it easy to read.

### 1. Split the code

One big file is the exact problem this tool finds. So v2 splits the code into small files, each less than 100 lines, each with 5 functions or less:

- `too_much_checker/cli.py` - options and running the tool
- `too_much_checker/checks.py` - file checks
- `too_much_checker/functions.py` - function checks
- `too_much_checker/report.py` - human and JSON output
- `main.py` - thin wrapper, so old use still works

### 2. Add 6 new checks

Old checks, kept: file length, function length, function count.
New checks: very long lines, unused imports, too many imports, deep nesting, duplicate function names, long file with no functions. Total is 9 checks.

### 3. Add real command line options

Use argparse. Add --recursive, --exclude, --json, --quiet, --version, and --max-lines, --max-function-lines, --max-functions, --max-line-length, --max-imports, --max-depth. Exit codes: 0 OK, 1 TOO MUCH, 2 folder not found.

### 4. Add tests

tests/test_checker.py, 5 tests, only Python's own unittest, no outside library. Run with python -m unittest discover -s tests -v.

### 5. Add CI

.github/workflows/ci.yml runs the tests on Python 3.10, 3.11 and 3.12, then runs the tool on examples (long files must be flagged as TOO MUCH, so exit code 1 is expected there) and on itself. The tool must pass its own check.

### 6. Add install file

pyproject.toml makes the command too-much-checker. Install with pip install .

### 7. Add professional files

README.md with badges, tables and examples. CHANGELOG.md. CONTRIBUTING.md. .gitignore.

### 8. Test it

Run the tests, run the tool on examples, run the tool on too_much_checker. All must pass, except examples, which must show long.py and messy.py as TOO MUCH.

## Version 2.1, auto-split

New file `too_much_checker/splitter.py`. `--split myfile.py` moves whole top-level functions to `helpers.py` in a new `myfile_split/` folder. It keeps the first 3 functions in the main file (tries 2, then 1, if the moved ones call the kept ones). It never changes the original file, never splits one function in half, and refuses files with a class, duplicate names, or functions that use a top-level variable. It only imports the moved functions the main file really uses. `--dry-run` shows the plan and writes nothing. New example `examples/split_me.py` and 3 tests in `tests/test_splitter.py`. CI also runs a dry run, a real split, and checks the split folder, then deletes it.
