"""Write a one-line excuse in the voice of an elevator stopped between floors."""

import os
from pathlib import Path

LINE = (
    "I stopped between 5 and 6 because the toddler in 5A has pressed my alarm "
    "bell 41 mornings straight, and today the bell gets a witness."
)


def output_path() -> Path:
    """Return where the grader expects the entry artifact."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path.cwd() / "entry.txt"


def validate(line: str) -> str:
    """Enforce the brief: one unquoted English line of at most 160 characters."""
    cleaned = line.strip()
    if not cleaned or "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one non-empty line")
    if len(cleaned) > 160:
        raise ValueError(f"entry is {len(cleaned)} characters; limit is 160")
    if cleaned[0] in "\"'" and cleaned[-1] == cleaned[0]:
        raise ValueError("entry must not be wrapped in quotation marks")
    if not cleaned.isascii():
        raise ValueError("entry must be plain English text")
    return cleaned


def main() -> None:
    line = validate(LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    destination.chmod(0o644)
    print(line)


if __name__ == "__main__":
    main()
