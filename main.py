#!/usr/bin/env python3
"""Wordless Standoff: robot vacuum vs. one stubborn sock.

High noon on the rug: a round robot vacuum in a cowboy hat, side brush
raised like a gunslinger's hand, faces one striped sock standing its
ground in a shaft of sunlight, dust drifting between them. No words.
Copies the bundled entry.png (1024x1024) to the output directory.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
