#!/usr/bin/env python3
"""Placard from 3026 — one museum wall card, written to /output/entry.txt.

The entry is a single sentence of museum copy: a year-3026 wall card
explaining an ordinary 2026 household object (a microwave oven) to future
archaeologists, in the flat, official voice of a real curatorial label.
Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Microwave oven, 2026: a steel box that heated food by agitating its "
    "water molecules, before which its owners stood in silence while it "
    "counted down from two minutes they had entered as one hundred and "
    "twenty seconds."
)

OUTPUT_PATH = "/output/entry.txt"


def verify() -> int:
    """Smoke test: print the entry and its length without writing output."""
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")
    ok = 1 <= len(ENTRY) <= 280 and ENTRY.strip() != ""
    print("gate: " + ("pass" if ok else "FAIL"))
    return 0 if ok else 1


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        return verify()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
