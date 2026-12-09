#!/usr/bin/env python3
"""Write the entry for make.fun's "Funniest Lazy One-Liner" bounty.

The gate accepts one UTF-8 text of 1 to 200 characters that is not only white
space, written to /output/entry.txt. The task asks for a single line, so this
program also refuses a second line.
"""

import os
import sys

ONE_LINER = "My meal prep consists of moving the cereal to a lower shelf."

MAX_CHARS = 200


def entry_line(joke: str) -> str:
    """Hold the line to the gate: one line, 1..200 characters, no newline inside."""
    line = " ".join(joke.split())
    if not line:
        raise ValueError("the entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the entry is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> int:
    try:
        line = entry_line(ONE_LINER)
    except ValueError as problem:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
