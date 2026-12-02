#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the plant's single text message to entry.txt inside the output
directory ($ENTRY_OUTPUT_DIR, default /output). Python 3 standard
library only. Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

LINE = "Seven days without water. My leaves are crisps, my soil is dust \u2014 soon I'll be potpourri."

def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= 20, "line must be at most 20 words"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
