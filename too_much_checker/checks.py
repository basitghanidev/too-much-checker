"""File-level checks. Each check returns a plain-word problem, or nothing."""

import ast


def read_lines(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.readlines()


def check_length(path, lines, limits):
    if len(lines) <= limits["max_lines"]:
        return []
    return [f"{path} has {len(lines)} lines. "
            "Idea: split it. Put maths in one file and printing in another."]


def check_long_lines(path, lines, limits):
    bad = [i + 1 for i, line in enumerate(lines)
           if len(line.rstrip("\n")) > limits["max_line_length"]]
    if not bad:
        return []
    return [f"{path} has {len(bad)} very long line(s), first at line {bad[0]}. "
            "Idea: break a long line into two short lines."]


def check_imports(path, tree, limits):
    imported, used = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(a.asname or a.name.split(".")[0] for a in node.names)
        if isinstance(node, ast.ImportFrom):
            imported.update(a.asname or a.name for a in node.names)
        if isinstance(node, ast.Name):
            used.add(node.id)
    unused = sorted(imported - used - {"__future__"})
    problems = []
    if len(imported) > limits["max_imports"]:
        problems.append(f"{path} imports {len(imported)} things. "
                        "Idea: keep only the imports this file really uses.")
    for name in unused:
        problems.append(f"{path} imports '{name}' but never uses it. "
                        "Idea: delete that import line.")
    return problems


def check_file(path, tree, limits):
    lines = read_lines(path)
    problems = check_length(path, lines, limits)
    problems += check_long_lines(path, lines, limits)
    problems += check_imports(path, tree, limits)
    return problems
