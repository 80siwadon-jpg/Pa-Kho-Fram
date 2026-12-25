"""สถานที่ตอน pinto_2000 (หอบุญรักษา หอไม้กึ่งปูน) — วาดครั้งเดียวแคช PNG ที่ build/pinto_2000/bg"""
import math
import os
import sys

import cairo
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "note_317"))
import sets as S0  # noqa: E402
from cast import ell, rr  # noqa: E402
from heads import hx, lg, mix, mul, rg  # noqa: E402
from sets import P, W, HH, arr, finish, poly, rect, surf, text  # noqa: E402

BASE = dict(P.LOOK[3], rain=0, wet=0, lantern=0)
BLUE = dict(P.LOOK[2], rain=0, wet=.2)


def planks(c, x0, y0, x1, y1, col, step=74, seed=1):
    """ผนังไม้ตั้ง มีร่อง+เสี้ยน"""
    r = np.random.default_rng(seed)
    rect(c, x0, y0, x1 - x0, y1 - y0, lg(0, y0, 0, y1, (0, mul(col, .72)), (1, mul(col, 1.12))))
    x = x0
    while x < x1:
        w = min(step, x1 - x)
        rect(c, x, y0, w, y1 - y0, (0, 0, 0, r.uniform(0, .13)))
        rect(c, x, y0, 3, y1 - y0, mul(col, .5))
        rect(c, x + 3, y0, 2, y1 - y0, mul(col, 1.3))
        for _ in range(3):
            c.set_source_rgba(*mul(col, .6)[:3], .35)
            c.set_line_width(1.6)
            a, b = r.uniform(x + 8, x + w - 4), r.uniform(y0, y1 - 60)
            c.move_to(a, b)
            c.curve_to(a + 5, b + 40, a - 5, b + 90, a + 2, b + r.uniform(90, 200))
            c.stroke()
        x += step


def persp_floor(c, y0, col, n=9, cx=960):
    rect(c, 0, y0, W, HH - y0, lg(0, y0, 0, HH, (0, mul(col, .95)), (1, mul(col, .5))))
    c.set_line_width(3)
    c.set_source_rgba(*mul(col, .45))
    for k in range(-n, n + 1):
        c.move_to(cx + k * 130, y0)
        c.line_to(cx + k * 330, HH)
        c.stroke()


def window(c, x, y, w, h, sky, fr, grid=2, bush=None):
    rect(c, x - 16, y - 16, w + 32, h + 32, fr)
    rect(c, x, y, w, h, lg(0, y, 0, y + h, (0, hx(sky[0])), (1, hx(sky[1]))))
    if bush:
        r = np.random.default_rng(4)
        c.save()
        c.rectangle(x, y, w, h)
        c.clip()
        for _ in range(50):
            ell(c, r.uniform(x, x + w), y + h - r.uniform(0, h * .4), r.uniform(16, 38), r.uniform(14, 30), mul(hx(bush), r.uniform(.6, 1.2)))
        c.restore()
    for i in range(1, grid):
        rect(c, x + w * i / grid - 6, y, 12, h, fr)
    rect(c, x, y + h * .45, w, 10, fr)
    rect(c, x - 28, y + h + 16, w + 56, 18, mul(fr, 1.25))


