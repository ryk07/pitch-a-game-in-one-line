#!/usr/bin/env python3
"""Pitch a Game in One Line -- entry program.

Writes a single original game pitch (at most 140 characters) to
/output/entry.txt. Stdlib only; the output path is absolute and never
depends on the working directory.
"""

from pathlib import Path

PITCH = (
    "MEMORY HARVEST: grow your childhood summers as crops \u2014 "
    "harvest one to feed your village, and that summer is gone from your mind forever."
)


def main() -> None:
    text = PITCH.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"pitch is {len(text)} characters, must be 1-140")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
