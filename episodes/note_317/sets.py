"""ฉากหลังตอน note_317 — วาดครั้งเดียวแคชเป็น PNG (build/note_317/bg) แล้วกล้องซูม/แพนบนภาพ"""
import math
import os
import sys

import cairo
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "order_317", "design"))
import places as P  # noqa: E402
from cast import ell, rr  # noqa: E402
from heads import hx, lg, mix, mul, rg  # noqa: E402
from places import H as HH, W, arr, finish, poly, rect, surf, text  # noqa: E402

NEON = dict(P.LOOK[1], rain=0)
TEAL = P.LOOK[2]
GOLD = P.LOOK[3]
CORR = dict(TEAL, wall="#28434e")
BURNT = dict(TEAL, wall="#1b2a33", fog="#4d7078")


def flat_low(L):
    """มุมต่ำมองเงย: ตึกสอบขึ้นฟ้า ห้อง 507 สว่างบนสุด"""
    s, c = surf()
    r = np.random.default_rng(2)
    P.sky(c, dict(L, moon=0), 1300)
    p = P.blur(arr(s)[..., :3], 3)
    s, c = surf()
    w = hx(L["wall"])
    cx, top, base = 960, 70, 1180
    hw = lambda y: 270 + (y - top) / (base - top) * 640      # ครึ่งกว้างที่ระดับ y
    ys = [top + (base - top) * (i / 6) ** 1.45 for i in range(7)]
    poly(c, [(cx + hw(top), top), (cx + hw(top) + 60, top + 40), (cx + hw(base) + 420, base), (cx + hw(base), base)], mul(w, .45))
    poly(c, [(cx - hw(top), top), (cx + hw(top), top), (cx + hw(base), base), (cx - hw(base), base)],
         lg(cx - 700, top, cx + 700, base, (0, mul(w, 1.9)), (.6, mul(w, 1.3)), (1, mul(w, .9))))
    poly(c, [(cx - hw(top) - 14, top - 18), (cx + hw(top) + 14, top - 18), (cx + hw(top) + 6, top + 8), (cx - hw(top) - 6, top + 8)], mul(w, 2.2))
    key = None
    for f in range(6):
        y0, y1 = ys[f], ys[f + 1]
        h = y1 - y0
        a, b = y0 + h * .16, y1 - h * .16
        for k in range(7):
            q = lambda u, y: cx - hw(y) + 2 * hw(y) * (k + u) / 7
            lit = f == 0 and k == 5
            quad = lambda u0, u1, ya, yb, col: poly(c, [(q(u0, ya), ya), (q(u1, ya), ya), (q(u1, yb), yb), (q(u0, yb), yb)], col)
            quad(.12, .88, a, b, mul(w, .26))
            if lit:
                quad(.12, .88, a, b, lg(0, a, 0, b, (0, hx("#fff2c4")), (1, hx(L["warm"]))))
                key = (q(.5, a), (a + b) / 2)
                ell(c, q(.5, a), a + (b - a) * .42, (b - a) * .15, (b - a) * .17, (.08, .05, .1, .95))
                quad(.34, .66, a + (b - a) * .55, b, (.08, .05, .1, .95))
            else:
                quad(.17, .5, a + h * .06, b, mul(w, .14))
                if r.random() < .75:
                    for _ in range(4):
                        x, rad = q(r.uniform(.1, .9), a), r.uniform(.3, .6) * h
                        rect(c, x - rad, a - rad, 2 * rad, 2 * rad, rg(x, a, 0, rad, (0, (.03, .02, .04, .5)), (1, (.03, .02, .04, 0))))
            quad(.05, .95, b, b + h * .08, mul(w, 2.3))
            c.set_source_rgba(*mul(w, .9))
            c.set_line_width(1 + h * .014)
            for z in range(9):
                u = .12 + z * .095
                c.move_to(q(u, b - h * .24), b - h * .24)
                c.line_to(q(u, b), b)
                c.stroke()
            quad(.1, .9, b - h * .27, b - h * .22, mul(w, 1.8))
    p = P.over(p, arr(s))
    return finish(p, L, [(key[0], key[1], 420, L["warm"], .85)], 5, None)