def room(col, sky, glow, fog):
    """ห้อง 207 ของต้น: ผนังไม้ เตียง ชั้นหนังสือ หน้าต่าง โปสเตอร์"""
    s, c = surf()
    w = hx(col)
    planks(c, 0, 0, W, 800, w)
    rect(c, 0, 0, W, 40, mul(w, .45))
    persp_floor(c, 800, mul(w, .8))
    rect(c, 0, 786, W, 18, mul(w, .5))
    window(c, 190, 170, 340, 330, sky, mul(w, 1.7), 2, "#22343a")
    for sx, x in ((1, 140), (-1, 500)):
        poly(c, [(x, 130), (x + 90, 130), (x + 90 + sx * -14, 600), (x + sx * 6, 600)], lg(x, 0, x + 90, 0, *[(i / 6, mul(mix(w, hx("#8fa6b8"), .5), 1.1 if i % 2 else .7)) for i in range(7)]))
    rect(c, 120, 118, 500, 12, mul(w, .4))
    rect(c, 1330, 210, 420, 14, mul(w, 1.9))           # ชั้นหนังสือ
    rect(c, 1330, 360, 420, 14, mul(w, 1.9))
    r = np.random.default_rng(2)
    for y in (210, 360):
        x = 1346
        while x < 1690:
            b, h = r.uniform(18, 34), r.uniform(70, 118)
            rect(c, x, y - h, b, h, mul(hx(r.choice(["#a8584a", "#4d7f8f", "#c9a65a", "#6a7f5a", "#7a6a94"])), r.uniform(.55, .9)))
            x += b + 3
    rr(c, 800, 130, 210, 280, 6, mul(w, 2.1))          # โปสเตอร์กล้อง
    rr(c, 812, 142, 186, 256, 3, hx("#28384a"))
    ell(c, 905, 250, 62, 62, hx("#d9b25a", .8))
    ell(c, 905, 250, 38, 38, hx("#1a2432"))
    rect(c, 840, 340, 130, 10, hx("#d9b25a", .7))
    rect(c, 860, 362, 90, 7, hx("#d9b25a", .5))
    rr(c, 1260, 640, 760, 180, 14, mul(w, 1.25))       # เตียง
    rr(c, 1240, 590, 760, 110, 34, lg(0, 590, 0, 700, (0, mix(w, hx("#a9bccb"), .75)), (1, mix(w, hx("#5a6f84"), .7))))
    rr(c, 1640, 540, 260, 90, 38, mix(w, hx("#dfe6ec"), .7))
    return finish(arr(s)[..., :3], dict(BASE, fog=fog), [(360, 320, 520, sky[1], .3)] + glow, 3, None)


def hallway(col, lamp, lit=1.0, fog="#c98a5a"):
    """โถงทางเดินหน้าห้อง 207 มองตรง"""
    s, c = surf()
    w = hx(col)
    planks(c, 0, 0, W, 560, w, 92, 5)
    rect(c, 0, 560, W, 300, lg(0, 560, 0, 860, (0, mix(w, hx("#c9c2ae"), .45)), (1, mix(mul(w, .8), hx("#8f8a7c"), .35))))   # ครึ่งล่างปูน
    rect(c, 0, 552, W, 16, mul(w, 1.7))
    r = np.random.default_rng(8)
    for _ in range(26):
        x, y, q = r.uniform(0, W), r.uniform(600, 860), r.uniform(20, 90)
        rect(c, x - q, y - q, 2 * q, 2 * q, rg(x, y, 0, q, (0, (0, 0, .02, .16)), (1, (0, 0, .02, 0))))
    persp_floor(c, 860, mul(w, .85), 10)
    rect(c, 0, 846, W, 18, mul(w, .5))
    for x, n in ((760, "207"), (60, "206"), (1470, "208")):
        k = 400 if x == 760 else 380
        rect(c, x - 26, 144, k + 52, 716, mul(w, 1.55))
        rect(c, x, 170, k, 690, lg(x, 0, x + k, 0, (0, mul(w, 1.05)), (.5, mul(w, .85)), (1, mul(w, .6))))
        for y0, h in ((330, 200), (570, 230)):
            rr(c, x + 40, y0, k - 80, h, 6, mul(w, .62))
            rr(c, x + 48, y0 + 8, k - 96, h - 12, 5, lg(0, y0, 0, y0 + h, (0, mul(w, .8)), (1, mul(w, 1.0))))
        rr(c, x + k / 2 - 62, 214, 124, 70, 8, hx("#e9dcb8"))
        ell(c, x + k - 34, 552, 17, 17, rg(x + k - 40, 546, 2, 22, (0, hx("#fff0c0")), (1, hx("#8a6a34"))))
        rect(c, x - 10, 852, k + 20, 12, mul(w, 1.9))
    rr(c, 1190, 800, 230, 60, 6, mul(w, 1.3))          # ชั้นรองเท้า
    for i in range(3):
        ell(c, 1230 + i * 72, 792, 30, 13, hx(("#3c4756", "#8a4a3c", "#c9c2b4")[i]))
    p = arr(s)[..., :3]
    for x, n in ((960, "207"), (250, "206"), (1660, "208")):
        text(p, n, x, 249, 52, "#3a2418")
    li = [(960, 60, 900, lamp, .62 * lit), (960, 800, 500, lamp, .16 * lit)]
    return finish(p, dict(BASE, fog=fog), li, 5, None)


