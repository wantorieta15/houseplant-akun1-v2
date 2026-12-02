#!/usr/bin/env python3
"""The Houseplant's Complaint — Akun 1.

A monstera, dry and sarcastic, bills its owner for a week of unpaid oxygen.
"""

import os

ENTRY = (
    "You forgot me for a week, so I've started charging rent "
    "for the oxygen you've been breathing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
