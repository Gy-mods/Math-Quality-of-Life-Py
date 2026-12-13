"""Checks on the package as a whole: exports, docs, compatibility, README, CLI."""

import ast
import doctest
import importlib.util
import inspect
import os
import pathlib
import re
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

import mathqol  # noqa: E402


class PackageTests(unittest.TestCase):
    def test_all_lists_every_public_function_once(self):
        public = {name for name, value in vars(mathqol).items()
                  if (inspect.isfunction(value) or inspect.isclass(value))
                  and not name.startswith("_")}
        self.assertEqual(public, set(mathqol.__all__))
        self.assertEqual(len(mathqol.__all__), len(set(mathqol.__all__)))

    def test_every_function_has_a_summary_and_an_example(self):
        parser = doctest.DocTestParser()
        for name in mathqol.__all__:
            with self.subTest(name=name):
                doc = inspect.getdoc(getattr(mathqol, name))
                summary = doc.splitlines()[0]
                self.assertTrue(summary.endswith("."))
                self.assertLessEqual(len(summary), 80)
                self.assertTrue(parser.get_examples(doc))

    def test_source_is_python_3_8_syntax(self):
        for path in SRC.rglob("*.py"):
            with self.subTest(file=path.name):
                ast.parse(path.read_text(encoding="utf-8"), str(path), feature_version=(3, 8))

    def test_no_standard_library_features_newer_than_3_8(self):
        forbidden = [
            r"math\.lcm", r"\.removeprefix\(", r"\.removesuffix\(", r"itertools\.pairwise",
            r"\.bit_count\(", r"functools\.cache\b", r"\bzoneinfo\b", r"\bgraphlib\b",
            r"\b(list|dict|tuple|set|type)\[", r"\w \| None",
        ]
        for path in SRC.rglob("*.py"):
            text = path.read_text(encoding="utf-8")
            for pattern in forbidden:
                with self.subTest(file=path.name, pattern=pattern):
                    self.assertIsNone(re.search(pattern, text))

    def load_script(self, name):
        spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_readme_references_are_up_to_date(self):
        make_readme = self.load_script("make_readme")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for language in ("en", "hu"):
            with self.subTest(language=language):
                self.assertEqual(make_readme.current_reference(readme, language),
                                 make_readme.build_reference(language),
                                 "README.md is out of date, run: python scripts/make_readme.py")

    def test_every_function_has_a_hungarian_summary(self):
        readme_hu = self.load_script("readme_hu")
        self.assertEqual(set(readme_hu.SUMMARIES), set(mathqol.__all__))
        for name, summary in readme_hu.SUMMARIES.items():
            with self.subTest(name=name):
                self.assertTrue(summary.endswith("."))
        titles = {sys.modules[getattr(mathqol, name).__module__].__doc__.strip().splitlines()[0]
                  for name in mathqol.__all__}
        self.assertEqual(set(readme_hu.TITLES), titles)

    def test_readme_count_and_copy_example_match_the_code(self):
        from mathqol import tools

        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        count = len(mathqol.__all__)
        self.assertIn(f"{count} ready-made helpers", readme)
        self.assertIn(f"{count} kész segédeszköz", readme)
        expected = tools._snippet("is_perfect", docstrings=False)
        blocks = readme.split('>>> show_source("is_perfect", docstrings=False)\n')[1:]
        self.assertEqual(len(blocks), 2)  # the English and the Hungarian part
        for block in blocks:
            self.assertEqual(block.split("```")[0].rstrip("\n"), expected)

    def test_version_lives_in_one_place(self):
        self.assertRegex(mathqol.__version__, r"^\d+\.\d+\.\d+$")
        pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('dynamic = ["version"]', pyproject)
        self.assertIn('version = { attr = "mathqol.__version__" }', pyproject)

    def test_pyproject_metadata(self):
        try:
            import tomllib
        except ImportError:
            self.skipTest("tomllib needs Python 3.11 or newer")
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
        self.assertEqual(project["name"], "mathqol")
        self.assertEqual(project["requires-python"], ">=3.8")
        self.assertEqual(project["license"], "MIT")
        self.assertTrue((ROOT / project["readme"]).is_file())
        for name in project["license-files"]:
            self.assertTrue((ROOT / name).is_file())

    def test_command_line(self):
        env = dict(os.environ, PYTHONPATH=str(SRC), PYTHONIOENCODING="utf-8")
        result = subprocess.run(
            [sys.executable, "-m", "mathqol", "roman"],
            capture_output=True, text=True, encoding="utf-8", env=env, cwd=str(ROOT.parent),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("to_roman(n)", result.stdout)


if __name__ == "__main__":
    unittest.main()
