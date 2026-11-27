#!/usr/bin/env python3
"""Entry program for The Moon Finally Answers Back.

Writes one line in the voice of the Moon, replying at last to
the wishes, howls and late-night promises of everyone staring
up at it, to the output directory (MAKEFUN_OUTPUT_DIR,
default /output) as entry.txt. Gate: 1 to 240 characters.
"""

import os

LINE = (
    "For four billion years you have wished on me, howled at "
    "me and promised me 'one day'. I am a rock. The audacity "
    "was always yours; I just reflect it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
