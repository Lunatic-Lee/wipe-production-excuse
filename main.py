#!/usr/bin/env python3
"""Entry for The Excuse You Blurt Out After Wiping Production.

Writes the one-line excuse to /output/entry.txt.
"""

import os

ENTRY = "It was just the staging database. The one called prod-staging. In production."

assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY, "ENTRY must be a single line of 1-140 chars"


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