def road(L):
    s, c = surf()
    r = np.random.default_rng(12)
    P.sky(c, L)
    vx, vy = 960, 500
    w = hx(L["wall"])
    for sx in (-1, 1):
        x = 1100
        for i in range(7):      # ตึกแถวสองฝั่งเข้าหาจุดรวมสายตา
            x2 = x * .66
            h = lambda q: q * (.62 + .2 * ((i * 7 + (sx > 0) * 3) % 5) / 5)
            col = mul(w, 1.5 - .1 * i)
            hh = h(x)
            poly(c, [(vx + sx * x, vy - hh), (vx + sx * x2, vy - hh * .66), (vx + sx * x2, vy + x2 * .33), (vx + sx * x, vy + x * .33)],
                 lg(vx + sx * x, 0, vx + sx * x2, 0, (0, mul(col, 1.1)), (1, mul(col, .7))))
            for a in range(3):
                for b in range(3):
                    u0, u1 = .12 + b * .29, .12 + b * .29 + .17
                    q0, q1 = x + (x2 - x) * u0, x + (x2 - x) * u1
                    v = .18 + a * .24
                    f = lambda q, vv: vy - q * hh / x * (1 - vv)
                    lit = r.random() < .4
                    poly(c, [(vx + sx * q0, f(q0, v)), (vx + sx * q1, f(q1, v)), (vx + sx * q1, f(q1, v + .15)), (vx + sx * q0, f(q0, v + .15))],
                         hx(L["warm"]) if lit else mul(w, .4))
            col = hx(L["neon"][(i + (sx > 0)) % 3])
            q = x * .84
            rr(c, vx + sx * q - q * .045, vy - q * .32, q * .09, q * .3, 6, mul(col, .95))
            x = x2
    poly(c, [(vx - 60, vy + 20), (vx + 60, vy + 20), (vx + 2600, HH), (vx - 2600, HH)], lg(0, vy, 0, HH, (0, mul(w, 1.2)), (1, mul(w, .5))))
    for sx in (-1, 1):
        for i in range(6):
            q = 1000 * .66 ** i
            c.set_source_rgba(*hx("#15141f"))
            c.set_line_width(q * .012)
            c.move_to(vx + sx * q * .8, vy + q * .3)
            c.line_to(vx + sx * q * .8, vy - q * .62)
            c.line_to(vx + sx * q * .64, vy - q * .66)
            c.stroke()
    lights = [(vx + sx * 1000 * .66 ** i * .64, vy - 1000 * .66 ** i * .64, 260 * .72 ** i + 40, L["warm"], .7) for sx in (-1, 1) for i in range(6)]
    P.cables(c)
    return finish(arr(s)[..., :3], L, lights + [(vx, vy, 500, L["neon"][0], .35)], 3, 640)


