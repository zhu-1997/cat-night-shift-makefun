"""Snack shelves and the glass-door cold drinks cooler."""
from __future__ import annotations

from PIL import ImageDraw, ImageFilter

from common import (CORAL, CREAM_LIGHT, CYAN, GOLD, LEAF, MUSTARD, N, ORANGE_SNACK,
                    OUT, PINK_SNACK, PURPLE, S, SHELF_BACK, SHELF_LIP, SHELF_LIP_HI,
                    SKY, TEAL, W, blur_add, box, el, line, new_layer, poly, rr,
                    vgrad)

ITEM_OUT = (25, 35, 45)


def tint(c, k):
    if k >= 0:
        return tuple(int(v + (255 - v) * k) for v in c)
    return tuple(int(v * (1 + k)) for v in c)


def chip_bag(d, cx, base, w, h, color, accent=CREAM_LIGHT, icon="dot"):
    x0, x1 = cx - w / 2, cx + w / 2
    top = base - h
    rr(d, x0, top + 5, x1, base - 4, w * 0.26, fill=color, outline=ITEM_OUT, width=3.2)
    rr(d, x0 + 4, top, x1 - 4, top + 8, 3, fill=tint(color, -0.18), outline=ITEM_OUT, width=2.8)
    rr(d, x0 + 4, base - 8, x1 - 4, base, 3, fill=tint(color, -0.18), outline=ITEM_OUT, width=2.8)
    cy = base - h * 0.52
    el(d, cx, cy, w * 0.30, h * 0.21, fill=accent)
    if icon == "fish":
        el(d, cx - 1, cy, w * 0.16, h * 0.09, fill=color)
        poly(d, [(cx + w * 0.10, cy), (cx + w * 0.23, cy - h * 0.08),
                 (cx + w * 0.23, cy + h * 0.08)], fill=color)
    else:
        el(d, cx, cy, w * 0.12, w * 0.12, fill=color)
    d.arc([int((x0 + 5) * S), int((top + 10) * S), int((x0 + 5 + w * 0.5) * S),
           int((base - h * 0.35) * S)], 110, 190, fill=tint(color, 0.55), width=W(2))


def box_item(d, cx, base, w, h, color, accent=CREAM_LIGHT):
    x0, x1 = cx - w / 2, cx + w / 2
    top = base - h
    rr(d, x0, top + 7, x1, base, 5, fill=color, outline=ITEM_OUT, width=3.2)
    rr(d, x0, top, x1, top + 11, 4, fill=tint(color, -0.2), outline=ITEM_OUT, width=3.2)
    rr(d, x0 + 6, top + 24, x1 - 6, base - 17, 6, fill=accent)
    el(d, cx, (top + 24 + base - 17) / 2, w * 0.16, w * 0.16, fill=tint(color, -0.1))
    line(d, [(x0 + 6, top + 17), (x1 - 6, top + 17)], tint(color, -0.35), 2.4)


def cup_noodle(d, cx, base, w, h, color, accent=MUSTARD):
    top = base - h
    poly(d, [(cx - w * 0.38, top + 10), (cx + w * 0.38, top + 10),
             (cx + w * 0.29, base), (cx - w * 0.29, base)],
         fill=color, outline=ITEM_OUT, width=3.2)
    rr(d, cx - w * 0.42, top, cx + w * 0.42, top + 13, 5, fill=(255, 250, 236),
       outline=ITEM_OUT, width=3.2)
    rr(d, cx - w * 0.27, top + 21, cx + w * 0.27, base - 11, 4, fill=CREAM_LIGHT)
    for k in range(2):
        yy = top + 27 + k * 8
        pts = [(cx - w * 0.17 + i * w * 0.11, yy + (2.2 if i % 2 else -2.2)) for i in range(4)]
        line(d, pts, accent, 2.4)
    el(d, cx, base - 5, w * 0.10, 3, fill=tint(color, -0.25))


def can(d, cx, base, w, h, color, accent=CREAM_LIGHT):
    x0, x1 = cx - w / 2, cx + w / 2
    top = base - h
    rr(d, x0, top + 4, x1, base, 5, fill=color, outline=ITEM_OUT, width=3)
    el(d, cx, top + 5, w / 2, 4, fill=(214, 224, 230), outline=ITEM_OUT, width=2.6)
    rr(d, x0 + 1.5, top + h * 0.34, x1 - 1.5, top + h * 0.68, 2, fill=accent)
    el(d, cx, top + h * 0.51, w * 0.14, w * 0.14, fill=tint(color, -0.15))
    line(d, [(x0 + 4.5, top + h * 0.16), (x0 + 4.5, base - 7)], tint(color, 0.45), 2)


