"""Run the whole test suite with a single command.

Usage:
    python test_main.py
"""

import sys
import pytest


def main():
    """Run every test in the tests folder and return pytest's exit code."""
    return pytest.main(["tests", "-v"])


if __name__ == "__main__":
    sys.exit(main())