def home(L, night=False):
    """บ้านโอ๊ตในอดีต: ไม้เก่า หน้าต่าง แสงลำ ชั้นวาง พัดลม ปฏิทิน"""
    s, c = surf()
    wd = hx("#a9744c") if not night else hx("#4a4a66")
    rect(c, 0, 0, W, 800, lg(0, 0, 0, 800, (0, mul(wd, .7)), (1, mul(wd, 1.1))))
    for k in range(25):
        rect(c, k * 80, 0, 3, 800, mul(wd, .5))
        rect(c, k * 80 + 3, 0, 2, 800, mul(wd, 1.3))
    rect(c, 0, 790, W, 290, lg(0, 790, 0, HH, (0, mul(wd, .85)), (1, mul(wd, .5))))
    for k in range(9):
        c.set_source_rgba(*mul(wd, .45))
        c.set_line_width(3)
        c.move_to(960 + (k - 4) * 150, 790)
        c.line_to(960 + (k - 4) * 420, HH)
        c.stroke()
    rect(c, 0, 770, W, 22, mul(wd, .55))
    sky = [("#ffe6b0", "#ffb86a")] if not night else [("#ff7a35", "#5a1f1a")]
    rect(c, 1240, 170, 400, 380, mul(wd, 1.6))
    rect(c, 1262, 192, 356, 336, lg(0, 192, 0, 528, (0, hx(sky[0][1])), (1, hx(sky[0][0]))))
    if night:
        for i, h in enumerate((90, 150, 120, 200, 110, 140)):
            rect(c, 1262 + i * 60, 528 - h, 58, h, hx("#1d1626"))
    rect(c, 1434, 192, 12, 336, mul(wd, 1.6))
    rect(c, 1262, 352, 356, 10, mul(wd, 1.6))
    for sx, x in ((-1, 1180), (1, 1640)):       # ม่าน
        poly(c, [(x, 140), (x + 100, 140), (x + 100 - sx * 24, 620), (x - sx * 24, 620)], lg(x, 0, x + 100, 0, *[(i / 6, mul(hx("#d98a6a" if not night else "#5a5a80"), 1.1 if i % 2 else .75)) for i in range(7)]))
    rect(c, 1160, 128, 600, 14, mul(wd, .4))
    rect(c, 170, 420, 420, 380, lg(170, 0, 590, 0, (0, mul(wd, .8)), (1, mul(wd, .5))))   # ตู้
    for i in range(3):
        for j in range(2):
            rr(c, 190 + j * 196, 440 + i * 116, 184, 100, 6, mul(wd, .95))
            ell(c, 190 + j * 196 + 92, 490 + i * 116, 8, 8, hx("#e9c46a"))
    rr(c, 230, 300, 170, 120, 10, hx("#3a2c30"))
    rr(c, 244, 312, 118, 94, 6, hx("#7fa8a0") if not night else hx("#2b3346"))
    rr(c, 450, 340, 90, 80, 8, hx("#d85c3a"))
    rr(c, 720, 210, 150, 200, 6, hx("#f6efe0"))      # ปฏิทิน
    rect(c, 720, 210, 150, 46, hx("#c8443a"))
    for i in range(4):
        for j in range(6):
            rect(c, 736 + j * 21, 276 + i * 30, 11, 14, hx("#8a8078"))
    p = arr(s)[..., :3]
    if night:
        lights = [(1440, 420, 700, "#ff6a25", .75), (960, 700, 420, "#ffb45e", .35)]
    else:
        lights = [(1440, 340, 900, "#ffd08a", .75), (900, 900, 500, "#ffb45e", .3)]
        s, c = surf()
        for k in range(3):   # ลำแสงเฉียง
            poly(c, [(1262 + k * 120, 192), (1362 + k * 120, 192), (560 + k * 150, HH), (320 + k * 150, HH)], lg(1400, 192, 500, HH, (0, (1, .85, .55, .22)), (1, (1, .8, .5, 0))))
        p = P.over(p, arr(s))
    return finish(p, dict(L, fog="#ffb45e" if not night else "#7a3a2a"), lights, 7, None)


