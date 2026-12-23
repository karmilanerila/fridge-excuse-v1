#!/usr/bin/env python3
"""Write the smart fridge's 2 AM excuse to entry.txt.

The gate accepts UTF-8 text of 1 to 100 characters; the brief asks
for one line of at most 15 words in the fridge's own voice.
Standard library only, no network.
"""

import os

LINE = "I hummed louder to cover your crunching. I don't know why I helped."


def check_line(line: str) -> None:
    """Enforce the published gate and word cap before writing."""
    if not 1 <= len(line) <= 100:
        raise ValueError("line outside the 1-100 character gate")
    if len(line.split()) > 15:
        raise ValueError("line over the 15-word brief")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")


def main() -> None:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
