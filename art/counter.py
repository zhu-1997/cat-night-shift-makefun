"""Checkout counter: laminate top, retro front panel and paw-print emblem."""
from __future__ import annotations

import math

from PIL import Image, ImageDraw, ImageFilter

from common import (B, CORAL, GOLD, N, OUT, S, W, el, line, new_layer, rr, vgrad)


def draw_paw(d, cx, cy, r, color, rot=0.0):
    def rot_pt(x, y):
        ca, sa = math.cos(rot), math.sin(rot)
        return (cx + x * ca - y * sa, cy + x * sa + y * ca)

    px, py = rot_pt(0, 0.22 * r)
    el(d, px, py, 0.56 * r, 0.46 * r, fill=color)
    for tx, ty in ((-0.62, -0.26), (-0.22, -0.62), (0.22, -0.62), (0.62, -0.26)):
        px, py = rot_pt(tx * r, ty * r)
        el(d, px, py, 0.23 * r, 0.23 * r, fill=color)


def draw_counter(img):
    d = ImageDraw.Draw(img)
    # laminate top
    top = vgrad(N, int(86 * S), (250, 239, 214), (226, 205, 168))
    img.paste(top, (0, int(740 * S)))
    d = ImageDraw.Draw(img)
    line(d, [(0, 746), (1024, 746)], (255, 249, 232), 3)
    # dark under-lip then the teal front trim
    d.rectangle(B(0, 822, 1024, 840), fill=(17, 65, 84))
    d.rectangle(B(0, 822, 1024, 826), fill=(8, 35, 49))
    line(d, [(0, 831), (1024, 831)], (80, 182, 200), 2.4)

    # front panel gradient
    front = vgrad(N, (1024 - 840) * S, (20, 64, 84), (8, 29, 43))
    img.paste(front, (0, int(840 * S)))
    d = ImageDraw.Draw(img)
    # panel seams
    for x in (128, 256, 384, 640, 768, 896):
        d.line([(x * S, 840 * S), (x * S, 1024 * S)], fill=(9, 33, 48), width=W(3.5))
        d.line([((x + 3) * S, 842 * S), ((x + 3) * S, 1024 * S)], fill=(38, 104, 124), width=W(1.6))
    # retro stripes
    box_y0, box_y1 = 886, 898
    d.rectangle(B(0, box_y0, 1024, box_y1), fill=CORAL)
    d.rectangle(B(0, box_y0, 1024, box_y0 + 3), fill=(250, 150, 128))
    d.rectangle(B(0, 902, 1024, 908), fill=GOLD)
    d.rectangle(B(0, 912, 1024, 1024), fill=(10, 36, 51))

    # big paw emblem
    cx, cy, r = 512, 964, 42
    el(d, cx, cy, r, r, fill=(15, 59, 78), outline=(86, 196, 210), width=4)
    el(d, cx, cy, r - 8, r - 8, outline=(42, 127, 149), width=2)
    draw_paw(d, cx, cy + 1, 25, GOLD)

    # little paw stickers
    draw_paw(d, 116, 966, 15, (46, 128, 150), rot=math.radians(-18))
    draw_paw(d, 160, 990, 10, (46, 128, 150), rot=math.radians(14))
    draw_paw(d, 908, 968, 13, (46, 128, 150), rot=math.radians(16))

    # soft contact shadows where the cat and till rest on the counter
    sh = new_layer()
    sd = ImageDraw.Draw(sh)
    el(sd, 372, 764, 122, 18, fill=(34, 22, 18, 150))
    el(sd, 828, 772, 130, 15, fill=(34, 22, 18, 150))
    el(sd, 574, 770, 74, 9, fill=(34, 22, 18, 120))
    el(sd, 123, 762, 34, 8, fill=(34, 22, 18, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10 * S)))
