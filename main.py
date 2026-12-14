#!/usr/bin/env python3
"""Write the phone-battery entry to the grading output path."""

import os

TEXT = (
    "You paid $9 to deliver $7 fries; at 3%, I'm somehow "
    "still responsible for your morning alarm."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if len(TEXT.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("entry must be a single line")
    if not TEXT.strip() or len(TEXT.split()) > 25 or len(TEXT) > 200:
        raise ValueError("entry must be non-empty, one line, <=25 words, <=200 chars")

    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
