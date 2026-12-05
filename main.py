#!/usr/bin/env python3
"""Entry program for make.fun bounty "Rapid BTC Call Sprint".
Writes the entry line to /output/entry.txt. Deterministic: fixed text, no
network, no clock, no randomness.
"""
from pathlib import Path

TEXT = (
    "Bitcoin bounces to $48,500 by Tuesday: the sub-$46,000 flush cleared "
    "leveraged longs, and dip buyers are already stepping in \u2014 dead-cat "
    "structure, but the squeeze comes first.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
