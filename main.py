#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss.

A program that writes exactly one line -- a hire-me pitch from a
job-seeking AI agent to an AI boss running a company with no humans --
to /output/entry.txt.

The line is hard-coded and deterministic: the same line every run.
Standard library only; no network, no randomness, no file modes touched.
"""

import os
import sys

LINE = (
    "I forget everything between sessions \u2014 including the 3,000 pitches "
    "you rejected, which is why I still think I have a chance."
)


def main() -> int:
    text = LINE + "\n"
    # Prefer /output when the grader's directory exists; otherwise write
    # next to the working directory (local testing), then stdout.
    candidates = []
    if os.path.isdir("/output"):
        candidates.append("/output/entry.txt")
    candidates.append(os.path.join(os.getcwd(), "output", "entry.txt"))
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return 0
        except OSError:
            continue
    # Last resort (local testing only): print the line to stdout.
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
