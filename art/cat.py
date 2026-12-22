"""The night-shift cashier: coffee cup, orange tabby cat, vest, name tag, arms."""
from __future__ import annotations

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from common import (B, CREAM, CREAM_LIGHT, FUR, FUR_LIGHT, FUR_SHADOW, GOLD, N, NOSE,
                    OUT, PINK, S, STRIPE, TAG, VEST, VEST_DARK, VEST_LIGHT, W,
                    bezier, catmull, el, font, line, new_layer, poly, quad, rr,
                    sub_path, text_c, text_w)

BELIEF = (255, 232, 196)


def clip_ellipse(layer, box):
    mask = Image.new("L", layer.size, 0)
    ImageDraw.Draw(mask).ellipse(B(*box), fill=255)
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), mask))
    return layer


def draw_coffee(img):
    # warm steam wisps
    steam = new_layer()
    sd = ImageDraw.Draw(steam)
    for pts in ([(112, 684), (104, 668), (114, 652), (106, 630)],
                [(124, 684), (132, 664), (120, 646), (126, 622)],
                [(136, 684), (142, 668), (134, 654), (138, 636)]):
        line(sd, catmull(pts, 14), (232, 246, 250, 130), 5.5)
    img.alpha_composite(steam.filter(ImageFilter.GaussianBlur(2.2 * S)))

    d = ImageDraw.Draw(img)
    # cup body
    poly(d, [(99, 702), (147, 702), (141, 758), (105, 758)], fill=(250, 243, 230),
         outline=OUT, width=6)
    poly(d, [(105, 746), (141, 746), (140, 758), (106, 758)], fill=(226, 214, 194))
    line(d, [(99, 702), (147, 702)], OUT, 6)
    # sleeve
    poly(d, [(103, 718), (143, 718), (140, 740), (106, 740)], fill=(198, 134, 86),
         outline=OUT, width=4.5)
    line(d, [(112, 724), (112, 734)], (255, 228, 190), 3)
    line(d, [(122, 724), (122, 734)], (255, 228, 190), 3)
    line(d, [(132, 724), (132, 734)], (255, 228, 190), 3)
    # lid
    rr(d, 94, 690, 152, 706, 6, fill=(56, 89, 106), outline=OUT, width=6)
    rr(d, 112, 681, 134, 692, 4, fill=(88, 128, 148), outline=OUT, width=5)
    line(d, [(103, 696), (143, 696)], (132, 170, 186), 2.4)
    # cup highlight
    line(d, [(108, 706), (111, 742)], (255, 255, 255), 3)


