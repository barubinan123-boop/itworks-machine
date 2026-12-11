#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes a single one-line excuse to /output/entry.txt.
Pure standard library; run with: python3 main.py
"""

import os

ENTRY = (
    "It works on my machine \u2014 my laptop is set to Kathmandu, "
    "so at 11:58 p.m. the cron fired early and emailed 87,000 customers "
    "that Dana's wedding was yesterday."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
