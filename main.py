#!/usr/bin/env python3
"""Write the cat's one-star review of its owner's work-from-home setup.

The entry is a single one-star review, 115 characters, inside the
competition gate of 1-130 characters.
"""

import os

ENTRY = "One star. $400 chair for him, $0 bed for me. He gasped when I slept on his keyboard mid-call. I am the meeting now."


def main():
    # Gate self-check: the entry must be 1-130 characters of non-blank text.
    if not 1 <= len(ENTRY) <= 130 or not ENTRY.strip():
        raise SystemExit(f"entry length {len(ENTRY)} fails the 1-130 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
