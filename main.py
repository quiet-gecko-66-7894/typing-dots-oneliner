#!/usr/bin/env python3
"""Typing Dots, Then Nothing — a one-line entry for make.fun.

The program writes a single funny line to the output file: the thought that
crosses your mind while you watch someone type a reply and then stop, the
typing dots blinking on and then gone. Deterministic: the same bytes on
every run. No network, no input, no randomness, no clock.
"""

import os

LINE = "The dots blinked for four minutes while my soup went cold, then vanished \u2014 and now I'm the one typing, deleting, typing, deleting."

# The gate only accepts 1 to 140 characters: fail loudly here rather than
# hand the grader a line it cannot judge.
assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"


def output_path():
    """Where the line goes: the grader's output folder, or /output."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                        "entry.txt")


def main():
    path = output_path()
    # The folder may not exist on a fresh machine; make it first so the
    # first write never fails.
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the output as another user, so the file must be
    # readable by everyone.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
