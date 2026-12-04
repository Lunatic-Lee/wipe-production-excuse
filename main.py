#!/usr/bin/env python3
"""Write the excuse blurted out after wiping production to /output/entry.txt."""

import os

ENTRY = "It was just the staging database. The one called prod-staging. In production."
OUTPUT_PATH = "/output/entry.txt"


def main():
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
