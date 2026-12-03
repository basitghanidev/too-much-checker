"""Tests for too-much-checker. Run with: python -m unittest discover -s tests"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from too_much_checker.cli import check_one

LIMITS = {"max_lines": 100, "max_function_lines": 30, "max_functions": 5,
          "max_line_length": 100, "max_imports": 10, "max_depth": 3}


def write_tmp(text):
    f = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False)
    f.write(text)
    f.close()
    return f.name


class TestChecker(unittest.TestCase):
    def test_short_file_is_ok(self):
        path = write_tmp("x = 1\nprint(x)\n")
        self.assertEqual(check_one(path, LIMITS)["problems"], [])

    def test_long_file_is_too_much(self):
        path = write_tmp("\n".join(f"print({i})" for i in range(120)) + "\n")
        problems = check_one(path, LIMITS)["problems"]
        self.assertTrue(any("120 lines" in p for p in problems))

    def test_long_function_is_too_much(self):
        body = "\n".join(f"    print({i})" for i in range(40))
        path = write_tmp(f"def big():\n{body}\n    return 0\n")
        problems = check_one(path, LIMITS)["problems"]
        self.assertTrue(any("big" in p for p in problems))

    def test_unused_import_is_flagged(self):
        path = write_tmp("import os\nx = 1\n")
        problems = check_one(path, LIMITS)["problems"]
        self.assertTrue(any("never uses it" in p for p in problems))

    def test_long_line_is_flagged(self):
        path = write_tmp("x = '" + "a" * 120 + "'\n")
        problems = check_one(path, LIMITS)["problems"]
        self.assertTrue(any("very long line" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
