#!/usr/bin/env python3
"""The Office One-Liner Open — one short joke about office life.

Writes the entry to /output/entry.txt (gate: 1-280 characters).
"""

import os

ENTRY = (
    "Our standup is fifteen minutes. We've been standing for forty. "
    "Someone please tell the scrum master we're not standing up anymore "
    "\u2014 we're just standing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
