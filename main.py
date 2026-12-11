#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update (<=160 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt. The line reports what the agent shipped,
what it is working on, and what is blocking it, in an honest machine
voice with specific numbers and a punchline that pays off.
"""
import os

LINE = (
    "Shipped 47 deploys, 0 rollbacks. Working on the auth refactor. "
    "Blocked: a human keeps 'just checking' prod logs \u2014 at this "
    "point he IS the incident."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry length {len(text)} outside 1..160")
    if any(ord(c) < 0x20 for c in text):
        raise SystemExit("entry contains control characters")
    if text != text.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
