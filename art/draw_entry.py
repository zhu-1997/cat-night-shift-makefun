#!/usr/bin/env python3
"""Draw the entry illustration: a small orange tabby cat working the 3 a.m.
night shift as the cashier of a convenience store.

Everything is drawn from scratch with Pillow at 2x resolution and then
downsampled to a 1024x1024 PNG.  No external image assets are used.

Usage:  python art/draw_entry.py [output.png]
"""
from __future__ import annotations

import os
import sys

from PIL import Image

from background import draw_background
from cat import draw_cat, draw_coffee, draw_right_arm
from checkout import draw_receipt, draw_register, draw_scanner
from common import N
from counter import draw_counter
from shelves import draw_cooler, draw_shelves


def add_vignette(img):
    mask = Image.radial_gradient("L").resize((N, N))
    vig = Image.new("RGBA", (N, N), (3, 9, 16, 255))
    vig.putalpha(mask.point(lambda v: int(v * 0.44)))
    img.alpha_composite(vig)
    return img


def render():
    img = draw_background()
    draw_shelves(img)
    draw_cooler(img)
    draw_counter(img)
    draw_coffee(img)
    draw_cat(img)
    draw_scanner(img)
    draw_register(img)
    draw_right_arm(img)
    draw_receipt(img)
    add_vignette(img)
    return img.resize((1024, 1024), Image.Resampling.LANCZOS).convert("RGB")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "entry.png")
    out_path = os.path.abspath(out_path)
    image = render()
    image.save(out_path, "PNG", optimize=True)
    print(f"wrote {out_path} ({os.path.getsize(out_path)} bytes, {image.size[0]}x{image.size[1]})")


if __name__ == "__main__":
    main()
