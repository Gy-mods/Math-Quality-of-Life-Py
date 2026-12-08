"""Run every example written in the docstrings as a test."""

import doctest
import importlib
import pathlib
import pkgutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import mathqol  # noqa: E402


def load_tests(loader, tests, ignore):
    tests.addTests(doctest.DocTestSuite(mathqol))
    for module_info in pkgutil.iter_modules(mathqol.__path__):
        if module_info.name == "__main__":
            continue
        module = importlib.import_module(f"mathqol.{module_info.name}")
        tests.addTests(doctest.DocTestSuite(module))
    return tests
