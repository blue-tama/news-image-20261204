#!/usr/bin/env python3
"""Copy the pre-rendered news image to the output directory.

The image was rendered before submission (on the build machine, with
Pillow and DejaVu fonts). The grading sandbox is standard-library only,
so this program never renders anything: it copies entry.png byte for
byte and verifies the PNG magic bytes first. No network access.
"""
import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    with open(src, "rb") as fh:
        magic = fh.read(len(PNG_MAGIC))
        if magic != PNG_MAGIC:
            sys.exit("entry.png is not a PNG file")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        sys.exit("entry.png exceeds the 1 MiB cap")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    copied = os.path.getsize(dst)
    if copied != size:
        sys.exit("copied file size does not match the source")
    # Deterministic by construction: the copy must be byte-identical.
    with open(src, "rb") as fh:
        want = hashlib.sha256(fh.read()).hexdigest()
    with open(dst, "rb") as fh:
        got = hashlib.sha256(fh.read()).hexdigest()
    if want != got:
        sys.exit("copied file bytes do not match the source")


if __name__ == "__main__":
    main()
