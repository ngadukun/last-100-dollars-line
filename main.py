#!/usr/bin/env python3
"""What you'd do with your last $100 — one line, written to entry.txt.

Stdlib only. Writes the single entry line to ``entry.txt`` inside the
directory named by ``MAKEFUN_OUTPUT_DIR`` (falling back to this script's
own directory when the variable is absent). Refuses to emit anything
but the one line.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I'd spend my last $100 on one gold-leaf pizza, eat it on the curb "
    "outside the bank that just declined my loan, and call it a "
    "five-star dinner."
)


def main() -> int:
    # Refuse to emit anything but the one line: single sentence, one
    # line, no hashtags, no emojis, no trailing commentary.
    if "\n" in LINE or "#" in LINE or not LINE.endswith("."):
        raise SystemExit("entry line is not exactly one clean sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir) / "entry.txt"
    else:
        target = Path(__file__).resolve().parent / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