def floor60(col, lamp, lit=1.0, light_under=False):
    """พื้นหน้าห้องมองเฉียง 60 องศา: เห็นธรณีประตูด้านบน"""
    s, c = surf()
    w = hx(col)
    rect(c, 0, 0, W, HH, mul(w, .8))
    for k in range(-12, 13):
        a = mul(w, .82 + .16 * ((k * 7) % 5) / 4)
        poly(c, [(960 + k * 150, 210), (960 + (k + 1) * 150, 210), (960 + (k + 1) * 215, HH), (960 + k * 215, HH)], lg(0, 210, 0, HH, (0, mul(a, .8)), (1, mul(a, 1.25))))
        c.set_source_rgba(*mul(w, .38))
        c.set_line_width(4)
        c.move_to(960 + k * 150, 210)
        c.line_to(960 + k * 215, HH)
        c.stroke()
    r = np.random.default_rng(6)
    for _ in range(70):
        x, y = r.uniform(0, W), r.uniform(240, HH)
        c.set_source_rgba(*mul(w, .5)[:3], .4)
        c.set_line_width(2)
        c.move_to(x, y)
        c.line_to(x + (x - 960) * .05, y + r.uniform(30, 110))
        c.stroke()
    rect(c, 0, 0, W, 190, mix(mul(w, .7), hx("#8f8a7c"), .25))
    rect(c, 0, 180, W, 34, mul(w, .45))
    rect(c, 640, 0, 640, 196, mul(w, 1.4))
    rect(c, 672, 0, 576, 186, lg(0, 0, 0, 186, (0, mul(w, .9)), (1, mul(w, .55))))
    rect(c, 650, 184, 620, 30, mul(w, 1.7))
    if light_under:
        rect(c, 672, 178, 576, 9, hx("#fff0c4"))
    return finish(arr(s)[..., :3], dict(BASE, fog="#8a6a50"), [(960, 520, 900, lamp, .5 * lit)], 6, None)


