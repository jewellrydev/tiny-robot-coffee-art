"""Tiny Robot Coffee Buddy Art Jam entry.

Copies the shipped artwork (art.png, drawn for this bounty: a tiny mint
robot buddy hugging a cup of coffee, heart-shaped steam, warm cozy
palette) to /output/entry.png and self-checks it against the gate:
a whole PNG, at most 1024x1024 pixels and at most 1 MiB.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "art.png")
OUT = "/output/entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_gate(path):
    size = os.path.getsize(path)
    assert size <= MAX_BYTES, f"entry too big: {size} bytes"
    with open(path, "rb") as fh:
        head = fh.read(24)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "entry is not a PNG"
    width, height = struct.unpack(">II", head[16:24])
    assert width <= MAX_SIDE and height <= MAX_SIDE, f"entry too large: {width}x{height}"
    return width, height, size


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)
    width, height, size = check_gate(OUT)
    print(f"wrote {OUT}: {width}x{height} PNG, {size} bytes")


if __name__ == "__main__":
    main()
