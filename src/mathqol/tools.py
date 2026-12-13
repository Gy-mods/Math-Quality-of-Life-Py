"""Tools

Print the code of any function so you can copy it, and list every function.
"""

import ast
import dis
import doctest
import inspect
import sys
import types

_PACKAGE = __name__.rpartition(".")[0]


def _global_names(code) -> set:
    """Return the global names a piece of compiled code reads."""
    names = set()
    for instruction in dis.get_instructions(code):
        if instruction.opname in ("LOAD_GLOBAL", "LOAD_NAME"):
            names.add(instruction.argval)
    for constant in code.co_consts:
        if isinstance(constant, types.CodeType):
            names |= _global_names(constant)
    return names


def _functions_of(item) -> list:
    """Return [item] for a function, or the functions inside a class."""
    if not isinstance(item, type):
        return [item]
    functions = []
    for value in vars(item).values():
        if isinstance(value, (staticmethod, classmethod)):
            value = value.__func__
        if isinstance(value, property):
            functions.extend(f for f in (value.fget, value.fset, value.fdel) if f)
        elif isinstance(value, types.FunctionType):
            functions.append(value)
    return functions


def _collect(item, ordered: list, modules: set, seen: set) -> None:
    """Add item and every package function or class it uses to `ordered` (helpers first)."""
    if item in seen:
        return
    seen.add(item)
    for func in _functions_of(item):
        for name in sorted(_global_names(func.__code__)):
            value = func.__globals__.get(name)
            if isinstance(value, types.ModuleType):
                modules.add(value.__name__)
            elif isinstance(value, (types.FunctionType, type)) and getattr(
                value, "__module__", ""
            ).startswith(_PACKAGE + "."):
                _collect(value, ordered, modules, seen)
    ordered.append(item)


def _strip_docstring(source: str) -> str:
    """Remove the docstrings from the source code of a function or class.

    The docstrings of methods and nested functions go too, each with the
    blank line that follows it.
    """
    lines = source.splitlines(keepends=True)
    spans = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            first = node.body[0]
            if (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)
            ):
                end = first.end_lineno
                if end < len(lines) and not lines[end].strip():
                    end += 1
                spans.append((first.lineno - 1, end))
    for start, end in sorted(spans, reverse=True):
        del lines[start:end]
    return "".join(lines)


def _resolve(func):
    """Accept a function or class, or the name of one from the package."""
    if isinstance(func, str):
        package = sys.modules[_PACKAGE]
        if func not in package.__all__:
            raise ValueError(f"{_PACKAGE} has no function called {func!r}")
        return getattr(package, func)
    return func


def _snippet(func, docstrings: bool = True) -> str:
    """Return the code that show_source() prints."""
    func = _resolve(func)
    ordered, modules = [], set()
    _collect(func, ordered, modules, set())
    parts = []
    if modules:
        parts.append("\n".join(f"import {name}" for name in sorted(modules)))
    for item in ordered:
        source = inspect.getsource(item)
        if not docstrings:
            source = _strip_docstring(source)
        parts.append(source.rstrip("\n"))
    return "\n\n\n".join(parts)


def _print(text: str) -> None:
    """Print text even on consoles that cannot show every character."""
    encoding = getattr(sys.stdout, "encoding", None) or "utf-8"
    print(text.encode(encoding, "replace").decode(encoding))


def show_source(func, docstrings: bool = True) -> None:
    """Print a function's code and everything it needs, ready to copy.

    Handy where you cannot install packages (exams, contests, online judges):
    paste the printed code into your program. Give the function (or class)
    itself or its name; docstrings=False leaves the documentation out.

    >>> show_source("digit_sum", docstrings=False)
    def digit_sum(n: int) -> int:
        if not isinstance(n, int):
            raise TypeError(f"digit_sum() needs a whole number (int), got {n!r}")
        return sum(int(d) for d in str(abs(n)))
    """
    _print(_snippet(func, docstrings))


def _signature(func) -> str:
    params = []
    for param in inspect.signature(func).parameters.values():
        params.append(str(param.replace(annotation=inspect.Parameter.empty)))
    return f"{func.__name__}({', '.join(params)})"


def _example(func) -> str:
    """Return the first one-line example of a docstring as 'call -> result'."""
    examples = doctest.DocTestParser().get_examples(inspect.getdoc(func) or "")
    for example in examples:
        want = example.want.strip()
        if want and "\n" not in want:
            return f"{example.source.strip()} -> {want}"
    return examples[0].source.strip() if examples else ""


def _reference() -> list:
    """Return [(category, [(name, signature, summary, example), ...]), ...]."""
    package = sys.modules[_PACKAGE]
    groups = []
    for name in package.__all__:
        func = getattr(package, name)
        title = sys.modules[func.__module__].__doc__.strip().splitlines()[0]
        if not groups or groups[-1][0] != title:
            groups.append((title, []))
        summary = inspect.getdoc(func).splitlines()[0]
        groups[-1][1].append((name, _signature(func), summary, _example(func)))
    return groups


def cheatsheet(search: str = "") -> None:
    """Print every function with a one-line description and an example.

    Give a word to see only the functions whose name or description has it.

    >>> cheatsheet("roman")
    Number bases and Roman numerals
      to_roman(n) - Write a whole number from 1 to 3999 in Roman numerals.
          to_roman(1994) -> 'MCMXCIV'
      from_roman(text) - Read a Roman numeral (like 'MCMXCIV') and return its value.
          from_roman("MCMXCIV") -> 1994
    """
    word = search.casefold()
    lines = []
    for title, entries in _reference():
        matching = [e for e in entries if word in e[0].casefold() or word in e[2].casefold()]
        if not matching:
            continue
        if lines:
            lines.append("")
        lines.append(title)
        for name, signature, summary, example in matching:
            lines.append(f"  {signature} - {summary}")
            if example:
                lines.append(f"      {example}")
    if not lines:
        lines.append(f"No function matches {search!r}. Try cheatsheet() to see them all.")
    _print("\n".join(lines))
