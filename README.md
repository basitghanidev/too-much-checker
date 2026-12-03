# too-much-checker

A small tool for Python beginners.

## The problem

A beginner often puts everything in one file. Input, maths, and printing all live together. The file gets long. It is hard to read. It is hard to fix.

This tool finds that mess. It does not fix the code for you. It tells you in plain words, and it gives you an idea to split the file.

## Who it helps

Python beginners. Students. Anyone learning to write clean code.

## How a person uses it

You need Python 3. No other install. No internet. No login.

Run it on a folder:

```
python main.py
```

Then type the folder name. Press Enter to check the current folder.

Or give the folder on the command line:

```
python main.py examples
python main.py my_project
```

## Example report

```
Checking 2 Python file(s) in: examples

short.py - 12 lines - OK

long.py - 130 lines - TOO MUCH
  - long.py has 130 lines. That is too much for one file. Idea: split it. Put the maths in one file, the printing in another file, and keep the input in this file.
  - In long.py, the function do_everything has 110 lines. That is too long for one function. Idea: split it into two smaller functions. One function should do one job only.

1 file(s) do too much. Split them, then run this tool again.
```

## What it checks

Three simple checks only:

1. A Python file with more than 100 lines is TOO MUCH.
2. A function with more than 30 lines is TOO MUCH.
3. A file with more than 5 functions does too many jobs.

That is all. No other checks in version 1.

## Files in this repo

- `main.py` - the full tool. Ready to run.
- `README.md` - this file.
- `PLAN.md` - the steps used to build it.
- `examples/short.py` - a small test file. It should say OK.
- `examples/long.py` - a long test file. It should say TOO MUCH.
- `LICENSE` - MIT license.

## Test it

```
python main.py examples
```

You should see short.py as OK and long.py as TOO MUCH.

## Rule of this repo

This tool explains the problem. It never writes the fix for you. You learn by splitting the file yourself.

## License

MIT. Anyone can use it and share it.
