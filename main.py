#!/usr/bin/env python3
"""Write the winning excuse — one line — to entry.txt.

The excuse is baked into this file: a specific, sayable micro-story
(3 a.m., a cat, a blank spreadsheet, one very patient client).
The output directory follows MAKEFUN_OUTPUT_DIR: unset means ./out
next to this file, an absolute path is used as-is, and a relative
path is resolved from this file's directory. The directory is only
ever created, never deleted.
"""

import os
from pathlib import Path

ENTRY = (
    "At 3am my cat sat on my laptop, emailed the client a blank "
    "spreadsheet, and I spent the morning calling the numbers "
    "'aspirational'."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path(__file__).resolve().parent / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return Path(__file__).resolve().parent / path


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