def bottle(d, cx, base, w, h, color, accent=CREAM_LIGHT):
    x0, x1 = cx - w / 2, cx + w / 2
    top = base - h
    rr(d, cx - w * 0.17, top, cx + w * 0.17, top + h * 0.11, 2.5, fill=tint(color, -0.25),
       outline=ITEM_OUT, width=2.6)
    rr(d, cx - w * 0.12, top + h * 0.08, cx + w * 0.12, top + h * 0.32, 2,
       fill=tint(color, 0.25), outline=ITEM_OUT, width=3)
    rr(d, x0 + 2, top + h * 0.26, x1 - 2, base, w * 0.32, fill=color, outline=ITEM_OUT, width=3)
    rr(d, x0 + 4, top + h * 0.47, x1 - 4, top + h * 0.74, 2.5, fill=accent)
    el(d, cx, top + h * 0.60, w * 0.13, w * 0.13, fill=accent if False else tint(color, -0.1))
    line(d, [(x0 + 6, top + h * 0.34), (x0 + 6, base - 8)], tint(color, 0.5), 2)


def carton(d, cx, base, w, h, color, accent=CREAM_LIGHT):
    x0, x1 = cx - w / 2, cx + w / 2
    top = base - h
    rr(d, x0, top + h * 0.24, x1, base, 3, fill=color, outline=ITEM_OUT, width=3)
    poly(d, [(x0, top + h * 0.26), (x1, top + h * 0.26), (cx, top)],
         fill=tint(color, 0.18), outline=ITEM_OUT, width=3)
    rr(d, x0 + 5, top + h * 0.47, x1 - 5, top + h * 0.78, 3, fill=accent)
    el(d, cx, top + h * 0.625, w * 0.13, w * 0.13, fill=tint(color, -0.12))


def draw_shelves(img):
    d = ImageDraw.Draw(img)
    rr(d, 26, 182, 300, 748, 14, fill=(36, 42, 60), outline=(8, 18, 27), width=6)
    interior = vgrad(int(242 * S), int(536 * S), (19, 49, 64), (10, 27, 39))
    img.paste(interior, (int(42 * S), int(198 * S)))
    d = ImageDraw.Draw(img)
    boards = [282, 394, 506, 618, 730]
    for y in boards:
        box(d, 38, y, 288, y + 12, fill=SHELF_LIP, outline=(74, 44, 24), width=3)
        line(d, [(43, y + 3), (283, y + 3)], SHELF_LIP_HI, 2.2)

    # row 1: boxes and bags
    box_item(d, 80, 280, 52, 72, CORAL)
    chip_bag(d, 140, 280, 50, 64, MUSTARD)
    box_item(d, 200, 280, 52, 70, TEAL)
    chip_bag(d, 252, 280, 44, 60, PINK_SNACK, icon="fish")
    # row 2: chip wall
    for cx, w, h, c, ic in ((66, 44, 62, CORAL, "dot"), (114, 46, 72, LEAF, "fish"),
                            (162, 46, 66, TEAL, "dot"), (210, 46, 74, MUSTARD, "fish"),
                            (256, 42, 62, PURPLE, "dot")):
        chip_bag(d, cx, 392, w, h, c, icon=ic)
    # row 3: cup noodles
    for cx, c in ((78, CORAL), (132, TEAL), (188, MUSTARD), (244, PURPLE)):
        cup_noodle(d, cx, 504, 46, 68, c)
    # row 4: cans and bottles
    can(d, 66, 616, 32, 52, CORAL)
    can(d, 108, 616, 32, 52, TEAL)
    can(d, 150, 616, 32, 52, MUSTARD)
    bottle(d, 204, 616, 34, 82, SKY)
    bottle(d, 250, 616, 34, 82, CORAL)
    # row 5: more snacks
    box_item(d, 82, 728, 54, 68, MUSTARD)
    chip_bag(d, 144, 728, 48, 64, TEAL, icon="fish")
    cup_noodle(d, 198, 728, 44, 64, CORAL)
    box_item(d, 252, 728, 46, 66, PURPLE)

    # little price tags on the shelf lips
    tags = [(64, 282), (148, 282), (236, 282), (90, 394), (176, 394), (252, 394),
            (58, 506), (132, 506), (214, 506), (84, 618), (170, 618), (242, 618),
            (60, 730), (140, 730), (206, 730), (262, 730)]
    for x, y in tags:
        rr(d, x - 9, y + 2.5, x + 9, y + 11, 2, fill=(255, 244, 214),
           outline=(120, 80, 36), width=1.8)
        line(d, [(x - 5, y + 7), (x + 2, y + 7)], (70, 72, 84), 1.8)
        el(d, x + 5.5, y + 7, 1.6, 1.6, fill=CORAL)


