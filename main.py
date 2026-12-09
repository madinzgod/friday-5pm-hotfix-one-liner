#!/usr/bin/env python3
"""Write the sharpest one-line Friday 5pm hotfix commit message to /output/entry.txt."""

import os

ENTRY = "hotfix: pin production to the last good build; Friday's 5pm deploy can wait until Monday"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
