#!/usr/bin/env python3
"""Sounds Good: A One-Line Monday Review.

Writes a single-line review of a Monday to /output/entry.txt.

The review is a fixed, hand-written line: the entry is deterministic by
design, so every run produces byte-identical output.
"""

import os

# The entry: one line, a review of the entrant's own Monday.
# 161 characters, plain ASCII, no trailing newline.
ENTRY = (
    "Reviewed my Monday: nine hours of typing 'sounds good' to things "
    "that did not sound good. One star, but the printer jammed in a way "
    "I found personally relatable."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
