#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to entry.txt, then copies the stored
result file into $MAKEFUN_OUTPUT_DIR. Stdlib only; no network, no files
outside this repository.
"""

import os
import shutil

ENTRY = (
    "Bitcoin: issuance under 1% a year while ETF demand keeps "
    "compounding beats gold by Dec 2027 \u2014 if you can stomach "
    "the drawdowns."
)

MAX_CHARS = 140


def main() -> None:
    # Self-check against the competition gate before writing anything:
    # UTF-8 text, 1-140 characters, not only whitespace, a single line.
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.encode("utf-8").decode("utf-8"), "entry must be UTF-8"
    # Byte size matters too: the leaderboard's Size column counts bytes,
    # and an exact tie breaks toward the smaller text.
    assert len(text.encode("utf-8")) <= MAX_CHARS, "entry over 140 bytes"

    # Write the stored result file next to this program.
    here = os.path.dirname(os.path.abspath(__file__))
    stored = os.path.join(here, "entry.txt")
    with open(stored, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Copy the stored result into the grader's output directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(stored, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
