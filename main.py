#!/usr/bin/env python3
"""Entry for Sell Ice to a Penguin in One Line (u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624).

Writes one line (max 200 characters) for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """Sure, you live on it - but is it artisanal, hand-chipped, and delivered? This one melts exclusively on your schedule."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
