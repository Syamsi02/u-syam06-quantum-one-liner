#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
Pure Python standard library only.
"""

import os

LINE = (
    "I ran your code in every universe at once. "
    "In 14 billion of them it works \u2014 "
    "in this one, you're reading the error log."
)


def main():
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
