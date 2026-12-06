#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun bounty entry.

Prints one line to stdout and writes exactly that line
(no trailing newline) to /output/entry.txt.
Python 3.13 stdlib only, no network, deterministic.
"""

import os

LINE = "Tab 47 is still loading because tab 12 warned me the typo might be load-bearing."


def main():
    # The brief caps the line at 200 characters; refuse loudly if it ever grows.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
