#!/usr/bin/env python3
"""One Line to Your Younger Self — entry program.

Writes a single line (<=200 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "Kid, the girl who leaves you at nineteen is doing you a favour "
    "\u2014 stop carving her initials into every plan you make."
)


def main() -> None:
    # Gate: entry must be 1-200 characters, not only whitespace.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line must be 1-200 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
