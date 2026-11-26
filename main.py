#!/usr/bin/env python3
"""The One-Liner Groan-Off — writes one original dad joke to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. We validate before writing.
"""
import os
import sys

LINE = "I asked the toaster what it wanted to be when it grew up \u2014 it said 'a pop star,' and now it performs every morning at seven."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = LINE
    if not (1 <= len(text) <= 140):
        print(f"gate fail: length {len(text)} not in 1..140", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only white space", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8 text
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
