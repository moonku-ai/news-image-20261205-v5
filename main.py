#!/usr/bin/env python3
"""news-image-20261205 v5 — 'THE SATURDAY LEDGER'.

Entry program for the make.fun competition "Sum up 5 December's world
news in one image". The front-page image is built at build time by
generate.py (Pillow, not part of this repository) and shipped here as
entry.png; this program simply validates it and copies it to the
grader's output path.

Pure Python standard library. No network, no randomness, no time input:
two runs write the same bytes.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def validate_png(path):
    """Check the file is a whole PNG of at most 1 MiB and 1024x1024."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds 1 MiB: %d bytes" % len(data))
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png is not a PNG file")
    if len(data) < 33:
        raise ValueError("entry.png is truncated")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("entry.png is %dx%d, over 1024x1024" % (width, height))
    if width <= 0 or height <= 0:
        raise ValueError("entry.png has invalid dimensions")
    # Whole-image check (RULES.txt): a PNG must run through its IEND chunk.
    if not data.rstrip().endswith(b"IEND" + struct.pack(">I", 0xAE426082)):
        raise ValueError("entry.png is truncated: no IEND chunk")
    return width, height, len(data)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    width, height, size = validate_png(src)

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # verify the copy byte for byte
    with open(dst, "rb") as fh:
        copied = fh.read()
    with open(src, "rb") as fh:
        original = fh.read()
    if copied != original:
        raise ValueError("copied entry.png differs from the source")
    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
