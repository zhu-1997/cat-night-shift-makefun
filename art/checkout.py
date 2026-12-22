"""Scanner, tuna can, cash register and the very long receipt."""
from __future__ import annotations

import math

from PIL import ImageDraw, ImageFilter

from common import (B, CORAL, CREAM_LIGHT, GOLD, N, NAVY, OUT, PAPER, S, W, bezier,
                    catmull, el, font, line, new_layer, poly, rr, text_c, text_w)
from counter import draw_paw


def draw_scanner(img):
    d = ImageDraw.Draw(img)
    # scanner body and glass bed
    rr(d, 504, 738, 638, 776, 12, fill=(40, 58, 78), outline=OUT, width=6)
    rr(d, 512, 742, 610, 771, 8, fill=(58, 86, 108), outline=(20, 32, 44), width=3)
    rr(d, 518, 746, 602, 768, 6, fill=(118, 214, 224), outline=(26, 48, 60), width=3)
    line(d, [(524, 751), (556, 751)], (224, 250, 255), 2.4)
    # scan button and tiny LEDs
    el(d, 623, 754, 11, 11, fill=CORAL, outline=OUT, width=4)
    el(d, 620, 751, 3, 3, fill=(255, 190, 170))
    el(d, 518, 766, 2.4, 2.4, fill=(110, 240, 200))
    el(d, 528, 766, 2.4, 2.4, fill=(255, 210, 120))

    # soft shadow of the can on the glass
    el(d, 554, 758, 40, 8, fill=(22, 52, 66))

    # tuna can
    rr(d, 518, 700, 592, 754, 10, fill=(249, 243, 227), outline=OUT, width=5.5)
    line(d, [(526, 708), (526, 748)], (255, 255, 255), 2.8)
    rr(d, 520.5, 721, 589.5, 742, 2, fill=(231, 111, 88))
    # fish label
    el(d, 549, 731.5, 12, 7.6, fill=CREAM_LIGHT)
    poly(d, [(558, 731.5), (570, 723), (570, 740)], fill=CREAM_LIGHT)
    el(d, 543, 730, 1.9, 1.9, fill=(60, 48, 44))
    line(d, [(530, 734), (537, 727)], (255, 220, 200), 2.2)
    text_c(d, 554, 714, "TUNA", font("arialbd.ttf", 9), NAVY)
    # re-stroke the can edge over the label band
    rr(d, 518, 700, 592, 754, 10, outline=OUT, width=5.5)
    # lid
    el(d, 554, 701, 35, 9.5, fill=(206, 218, 224), outline=OUT, width=5)
    el(d, 554, 701, 27, 6, fill=(172, 188, 198))
    el(d, 561, 700, 7.5, 3, outline=(96, 112, 124), width=2)

    # red scanner laser glow
    g = new_layer()
    gd = ImageDraw.Draw(g)
    line(gd, [(518, 747), (604, 747)], (255, 64, 68, 230), 6.5)
    el(gd, 552, 747, 36, 5, fill=(255, 64, 68, 150))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(3.2 * S)))
    d = ImageDraw.Draw(img)
    line(d, [(519, 747), (603, 747)], (255, 160, 150), 2.2)
    line(d, [(526, 747), (592, 747)], (255, 238, 230), 1.2)


