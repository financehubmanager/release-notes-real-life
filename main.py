#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line (107 characters) to
/output/entry.txt. Fully deterministic: no network, no clock, no
randomness, no environment, no input files. The line is a constant.
"""

import os

ENTRY = (
    "v0.9.2 \u2014 Watered the plant on schedule for the first time "
    "in 214 days. It died anyway. It drowned."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