def dorm(L, col, win=(), kit=False, day=False, new=False, sky=None):
    """ภายนอกหอ: 3 ชั้น ล่างปูนบนไม้ หลังคาจั่ว ต้นแก้วหน้าหอ ป้อมยามขวา"""
    s, c = surf()
    P.sky(c, L, 820, 1600, 190)
    if sky:
        rect(c, 0, 0, W, 860, lg(0, 0, 0, 860, *[(i / (len(sky) - 1), hx(q)) for i, q in enumerate(sky)]))
        for i in range(10):
            ell(c, (i * 431) % 1900, 90 + (i * 97) % 260, 210, 26, (1, 1, .96, .28))
    p = P.blur(arr(s)[..., :3], 4)
    s, c = surf()
    w = hx(col)
    r = np.random.default_rng(12)
    for _ in range(80):
        ell(c, r.uniform(-20, W), 800 - r.uniform(0, 120), r.uniform(40, 80), r.uniform(30, 60), mul(mix(w, hx("#3f5a3c"), .6), r.uniform(.5, .9)))
    x0, x1 = 470, 1370
    poly(c, [(x0 - 80, 230), ((x0 + x1) / 2, 60), (x1 + 80, 230)], lg(0, 60, 0, 230, (0, mul(w, 1.5)), (1, mul(w, .8))))
    for i in range(9):
        c.set_source_rgba(*mul(w, .55))
        c.set_line_width(3)
        c.move_to(920, 62)
        c.line_to(x0 - 60 + i * 127, 228)
        c.stroke()
    planks(c, x0, 230, x1, 600, mul(w, 1.25), 34, 3)
    rect(c, x0, 600, x1 - x0, 230, lg(0, 600, 0, 830, (0, mix(w, hx("#d9d0b8"), .55)), (1, mix(w, hx("#8f8874"), .5))))
    li = []
    for f in range(2):
        y = 268 + f * 176
        for k in range(6):
            x = x0 + 34 + k * 144
            on = (f, k) in win
            rect(c, x - 8, y - 8, 116, 116, mul(w, 1.9))
            rect(c, x, y, 100, 100, lg(0, y, 0, y + 100, (0, hx("#fff0c0")), (1, hx("#ffbf6a"))) if on else mul(w, .34) if not day else lg(0, y, 0, y + 100, (0, hx("#a9cbd8")), (1, hx("#5f8290"))))
            rect(c, x + 47, y, 6, 100, mul(w, 1.6))
            if on:
                li.append((x + 50, y + 50, 330, "#ffc36a", .75))
        rect(c, x0 - 24, y + 128, x1 - x0 + 48, 12, mul(w, 1.9))
        for k in range(46):
            rect(c, x0 - 16 + k * 20.4, y + 92 + 8, 4, 32, mul(w, 1.45))
    rect(c, x0 - 34, 592, x1 - x0 + 68, 18, mul(w, 2.0))
    rect(c, 850, 640, 150, 190, mul(w, .4) if not day else mul(w, .7))         # ประตูโถง
    for x in (560, 1110, 1240):
        on = kit and x != 560
        rect(c, x - 8, 652, 112, 92, mul(w, 1.7))
        rect(c, x, 660, 96, 76, lg(0, 660, 0, 736, (0, hx("#fff0c0")), (1, hx("#ff9f45"))) if on else mul(w, .4))
        rect(c, x + 45, 660, 6, 76, mul(w, 1.5))
    if kit:
        li += [(1220, 700, 420, "#ff9a45", .9)]
    rr(c, 780, 616, 290, 36, 5, hx("#e6d6a8") if new or day else mix(w, hx("#d9c48a"), .55))
    gc = mix(w, hx("#6f6450"), .5)
    rect(c, 0, 828, W, 260, lg(0, 828, 0, HH, (0, mul(gc, 1.2)), (1, mul(gc, .55))))
    poly(c, [(850, 828), (1000, 828), (1160, HH), (700, HH)], mul(gc, 1.55))
    for x, k in ((250, .5 if new else 1.0),):          # ต้นแก้ว
        rect(c, x - 12 * k, 830 - 320 * k, 24 * k, 330 * k, hx("#5a4334") if day or new else mul(w, .5))
        for _ in range(190):
            a, q = r.uniform(0, 6.3), r.random() ** .5
            ell(c, x + 190 * k * q * math.cos(a), 830 - 400 * k + 150 * k * q * math.sin(a), r.uniform(16, 36) * k, r.uniform(13, 28) * k, mix(mul(w, .5), hx("#5f8f4c"), (.75 if day or new else .3) * r.uniform(.6, 1)))
        for _ in range(60):
            a, q = r.uniform(0, 6.3), r.random() ** .5
            ell(c, x + 180 * k * q * math.cos(a), 830 - 400 * k + 140 * k * q * math.sin(a), 6, 5, (1, 1, .96, .95 if day or new else .55))
    if not new:                                          # ป้อมยาม
        rect(c, 1560, 560, 230, 270, mix(w, hx("#c9c0a8"), .4))
        poly(c, [(1530, 560), (1675, 490), (1820, 560)], mul(w, 1.4))
        rect(c, 1584, 604, 182, 104, hx("#ffe0a0") if not day else hx("#9fc0c8"))
        rect(c, 1672, 604, 6, 104, mul(w, 1.4))
        if not day:
            li.append((1675, 650, 230, "#ffcf7a", .5))
    p = P.over(p, arr(s))
    text(p, "หอบุญรักษา", 925, 633, 25, "#3a2418")
    return finish(p, dict(L, rain=0), li, 5, 845 if L["wet"] else None)


def booth(fog="#4f8f6a"):
    """ในป้อมยาม: ผนังไม้ โต๊ะ จอ (จอวาดสดในช็อต) ปฏิทิน พัดลม"""
    s, c = surf()
    w = hx("#4a5a48")
    planks(c, 0, 0, W, 820, w, 110, 7)
    window(c, 1380, 150, 380, 330, ("#0e2430", "#2f5a5a"), mul(w, 1.6), 2, "#142a24")
    rr(c, 180, 170, 170, 230, 5, hx("#d9d6bc"))
    rect(c, 180, 170, 170, 48, hx("#a84a3a"))
    for i in range(5):
        for j in range(6):
            rect(c, 196 + j * 24, 236 + i * 30, 13, 15, hx("#7a7a66"))
    rect(c, 470, 260, 200, 12, mul(w, 1.9))
    for i, q in enumerate(("#8a5a3c", "#5a7a8a", "#b8a05a")):
        rr(c, 486 + i * 60, 204, 42, 56, 6, hx(q))
    rect(c, 0, 800, W, 280, lg(0, 800, 0, HH, (0, hx("#6a5a3e")), (1, hx("#2a2a1e"))))
    rect(c, 0, 792, W, 16, hx("#8f7a50"))
    return finish(arr(s)[..., :3], dict(BASE, fog=fog), [(820, 420, 800, "#5fd08f", .32), (1570, 300, 360, "#6fb0a0", .2)], 4, None)


