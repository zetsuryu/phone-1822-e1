#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — Entry #1.

Writes a single funny line about the moment a phone dies at 1% battery
to /output/entry.txt. Standard library only.
"""

import os

LINE = "My phone hit 1% three steps from the charger and collapsed like a marathon runner who could see the finish line."
OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(text):
    """Check the line against the gate: 1-140 chars, UTF-8, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(text)}")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")
    return True


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
