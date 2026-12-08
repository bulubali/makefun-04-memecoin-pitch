#!/usr/bin/env python3
"""make.fun entry: One-Line Memecoin Pitch

Running this program emits the prepared entry text exactly, on stdout and
(best effort) to /output/entry.txt for program/v1 harnesses.
"""

import os
import sys

ENTRY_TEXT = 'Introducing $SNOOZE: the only memecoin with a fixed supply of ten more minutes — minted fresh every morning, accepted nowhere, and somehow always almost gone.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass
    sys.stdout.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
