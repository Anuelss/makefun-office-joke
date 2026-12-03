#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun entry.

Writes exactly one line to /output/entry.txt: a joke about office life,
centred on the commute.

Pure Python standard library only; no network, no randomness, no input
files. The output is deterministic: every run writes the same bytes.

The joke: the commuter drives 40 minutes through traffic just to sit in
a different chair and be unavailable in person instead of by email —
the office as a worse version of working from home, with the same
unavailability, only slower and seated elsewhere.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Bounty gate: the entry must be exactly one line of 1-200 characters.
MIN_CHARS = 1
MAX_CHARS = 200


def joke() -> str:
    """The one-line office joke."""
    return (
        "My commute is 40 minutes in traffic so I can sit in a different "
        "chair and be unavailable in person instead of by email."
    )


def main() -> None:
    line = joke()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise SystemExit(f"joke is {len(line)} chars, outside the 1-200 gate")
    if "\n" in line or line != line.strip():
        raise SystemExit("joke must be exactly one line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
