#!/usr/bin/env python3
"""Copy the pre-rendered poster to the output directory.

The poster itself (entry.png) is drawn by the scratch builder
news27-r2-build/build_poster.py; this entrypoint only copies it,
so both runs write byte-identical output and need no network.
Standard library only.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MIN_SIZE = 350_000
MAX_SIZE = 500_000


def validate_png(path):
    """Check the poster is a valid 1024x1024 PNG of expected size."""
    if not os.path.isfile(path):
        raise SystemExit("validation failed: entry.png missing at %s" % path)
    size = os.path.getsize(path)
    if not MIN_SIZE <= size <= MAX_SIZE:
        raise SystemExit(
            "validation failed: entry.png size %d bytes outside %d-%d"
            % (size, MIN_SIZE, MAX_SIZE)
        )
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != PNG_MAGIC:
        raise SystemExit("validation failed: entry.png missing PNG magic bytes")
    if len(header) < 33 or header[12:16] != b"IHDR":
        raise SystemExit("validation failed: entry.png missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            "validation failed: entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )


def main():
    validate_png(SRC)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
