#!/usr/bin/env python3
"""Publish the lazy one-liner for make.fun's "Funniest Lazy One-Liner".

The gate takes UTF-8 text of 1..200 characters that is not only white space,
written to /output/entry.txt, and the task asks for a single line. Both rules
live in `checked_line`; everything else is file plumbing.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

JOKE = "My meal prep consists of moving the cereal to a lower shelf."
LIMIT = 200
# The gate reads /output by default; local checks point MAKEFUN_OUTPUT_DIR elsewhere.
DEFAULT_DIR = "/output"


class EmptyEntry(ValueError):
    """The joke collapsed to nothing, so there is no entry to write."""


def checked_line(text: str) -> str:
    """Flatten to one spaced line and enforce the gate's limits."""
    flat = " ".join(text.split())
    if not flat:
        raise EmptyEntry("entry is blank")
    if len(flat) > LIMIT:
        raise ValueError(f"entry is {len(flat)} chars; the gate allows {LIMIT}")
    return flat


def write_entry(line: str, directory: str) -> Path:
    """Create the output directory if needed and drop the line in it."""
    target = Path(directory).expanduser()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(line, encoding="utf-8")
    return path


def main() -> int:
    try:
        line = checked_line(JOKE)
    except ValueError as exc:
        print(f"refusing to write: {exc}", file=sys.stderr)
        return 1

    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_DIR)
    path = write_entry(line, directory)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
