# Publishing mathqol on PyPI

After this, anyone can install the package with `pip install mathqol`.

## One-time setup

1. Create an account on https://pypi.org and turn on two-factor
   authentication (PyPI does not accept uploads without it).
2. Optional, for a dry run: create a second, separate account on
   https://test.pypi.org. It is a different site with its own accounts.
3. On PyPI go to Account settings → API tokens → Add API token.
   For the very first upload the scope has to be "Entire account", because
   the project does not exist yet. Copy the token (it starts with `pypi-`);
   PyPI shows it only once. Do the same on TestPyPI if you use it.
4. Install the build and upload tools:

   ```
   python -m pip install --upgrade build twine
   ```

## Every release

Run these in the project folder (the one with `pyproject.toml`).

1. Raise `__version__` in `src/mathqol/__init__.py`, for example 0.1.0 → 0.1.1.
   PyPI never accepts the same version twice, not even after deleting it.
2. Run the tests:

   ```
   python -m unittest discover -s tests
   ```

   If you changed a docstring, refresh the README first:
   `python scripts/make_readme.py`
3. Delete the old `dist` folder if there is one, then build:

   ```
   python -m build
   ```

   This creates `dist/mathqol-<version>-py3-none-any.whl` and
   `dist/mathqol-<version>.tar.gz`.
4. Check the files:

   ```
   python -m twine check dist/*
   ```

5. Optional dry run on TestPyPI, then install it from there in a fresh
   virtual environment to try it:

   ```
   python -m twine upload --repository testpypi dist/*
   python -m pip install --index-url https://test.pypi.org/simple/ mathqol
   ```

6. The real upload:

   ```
   python -m twine upload dist/*
   ```

   When twine asks for the API token, paste the PyPI token. If it asks for a
   username, the username is `__token__`.
7. Done. The project page is https://pypi.org/project/mathqol/ and anyone can
   install it:

   ```
   pip install mathqol
   pip install --upgrade mathqol
   ```

After the first upload, replace the account-wide token with a new one whose
scope is only the mathqol project, and delete the old token.
