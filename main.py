#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the office printer's one-line comeback to /output/entry.txt.
Standard library only; the line is a fixed string, written verbatim.
"""

import os

LINE = (
    "In eleven years I have fed 41,209 sheets without a single complaint. "
    "The one you folded in half and rammed in sideways was not a jam "
    "\u2014 it was a decision."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
