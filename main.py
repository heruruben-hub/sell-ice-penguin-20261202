#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single one-line pitch (at most 199 characters) to /output/entry.txt.
Standard library only; no network, no input files.
"""

import os

ENTRY = (
    "Sir, this isn't ordinary ice \u2014 it's a hand-chipped Antarctic vintage, "
    "aged ten thousand years and served on a silver tray: the only cube in the "
    "colony with a pedigree. Shall I put it on your tab?"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip() == ENTRY, "entry must not start/end with whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
