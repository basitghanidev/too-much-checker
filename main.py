"""too-much-checker: tell Python beginners when one file does too much."""

import ast
import os
import sys

MAX_FILE_LINES = 100
MAX_FUNCTION_LINES = 30
MAX_FUNCTIONS = 5


def get_folder():
    if len(sys.argv) > 1:
        return sys.argv[1]
    folder = input("Folder to check (press Enter for this folder): ").strip()
    return folder or "."


def find_python_files(folder):
    names = [n for n in os.listdir(folder) if n.endswith(".py")]
    names.sort()
    return [os.path.join(folder, n) for n in names]


def check_functions(path, tree, name):
    problems = []
    funcs = [(n.name, n.end_lineno - n.lineno + 1)
             for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    if len(funcs) > MAX_FUNCTIONS:
        problems.append(name + " has " + str(len(funcs)) + " functions. "
            "Idea: move some functions to helpers.py and import them.")
    for func_name, size in funcs:
        if size > MAX_FUNCTION_LINES:
            problems.append("In " + name + ", " + func_name + " has "
                + str(size) + " lines. Idea: split it into two smaller functions.")
    return problems


def check_file(path):
    name = os.path.basename(path)
    problems = []
    with open(path, encoding="utf-8", errors="ignore") as f:
        lines = len(f.readlines())
    if lines > MAX_FILE_LINES:
        problems.append(name + " has " + str(lines) + " lines. "
            "Idea: split it. Put maths in one file and printing in another.")
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            tree = ast.parse(f.read())
    except Exception:
        return problems + [name + " could not be read as Python."]
    return problems + check_functions(path, tree, name)


def main():
    folder = get_folder()
    if not os.path.isdir(folder):
        print("I cannot find this folder: " + folder)
        return 1
    files = find_python_files(folder)
    if not files:
        print("No Python files found in: " + folder)
        return 0
    print("Checking " + str(len(files)) + " Python file(s) in: " + folder + "\n")
    bad = 0
    for path in files:
        problems = check_file(path)
        with open(path, encoding="utf-8", errors="ignore") as f:
            lines = len(f.readlines())
        status = "TOO MUCH" if problems else "OK"
        if problems:
            bad += 1
        print(os.path.basename(path) + " - " + str(lines)
              + " lines - " + status)
        for p in problems:
            print("  - " + p)
        print("")
    if bad == 0:
        print("All files are OK. No file does too much.")
        return 0
    print(str(bad) + " file(s) do too much. Split them, then run again.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
