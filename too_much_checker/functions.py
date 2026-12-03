"""Function-level checks: long functions, too many jobs, deep nesting."""

import ast


def get_functions(tree):
    funcs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            size = (node.end_lineno or node.lineno) - node.lineno + 1
            funcs.append((node.name, size, node))
    return funcs


def max_depth(node, depth=0):
    kinds = (ast.If, ast.For, ast.While, ast.Try, ast.With)
    best = depth
    for child in ast.iter_child_nodes(node):
        if isinstance(child, kinds):
            best = max(best, max_depth(child, depth + 1))
        else:
            best = max(best, max_depth(child, depth))
    return best


def check_functions(path, tree, limits):
    funcs = get_functions(tree)
    problems = []
    if len(funcs) > limits["max_functions"]:
        problems.append(f"{path} has {len(funcs)} functions. "
                        "Idea: move some functions to helpers.py and import them.")
    names = [name for name, _, _ in funcs]
    for name in sorted(set(names)):
        if names.count(name) > 1:
            problems.append(f"{path} defines '{name}' more than once. "
                            "Idea: give each function a different, clear name.")
    for name, size, node in funcs:
        if size > limits["max_function_lines"]:
            problems.append(f"In {path}, '{name}' has {size} lines. "
                            "Idea: split it into two smaller functions.")
        if max_depth(node) > limits["max_depth"]:
            problems.append(f"In {path}, '{name}' is nested too deep. "
                            "Idea: move the inner part into a helper function.")
    if funcs == []:
        with open(path, encoding="utf-8", errors="ignore") as f:
            long_no_func = len(f.readlines()) > 50
    else:
        long_no_func = False
    if long_no_func:
        problems.append(f"{path} has no functions but is long. "
                        "Idea: put the main work into one function called main.")
    return problems