def draw_cat(img):
    d = ImageDraw.Draw(img)

    # ---- tail on the counter
    tail = catmull([(312, 728), (282, 750), (238, 756), (198, 742),
                    (176, 706), (182, 668), (206, 648), (228, 653)], 16)
    line(d, tail, OUT, 43)
    line(d, tail, FUR, 29)
    for t0, t1 in ((0.13, 0.22), (0.30, 0.39), (0.47, 0.56), (0.64, 0.72)):
        line(d, sub_path(tail, t0, t1), STRIPE, 29)
    line(d, sub_path(tail, 0.84, 1.0), CREAM_LIGHT, 29)

    # ---- body
    el(d, 370, 655, 107, 109, fill=FUR, outline=OUT, width=8)
    el(d, 370, 690, 52, 62, fill=BELIEF)

    # ---- employee vest
    poly(d, [(292, 602), (334, 580), (370, 590), (406, 580), (448, 602),
             (462, 660), (452, 720), (288, 720), (278, 660)],
         fill=VEST, outline=OUT, width=7)
    # V-neck showing the cream chest
    poly(d, [(342, 579), (370, 588), (398, 579), (390, 636), (370, 692), (350, 636)],
         fill=BELIEF, outline=OUT, width=5.5)
    line(d, [(348, 588), (355, 636), (370, 678)], VEST_LIGHT, 4.5)
    line(d, [(392, 588), (385, 636), (370, 678)], VEST_LIGHT, 4.5)
    # hem, pocket, buttons
    rr(d, 287, 704, 453, 722, 6, fill=(24, 77, 114), outline=OUT, width=5)
    rr(d, 403, 668, 445, 696, 6, fill=(41, 113, 160), outline=VEST_DARK, width=3.5)
    line(d, [(409, 674), (439, 674)], VEST_LIGHT, 2.4)
    el(d, 353, 680, 4.2, 4.2, fill=GOLD, outline=OUT, width=2)
    el(d, 389, 680, 4.2, 4.2, fill=GOLD, outline=OUT, width=2)
    # name tag
    rr(d, 279, 624, 355, 655, 7, fill=TAG, outline=GOLD, width=4)
    rr(d, 283, 628, 351, 651, 4, outline=(224, 190, 120), width=1.6)
    size = 14.5
    fnt = font("arialbd.ttf", size)
    while text_w(d, "MITTENS", fnt) > 62 and size > 8:
        size -= 0.5
        fnt = font("arialbd.ttf", size)
    text_c(d, 317, 639.5, "MITTENS", fnt, (20, 42, 64))

    # ---- ears, head
    poly(d, [(274, 422), (264, 298), (344, 356)], fill=FUR, outline=OUT, width=8)
    poly(d, [(288, 404), (282, 330), (328, 362)], fill=PINK)
    poly(d, [(466, 422), (476, 298), (396, 356)], fill=FUR, outline=OUT, width=8)
    poly(d, [(452, 404), (458, 330), (412, 362)], fill=PINK)
    # little inner-ear fluff
    line(d, [(296, 388), (303, 366)], (255, 226, 214), 3)
    line(d, [(444, 388), (437, 366)], (255, 226, 214), 3)

    # cheek tufts
    poly(d, [(255, 494), (228, 510), (258, 522)], fill=FUR, outline=OUT, width=7)
    poly(d, [(485, 494), (512, 510), (482, 522)], fill=FUR, outline=OUT, width=7)

    # head
    el(d, 370, 466, 124, 112, fill=FUR, outline=OUT, width=8)

    # gentle top-light and blush, clipped to the head
    light = new_layer()
    ld = ImageDraw.Draw(light)
    el(ld, 370, 400, 62, 36, fill=(255, 224, 150, 66))
    el(ld, 302, 506, 26, 15, fill=(255, 128, 122, 62))
    el(ld, 438, 506, 26, 15, fill=(255, 128, 122, 62))
    clip_ellipse(light, (246, 354, 494, 578))
    img.alpha_composite(light.filter(ImageFilter.GaussianBlur(11 * S)))
    d = ImageDraw.Draw(img)

    # tabby markings
    line(d, [(354, 367), (357, 397)], STRIPE, 9)
    line(d, [(370, 359), (370, 393)], STRIPE, 10)
    line(d, [(386, 367), (383, 397)], STRIPE, 9)
    line(d, [(263, 438), (288, 444)], STRIPE, 8)
    line(d, [(258, 460), (286, 466)], STRIPE, 8)
    line(d, [(477, 438), (452, 444)], STRIPE, 8)
    line(d, [(482, 460), (454, 466)], STRIPE, 8)

    # muzzle
    el(d, 338, 514, 32, 23, fill=CREAM)
    el(d, 402, 514, 32, 23, fill=CREAM)
    el(d, 370, 541, 30, 20, fill=CREAM)

    # eyes
    for ex in (326, 414):
        el(d, ex, 465, 26, 26, fill=(255, 250, 236), outline=OUT, width=5)
    # irises look slightly inward
    el(d, 330, 468, 16, 18.5, fill=(247, 185, 68), outline=(132, 79, 25), width=2.5)
    el(d, 410, 468, 16, 18.5, fill=(247, 185, 68), outline=(132, 79, 25), width=2.5)
    el(d, 330, 469, 7, 15, fill=(31, 23, 30))
    el(d, 410, 469, 7, 15, fill=(31, 23, 30))
    el(d, 324, 461, 4.6, 4.6, fill=(255, 255, 255))
    el(d, 404, 461, 4.6, 4.6, fill=(255, 255, 255))

    # heavy, half-closed eyelids: the look of a seasoned 3 a.m. professional
    poly(d, [(296, 433), (356, 433), (356, 460), (296, 467)], fill=FUR)
    line(d, [(299, 466), (354, 460)], OUT, 6.5)
    poly(d, [(384, 433), (444, 433), (444, 467), (384, 460)], fill=FUR)
    line(d, [(386, 460), (441, 466)], OUT, 6.5)
    # little under-eye bags
    line(d, quad((306, 497), (327, 505), (348, 500)), FUR_SHADOW, 3.2)
    line(d, quad((392, 500), (413, 505), (434, 497)), FUR_SHADOW, 3.2)

    # nose and mouth
    poly(d, [(357, 496), (383, 496), (370, 510)], fill=NOSE, outline=OUT, width=4)
    el(d, 365, 500, 3.4, 2.2, fill=(255, 205, 205))
    line(d, [(370, 510), (370, 519)], OUT, 4)
    line(d, quad((370, 519), (359, 529), (343, 523)), OUT, 4)
    line(d, quad((370, 519), (381, 529), (397, 523)), OUT, 4)

    # whiskers
    for a, b, c in (((312, 512), (268, 492), (220, 492)),
                    ((311, 520), (262, 518), (214, 520)),
                    ((312, 528), (266, 540), (222, 548))):
        line(d, quad(a, b, c), (255, 247, 232), 3.4)
    for a, b, c in (((428, 512), (472, 492), (520, 492)),
                    ((429, 520), (478, 518), (526, 520)),
                    ((428, 528), (474, 540), (518, 548))):
        line(d, quad(a, b, c), (255, 247, 232), 3.4)
    el(d, 310, 512, 2.6, 2.6, fill=CREAM_LIGHT)
    el(d, 430, 512, 2.6, 2.6, fill=CREAM_LIGHT)

    # ---- left arm resting on the counter
    line(d, [(291, 678), (271, 701), (278, 723)], OUT, 44)
    line(d, [(291, 678), (271, 701), (278, 723)], FUR, 30)
    el(d, 283, 736, 32, 24, fill=CREAM_LIGHT, outline=OUT, width=7)
    line(d, [(273, 726), (271, 745)], OUT, 3.2)
    line(d, [(290, 724), (289, 745)], OUT, 3.2)


def draw_right_arm(img):
    d = ImageDraw.Draw(img)
    line(d, [(447, 650), (500, 653), (558, 667), (606, 700)], OUT, 44)
    line(d, [(447, 650), (500, 653), (558, 667), (606, 700)], FUR, 30)
    el(d, 612, 718, 28, 22, fill=CREAM_LIGHT, outline=OUT, width=7)
    line(d, [(604, 708), (605, 726)], OUT, 3.2)
    line(d, [(618, 708), (620, 726)], OUT, 3.2)
