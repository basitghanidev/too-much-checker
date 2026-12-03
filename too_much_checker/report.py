"""Output: plain human report, or JSON for other tools."""

import json


def print_human(results):
    bad = 0
    for item in results:
        status = "TOO MUCH" if item["problems"] else "OK"
        if item["problems"]:
            bad += 1
        print(f"{item['file']} - {item['lines']} lines - {status}")
        for problem in item["problems"]:
            print(f"  - {problem}")
        print("")
    return bad


def print_json(results):
    print(json.dumps({"files": results, "bad_files": sum(
        1 for item in results if item["problems"])}, indent=2))
    return sum(1 for item in results if item["problems"])


def print_summary(bad, total, quiet):
    if quiet:
        return
    if bad == 0:
        print("All files are OK. No file does too much.")
    else:
        print(f"{bad} of {total} file(s) do too much. "
              "Split them, then run this tool again.")
