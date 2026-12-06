#!/usr/bin/env python3
"""Entrypoint: write the built front page to the output directory.

The image is drawn by draw.py (deterministic, stdlib + Pillow at build
time) and shipped in this repository as entry.png. This program only
copies those bytes, so every run writes identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
