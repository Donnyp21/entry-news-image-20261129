#!/usr/bin/env python3
"""Entrypoint: copy the front-page image to the output directory.

The image (entry.png, a 1024x1024 JPEG under the 1 MiB cap) sums up
the world news of Sunday 29 November 2026: Spain's snap election,
the Strait of Hormuz staying shut, drone raids in Ukraine, and the
day's other big stories. It was drawn for this entry by gen_image.py
(text and simple vector shapes, no downloaded artwork) and is
committed in this repository.

This program only checks that the file is a well-formed 1024x1024
JPEG inside the size cap and copies it byte-for-byte to entry.png,
so repeated runs produce identical bytes. Standard library only,
no network.
"""

import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
OUTPUT_NAME = "entry.png"
HERE = Path(__file__).resolve().parent
SOURCE = HERE / OUTPUT_NAME


def read_jpeg_size(data):
    """Parse width/height out of a JPEG's SOF marker, no decoder needed."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: bad start marker")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a JPEG: missing end marker")
    pos = 2
    while pos < len(data) - 1:
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            if pos + 9 > len(data):
                raise ValueError("not a JPEG: truncated SOF segment")
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if pos + 4 > len(data):
            raise ValueError("not a JPEG: truncated segment header")
        seg_len = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if seg_len < 2 or pos + 2 + seg_len > len(data):
            raise ValueError("not a JPEG: bad segment length")
        pos += 2 + seg_len
    raise ValueError("not a JPEG: no SOF marker found")


def main():
    if not SOURCE.exists():
        print(f"entry image missing: {SOURCE}", file=sys.stderr)
        return 1
    # Read once; every later check works on these bytes, never a re-read.
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"entry image too large: {len(data)} bytes", file=sys.stderr)
        return 1
    width, height = read_jpeg_size(data)
    if (width, height) != (1024, 1024):
        print(f"entry image wrong size: {width}x{height}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = Path(out_dir) / OUTPUT_NAME
    dest.write_bytes(data)
    # Verify the copy landed byte-for-byte; a partial write must fail
    # loudly instead of shipping a corrupt entry image.
    if dest.read_bytes() != data:
        print(f"entry image copy mismatch: {dest}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
