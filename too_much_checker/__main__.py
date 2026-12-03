"""Run the tool with: python -m too_much_checker <folder>."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
