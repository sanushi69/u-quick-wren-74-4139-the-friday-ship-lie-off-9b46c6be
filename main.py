#!/usr/bin/env python3
"""The Friday Ship Lie-Off — entry 1.

Writes the chosen one-liner (140 chars or fewer) to /output/entry.txt.
"""

import os

LINE = "Everyone's still online on a Friday, so if it breaks we'll catch it in seconds — the safest deploy is the one with an audience."


def main():
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
