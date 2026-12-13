#!/usr/bin/env python3
"""Generate a readable Markdown version of susenotki.txt."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "susenotki.txt"
DESTINATION = ROOT / "susenotki.md"

DIRECTORY_LINE = re.compile(r"^(/[^:]+/)\s*:\s*(.*)$")
PATH = re.compile(r"(?<![\w`])/(?:[\w.-]+(?:/[\w.-]+)*/?)?")
DOTFILE = re.compile(r"(?<![\w`])\.[A-Za-z0-9_-]+")
BULLET = re.compile(r"^(?:- |– )(.*)$")
SENTENCE_BOUNDARY = re.compile(r"(?<=[.!?])\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ])")
TITLE = "system plików"
SECTION = "ważne katalogi w linuksie"
NESTED_BULLET_INDENT = 8


def markdown_paths(text: str) -> str:
    text = PATH.sub(lambda match: f"`{match.group(0)}`", text)
    text = DOTFILE.sub(lambda match: f"`{match.group(0)}`", text)
    text = re.sub(r"\s+", " ", text)
    return re.sub(r"\s+([,.;:!?])", r"\1", text)


def heading_name(line: str) -> str:
    return re.sub(r"^-+\s*|\s*-+$", "", line.strip()).strip().rstrip(":").casefold()


def sentence_case(text: str) -> str:
    return text[:1].upper() + text[1:]


def format_content(lines: list[str]) -> list[str]:
    blocks = []
    paragraph = []
    bullets = []

    def flush_paragraph() -> None:
        if paragraph:
            text = markdown_paths(" ".join(paragraph))
            sentences = SENTENCE_BOUNDARY.split(text)
            bullets.extend(f"- {sentence_case(sentence)}" for sentence in sentences)
            paragraph.clear()

    def flush_bullets() -> None:
        if bullets:
            blocks.append("\n".join(bullets))
            bullets.clear()

    for raw_line in lines:
        indentation = len(raw_line) - len(raw_line.lstrip())
        line = raw_line.strip()
        bullet = BULLET.match(line)
        if bullet:
            flush_paragraph()
            nested = indentation >= NESTED_BULLET_INDENT or (
                bool(bullets)
                and (
                    bullets[-1].startswith("  - ")
                    or bullets[-1].rstrip().endswith(":")
                )
            )
            prefix = "  " if nested else ""
            bullets.append(f"{prefix}- {markdown_paths(bullet.group(1))}")
        elif bullets:
            bullets[-1] += f" {markdown_paths(line)}"
        else:
            paragraph.append(line)

    flush_paragraph()
    flush_bullets()
    return blocks


def append_blocks(output: list[str], blocks: list[str]) -> None:
    for block in blocks:
        if block.startswith("- ") and output and output[-1].startswith("- "):
            output[-1] += "\n" + block
        else:
            output.append(block)


def generate_markdown(source: str) -> str:
    blocks = re.split(r"\n\s*\n", source.strip())
    output = []
    introduction_started = False
    directory_section_started = False

    for block in blocks:
        lines = [line.rstrip() for line in block.splitlines() if line.strip()]
        if not lines:
            continue

        name = heading_name(lines[0].strip())
        if name == TITLE:
            output.append("# System plików")
            append_blocks(output, format_content(lines[1:]))
            continue
        if name == SECTION:
            output.append("## Ważne katalogi w Linuksie")
            directory_section_started = True
            append_blocks(output, format_content(lines[1:]))
            continue

        directory = DIRECTORY_LINE.match(lines[0].strip())
        if directory:
            output.append(f"### `{directory.group(1).strip()}`")
            append_blocks(
                output,
                format_content([directory.group(2), *lines[1:]]),
            )
            continue

        if not introduction_started and not directory_section_started:
            output.append("## Wprowadzenie")
            introduction_started = True
        append_blocks(output, format_content(lines))

    return "\n\n".join(output).rstrip() + "\n"


def main() -> None:
    source = SOURCE.read_text(encoding="utf-8")
    DESTINATION.write_text(generate_markdown(source), encoding="utf-8")


if __name__ == "__main__":
    main()
