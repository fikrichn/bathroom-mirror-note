"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes the one-line mirror note to /output/entry.txt.
"""

import os

LINE = (
    "You look tired, love — coffee's on, your shirt's inside-out, "
    "and I still choose you before I'm even fully awake."
)
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Mirror-note gate check: 1..140 chars, exactly one line, trimmed."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be 1..{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("read-back mismatch: file on disk differs from LINE")
    print(LINE)


if __name__ == "__main__":
    main()
