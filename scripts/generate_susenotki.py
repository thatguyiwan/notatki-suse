#!/usr/bin/env python3
"""Generate a readable Markdown version of susenotki.txt."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "susenotki.txt"
DESTINATION = ROOT / "susenotki.md"

DIRECTORY_LINE = re.compile(r"^(/[^:]+/)\s*:\s*(.*)$")
DEFINITION_LINE = re.compile(r"^([^:]{1,60}?)\s*:\s*(.*)$")
PATH = re.compile(r"(?<![\w`])/(?:[\w.-]+(?:/[\w.-]+)*/?)?")
DOTFILE = re.compile(r"(?<![\w`])\.[A-Za-z0-9_-]+")
BULLET = re.compile(r"^(?:- |– )(.*)$")
QUOTED_COMMAND = re.compile(r'^"[^"]+"\s')
COMMAND_EXAMPLE = re.compile(
    r"^(?P<bullet>(?:- |– )?)"
    r"(?P<command>(?:grep|egrep)\s+(?:-[A-Za-z]+\s+)?"
    r"(?:'[^']*'|\"[^\"]*\"|\S+)\s+\S+)"
    r"[ \t]+(?P<description>\S.*)$"
)
NUMBERED_HEADING = re.compile(r"^(\d+(?:\.\d+)*\.?)\s+(.+?)\s*:?$")
TITLE = "system plików"
SECTION = "ważne katalogi w linuksie"


def markdown_paths(text: str) -> str:
    text = PATH.sub(lambda match: f"`{match.group(0)}`", text)
    text = DOTFILE.sub(lambda match: f"`{match.group(0)}`", text)
    text = re.sub(r"\s+", " ", text)
    return re.sub(r"\s+([,.;:!?])", r"\1", text)


def heading_name(line: str) -> str:
    return clean_heading(line).rstrip(":").casefold()


def clean_heading(line: str) -> str:
    return re.sub(r"^-+\s*|\s*-+$", "", line.strip()).strip()


def inline_code(text: str) -> str:
    longest_backtick_run = max(
        (len(run) for run in re.findall(r"`+", text)),
        default=0,
    )
    delimiter = "`" * (longest_backtick_run + 1)
    padding = " " if text.startswith("`") or text.endswith("`") else ""
    return f"{delimiter}{padding}{text}{padding}{delimiter}"


def normalize_command_spacing(command: str) -> str:
    normalized = []
    quote = None
    escaped = False

    for character in command:
        if escaped:
            normalized.append(character)
            escaped = False
        elif character == "\\" and quote != "'":
            normalized.append(character)
            escaped = True
        elif quote:
            normalized.append(character)
            if character == quote:
                quote = None
        elif character in {"'", '"'}:
            quote = character
            normalized.append(character)
        elif character.isspace():
            if normalized and normalized[-1] != " ":
                normalized.append(" ")
        else:
            normalized.append(character)

    return "".join(normalized).strip()


def numbered_heading(line: str) -> tuple[int, str, str] | None:
    match = NUMBERED_HEADING.match(clean_heading(line))
    if not match:
        return None

    number = match.group(1)
    title = match.group(2).rstrip(":").strip()
    title = title[:1].upper() + title[1:]
    return len(number.rstrip(".").split(".")), number, f"{number} {title}"


def format_content(lines: list[str]) -> list[str]:
    blocks = []
    paragraph = []
    bullets = []

    def flush_paragraph() -> None:
        if paragraph:
            blocks.append(markdown_paths(" ".join(paragraph)))
            paragraph.clear()

    def flush_bullets() -> None:
        if bullets:
            blocks.append("\n".join(bullets))
            bullets.clear()

    for raw_line in lines:
        indentation = len(raw_line) - len(raw_line.lstrip())
        line = raw_line.strip()
        command = COMMAND_EXAMPLE.match(line)
        if command:
            flush_paragraph()
            flush_bullets()
            blocks.append(
                f"{command.group('bullet')}"
                f"{inline_code(normalize_command_spacing(command.group('command')))} — "
                f"{markdown_paths(command.group('description'))}"
            )
            continue

        bullet = BULLET.match(line)
        if bullets and indentation >= 4 and QUOTED_COMMAND.match(line):
            bullets.append(f"  - {markdown_paths(line)}")
        elif bullet:
            flush_paragraph()
            bullets.append(f"- {markdown_paths(bullet.group(1))}")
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
    current_section_number = ""

    for block in blocks:
        lines = [line.rstrip() for line in block.splitlines() if line.strip()]
        if not lines:
            continue

        numbered = numbered_heading(lines[0])
        if numbered:
            level, number, title = numbered
            output.append(f"{'#' * min(level, 6)} {title}")
            if level > 1:
                directory_section_started = True
            current_section_number = number.rstrip(".")
            append_blocks(output, format_content(lines[1:]))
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

        definition = DEFINITION_LINE.match(lines[0].strip())
        if current_section_number == "1.3" and definition:
            label = definition.group(1).strip()
            label = label[:1].upper() + label[1:]
            output.append(f"### {label}")
            append_blocks(
                output,
                format_content([definition.group(2), *lines[1:]]),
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
