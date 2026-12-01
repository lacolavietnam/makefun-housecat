"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun entry.

Writes the cat's single-sentence, zero-regret apology to /output/entry.txt
(the file the gate reads) and prints it, byte-identical to entry.txt.
"""

import os
import sys

ENTRY = (
    "Sorry about your coffee on the keyboard, but you left a full cup on the "
    "edge of my desk, and by cat law anything on an edge is already on the "
    "floor — I just signed the paperwork."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
