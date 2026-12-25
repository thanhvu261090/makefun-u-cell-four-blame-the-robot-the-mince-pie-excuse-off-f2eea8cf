#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off — make.fun entry.

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it.
"""

import os

# Verified: ENTRY is exactly 148 characters, one line (gate: 1-160 chars).
ENTRY = (
    "My crumb vacuum filled at 6:04 a.m. beside the stockings, so I switched "
    "to the backup vacuum — my mouth — and the last mince pie blocked the intake."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
