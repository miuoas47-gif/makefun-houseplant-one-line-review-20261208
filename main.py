#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

A deterministic program: it writes exactly one line -- the houseplant's
one-line review of its human -- to entry.txt in the output directory.
No arguments, no randomness, no clock, no network, stdlib only.
"""

import os
import sys

REVIEW = (
    "Five stars: he waters me on schedule, talks to me like a coworker, "
    "and only panics when I droop -- the most consistent manager "
    "I have ever had."
)

OUTPUT_FILENAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"


def review_line() -> str:
    """Return the review, enforcing the one-line rule at runtime."""
    line = REVIEW.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if not line:
        raise ValueError("review must not be empty")
    return line


def main() -> int:
    out_dir = os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(review_line() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