def corridor(L, lit=True, door=True):
    s, c = surf()
    w = hx(L["wall"])
    x0, x1, y0, y1 = 690, 950, 370, 610
    rect(c, 0, 0, W, HH, mul(w, .5))
    poly(c, [(0, 0), (W, 0), (x1, y0), (x0, y0)], lg(0, 0, 0, y0, (0, mul(w, .9)), (1, mul(w, .35))))
    poly(c, [(0, HH), (W, HH), (x1, y1), (x0, y1)], lg(0, y1, 0, HH, (0, mul(w, .5)), (1, mul(w, 1.3))))
    poly(c, [(0, 0), (x0, y0), (x0, y1), (0, HH)], lg(0, 0, x0, 0, (0, mul(w, 1.9)), (1, mul(w, .6))))
    poly(c, [(W, 0), (x1, y0), (x1, y1), (W, HH)], lg(x1, 0, W, 0, (0, mul(w, .6)), (1, mul(w, 1.7))))
    rect(c, x0, y0, x1 - x0, y1 - y0, mul(w, .45))
    rect(c, 770, 430, 100, 180, mul(w, .8))
    f = lambda d: (x0 - d * x0, y0 - d * y0, y1 + d * (HH - y1))
    g = lambda d: (x1 + d * (W - x1), y0 - d * y0, y1 + d * (HH - y1))

    def dr(fn, a, b, col, tp=.24):
        xa, ta, ba = fn(a)
        xb, tb, bb = fn(b)
        poly(c, [(xa, ta + (ba - ta) * tp), (xb, tb + (bb - tb) * tp), (xb, bb), (xa, ba)], col)
    for fn, ds in ((f, ((.04, .1), (.17, .28), (.42, .66))), (g, ((.03, .08), (.13, .22)))):
        for a, b in ds:
            dr(fn, a - .012, b + .015, mul(w, 1.9), .215)
            dr(fn, a, b, mul(w, .26))
    dr(g, .33, .74, hx("#8a5a3c") if lit else mul(w, 1.5), .2)
    dr(g, .37, .69, lg(1300, 0, 1650, 0, (0, hx("#ffe9b8")), (1, hx("#ffc56a"))) if lit else mul(w, .2))
    r = np.random.default_rng(3)
    for _ in range(60 if lit else 110):
        x, y, q = r.uniform(0, W), r.uniform(0, 420 if lit else 800), r.uniform(60, 220)
        rect(c, x - q, y - q, 2 * q, 2 * q, rg(x, y, 0, q, (0, (.02, .01, .03, .22)), (1, (.02, .01, .03, 0))))
    for _ in range(90):      # เศษปูน
        x, y = r.uniform(0, W), r.uniform(700, HH)
        ell(c, x, y, r.uniform(3, 12), r.uniform(2, 6), mul(w, r.uniform(.5, 1.9)))
    p = arr(s)[..., :3]
    if lit:
        s, c = surf()    # แสงทอดบนพื้น
        poly(c, [(1244, 846), (1621, 1010), (900, HH), (300, 960)], lg(1450, 900, 500, 1000, (0, (1, .82, .5, .5)), (1, (1, .8, .5, 0))))
        p = P.over(p, arr(s))
    lights = [(1470, 560, 640, "#ffcf7a", .6)] if lit else [(820, 500, 300, "#6f9fb0", .25)]
    return finish(p, L, lights, 4, None)


def stairtop(L):
    """ช่องบันไดมองลงจากด้านบน: เวียนสี่เหลี่ยมลงไปห้าชั้น"""
    s, c = surf()
    w = hx(L["wall"])
    rect(c, 0, 0, W, HH, mul(w, .3))
    for i in range(6):
        k = .78 ** i
        hw, hh, b = 900 * k, 640 * k, 250 * k
        col = mul(w, 2.0 * .74 ** i)
        rect(c, 960 - hw, 540 - hh, 2 * hw, 2 * hh, col)
        n = 13
        for j in range(n):
            u = -1 + 2 * j / n
            sh = mul(col, .72 if j % 2 else 1.12)
            rect(c, 960 + u * (hw - b), 540 - hh, 2 * (hw - b) / n, b, sh)
            rect(c, 960 + u * (hw - b), 540 + hh - b, 2 * (hw - b) / n, b, sh)
            if j < 9:
                v = -1 + 2 * j / 9
                rect(c, 960 - hw, 540 + v * (hh - b), b, 2 * (hh - b) / 9, mul(col, .78 if j % 2 else 1.08))
                rect(c, 960 + hw - b, 540 + v * (hh - b), b, 2 * (hh - b) / 9, mul(col, .78 if j % 2 else 1.08))
        c.set_source_rgba(*mul(hx("#a86a48"), .74 ** i))
        c.set_line_width(16 * k)
        c.rectangle(960 - hw + b, 540 - hh + b, 2 * (hw - b), 2 * (hh - b))
        c.stroke()
    rect(c, 860, 480, 200, 120, (.01, .01, .03, 1))
    return finish(arr(s)[..., :3], L, [(960, 540, 260, "#4fa0b0", .25), (300, 160, 700, "#bfe6ff", .3)], 4, None)


