#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes the entry line to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.
"""

import os

ENTRY = "Sorry I'm late, boss \u2014 my alarm clock unionised overnight and refused to ring until I agreed to its demands."

assert isinstance(ENTRY, str)
assert 1 <= len(ENTRY) <= 159, "entry must be 1-159 characters"
assert ENTRY.strip() and "\n" not in ENTRY, "entry must be a single non-blank line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
