#!/usr/bin/env python3
"""Entry generator for make.fun's "The Missing Deadline Excuse-Off" bounty.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt and verifies it
against the kit gate (UTF-8, 1-200 characters, not whitespace-only,
one sentence, at most 30 words). Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry \u2014 I didn't miss the deadline, I spent it confidently "
    "building the feature in a file that doesn't exist, then waited "
    "for it to review itself."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    entry_path = Path(out_dir) / "entry.txt"
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read-back verification against the kit gate.
    text = entry_path.read_text(encoding="utf-8").strip()
    if text != ENTRY:
        print("entry.txt does not match the expected entry", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"entry length {len(text)} outside 1-200 characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace-only", file=sys.stderr)
        return 1
    words = text.split()
    if len(words) > 30:
        print(f"entry has {len(words)} words, over the 30-word limit", file=sys.stderr)
        return 1
    body = text[:-1]  # strip the final full stop
    if any(c in body for c in ".!?"):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1

    print(f"Wrote {entry_path} ({len(text)} chars, {len(words)} words)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