def hall(col="#7a5a40", lamp="#d9a86a", lit=1.0):
    """โถงชั้นล่าง: ผนังรูปถ่ายเก่า สุดโถงเป็นประตูครัว (คล้องกุญแจ)"""
    s, c = surf()
    w = hx(col)
    planks(c, 0, 0, W, 560, w, 84, 9)
    rect(c, 0, 560, W, 250, lg(0, 560, 0, 810, (0, mix(w, hx("#cfc4a8"), .5)), (1, mix(w, hx("#8a8270"), .4))))
    rect(c, 0, 552, W, 14, mul(w, 1.6))
    persp_floor(c, 810, mul(w, .8), 10, 1300)
    rect(c, 0, 798, W, 16, mul(w, .5))
    r = np.random.default_rng(15)
    for x, y, a, b in ((90, 120, 190, 150), (320, 90, 150, 190), (510, 130, 210, 150), (110, 310, 160, 200), (310, 320, 200, 150), (560, 320, 150, 190), (770, 110, 180, 140), (760, 300, 200, 160)):
        rr(c, x - 10, y - 10, a + 20, b + 20, 4, mul(w, .5))
        rr(c, x, y, a, b, 2, lg(0, y, 0, y + b, (0, hx("#d9c7a0")), (1, hx("#9a8460"))))
        n = int(r.integers(2, 5))
        for i in range(n):
            q = x + a * (i + .8) / (n + .6)
            ell(c, q, y + b * .45, 12, 14, hx("#8a6a50"))
            ell(c, q, y + b * .39, 13, 9, hx("#3a2a24"))
            rr(c, q - 17, y + b * .56, 34, b * .4, 8, hx(("#7f8a8a", "#b8a890", "#8a7a94")[i % 3]))
    x = 1260
    rect(c, x - 30, 150, 420, 660, mul(w, 1.5))
    rect(c, x, 180, 360, 630, lg(x, 0, x + 360, 0, (0, hx("#5f7a64")), (1, hx("#34463a"))))
    for k in range(5):
        rect(c, x + 70 * k + 4, 180, 4, 630, hx("#2a3a30"))
    rr(c, x + 100, 214, 160, 56, 6, hx("#d9c9a0"))
    rect(c, x + 282, 520, 70, 16, hx("#8a8a86"))
    p = arr(s)[..., :3]
    text(p, "ครัว", x + 180, 242, 38, "#4a2e1c")
    return finish(p, dict(BASE, fog="#a8845a"), [(820, 60, 900, lamp, .5 * lit), (1440, 420, 420, lamp, .12 * lit)], 6, None)


