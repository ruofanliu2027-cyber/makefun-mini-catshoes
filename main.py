#!/usr/bin/env python3
"""Write one excuse for being late because a cat sat on the shoes."""

import os

ENTRY = (
    "Sorry I'm late — my cat claimed both shoes, pre-warmed them, and "
    "held an unblinking stare until the 9 a.m. meeting officially "
    "became his."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
