#!/usr/bin/env python3
"""The Office One-Liner Open — deterministic entry writer.

Writes exactly one one-liner to /output/entry.txt.
No randomness, no network, no wall clock: same bytes on every run.
"""

import os

ENTRY = (
    "Our stapler has jammed 14 times this week, and each "
    "time Dave from accounts blames the staples and the "
    "alignment of the planets before admitting it has been "
    "empty since March and he was just pressing it for luck."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
