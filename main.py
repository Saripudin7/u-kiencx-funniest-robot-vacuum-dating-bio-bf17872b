#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one single-line dating-app bio, as written by a robot vacuum
cleaner about itself, to /output/entry.txt.

The program is fully deterministic: the bio is a fixed string, there is
no randomness, no clock, no network and no input other than this file,
so every run produces byte-identical output. Python standard library
only; compatible with Python 3.12 and later.
"""

import os
from pathlib import Path

# The bio itself: one line, written in the vacuum's own voice.
# Crumbs and the swallowed sock are its daily life; the joke turns at
# the end, where "ghosting" meets the one thing every vacuum fears:
# a dead battery.
BIO = (
    "I eat crumbs for a living and once swallowed your favourite sock. "
    "Swipe right \u2014 I'll never ghost you, I just run out of battery."
)

MIN_LENGTH = 1
MAX_LENGTH = 160

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def build_entry() -> str:
    """Return the bio, enforcing the competition's gate (1-160 chars)."""
    text = BIO.strip()
    if not text:
        raise ValueError("bio must not be only white space")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "bio is %d characters, outside the %d-%d limit"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("bio must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("bio must not contain control characters")
    return text


def main() -> int:
    text = build_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
