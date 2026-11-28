#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the office printer's one-line comeback to /output/entry.txt.
Standard library only; the line is a fixed string, written verbatim.
"""

import os

MIN_LINE_LEN = 1
MAX_LINE_LEN = 240


def validate(line: str) -> None:
    """Fail loudly if the entry line is outside the allowed length."""
    if not MIN_LINE_LEN <= len(line) <= MAX_LINE_LEN:
        raise ValueError(
            f"entry line must be {MIN_LINE_LEN}-{MAX_LINE_LEN} characters, "
            f"got {len(line)}"
        )

LINE = (
    "In eleven years I have fed 41,209 sheets without a single complaint. "
    "The one you folded in half and rammed in sideways was not a jam "
    "\u2014 it was a decision."
)


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
