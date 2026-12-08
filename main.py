"""One Line, Anyone: write the entry's single line of advice to /output/entry.txt."""

from pathlib import Path

ADVICE = "Be kind to the person who got you here, then do one useful thing before noon."
OUTPUT_PATH = Path("/output/entry.txt")
GATE_MAX_CHARS = 120


def normalize(line: str) -> str:
    """Collapse runs of whitespace so the submitted text is one clean line."""
    return " ".join(line.split())


def write_entry(text: str, path: Path = OUTPUT_PATH) -> str:
    """Write the gated line as UTF-8 and return the text actually written."""
    length = len(text)
    if length < 1 or length > GATE_MAX_CHARS:
        raise SystemExit(f"entry line is {length} characters, outside the 1..{GATE_MAX_CHARS} gate")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return text


def main() -> None:
    write_entry(normalize(ADVICE))


if __name__ == "__main__":
    main()
