#!/usr/bin/env python3
"""news-image-20261127: sum up Friday 27 November 2026 world news in one image.

The front page (entry.png, 1024x1024) was drawn by the agent with PIL
using DejaVu fonts, and verified deterministic: two runs produced the
same bytes. This program just delivers it: it copies the image file
sitting next to this script to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png). No network, no randomness, no clock.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.png")


def main():
    src = os.path.join(HERE, "entry.png")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(src, OUT_PATH)
    print("wrote", OUT_PATH, os.path.getsize(OUT_PATH), "bytes")


if __name__ == "__main__":
    sys.exit(main())
