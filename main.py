#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line of text (the excuse) to
$MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline.
Gate: UTF-8, one line, 1-120 characters, not only whitespace.
"""

import os
import sys

ENTRY = "I texted 'on my way' from bed at 8:47. My boss replied: 'Your location says home — your text got here before you did.'"


def _check_gate(text: str) -> None:
    """Kit gate self-check: UTF-8, one line, 1-120 chars, not only whitespace."""
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"


def main() -> int:
    _check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