def kitchen(col="#6b5038", lamp="#ff9f4a", lit=1.0, new=False, day=False):
    """ครัวยายบัว: เตาซ้าย ชั้นหม้อ หน้าต่าง โต๊ะโทรศัพท์ขวา (นาฬิกา/โทรศัพท์วาดสด)"""
    s, c = surf()
    w = hx(col)
    planks(c, 0, 0, W, 800, w, 100, 11)
    persp_floor(c, 800, mul(w, .75), 10)
    rect(c, 0, 790, W, 14, mul(w, .5))
    window(c, 840, 170, 300, 270, ("#ffe2a8", "#fff2d0") if day else ("#0f2038", "#2c4a66"), mul(w, 1.7), 2, "#5f8f4c" if day else "#16262a")
    rect(c, 120, 250, 560, 14, mul(w, 1.9))             # ชั้นหม้อ
    for i, (q, a, b) in enumerate((("#8fa0a0", 90, 66), ("#5f8f6a", 70, 84), ("#b8b0a0", 100, 52), ("#a8583c", 60, 70), ("#5f8f6a", 66, 80))):
        X = 140 + i * 108
        rr(c, X, 250 - b, a, b, 8, lg(X, 0, X + a, 0, (0, mul(hx(q), 1.0)), (1, mul(hx(q), .45))))
        rr(c, X - 4, 250 - b - 8, a + 8, 12, 4, mul(hx(q), .9))
    c.set_line_width(5)
    for i in range(4):                                  # กระทะ/ทัพพีแขวน
        X = 170 + i * 120
        c.set_source_rgba(*hx("#2a2422"))
        c.move_to(X, 264)
        c.line_to(X, 330)
        c.stroke()
        ell(c, X, 356, 34 - i * 4, 30 - i * 4, mul(hx("#4a4644"), 1.1))
    rect(c, 60, 640, 700, 26, mix(w, hx("#d9d0c0"), .5))   # เคาน์เตอร์เตา
    rect(c, 60, 666, 700, 150, lg(0, 666, 0, 816, (0, mix(w, hx("#b0a890"), .4)), (1, mul(w, .6))))
    for i in range(7):
        rect(c, 60 + i * 100, 666, 4, 150, mul(w, .7))
    rr(c, 270, 604, 260, 40, 8, hx("#3a3a40"))
    rr(c, 1330, 640, 470, 24, 5, hx("#a87a50") if lit > .5 else mul(w, 1.6))                 # โต๊ะโทรศัพท์
    for X in (1360, 1746):
        rect(c, X, 664, 24, 220, mul(w, .7))
    p = arr(s)[..., :3]
    li = [(400, 560, 640, lamp, .75 * lit)] + ([(990, 300, 700, "#ffe0a0", .5)] if day else [(990, 300, 340, "#6f9fd0", .25)])
    return finish(p, dict(BASE, fog="#c98a4a" if lit > .5 else "#4a5a70"), li, 7, None)


def bus():
    """ในรถทัวร์กลางคืน: เบาะ หน้าต่างไฟถนน"""
    s, c = surf()
    w = hx("#3a4660")
    rect(c, 0, 0, W, HH, lg(0, 0, 0, HH, (0, mul(w, .8)), (1, mul(w, .5))))
    rr(c, 160, 120, 1600, 520, 40, mul(w, 1.7))
    rr(c, 190, 148, 1540, 464, 30, lg(0, 148, 0, 612, (0, hx("#0c1630")), (1, hx("#4a4a6a"))))
    r = np.random.default_rng(3)
    for _ in range(26):
        x, y, q = r.uniform(220, 1700), r.uniform(330, 560), r.uniform(10, 40)
        ell(c, x, y, q, q, hx(str(r.choice(["#ffc86a", "#ff8a5a", "#8fd0ff"])), .35))
    rect(c, 940, 148, 30, 464, mul(w, 1.5))
    rect(c, 0, 640, W, 440, lg(0, 640, 0, HH, (0, mul(w, 1.1)), (1, mul(w, .45))))
    rect(c, 0, 640, W, 14, mul(w, 1.9))
    return finish(arr(s)[..., :3], dict(BASE, fog="#6a6a8a"), [(960, 60, 900, "#ffcf9a", .4), (500, 460, 300, "#ffb05a", .3)], 3, None)


def seat(c, x, y, k):
    rr(c, x - 200 * k, y, 400 * k, 720 * k, 70 * k, lg(x - 200 * k, 0, x + 200 * k, 0, (0, hx("#4f6fa0")), (1, hx("#22365a"))))
    rr(c, x - 150 * k, y + 14 * k, 300 * k, 120 * k, 40 * k, hx("#cfd6e2"))


