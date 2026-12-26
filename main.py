#!/usr/bin/env python3
"""Excuse for waking up mid-meeting, delivered as one line.

The joke: the sleeper was never asleep, only buffering.
Running this file writes the line to entry.txt under the
output directory named by MAKEFUN_OUTPUT_DIR (default /output)
and echoes it to stdout for a quick sanity check.
"""

import os
import sys

EXCUSE = (
    "Sorry, I wasn't asleep — I was buffering the Q3 roadmap, "
    "and my eyelids were just the loading screen."
)
LIMIT = 160


def deliver(text: str) -> str:
    """Validate the line, persist it, and return where it went."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"line is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must stay on a single line")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return target


if __name__ == "__main__":
    deliver(EXCUSE)
    sys.stdout.write(EXCUSE + "\n")
