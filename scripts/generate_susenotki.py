#!/usr/bin/env python3
"""Generate the Markdown version of susenotki.txt."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "susenotki.txt"
DESTINATION = ROOT / "susenotki.md"
DIRECTORY_LINE = re.compile(r"^(/[^:]+/)\s*:\s*(.*)$")
PATH = re.compile(r"/(?:[\w.-]+/)*[\w.-]+/?")


def markdown_path(text: str) -> str:
    return PATH.sub(lambda match: f"`{match.group(0)}`", text)


def format_lines(lines: list[str]) -> list[str]:
    blocks = []
    paragraph = []
    bullets = []

    def flush_paragraph() -> None:
        if paragraph:
            blocks.append(markdown_path(" ".join(paragraph)))
            paragraph.clear()

    def flush_bullets() -> None:
        if bullets:
            blocks.append("\n".join(bullets))
            bullets.clear()

    for line in lines:
        line = line.strip()
        if line.startswith(("- ", "– ")):
            flush_paragraph()
            bullets.append(f"- {markdown_path(line[2:])}")
        elif bullets:
            bullets[-1] += f" {markdown_path(line)}"
        else:
            paragraph.append(line)

    flush_paragraph()
    flush_bullets()
    return blocks


def generate_markdown(source: str) -> str:
    blocks = re.split(r"\n\s*\n", source.strip())
    output = []

    for index, block in enumerate(blocks):
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if not lines:
            continue

        if index == 0 and lines[0].strip("- ").upper() == "SYSTEM PLIKÓW":
            output.append("# System plików")
            continue

        if lines[0].lower() == "ważne katalogi w linuksie:":
            output.append("## Ważne katalogi w Linuksie")
            continue

        directory = DIRECTORY_LINE.match(lines[0])
        if directory:
            output.append(f"### `{directory.group(1)}`")
            output.extend(
                format_lines([directory.group(2), *lines[1:]])
            )
            continue

        output.extend(format_lines(lines))

    return "\n\n".join(output) + "\n"


def main() -> None:
    DESTINATION.write_text(
        generate_markdown(SOURCE.read_text(encoding="utf-8")),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
