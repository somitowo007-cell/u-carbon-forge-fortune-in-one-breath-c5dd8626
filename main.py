#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one fortune-cookie sentence for a person living in 2026
to /output/entry.txt (or $OUTPUT_PATH when set). Deterministic:
no network, no clock, no randomness. The text is 56 characters,
inside the 1-80 character gate, with no trailing newline.
"""

import os
import sys

ENTRY = "Your phone can wait; the person across the table cannot."


def main() -> int:
    text = ENTRY.strip()
    if not text or not text.strip() or len(text) > 80:
        print(f"entry fails the gate: {len(text)} characters", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
