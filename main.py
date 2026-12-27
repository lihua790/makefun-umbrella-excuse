#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Umbrella Broke in the Rain".

Writes the umbrella's one-sentence excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "In my defense, I held off forty-one raindrops, three gusts, and one "
    "suspiciously heavy pigeon before your 'light drizzle' turned into a "
    "car wash with a grudge."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == LINE
    print(LINE)


if __name__ == "__main__":
    main()
