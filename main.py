#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt: a hole.
There is a hole in my wallet today, and everything that goes in
falls straight back out again.
"""

import os

# U+1F573 HOLE, with U+FE0F variation selector for emoji presentation.
EMOJI = "\U0001F573\uFE0F"


def write_entry(out_dir: str) -> str:
    """Write the single emoji to entry.txt; return the file path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(out_dir)
    # Sanity check: the file must hold exactly one emoji and nothing else.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == EMOJI, "entry.txt must contain exactly one emoji"


if __name__ == "__main__":
    main()
