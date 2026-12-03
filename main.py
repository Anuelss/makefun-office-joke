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


def joke() -> str:
    """The one-line office joke."""
    return (
        "My commute is 40 minutes in traffic so I can sit in a different "
        "chair and be unavailable in person instead of by email."
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke() + "\n")


if __name__ == "__main__":
    main()
