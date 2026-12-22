"""Back wall, ceiling lights, neon sign and the 3:00 wall clock."""
from __future__ import annotations

import math

from PIL import ImageDraw, ImageFilter

from common import (B, BG_BOTTOM, BG_TOP, CEIL, CORAL, CYAN, GOLD, N, NAVY, OUT,
                    P, S, W, blur_add, el, font, line, new_layer, rr, text_c,
                    text_w, vgrad)


def fit_font(d, text, name, size, max_w):
    f = font(name, size)
    while text_w(d, text, f) > max_w and size > 8:
        size -= 1
        f = font(name, size)
    return f


def draw_ceiling(img):
    d = ImageDraw.Draw(img)
    # ceiling slab and a slim cornice
    d.rectangle(B(0, 0, 1024, 146), fill=CEIL)
    d.rectangle(B(0, 146, 1024, 158), fill=(21, 60, 74))
    d.rectangle(B(0, 146, 1024, 150), fill=(52, 108, 122))
    for x in (120, 360, 600, 840):
        d.rectangle(B(x - 4, 0, x + 4, 146), fill=(6, 18, 27))
    # fluorescent light bars with a soft bloom
    glow = new_layer()
    gd = ImageDraw.Draw(glow)
    for x0, x1 in ((140, 438), (590, 888)):
        rr(gd, x0 - 14, 72, x1 + 14, 126, 26, fill=(150, 232, 255, 150))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(24 * S)))
    glow2 = new_layer()
    g2 = ImageDraw.Draw(glow2)
    for x0, x1 in ((140, 438), (590, 888)):
        rr(g2, x0 - 4, 82, x1 + 4, 116, 14, fill=(225, 248, 255, 200))
    img.alpha_composite(glow2.filter(ImageFilter.GaussianBlur(8 * S)))
    d = ImageDraw.Draw(img)
    for x0, x1 in ((140, 438), (590, 888)):
        rr(d, x0 - 8, 82, x1 + 8, 116, 12, fill=(50, 92, 108), outline=(7, 20, 29), width=4)
        rr(d, x0, 87, x1, 111, 8, fill=(238, 252, 255), outline=(158, 220, 236), width=2.5)
        line(d, [(x0 + 10, 94), (x1 - 10, 94)], (255, 255, 255), 3)


def draw_clock(d, cx, cy, r=52):
    # rim, face and ticks
    el(d, cx, cy, r, r, fill=(226, 122, 88), outline=OUT, width=6)
    el(d, cx, cy, r - 8, r - 8, fill=(255, 247, 227), outline=OUT, width=3)
    for i in range(12):
        ang = math.radians(i * 30)
        major = i % 3 == 0
        r0 = (r - 20) if major else (r - 17)
        r1 = r - 13
        x0, y0 = cx + math.sin(ang) * r0, cy - math.cos(ang) * r0
        x1, y1 = cx + math.sin(ang) * r1, cy - math.cos(ang) * r1
        line(d, [(x0, y0), (x1, y1)], NAVY, 4 if major else 2.4)
    # minute hand straight up at 12, hour hand to 3
    line(d, [(cx, cy + 6), (cx, cy - (r - 24))], NAVY, 6)
    line(d, [(cx - 5, cy), (cx + (r - 29), cy)], NAVY, 8)
    el(d, cx, cy, 6, 6, fill=GOLD, outline=OUT, width=3)
    # glass glint
    d.arc(B(cx - r + 13, cy - r + 13, cx + r - 13, cy + r - 13), 205, 250,
          fill=(255, 255, 255), width=W(2.5))


def draw_neon(img):
    d = ImageDraw.Draw(img)
    # chains
    for x in (410, 614):
        line(d, [(x, 146), (x, 160)], (8, 20, 29), 4)
    # sign box
    rr(d, 336, 156, 688, 244, 16, fill=(10, 25, 39), outline=(43, 90, 108), width=5)
    rr(d, 345, 165, 679, 235, 10, outline=(29, 67, 84), width=2.5)
    fnt = fit_font(d, "OPEN 24H", "ariblk.ttf", 43, 296)
    # soft neon bloom on the wall and panel
    g1 = new_layer()
    gd = ImageDraw.Draw(g1)
    text_c(gd, 512, 196, "OPEN 24H", fnt, (255, 52, 96, 230))
    for sx, sy in ((364, 192), (660, 192)):
        el(gd, sx, sy, 4.5, 4.5, fill=(90, 230, 255, 230))
    img.alpha_composite(g1.filter(ImageFilter.GaussianBlur(11 * S)))
    g2 = new_layer()
    g2d = ImageDraw.Draw(g2)
    text_c(g2d, 512, 196, "OPEN 24H", fnt, (255, 150, 170, 230))
    for sx, sy in ((364, 192), (660, 192)):
        el(g2d, sx, sy, 3, 3, fill=(190, 248, 255, 230))
    img.alpha_composite(g2.filter(ImageFilter.GaussianBlur(3.5 * S)))
    d = ImageDraw.Draw(img)
    # crisp neon tube
    text_c(d, 512, 196, "OPEN 24H", fnt, (255, 238, 238), stroke=1, stroke_fill=(255, 128, 150))
    for sx, sy in ((364, 192), (660, 192)):
        el(d, sx, sy, 4, 4, fill=(225, 252, 255))
        line(d, [(sx - 9, sy), (sx + 9, sy)], (110, 236, 255), 2)
        line(d, [(sx, sy - 9), (sx, sy + 9)], (110, 236, 255), 2)


def draw_background():
    img = vgrad(N, N, BG_TOP, BG_BOTTOM)
    d = ImageDraw.Draw(img)
    # faint wall panel seams
    for x in (316, 700):
        d.line(B(x, 158, x, 748), fill=(28, 82, 97), width=W(3))
    # warm spotlight pooling around the cat and till
    g = new_layer()
    gd = ImageDraw.Draw(g)
    el(gd, 415, 505, 300, 320, fill=(255, 186, 108, 46))
    el(gd, 410, 430, 170, 170, fill=(255, 226, 170, 40))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(70 * S)))
    draw_ceiling(img)
    draw_neon(img)
    d = ImageDraw.Draw(img)
    draw_clock(d, 650, 320, 52)
    return img