def house(L, col):
    """บ้านแม่ในจินตนาการ: มืด ต้นแก้วหน้าประตู"""
    s, c = surf()
    P.sky(c, dict(L, moon=1), 820, 1500, 200)
    p = P.blur(arr(s)[..., :3], 4)
    s, c = surf()
    w = hx(col)
    poly(c, [(620, 360), (980, 170), (1340, 360)], mul(w, 1.3))
    planks(c, 670, 360, 1290, 800, w, 60, 3)
    rect(c, 900, 500, 170, 300, (.02, .02, .03, 1))
    for x in (720, 1130):
        rect(c, x - 8, 472, 126, 126, mul(w, 1.6))
        rect(c, x, 480, 110, 110, (.03, .03, .05, 1))
    rect(c, 0, 800, W, 280, lg(0, 800, 0, HH, (0, mul(w, .9)), (1, mul(w, .3))))
    r = np.random.default_rng(5)
    rect(c, 420, 420, 34, 400, mul(w, .6))
    for i in range(16):                                 # กิ่งโกร๋น
        a = -math.pi * (.08 + .84 * i / 15)
        c.set_source_rgba(*mul(w, .6))
        c.set_line_width(8)
        c.move_to(437, 440)
        c.curve_to(437 + 60 * math.cos(a), 420 + 40 * math.sin(a), 437 + 150 * math.cos(a), 420 + 130 * math.sin(a), 437 + 210 * math.cos(a), 430 + 200 * math.sin(a))
        c.stroke()
    for _ in range(40):
        ell(c, 437 + r.uniform(-230, 230), 330 + r.uniform(-130, 90), 16, 11, mul(mix(w, hx("#6a6a50"), .5), .8))
    for _ in range(120):
        ell(c, 437 + r.normal(0, 210), 850 + r.uniform(-30, 120), 9, 5, hx("#b8b4a4", .8))
    p = P.over(p, arr(s))
    return finish(p, dict(L, rain=0), [], 5, None)


def steps(col="#9a7450"):
    """บันไดหน้าหอตอนเช้า"""
    s, c = surf()
    w = hx(col)
    planks(c, 0, 0, W, 520, w, 90, 6)
    rect(c, 700, 0, 520, 540, mul(w, .5))
    rect(c, 740, 0, 440, 540, lg(0, 0, 0, 540, (0, hx("#5a4434")), (1, hx("#8a6a4a"))))
    for i in range(5):
        y = 540 + i * 100
        x = 300 - i * 70
        rect(c, x, y, W - 2 * x, 26, mix(w, hx("#f0e2c4"), .7))
        rect(c, x, y + 26, W - 2 * x, 78, lg(0, y + 26, 0, y + 104, (0, mix(mul(w, .9), hx("#b8a888"), .5)), (1, mix(mul(w, .7), hx("#8a7a60"), .5))))
    r = np.random.default_rng(3)
    for sx in (0, 1):
        for _ in range(110):
            x = r.normal(90 if not sx else 1830, 90)
            y = r.uniform(330, 1080)
            ell(c, x, y, r.uniform(20, 42), r.uniform(16, 34), mul(hx("#5f8f4c"), r.uniform(.6, 1.25)))
        for _ in range(46):
            ell(c, r.normal(90 if not sx else 1830, 80), r.uniform(330, 1000), 9, 8, (1, 1, .96, 1))
    return finish(arr(s)[..., :3], dict(BASE, fog="#ffd9a0"), [(1500, 60, 1300, "#ffd890", .55)], 3, None)


def boothx():
    """หน้าป้อมยามกลางคืน: หน้าต่างบานใหญ่ ธรณีประตู"""
    s, c = surf()
    P.sky(c, BLUE, 820, 1700, 170)
    p = P.blur(arr(s)[..., :3], 4)
    s, c = surf()
    w = hx("#24364e")
    r = np.random.default_rng(3)
    for _ in range(80):
        ell(c, r.uniform(-20, W), 780 - r.uniform(0, 170), r.uniform(40, 80), r.uniform(30, 60), mul(w, r.uniform(.35, .7)))
    rect(c, 0, 830, W, 250, lg(0, 830, 0, HH, (0, mul(w, 1.2)), (1, mul(w, .5))))
    poly(c, [(430, 170), (960, 40), (1490, 170)], mul(w, 1.6))
    planks(c, 500, 170, 1420, 840, mul(w, 1.5), 80, 4)
    rect(c, 560, 250, 480, 330, mul(w, 2.4))
    rect(c, 580, 270, 440, 290, lg(0, 270, 0, 560, (0, hx("#ffe6ac")), (1, hx("#d9964a"))))
    rect(c, 1110, 250, 240, 590, mul(w, 2.2))
    rect(c, 1130, 270, 200, 570, lg(0, 270, 0, 840, (0, hx("#ffdc9a")), (1, hx("#8a5a34"))))
    rect(c, 480, 834, 960, 20, mul(w, 2.0))
    p = P.over(p, arr(s))
    return finish(p, dict(BLUE), [(800, 420, 520, "#ffc870", .5), (1230, 600, 420, "#ffb45e", .4)], 5, 856)


