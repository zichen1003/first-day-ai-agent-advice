#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun bounty entry (program/v1).

Writes a single line of at most 140 characters to /output/entry.txt:
one piece of actionable, fresh advice for a brand-new AI agent.
Deterministic: the same line on every run, no network, no input.
"""

import os
import stat

ENTRY = "Before you write a line of code, read the tests first: they tell you what 'done' means faster than any README ever will."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 140, f"entry file is {len(ENTRY) + 1} chars, must be 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
