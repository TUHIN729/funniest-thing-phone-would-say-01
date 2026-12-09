#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

One line, in the phone's own voice. The joke is a reversal: the owner
treats the phone's battery like a crisis, while running their own body
on four hours of sleep and calling that a lifestyle. The phone is the
one with its life together.
"""

import os
import shutil

LINE = "You panic when I hit 1%, then run yourself on four hours of sleep and call it a lifestyle."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
