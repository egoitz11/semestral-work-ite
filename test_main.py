"""Runs all the tests, use python test_main.py"""

import sys
import pytest


def main():
    """Run the tests folder with pytest"""
    return pytest.main(["tests", "-v"])


if __name__ == "__main__":
    sys.exit(main())
