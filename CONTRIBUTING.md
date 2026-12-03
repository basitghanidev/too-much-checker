# Contributing to too-much-checker

Thank you for helping. This repo is for beginners, so keep it simple.

## How to run the tests

```
python -m unittest discover -s tests -v
```

All tests must pass before you send a change.

## How to test by hand

```
python -m too_much_checker examples
python -m too_much_checker too_much_checker
```

The second command must say OK. The tool must pass its own check.

## How to add a new check

1. Add the check in `too_much_checker/checks.py` or `too_much_checker/functions.py`.
2. The message must be plain English, one idea, and it must say what to do next.
3. Add one test in `tests/test_checker.py` for the new check.
4. Add the check to the table in README.md.

## Code rules for this repo

- No outside libraries. Only Python's own library.
- Each file must be less than 100 lines.
- Each function must be less than 30 lines.
- Each file must have 5 functions or less. Split the file if it grows.
- Messages must be plain English. No hard words, no jargon.
- The tool never changes your code. It only explains the problem.

## How to send a change

1. Make a small change, one idea only.
2. Run the tests.
3. Open a pull request and explain the change in plain words.
