#!/usr/bin/env python3
"""Indonesia in One Line - entry program.

Writes a single original line (at most 280 characters) promoting
Indonesia to the world to /output/entry.txt.

Run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

LINE = (
    "Watch sunrise spill over Bromo's smoking crater, eat rendang with "
    "your hands in a Padang kitchen, then float over a Raja Ampat reef "
    "so alive it hums \u2014 Indonesia isn't a place you visit, it's "
    "the trip you'll measure every other trip against, so book the ticket."
)


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 280:
        print(f"entry line is {len(text)} characters; must be 1-280",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
