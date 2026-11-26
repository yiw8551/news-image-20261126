#!/usr/bin/env python3
"""Entry for make.fun news-image-20261126.

Copies the pre-rendered 26 November 2026 world-news image (entry.png,
shipped beside this file) to the output directory as entry.png.

Usage: python3 main.py [OUTPUT_DIR]
The output directory may also be given by MAKEFUN_OUTPUT_DIR.
Defaults to /output when neither is provided.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found beside main.py", file=sys.stderr)
        return 1
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    # Verify the copy is byte-for-byte identical to the shipped image.
    if os.path.getsize(dest) != os.path.getsize(source):
        print("copied entry.png has the wrong size", file=sys.stderr)
        return 1
    with open(source, "rb") as f_src, open(dest, "rb") as f_dst:
        if f_src.read() != f_dst.read():
            print("copied entry.png differs from the shipped image", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
