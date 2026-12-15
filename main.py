#!/usr/bin/env python3
"""Write a one-line excuse for being late to entry.txt."""

import os
from pathlib import Path

EXCUSE = "Sorry I'm late — my neighbor locked himself out in just a towel, and apparently I'm now the building's locksmith."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