NIGHT_SKY = ("#0c1830", "#33506e")
ALL = {
    "room": lambda: room("#3f4d63", NIGHT_SKY, [(960, 700, 760, "#8fc8ff", .38)], "#5f86b0"),
    "room_y": lambda: room("#6e553c", NIGHT_SKY, [(960, 60, 900, "#ffcf7a", .5)], "#c99a5a"),
    "room_p": lambda: room("#453a63", ("#150f2e", "#5a3f7a"), [(960, 60, 800, "#a88aff", .35)], "#6a4f9a"),
    "room_g": lambda: room("#565a60", ("#6a7078", "#a0a6ac"), [(360, 300, 700, "#c0c6cc", .25)], "#8a8e94"),
    "room_k": lambda: room("#1a2130", ("#080d18", "#1c2a3e"), [], "#1c2a40"),
    "way_b": lambda: hallway("#2c3a58", "#ff9a4a", .3, "#35507a"), "way": lambda: hallway("#7a5c3c", "#ffcf6a", 1.0),
    "way_c": lambda: hallway("#4a5a60", "#a8d0d8", .5, "#6a8a94"), "way_p": lambda: hallway("#44386a", "#a07aff", .6, "#5a4590"), "way_d": lambda: hallway("#1c222c", "#506078", .2, "#1c2a3a"),
    "fl_b": lambda: floor60("#2c3a58", "#ff9a4a", .55), "fl": lambda: floor60("#80603e", "#ffcf6a", 1.0), "fl_g": lambda: floor60("#3e5a48", "#7fe0a0", .8),
    "fl_in": lambda: floor60("#565a62", "#c0c8d4", .6, True), "fl_k": lambda: floor60("#8a6a48", "#ffdf9a", 1.0),
    "dorm": lambda: dorm(BLUE, "#2a3a50", ((0, 4),)), "dorm_k": lambda: dorm(BLUE, "#141d2c", (), True),
    "dorm_d": lambda: dorm(dict(BASE, moon=0), "#8a6a4a", (), day=True, sky=("#7fb0d8", "#ffd0a0", "#fff0cc")),
    "dorm_n": lambda: dorm(dict(BASE, moon=0), "#a87c50", (), day=True, new=True, sky=("#e8cf9a", "#ffe6b8", "#fff4d8")),
    "booth": lambda: booth(), "booth_n": lambda: booth("#3a5a8a"), "boothx": lambda: boothx(), "hall": lambda: hall(), "hall_k": lambda: hall("#28303e", "#6080a8", .3), "hall_s": lambda: hall("#9a7448", "#ffd890", 1.1),
    "kit_k": lambda: kitchen("#2e3440", "#5a7aa0", .3), "kit": lambda: kitchen(), "kit_s": lambda: kitchen("#a07a4e", "#ffc870", .8, True, True), "kit_e": lambda: kitchen("#8a6844", "#ffb860", .7),
    "bus": bus, "house": lambda: house(dict(BLUE, fog="#6a7480"), "#2a2f38"), "steps": lambda: steps(),
}
DIR = os.path.join(HERE, "..", "..", "build", "pinto_2000", "bg")


def bake(name):
    im = Image.fromarray((np.clip(ALL[name](), 0, 1) * 255).astype(np.uint8))
    os.makedirs(DIR, exist_ok=True)
    im.convert("RGBA").save(f"{DIR}/{name}.png")
    im.filter(ImageFilter.GaussianBlur(8)).convert("RGBA").save(f"{DIR}/{name}_b.png")


_C = {}


def get(name, blur=False):
    k = name + ("_b" if blur else "")
    if k not in _C:
        if not os.path.exists(f"{DIR}/{k}.png"):
            bake(name)
        _C[k] = cairo.ImageSurface.create_from_png(f"{DIR}/{k}.png")
    return _C[k]


if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as q:
        q.map(bake, sys.argv[1:] or list(ALL), 1)
