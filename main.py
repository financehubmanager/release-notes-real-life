#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line (118 characters) to
/output/entry.txt. Fully deterministic: no network, no clock, no
randomness, no environment, no input files. The line is a constant.
"""

import os

ENTRY = (
    "v2.3 \u2014 Put the phone in another room at dinner. Mum texted "
    "from across the table: 'Pass the salt.' I passed the phone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