def floor(L):
    s, c = surf()
    w = hx(L["wall"])
    r = np.random.default_rng(8)
    for i in range(9):
        for j in range(6):
            rect(c, i * 230 - 40, j * 200 - 30, 226, 196, mul(w, r.uniform(1.2, 1.7)))
    for _ in range(90):
        x, y, q = r.uniform(0, W), r.uniform(0, HH), r.uniform(40, 200)
        rect(c, x - q, y - q, 2 * q, 2 * q, rg(x, y, 0, q, (0, (.02, .02, .03, .4)), (1, (.02, .02, .03, 0))))
    for _ in range(200):
        ell(c, r.uniform(0, W), r.uniform(0, HH), r.uniform(2, 11), r.uniform(2, 8), mul(w, r.uniform(.4, 2.4)))
    return finish(arr(s)[..., :3], L, [], 4, None)


def table(L):
    s, c = surf()
    rect(c, 0, 0, W, HH, lg(0, 0, W, HH, (0, hx("#8a4a34")), (1, hx("#5a2f2a"))))
    r = np.random.default_rng(5)
    for i in range(7):
        rect(c, 0, i * 160, W, 4, hx("#3d1f1c"))
        for _ in range(10):
            c.set_source_rgba(.2, .08, .06, .3)
            c.set_line_width(2)
            y, x = i * 160 + r.uniform(10, 150), r.uniform(-200, W)
            c.move_to(x, y)
            c.curve_to(x + 150, y - 9, x + 300, y + 9, x + 460, y)
            c.stroke()
    return finish(arr(s)[..., :3], L, [(500, 100, 1100, "#ffc070", .55)], 4, None)


ALL = {
    "stall": lambda: P.stall(GOLD), "stall_n": lambda: P.stall(NEON), "flat": lambda: P.flat(NEON, False), "flat_t": lambda: P.flat(TEAL, False),
    "flat_low": lambda: flat_low(NEON), "road": lambda: road(NEON), "home": lambda: home(GOLD), "home_n": lambda: home(GOLD, True),
    "corr": lambda: corridor(CORR), "corr_off": lambda: corridor(BURNT, False), "stairtop": lambda: stairtop(CORR), "floor": lambda: floor(BURNT), "table": lambda: table(GOLD),
}
DIR = os.path.join(HERE, "..", "..", "build", "note_317", "bg")


def bake(name):
    im = Image.fromarray((np.clip(ALL[name](), 0, 1) * 255).astype(np.uint8))
    os.makedirs(DIR, exist_ok=True)
    im.convert("RGBA").save(f"{DIR}/{name}.png")
    from PIL import ImageFilter
    im.filter(ImageFilter.GaussianBlur(8)).convert("RGBA").save(f"{DIR}/{name}_b.png")


_C = {}


def get(name, blur):
    k = name + ("_b" if blur else "")
    if k not in _C:
        if not os.path.exists(f"{DIR}/{k}.png"):
            bake(name)
        _C[k] = cairo.ImageSurface.create_from_png(f"{DIR}/{k}.png")
    return _C[k]


if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as q:
        q.map(bake, sys.argv[1:] or list(ALL))
