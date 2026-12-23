#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug — make.fun entry.

Writes one square picture to /output/entry.png: a round cream-and-ginger
house cat sits calmly on a kitchen table, one front paw still resting
casually on top of the blue coffee mug it has just toppled, head turned
sharply away with wide innocent eyes and a tiny pursed mouth as if
whistling, while coffee pools across the table and a trail of coffee
paw prints leads straight to the suspect.

Four original candidates were generated and compared for this entry:

1. A photoreal orange tabby staring into the camera beside a white mug,
   one paw print in the spill — clean, but the cat only looks startled.
2. A grey illustrated cat giving the spill a guilty side-eye, red mug,
   splash frozen mid-air — charming, but the denial is aimed at the mug.
3. A photoreal tuxedo cat, head tilted, beside a mug reading
   "I SAW NOTHING" — the caption does work the picture should do.
4. This one: the paw is still on the mug. The evidence and the act of
   innocence are in the same gesture, which is the whole joke — the cat
   is calmly holding the crime scene while looking at nothing at all.

The picture ships in this repository as cat-mug.png (1024x1024 PNG,
under the 1 MiB gate). This program uses only the standard library,
validates the PNG signature, dimensions and size against the gate, and
copies the bytes to /output/entry.png. No network, no secrets, no
dependencies. For a local check that leaves /output untouched, point
MAKEFUN_OUTPUT_DIR at a scratch directory.
"""

import os
import struct
import sys
from pathlib import Path

ASSET = Path(__file__).resolve().parent / "cat-mug.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576  # 1 MiB gate


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width and height from a PNG IHDR chunk."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("asset is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("asset PNG has no IHDR chunk")
    if not data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82"):
        raise ValueError("asset PNG is truncated (no IEND trailer)")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.png"
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output/entry.png")
    return Path("output/entry.png")


def main() -> int:
    data = ASSET.read_bytes()
    width, height = png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB gate")
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    print(f"wrote {dest} ({width}x{height}, {len(data)} bytes)")
    print("The cat clearly did not knock over that mug.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
