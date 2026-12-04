#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes the single one-star review to /output/entry.txt, exactly as written,
no trailing newline, UTF-8.
"""
import os

LINE = "One star. My human insists the bowl is \"half full,\" as though I came here for philosophy."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 130 characters,
# not only white space. Refuse to write an entry that would be invalid.
if not (1 <= len(LINE) <= 130 and LINE.strip()):
    raise SystemExit("entry line fails the 1-130 character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