def draw_cooler(img):
    # cyan spill from the fridge onto the wall
    g = new_layer()
    gd = ImageDraw.Draw(g)
    el(gd, 862, 480, 190, 280, fill=(70, 205, 235, 52))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(46 * S)))

    d = ImageDraw.Draw(img)
    rr(d, 724, 182, 996, 748, 14, fill=(120, 158, 180), outline=(8, 20, 30), width=6)
    interior = vgrad(int(236 * S), int(510 * S), (10, 43, 62), (31, 124, 150))
    img.paste(interior, (int(742 * S), int(220 * S)))
    d = ImageDraw.Draw(img)

    bases = [304, 406, 508, 610, 714]
    for y in bases:
        box(d, 744, y - 2, 976, y + 7, fill=(168, 210, 226), outline=(9, 31, 44), width=2.8)
        line(d, [(748, y + 1), (972, y + 1)], (226, 248, 255), 2)

    # row 1: cartons
    for cx, c in ((778, (250, 240, 226)), (818, SKY), (894, PINK_SNACK), (940, MUSTARD)):
        carton(d, cx, 303, 30, 74, c)
    # row 2: bottles
    for cx, c in ((771, CORAL), (800, LEAF), (829, MUSTARD), (894, SKY), (925, PINK_SNACK), (954, TEAL)):
        bottle(d, cx, 405, 25, 82, c)
    # row 3: cans
    for cx, c in ((774, TEAL), (802, MUSTARD), (830, CORAL), (900, SKY), (928, LEAF), (956, PURPLE)):
        can(d, cx, 507, 25, 56, c)
    # row 4: bottles
    for cx, c in ((772, MUSTARD), (801, CORAL), (830, SKY), (898, TEAL), (928, PURPLE), (956, LEAF)):
        bottle(d, cx, 609, 26, 84, c)
    # row 5: cans
    for cx, c in ((772, PINK_SNACK), (800, SKY), (828, MUSTARD), (900, CORAL), (928, TEAL), (956, LEAF)):
        can(d, cx, 713, 26, 58, c)

    # glass tint and diagonal reflections
    glass = new_layer()
    gd = ImageDraw.Draw(glass)
    gd.rectangle([742 * S, 220 * S, 978 * S, 730 * S], fill=(120, 220, 255, 22))
    poly(gd, [(752, 220), (794, 220), (764, 730), (742, 730)], fill=(255, 255, 255, 26))
    poly(gd, [(800, 220), (814, 220), (784, 730), (770, 730)], fill=(255, 255, 255, 16))
    poly(gd, [(890, 220), (918, 220), (886, 730), (866, 730)], fill=(255, 255, 255, 26))
    poly(gd, [(938, 220), (950, 220), (920, 730), (908, 730)], fill=(255, 255, 255, 15))
    img.alpha_composite(glass)

    d = ImageDraw.Draw(img)
    # mullion, handles and inner frame
    rr(d, 856, 220, 866, 730, 3, fill=(143, 180, 201), outline=(9, 28, 40), width=3.5)
    rr(d, 842, 430, 850, 562, 4, fill=(230, 242, 248), outline=(9, 28, 40), width=3)
    rr(d, 878, 430, 886, 562, 4, fill=(230, 242, 248), outline=(9, 28, 40), width=3)
    rr(d, 742, 220, 978, 730, 8, outline=(9, 28, 40), width=4)

    # header panel with a small snowflake and indicator lights
    rr(d, 736, 190, 984, 214, 5, fill=(17, 71, 94), outline=(8, 24, 34), width=3.2)
    cx, cy = 860, 202
    for ang in (0, 60, 120):
        dx, dy = 7 * __import__("math").cos(__import__("math").radians(ang)), 7 * __import__("math").sin(__import__("math").radians(ang))
        line(d, [(cx - dx, cy - dy), (cx + dx, cy + dy)], (190, 244, 255), 2.2)
    el(d, 754, 202, 3.5, 3.5, fill=(255, 220, 130))
    el(d, 966, 202, 3.5, 3.5, fill=(130, 245, 220))
