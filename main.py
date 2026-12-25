"""Funniest One-Line Review of Your Own Life in 2026 — make.fun entry.

Writes the single review line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output as the kit specifies).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Two stars: 2026 was a slow art-house film where nothing happened "
    "for months — then my car, my tooth, and my landlord all sent "
    "bills in the same week."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validated_line() -> str:
    """Return the review line, refusing anything the gate would reject."""
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    return text


def main() -> None:
    text = validated_line()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
