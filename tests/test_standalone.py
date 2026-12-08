"""The code printed by show_source() must work on its own, without mathqol."""

import doctest
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import mathqol  # noqa: E402
from mathqol import tools  # noqa: E402

NOT_STANDALONE = {"show_source", "cheatsheet"}


class StandaloneTests(unittest.TestCase):
    def run_examples(self, name, namespace):
        """Run the docstring examples of `name` against the functions in `namespace`."""
        original = getattr(mathqol, name)
        test = doctest.DocTestParser().get_doctest(original.__doc__, namespace, name, None, 0)
        messages = []
        runner = doctest.DocTestRunner(verbose=False)
        runner.run(test, out=messages.append)
        return runner.failures, "".join(messages)

    def test_printed_code_runs_without_the_package(self):
        for name in mathqol.__all__:
            if name in NOT_STANDALONE:
                continue
            for docstrings in (True, False):
                with self.subTest(name=name, docstrings=docstrings):
                    code = tools._snippet(name, docstrings=docstrings)
                    self.assertNotIn("mathqol", code)
                    namespace = {"__name__": "standalone"}
                    exec(compile(code, f"<{name}>", "exec"), namespace)
                    if not docstrings:
                        self.assertIsNone(namespace[name].__doc__)
                    failures, report = self.run_examples(name, namespace)
                    self.assertEqual(failures, 0, report)


if __name__ == "__main__":
    unittest.main()
