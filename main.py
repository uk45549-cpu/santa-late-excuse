#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun entry.

Writes one line (1-140 characters) to /output/entry.txt:
the excuse Santa gives at the door for a late Christmas delivery.
Pure standard library, deterministic, no network.
"""

import os
import sys

LINE = (
    "Sorry I'm late — your chimney wanted a verification code, "
    "Mrs Claus had my phone, and the reindeer refused to read it aloud."
)


def output_path() -> str:
    """Where the harness expects the entry, with local fallbacks."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("out", "entry.txt")


def main() -> int:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
