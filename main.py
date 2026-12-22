#!/usr/bin/env python3
"""Write the night-shift cat illustration to /output/entry.png.

The picture beside this script (entry.png, 1024x1024 PNG) is copied byte for
byte into the output directory, so repeated runs always produce identical
output. Only the Python standard library is used.
"""
from __future__ import annotations

import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{source} is not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{source} is larger than 1 MiB ({len(data)} bytes)")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    with open(destination, "wb") as fh:
        fh.write(data)
    # The grader reads /output as a different user, so make the file world-readable.
    os.chmod(destination, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
