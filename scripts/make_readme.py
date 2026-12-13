"""Rebuild the function references in README.md (English and Hungarian).

The English table comes from the docstrings, the Hungarian one from
scripts/readme_hu.py. Run it from the project folder after adding or changing
a function:

    python scripts/make_readme.py
"""

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import readme_hu  # noqa: E402
from mathqol import tools  # noqa: E402

README = ROOT / "README.md"
MARKERS = {
    "en": ("<!-- reference:start -->", "<!-- reference:end -->"),
    "hu": ("<!-- reference-hu:start -->", "<!-- reference-hu:end -->"),
}
HEADERS = {
    "en": "| Function | What it does | Example |",
    "hu": "| Függvény | Mit csinál | Példa |",
}


def _markdown(text: str) -> str:
    """Escape the characters that would break a Markdown table cell."""
    return text.replace("|", "\\|").replace("*", "\\*")


def build_reference(language: str = "en") -> str:
    lines = []
    for title, entries in tools._reference():
        heading = readme_hu.TITLES[title] if language == "hu" else title
        lines += [f"### {heading}", "", HEADERS[language], "| --- | --- | --- |"]
        for name, signature, summary, example in entries:
            text = readme_hu.SUMMARIES[name] if language == "hu" else summary
            call, _, result = example.partition(" -> ")
            shown = f"`{call}` → `{result}`" if result else f"`{call}`"
            lines.append(f"| `{signature}` | {_markdown(text)} | {shown} |")
        lines.append("")
    return "\n".join(lines).strip()


def current_reference(text: str, language: str = "en") -> str:
    start, end = MARKERS[language]
    return text[text.index(start) + len(start):text.index(end)].strip()


def main() -> None:
    text = README.read_text(encoding="utf-8")
    for language, (start_marker, end_marker) in MARKERS.items():
        start = text.index(start_marker) + len(start_marker)
        end = text.index(end_marker)
        text = text[:start] + "\n\n" + build_reference(language) + "\n\n" + text[end:]
    README.write_text(text, encoding="utf-8")
    count = sum(len(entries) for _, entries in tools._reference())
    print(f"README.md updated: {count} functions, English and Hungarian")


if __name__ == "__main__":
    main()
