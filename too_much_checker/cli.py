"""Command line: find files, run all checks, print the report."""

import argparse
import ast
import os
import sys

from . import __version__
from .checks import check_file, read_lines
from .functions import check_functions
from .report import print_human, print_json, print_summary
from .splitter import split_file

SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}


def parse_args(argv=None):
    p = argparse.ArgumentParser(prog="too-much-checker",
                                description="Plain-word checks for Python files.")
    p.add_argument("folder", nargs="?", default=".",
                   help="folder to check (default: current folder)")
    p.add_argument("--recursive", action="store_true", help="check subfolders too")
    p.add_argument("--max-lines", type=int, default=100)
    p.add_argument("--max-function-lines", type=int, default=30)
    p.add_argument("--max-functions", type=int, default=5)
    p.add_argument("--max-line-length", type=int, default=100)
    p.add_argument("--max-imports", type=int, default=15)
    p.add_argument("--max-depth", type=int, default=3)
    p.add_argument("--exclude", action="append", default=[],
                   help="folder or file name to skip, can be used many times")
    p.add_argument("--json", action="store_true", help="print JSON, not text")
    p.add_argument("--quiet", action="store_true", help="print problems only")
    p.add_argument("--split", action="store_true",
                   help="split one file into two files, in a new folder")
    p.add_argument("--dry-run", action="store_true",
                   help="with --split, show the plan only, write nothing")
    p.add_argument("--version", action="version", version="%(prog)s " + __version__)
    return p.parse_args(argv)


def find_files(folder, recursive, exclude):
    found = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and d not in exclude]
        for name in sorted(names):
            if name.endswith(".py") and name not in exclude:
                found.append(os.path.join(root, name))
        if not recursive:
            break
    return sorted(found)


def check_one(path, limits):
    try:
        tree = ast.parse("".join(read_lines(path)))
    except Exception:
        return {"file": path, "lines": 0,
                "problems": [f"{path} could not be read as Python."]}
    problems = check_file(path, tree, limits)
    problems += check_functions(path, tree, limits)
    return {"file": path, "lines": len(read_lines(path)), "problems": problems}


def main(argv=None):
    args = parse_args(argv)
    if args.split:
        return split_file(args.folder, dry_run=args.dry_run)
    if not os.path.isdir(args.folder):
        print(f"I cannot find this folder: {args.folder}")
        return 2
    limits = {"max_lines": args.max_lines,
              "max_function_lines": args.max_function_lines,
              "max_functions": args.max_functions,
              "max_line_length": args.max_line_length,
              "max_imports": args.max_imports, "max_depth": args.max_depth}
    files = find_files(args.folder, args.recursive, set(args.exclude))
    if not files:
        print(f"No Python files found in: {args.folder}")
        return 0
    if not args.json and not args.quiet:
        print(f"Checking {len(files)} Python file(s) in: {args.folder}\n")
    results = [check_one(path, limits) for path in files]
    bad = print_json(results) if args.json else print_human(results)
    print_summary(bad, len(files), args.quiet or args.json)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
