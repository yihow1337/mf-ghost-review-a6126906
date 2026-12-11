#!/usr/bin/env python3
"""Write the competition artifact: a ghost's five-star review of the house.

Reads entry.txt (the review, UTF-8) and writes identical bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 500  # the sealed scorer's ceiling
SOURCE = Path(__file__).resolve().parent / "entry.txt"


def review() -> str:
    """The review, normalised to one trailing newline so every run matches."""
    return SOURCE.read_text(encoding="utf-8").strip() + "\n"


def main() -> int:
    text = review()
    if not text.strip():
        print("gate: review is blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"gate: {len(text)} chars exceeds {MAX_CHARS}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes: no platform newline translation, so the output is
    # byte-for-byte identical on every run.
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
