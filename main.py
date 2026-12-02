#!/usr/bin/env python3
"""Warning label entry: writes the winning one-line label to /output/entry.txt."""
from pathlib import Path

ENTRY = "WARNING: Battery lasts 16 hours, recharges in 8, and still insists it only needs five minutes more."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
