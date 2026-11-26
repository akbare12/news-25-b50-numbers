#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to the grader output directory.

Standard library only: os, shutil, sys. The image is rendered at
build time by gen.py and shipped in this repo as entry.png.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if not os.path.isfile(dst) or os.path.getsize(dst) == 0:
        raise SystemExit("copy to output directory failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
