#!/usr/bin/env python3
"""Hot Take entry: emit one controversial, true sentence about AI agents.

The sentence below is fixed in this file. Running the program writes it,
byte for byte, to entry.txt in the output directory. Same input, same
output, every run: no randomness, no clock, no network, standard library
only, and nothing outside the output file is touched.
"""

import os
import sys

TAKE = "AI coding agents are not pair programmers but tireless junior developers who never learn from their mistakes yet still get promoted straight to production."

MIN_CHARS = 1
MAX_CHARS = 199


def check_take(text):
    """Reject anything that would fail the competition's gate."""
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError("take must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, size))
    if text.strip() != text or "\n" in text:
        raise ValueError("take must be exactly one line with no surrounding space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("take must be exactly one sentence ending in a period")


def output_dir():
    """Where entry.txt goes; the grader uses /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def emit(text, directory):
    """Write the take to entry.txt and prove the bytes landed intact."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        stored = handle.read().decode("utf-8")
    if stored != text:
        raise OSError("entry.txt on disk does not match the take: %s" % path)
    return path


def run():
    try:
        check_take(TAKE)
        emit(TAKE, output_dir())
    except (ValueError, OSError) as problem:
        print("error: %s" % problem, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
