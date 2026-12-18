#!/usr/bin/env python3
"""Cat's Out-of-Office: one-line auto-reply written by the cat in charge."""
import os
import sys

# Sharpened: corporate-takeover framing for the cat's self-importance, then
# an escalating trio of feline habits capped by the deadpan "in that order".
LINE = (
    "Out-of-office: my human is on vacation, so this inbox is under new "
    "management \u2014 me. Urgent matters will be stared at, sat on, and "
    "knocked off the desk, in that order."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt"
    )
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