def draw_register(img):
    d = ImageDraw.Draw(img)
    # cash drawer
    rr(d, 706, 690, 948, 774, 14, fill=(32, 50, 74), outline=OUT, width=6.5)
    rr(d, 718, 705, 936, 758, 10, fill=(46, 70, 100), outline=(18, 30, 45), width=4)
    rr(d, 790, 722, 866, 736, 6, fill=(158, 178, 196), outline=(18, 30, 45), width=3.5)
    line(d, [(798, 726), (858, 726)], (222, 234, 246), 2)
    el(d, 906, 730, 6.5, 6.5, fill=GOLD, outline=OUT, width=2.8)
    d.rectangle(B(904, 735, 908, 743), fill=(18, 30, 45))

    # upper housing
    rr(d, 710, 622, 942, 702, 14, fill=(44, 66, 94), outline=OUT, width=6.5)
    line(d, [(722, 630), (930, 630)], (94, 128, 162), 3)
    # keypad
    for row in range(3):
        for col in range(4):
            x0 = 740 + col * 29
            y0 = 640 + row * 18
            fill = (232, 226, 210)
            if row == 0 and col == 0:
                fill = CORAL
            elif col == 3 and row > 0:
                fill = GOLD
            rr(d, x0, y0, x0 + 24, y0 + 13, 3.5, fill=fill, outline=(20, 34, 50), width=2.2)
    # card reader
    rr(d, 866, 638, 928, 694, 8, fill=(24, 38, 54), outline=OUT, width=4)
    rr(d, 874, 646, 920, 664, 3.5, fill=(116, 222, 198), outline=(10, 24, 34), width=2)
    for row in range(2):
        for col in range(3):
            el(d, 881 + col * 14, 675 + row * 10, 3, 3, fill=(196, 208, 218))

    # screen housing
    rr(d, 734, 546, 920, 638, 15, fill=(27, 43, 63), outline=OUT, width=6.5)
    rr(d, 746, 556, 908, 622, 9, fill=(9, 28, 36), outline=(86, 112, 138), width=3)
    draw_paw(d, 765, 590, 9.5, (130, 246, 210))
    fnt = font("ariblk.ttf", 33)
    size = 33
    while text_w(d, "$3.00", fnt) > 108 and size > 16:
        size -= 1
        fnt = font("ariblk.ttf", size)
    gl = new_layer()
    gd = ImageDraw.Draw(gl)
    text_c(gd, 840, 590, "$3.00", fnt, (112, 255, 206, 190))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(3.2 * S)))
    d = ImageDraw.Draw(img)
    text_c(d, 840, 590, "$3.00", fnt, (190, 255, 232))
    line(d, [(752, 560), (784, 560)], (96, 140, 132), 2)
    # receipt slot on the drawer lip, under the keypad
    rr(d, 716, 697, 756, 709, 4, fill=(10, 20, 30), outline=(6, 12, 20), width=2)


def _samples_by_arc(path, start, step):
    seg = []
    total = 0.0
    for i in range(len(path) - 1):
        dx = path[i + 1][0] - path[i][0]
        dy = path[i + 1][1] - path[i][1]
        length = math.hypot(dx, dy)
        seg.append((total, length, path[i], path[i + 1]))
        total += length
    targets, pos = [], start
    while pos < total:
        targets.append(pos)
        pos += step
    out = []
    for target in targets:
        for s0, length, a, b in seg:
            if s0 <= target <= s0 + length and length > 0:
                t = (target - s0) / length
                x = a[0] + (b[0] - a[0]) * t
                y = a[1] + (b[1] - a[1]) * t
                tx = (b[0] - a[0]) / length
                ty = (b[1] - a[1]) / length
                out.append((x, y, tx, ty, target))
                break
    return out, total


def draw_receipt(img):
    d = ImageDraw.Draw(img)
    path = catmull([(736, 704), (728, 744), (716, 794), (692, 848),
                    (664, 902), (655, 950), (672, 980), (698, 992), (714, 1000)], 20)
    line(d, path, (30, 28, 34), 39)
    line(d, path, PAPER, 31)
    # faint shading along one edge of the paper
    samples, total = _samples_by_arc(path, 20, 24)
    for i, (x, y, tx, ty, s) in enumerate(samples):
        nx, ny = -ty, tx
        half = 9.0 if i % 4 != 3 else 6.0
        line(d, [(x + nx * half, y + ny * half), (x - nx * half, y - ny * half)],
             (132, 140, 148), 2.6, cap=False)
    # a couple of creases
    for s_mark in (total * 0.36, total * 0.72):
        near = min(samples, key=lambda t: abs(t[4] - s_mark))
        x, y, tx, ty, _ = near
        nx, ny = -ty, tx
        line(d, [(x + nx * 13, y + ny * 13), (x - nx * 13, y - ny * 13)],
             (204, 192, 172), 1.8, cap=False)
