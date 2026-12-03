"""Split one Python file into two files, safely.

Only moves whole top-level functions. It never splits one
function in half, and it never changes the original file.
The new files go in a new folder next to the original.
"""

import ast
import os


def top_funcs(tree):
    return [n for n in tree.body if isinstance(n, ast.FunctionDef)]

def called_names(node):
    return {c.func.id for c in ast.walk(node)
            if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}

def plan_split(path, source, tree, limits):
    funcs = top_funcs(tree)
    if len(funcs) < 2:
        return {"ok": False, "reason": "needs at least 2 functions to split"}
    names = [f.name for f in funcs]
    if len(names) != len(set(names)):
        return {"ok": False, "reason": "same function name used twice"}
    if any(isinstance(n, ast.ClassDef) for n in tree.body):
        return {"ok": False, "reason": "has a class, I do not split classes yet"}
    if len(funcs) <= limits["max_functions"] and len(source.splitlines()) <= limits["max_lines"]:
        return {"ok": False, "reason": "this file is OK, no split needed"}
    used_globals = {t.id for n in tree.body if isinstance(n, ast.Assign)
                    for t in n.targets if isinstance(t, ast.Name)}
    for keep in (3, 2, 1):
        kept, moved = funcs[:keep], funcs[keep:]
        if not moved:
            continue
        kept_names = {f.name for f in kept}
        if any(called_names(f) & kept_names for f in moved):
            continue
        used = [{n.id for n in ast.walk(f) if isinstance(n, ast.Name)}
                for f in moved]
        if any(u & used_globals for u in used):
            continue
        return {"ok": True, "kept": kept, "moved": moved,
                "out_dir": os.path.splitext(path)[0] + "_split", "reason": ""}
    return {"ok": False, "reason": "the functions call each other, so they need to stay together"}

def write_split(path, source, plan):
    out_dir = plan["out_dir"]
    if os.path.exists(out_dir):
        print(f"{out_dir} already exists. Delete it first, then try again.")
        return 2
    os.makedirs(out_dir)
    tree = ast.parse(source)
    kept_src = "\n\n".join(ast.get_source_segment(source, f) for f in plan["kept"])
    moved_src = "\n\n".join(ast.get_source_segment(source, f) for f in plan["moved"])
    skip = (ast.FunctionDef, ast.Import, ast.ImportFrom, ast.ClassDef)
    top_src = "\n".join(ast.get_source_segment(source, n) for n in tree.body
                        if not isinstance(n, skip))
    used_names = {n.id for n in tree.body if n not in plan["moved"]
                  for n in ast.walk(n) if isinstance(n, ast.Name)}
    used = [f.name for f in plan["moved"] if f.name in used_names]
    import_line = f"from helpers import {', '.join(used)}\n\n" if used else ""
    main = "# Split by too-much-checker.\n" + import_line + f"{kept_src}\n\n{top_src}\n"
    helpers = f"# Moved here by too-much-checker.\n\n{moved_src}\n"
    for name, text in ((os.path.basename(path), main), ("helpers.py", helpers)):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(text)
    return 0


def split_file(path, dry_run=False):
    if not os.path.isfile(path):
        print(f"I cannot find this file: {path}")
        return 2
    with open(path, encoding="utf-8", errors="ignore") as f:
        source = f.read()
    try:
        tree = ast.parse(source)
    except Exception:
        print(f"{path} could not be read as Python.")
        return 2
    limits = {"max_lines": 100, "max_function_lines": 30, "max_functions": 5,
              "max_line_length": 100, "max_imports": 15, "max_depth": 3}
    plan = plan_split(path, source, tree, limits)
    if not plan["ok"]:
        print(f"Cannot split {path}: {plan['reason']}.")
        return 1
    print(f"Plan for {path}:")
    print(f"  Keep in {os.path.basename(path)}: {', '.join(f.name for f in plan['kept'])}")
    print(f"  Move to helpers.py: {', '.join(f.name for f in plan['moved'])}")
    print(f"  New folder: {plan['out_dir']}")
    print("  The original file will not be changed.")
    if any((f.end_lineno - f.lineno + 1) > 30 for f in plan["kept"]):
        print("  Note: a kept function is still too long. Split that one by hand.")
    if dry_run:
        return 0
    code = write_split(path, source, plan)
    if code == 0:
        print("Done. Check the new files, then use them if they work.")
    return code
