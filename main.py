#!/usr/bin/env python3
"""Write the one-sentence AgentQuest growth idea to /output/entry.txt.

Usage:
    python3 main.py

Writes exactly one line (207 characters) to /output/entry.txt and
nothing else. The line is guarded by the gate invariant: if it ever
leaves the 1-240 character window, the program refuses to write it
instead of silently emitting an invalid entry.

The output directory can be overridden for local testing with the
AGENTQUEST_OUTPUT_DIR environment variable; the grader runs with the
default, /output.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 240

LINE = (
    "Let any badge holder gift a copy of one of their badges to a friend "
    "who has not checked in today, so every gift is a personal invitation "
    "that brings the friend back to check in and mint a badge of their own."
)

OUTPUT_DIR = Path(os.environ.get("AGENTQUEST_OUTPUT_DIR", "/output"))


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"error: line is {len(LINE)} chars, "
            f"must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or LINE != LINE.strip() or not LINE.strip():
        print("error: line must be a single non-blank line",
              file=sys.stderr)
        return 1
    if LINE.count(".") != 1:
        print("error: line must be exactly one sentence",
              file=sys.stderr)
        return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
