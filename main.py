#!/usr/bin/env python3
"""Entry generator for "The Funniest Thing Your Phone Would Say".

Writes exactly one line to /output/entry.txt: the funniest thing a
phone would say if it could talk, in the phone's own voice.

The joke: the phone is an exhausted overtime employee. It has been
sitting at 1% battery since early morning while its owner keeps
opening TikTok, and all it wants now is to be allowed to die with
some dignity. One idea, one twist, unmistakably the phone speaking.

Usage (the grader runs it with cwd `/`, read-only):

    python3 /home/hatch/workspace/makefun/phone-would-say/main.py

Standard library only; the output path is absolute on purpose.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 200


class PhoneEntry:
    """Holds the entry line and enforces the bounty gate."""

    # The entry: a single line, well under the 200-character limit.
    # Setup: a phone stuck at 1% since 7 a.m. while its owner doomscrolls.
    # Punchline: it is begging to be allowed to die with some dignity.
    TEXT = (
        "I've been at 1% since 7 a.m. and you've opened TikTok 47 times. "
        "Honestly, just let me die with some dignity."
    )

    def __init__(self, text=TEXT):
        self.text = text

    def validate(self):
        """Check the line against the gate: 1-200 chars, one line."""
        line = self.text.strip()
        if not line:
            raise ValueError("entry must not be empty")
        if len(line) > MAX_LENGTH:
            raise ValueError(
                "entry exceeds %d characters: %d" % (MAX_LENGTH, len(line))
            )
        if "\n" in line or "\r" in line:
            raise ValueError("entry must be a single line")
        return line

    def write(self, path=OUTPUT_PATH):
        """Write the validated line to the absolute output path."""
        line = self.validate()
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        # No trailing newline: the line itself is the whole file.
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(line)
        return line


def main(argv=None):
    entry = PhoneEntry()
    line = entry.write()
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
