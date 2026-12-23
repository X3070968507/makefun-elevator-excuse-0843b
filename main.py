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


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
