"""Rebuild the function reference in README.md from the docstrings.

Run it from the project folder after adding or changing a function:

    python scripts/make_readme.py
"""

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from mathqol import tools  # noqa: E402

README = ROOT / "README.md"
START = "<!-- reference:start -->"
END = "<!-- reference:end -->"


def _markdown(text: str) -> str:
    """Escape the characters that would break a Markdown table cell."""
    return text.replace("|", "\\|").replace("*", "\\*")


def build_reference() -> str:
    lines = []
    for title, entries in tools._reference():
        lines += [f"### {title}", "", "| Function | What it does | Example |", "| --- | --- | --- |"]
        for name, signature, summary, example in entries:
            call, _, result = example.partition(" -> ")
            shown = f"`{call}` → `{result}`" if result else f"`{call}`"
            lines.append(f"| `{signature}` | {_markdown(summary)} | {shown} |")
        lines.append("")
    return "\n".join(lines).strip()


def current_reference(text: str) -> str:
    return text[text.index(START) + len(START):text.index(END)].strip()


def main() -> None:
    text = README.read_text(encoding="utf-8")
    start = text.index(START) + len(START)
    end = text.index(END)
    README.write_text(text[:start] + "\n\n" + build_reference() + "\n\n" + text[end:], encoding="utf-8")
    count = sum(len(entries) for _, entries in tools._reference())
    print(f"README.md updated: {count} functions")


if __name__ == "__main__":
    main()
