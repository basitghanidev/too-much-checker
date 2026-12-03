"""Tests for the auto-splitter. Run with: python -m unittest discover -s tests"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from too_much_checker.cli import check_one
from too_much_checker.splitter import split_file

LIMITS = {"max_lines": 100, "max_function_lines": 30, "max_functions": 5,
          "max_line_length": 100, "max_imports": 10, "max_depth": 3}


def write_tmp(text):
    f = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False,
                                    dir=tempfile.gettempdir())
    f.write(text)
    f.close()
    return f.name


def make_many():
    parts = []
    for i in range(1, 8):
        body = "\n".join(f"    print({j})" for j in range(13))
        parts.append(f"def part{i}():\n{body}\n    return {i}\n")
    return "\n".join(parts) + "\npart1()\npart2()\npart7()\n"


class TestSplitter(unittest.TestCase):
    def test_split_makes_two_ok_files(self):
        path = write_tmp(make_many())
        out = os.path.splitext(path)[0] + "_split"
        try:
            self.assertEqual(split_file(path), 0)
            main = os.path.join(out, os.path.basename(path))
            helpers = os.path.join(out, "helpers.py")
            self.assertEqual(check_one(main, LIMITS)["problems"], [])
            self.assertEqual(check_one(helpers, LIMITS)["problems"], [])
            before = subprocess.run([sys.executable, path],
                                    capture_output=True, text=True)
            after = subprocess.run([sys.executable, main],
                                   capture_output=True, text=True)
            self.assertEqual(before.stdout, after.stdout)
        finally:
            shutil.rmtree(out, ignore_errors=True)
            os.remove(path)

    def test_one_function_cannot_split(self):
        path = write_tmp("def only():\n    return 1\n")
        try:
            self.assertEqual(split_file(path), 1)
        finally:
            os.remove(path)

    def test_dry_run_writes_nothing(self):
        path = write_tmp(make_many())
        out = os.path.splitext(path)[0] + "_split"
        try:
            self.assertEqual(split_file(path, dry_run=True), 0)
            self.assertFalse(os.path.exists(out))
        finally:
            os.remove(path)


if __name__ == "__main__":
    unittest.main()
