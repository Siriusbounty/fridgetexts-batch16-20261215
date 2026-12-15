#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line, stdlib only."""

import os

LINE = (
    "3:07 AM. Yesterday-you left the good leftovers and a note: "
    "'don't touch.' You're on bite four. I'm just the mailbox, not security."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
