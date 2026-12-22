"""Shared palette, scaling helpers and vector drawing utilities (Pillow only)."""
from __future__ import annotations

import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersampling factor
WIDTH = HEIGHT = 1024
N = WIDTH * S
FONT_DIR = os.environ.get("MAKEART_FONT_DIR", r"C:\Windows\Fonts")

# ---------------------------------------------------------------- palette
OUT = (44, 28, 36)
FUR = (244, 158, 72)
FUR_LIGHT = (255, 201, 124)
FUR_SHADOW = (214, 121, 48)
STRIPE = (198, 100, 36)
CREAM = (255, 235, 199)
CREAM_LIGHT = (255, 247, 230)
PINK = (240, 148, 152)
NOSE = (232, 112, 124)
VEST = (30, 93, 136)
VEST_DARK = (18, 61, 92)
VEST_LIGHT = (68, 142, 186)
GOLD = (255, 209, 102)
TAG = (255, 246, 219)
NAVY = (20, 38, 58)

BG_TOP = (9, 28, 41)
BG_BOTTOM = (22, 72, 86)
CEIL = (8, 23, 34)
SHELF_BACK = (13, 36, 49)
SHELF_LIP = (236, 176, 78)
SHELF_LIP_HI = (255, 223, 150)
COOLER_FRAME = (143, 180, 201)
COOLER_DARK = (14, 43, 59)
CYAN = (104, 226, 240)
CORAL = (235, 111, 88)
MUSTARD = (240, 190, 86)
TEAL = (45, 160, 158)
SKY = (86, 160, 214)
LEAF = (127, 176, 105)
PURPLE = (142, 125, 190)
PINK_SNACK = (232, 143, 168)
ORANGE_SNACK = (242, 140, 69)
PAPER = (255, 248, 234)

# ---------------------------------------------------------------- helpers


def P(x, y):
    return (x * S, y * S)


def B(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def L(pts):
    return [(x * S, y * S) for x, y in pts]


def W(w):
    return max(1, int(round(w * S)))


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), int(round(size * S)))


def new_layer(size=N):
    return Image.new("RGBA", (size, size), (0, 0, 0, 0))


def vgrad(w, h, c0, c1):
    """Vertical RGB gradient returned as RGBA."""
    img = Image.new("RGB", (w, h), c0)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        col = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=col)
    return img.convert("RGBA")


def rr(d, x0, y0, x1, y1, r, fill=None, outline=None, width=0):
    d.rounded_rectangle(B(x0, y0, x1, y1), radius=r * S, fill=fill,
                        outline=outline if width else None,
                        width=W(width) if width else 0)


def el(d, cx, cy, rx, ry, fill=None, outline=None, width=0):
    d.ellipse(B(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill,
              outline=outline if width else None, width=W(width) if width else 0)


def box(d, x0, y0, x1, y1, fill=None, outline=None, width=0):
    d.rectangle(B(x0, y0, x1, y1), fill=fill,
                outline=outline if width else None, width=W(width) if width else 0)


def poly(d, pts, fill=None, outline=None, width=0):
    d.polygon(L(pts), fill=fill,
              outline=outline if width else None, width=W(width) if width else 0)


def line(d, pts, fill, width, cap=True):
    """Thick polyline with round-ish joins and optional round caps."""
    d.line(L(pts), fill=fill, width=W(width), joint="curve")
    if cap:
        r = width / 2.0
        for x, y in (pts[0], pts[-1]):
            el(d, x, y, r, r, fill=fill)


def bezier(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        x = u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0]
        y = u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]
        out.append((x, y))
    return out


def quad(p0, p1, p2, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0],
                    u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]))
    return out


def catmull(points, steps=18):
    """Smooth Catmull-Rom curve through control points."""
    pts = list(points)
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(i + 2, len(pts) - 1)]
        for j in range(steps):
            t = j / steps
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out


def sub_path(pts, t0, t1):
    """Portion of a sampled path between fractions t0..t1."""
    n = len(pts)
    a = max(0, int(round(t0 * (n - 1))))
    b = min(n - 1, int(round(t1 * (n - 1))))
    return pts[a:b + 1]


def text_c(d, cx, cy, text, fnt, fill, stroke=0, stroke_fill=None):
    bbox = d.textbbox((0, 0), text, font=fnt, stroke_width=stroke)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = cx * S - tw / 2 - bbox[0]
    y = cy * S - th / 2 - bbox[1]
    d.text((x, y), text, font=fnt, fill=fill, stroke_width=stroke,
           stroke_fill=stroke_fill)


def text_w(d, text, fnt):
    b = d.textbbox((0, 0), text, font=fnt)
    return (b[2] - b[0]) / S


def blur_add(img, layer, radius):
    """Blur a layer (logical radius) and composite it onto img."""
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(radius * S)))


def glow_dot(layer, cx, cy, r, color, blur):
    d = ImageDraw.Draw(layer)
    el(d, cx, cy, r, r, fill=color)
    return layer
