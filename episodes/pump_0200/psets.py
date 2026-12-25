"""ฉากตอน pump_0200 — วาดครั้งเดียวแคช PNG ที่ build/pump_0200/bg · kiosk() ใช้วาดตู้สดในช็อตใกล้ได้ด้วย"""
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

FOG = dict(P.LOOK[2], rain=0, wet=.5)
NEON = dict(P.LOOK[1], rain=0, wet=.6)
DAWN = dict(P.LOOK[3], sky=("#5b7fb0", "#f0b48a", "#ffe0a8"), wall="#8a6a62", fog="#ffd9a8", wet=.18, lantern=0)
ROOM = dict(P.LOOK[3], wet=0)
DARK = dict(FOG, wall="#0f2a28", warm="#3ddc84", fog="#2f6a58", moon=0)
BASE = 800


def kiosk(c, scr="idle", glow=1.0):
    """ตู้น้ำมันหยอดเหรียญ: กว้าง 260 สูง 560 จุดกำเนิด = กลางฐาน"""
    ell(c, 0, 4, 190, 22, (0, 0, 0, .45))
    rr(c, -146, -26, 292, 30, 6, lg(-146, 0, 146, 0, (0, hx("#8d8f98")), (1, hx("#3f4250"))))
    rr(c, -130, -560, 260, 540, 20, lg(-130, 0, 130, 0, (0, hx("#ff9a5c")), (.35, hx("#e8693a")), (1, hx("#8c2f28"))))
    rr(c, -130, -330, 260, 24, 2, hx("#fff0d2"))
    rr(c, -130, -300, 260, 10, 2, hx("#2c5f8a"))
    rr(c, -142, -620, 284, 76, 14, lg(0, -620, 0, -544, (0, hx("#fffbe8") if scr != "off" else hx("#5a6a5e")), (1, hx("#ffd98a") if scr != "off" else hx("#33443c"))))
    col = {"idle": "#7fe8c8", "red": "#ff4a3d", "off": "#16201f"}[scr]
    rr(c, -104, -524, 208, 92, 12, hx("#15181f"))
    rr(c, -96, -516, 192, 76, 8, lg(0, -516, 0, -440, (0, mul(hx(col), 1.1)), (1, mul(hx(col), .7))))
    for i in range(12):          # แป้นตัวเลข
        rr(c, -100 + (i % 3) * 36, -416 + (i // 3) * 21, 30, 16, 4, hx("#ffe9a8") if i == 10 else hx("#f1f2f5"))
    rr(c, 22, -416, 82, 78, 10, hx("#2a2d38"))      # ช่องหยอด
    rr(c, 58, -402, 10, 40, 5, hx("#05060a"))
    ell(c, 63, -350, 7, 7, hx("#ffcf4a"))
    rr(c, -96, -274, 192, 92, 12, hx("#23262f"))    # ถาดทอน
    rr(c, -84, -262, 168, 68, 10, lg(0, -262, 0, -194, (0, hx("#07080c")), (1, hx("#3f4452"))))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(13)                            # สาย+หัวจ่าย
    c.set_source_rgba(*hx("#14151c"))
    c.move_to(130, -150)
    c.curve_to(236, -60, 232, -330, 168, -372)
    c.stroke()
    rr(c, 128, -430, 46, 84, 10, hx("#2a2d38"))
    rr(c, 140, -452, 24, 60, 8, hx("#dfe3ea"))
    for i in range(3):
        rr(c, -84, -150 + i * 34, 168, 14, 7, hx("#7a2a25", .6))


def pump(L, scr="idle", lit=True, fog=1.0):
    s, c = surf()
    r = np.random.default_rng(21)
    P.sky(c, L, 760, 1650, 170)
    w = hx(L["wall"])
    for i in range(18):          # เมืองไกล + แนวไม้
        h = r.uniform(60, 190)
        rect(c, i * 112 - 30, 650 - h, 104, h + 100, mix(w, hx(L["sky"][1]), .6))
        for q in range(5):
            if r.random() < .35:
                rect(c, i * 112 - 14 + q * 18, 676 - h, 8, 12, hx(L["warm"], .5))
    p = P.blur(arr(s)[..., :3], 5)
    s, c = surf()
    for k in range(90):
        x = r.uniform(-20, W)
        ell(c, x, 690 - r.uniform(0, 70), r.uniform(30, 70), r.uniform(24, 54), mul(w, r.uniform(.45, .8)))
    rect(c, 0, 680, W, 400, lg(0, 680, 0, HH, (0, mul(w, 1.25)), (1, mul(w, .45))))
    poly(c, [(1560, 330), (W + 30, 200), (W + 30, 860), (1560, 740)], lg(1560, 0, W, 0, (0, mul(w, .9)), (1, mul(w, 1.7))))   # กำแพงซอย
    poly(c, [(1400, 390), (1560, 330), (1560, 742), (1400, 720)], mul(w, .6))
    poly(c, [(1440, 742), (1560, 742), (1560, 400), (1440, 440)], (.01, .015, .02, 1))
    # ร้าน/ห้องพัก
    rect(c, 70, 330, 470, 440, lg(70, 0, 540, 0, (0, mul(w, 1.3)), (1, mul(w, 2.1))))
    rect(c, 50, 306, 512, 34, mul(w, 2.7))
    on = hx(L["warm"]) if lit else mul(w, .5)
    rect(c, 110, 450, 230, 180, lg(0, 450, 0, 630, (0, mul(on, 1.1)), (1, mul(on, .75))))
    rect(c, 222, 450, 7, 180, mul(w, 1.2))
    for i in range(5):
        rect(c, 126 + i * 42, 590 - (i % 3) * 8, 26, 40 + (i % 3) * 8, mul(on, .45))
    rect(c, 392, 460, 110, 310, mul(w, .8))
    rect(c, 402, 470, 90, 300, lg(0, 470, 0, 770, (0, mul(on, .95)), (1, mul(on, .5))))
    poly(c, [(90, 402), (560, 402), (590, 446), (70, 446)], hx("#a8472f") if lit else mul(w, 1.6))
    # หลังคาปั๊ม
    for x in (700, 1270):
        rect(c, x, 230, 40, 580, lg(x, 0, x + 40, 0, (0, mul(w, 3.2)), (.4, mul(w, 2.2)), (1, mul(w, 1.0))))
        rect(c, x - 14, 770, 68, 44, hx("#c9552f") if lit else mul(w, 1.4))
    poly(c, [(560, 150), (1420, 150), (1460, 236), (520, 236)], lg(0, 150, 0, 236, (0, mul(w, 1.6)), (1, mul(w, 2.4))))
    rect(c, 520, 232, 940, 40, lg(520, 0, 1460, 0, (0, hx("#f58a4b")), (.5, hx("#e8693a")), (1, hx("#a13c2a"))) if lit else mul(w, 1.7))
    lights = []
    for x in (640, 830, 1010, 1190, 1350):
        rr(c, x - 50, 272, 100, 10, 5, hx("#fffbe6") if lit else mul(w, 2.2))
        if lit:
            lights.append((x, 284, 230, "#fff0c4", .5))
    if lit:
        poly(c, [(560, 282), (1420, 282), (1560, 860), (420, 860)], lg(0, 282, 0, 860, (0, (1, .95, .78, .2)), (1, (1, .95, .78, .02))))
    c.save()
    c.translate(990, BASE + 6)
    c.scale(.78, .78)
    kiosk(c, scr)
    c.restore()
    rr(c, 850, BASE - 6, 290, 22, 8, mul(w, 2.4))
    # ป้ายราคา
    rect(c, 596, 430, 12, 370, mul(w, 1.5))
    rr(c, 556, 330, 92, 210, 10, hx("#1c2130"))
    for i in range(3):
        rr(c, 568, 348 + i * 62, 68, 46, 5, hx(("#ffcf5a", "#ff7a4a", "#6fe0c0")[i]) if lit else mul(w, 1.2))
    for x, h in ((1180, 96), (1238, 80)):      # ถังน้ำมัน
        rr(c, x, BASE - h, 54, h, 8, lg(x, 0, x + 54, 0, (0, hx("#5e8fae")), (1, hx("#1f3850"))))
        rect(c, x, BASE - h * .6, 54, 5, hx("#17283a"))
    P.cables(c)
    p = P.over(p, arr(s))
    if lit:
        text(p, "น้ำมันหยอดเหรียญ 24 ชม.", 990, 251, 30, "#fff6dc")
        text(p, "เติมเอง", 990, 351, 34, "#a8361f")
    for i, v in enumerate(("36", "38", "31")):
        text(p, v, 602, 371 + i * 62, 32, "#1a1c26" if lit else "#0c1614")
    if lit:
        lights += [(990, 440, 330, {"idle": "#8ff0d0", "red": "#ff3a2a"}[scr], .3), (225, 540, 380, L["warm"], .5), (990, 840, 620, "#ffeec0" if scr == "idle" else "#ff4030", .22 if scr == "idle" else .5)]
    else:
        lights = [(540, 300, 420, "#35e07f", .55), (1400, 300, 260, "#35e07f", .3)]
    return finish(p, L, lights, 5, BASE + 10)


def room(L, night=False, coat=True):
    """ห้องพักพนักงาน: เคาน์เตอร์ รูปถ่ายพ่อลูก วิทยุบนชั้น เสื้อกันฝนแขวน พัดลมเพดาน จอคอม"""
    s, c = surf()
    wd = hx("#7d6a58") if not night else hx("#33485a")
    rect(c, 0, 0, W, 800, lg(0, 0, 0, 800, (0, mul(wd, .6)), (1, mul(wd, 1.15))))
    rect(c, 0, 470, W, 330, lg(0, 470, 0, 800, (0, hx("#3f6f73") if not night else hx("#25404e")), (1, hx("#2c4f55") if not night else hx("#182c38"))))
    rect(c, 0, 462, W, 12, mul(wd, 1.6))
    rect(c, 0, 800, W, 280, lg(0, 800, 0, HH, (0, mul(wd, .7)), (1, mul(wd, .35))))
    rr(c, 1180, 130, 460, 330, 10, mul(wd, 1.7))            # หน้าต่างเห็นปั๊มกลางคืน
    rect(c, 1200, 150, 420, 290, lg(0, 150, 0, 440, (0, hx("#101a38")), (1, hx("#2b3c66"))))
    rect(c, 1230, 230, 300, 18, hx("#e8693a"))
    for x in (1270, 1380, 1490):
        rr(c, x - 26, 250, 52, 7, 3, hx("#fff6d8"))
    rect(c, 1360, 330, 40, 110, hx("#e8693a"))
    rect(c, 1366, 342, 28, 20, hx("#8ff0d0"))
    rect(c, 1406, 150, 9, 290, mul(wd, 1.7))
    rr(c, 250, 250, 420, 20, 5, hx("#8a5a3a"))              # ชั้น + วิทยุ
    rr(c, 330, 140, 230, 112, 14, lg(330, 0, 560, 0, (0, hx("#c98a52")), (1, hx("#6d3f28"))))
    ell(c, 390, 200, 40, 40, hx("#2a1d1c"))
    for q in range(4):
        c.set_source_rgba(.75, .6, .42, .8)
        c.set_line_width(2)
        c.arc(390, 200, 9 + q * 8, 0, 7)
        c.stroke()
    rr(c, 446, 162, 98, 34, 5, hx("#ffe6a0"))
    rect(c, 490, 164, 3, 30, hx("#d8402c"))
    for x in (466, 524):
        ell(c, x, 222, 13, 13, hx("#efe0c0"))
    c.set_source_rgba(*hx("#c9ccd4"))
    c.set_line_width(4)
    c.move_to(540, 142)
    c.line_to(620, 40)
    c.stroke()
    for x, h, col in ((600, 60, "#b8584a"), (625, 74, "#4d7f8f"), (648, 54, "#d9b65a")):
        rect(c, x, 250 - h, 20, h, hx(col))
    rr(c, 840, 190, 150, 14, 5, hx("#5a3a28"))              # ตะขอ + เสื้อกันฝนลุง
    c.set_source_rgba(*hx("#c9ccd4"))
    c.set_line_width(5)
    c.arc(915, 214, 10, -1.5, 2.4)
    c.stroke()
    if coat:
      poly(c, [(915, 226), (985, 262), (1020, 520), (970, 536), (964, 640), (866, 640), (860, 536), (810, 520), (845, 262)],
         lg(810, 0, 1020, 0, (0, hx("#f0d060")), (.5, hx("#d0a93c")), (1, hx("#80621f"))))
      ell(c, 915, 262, 42, 34, hx("#8f7024"))
      rect(c, 913, 290, 4, 350, hx("#80621f"))
    rect(c, 0, 690, W, 34, lg(0, 690, 0, 724, (0, hx("#c98f5e")), (1, hx("#7d4f33"))))     # เคาน์เตอร์
    rect(c, 0, 724, W, 356, lg(0, 724, 0, HH, (0, hx("#6d4532")), (1, hx("#33201c"))))
    for i in range(9):
        rect(c, i * 220 + 10, 744, 200, 316, hx("#7d5038", .5))
    rr(c, 1560, 520, 260, 160, 10, hx("#1d2029"))           # จอคอม
    rr(c, 1574, 532, 232, 132, 5, lg(0, 532, 0, 664, (0, hx("#7fc4e8")), (1, hx("#3a6f9a"))))
    rect(c, 1670, 676, 40, 18, hx("#1d2029"))
    rr(c, 120, 560, 150, 132, 6, hx("#a8703f"))             # กรอบรูปพ่อลูก
    rr(c, 133, 573, 124, 106, 3, hx("#ffe2ae"))
    ell(c, 176, 612, 20, 22, hx("#d59a72"))
    ell(c, 176, 600, 21, 13, hx("#241f29"))
    rr(c, 150, 634, 52, 45, 10, hx("#2c5f8a"))
    ell(c, 222, 636, 16, 17, hx("#efbf9b"))
    ell(c, 222, 627, 18, 12, hx("#33262b"))
    rr(c, 203, 652, 38, 27, 8, hx("#f4a3b5"))
    p = arr(s)[..., :3]
    li = [(960, 40, 900, "#ffc070", .5), (1410, 300, 380, "#ffb070", .2), (1690, 600, 260, "#8fd0f0", .3)]
    if night:
        li = [(495, 180, 420, "#ffc860", .5), (1410, 280, 460, "#7fc0e0", .3), (1690, 600, 240, "#8fd0f0", .25)]
    return finish(p, dict(L, fog="#c98a5a" if not night else "#3f6a80"), li, 7, None)


def gate(L):
    """หน้าบ้านตอนเช้า: รั้ว ต้นไม้ แดดอุ่น"""
    s, c = surf()
    r = np.random.default_rng(6)
    P.sky(c, L, 700)
    rect(c, 0, 0, W, 760, lg(0, 0, 0, 760, (0, hx("#8fb8dc")), (.6, hx("#ffd9ae")), (1, hx("#fff0cc"))))
    for i in range(14):
        ell(c, r.uniform(0, W), r.uniform(60, 330), r.uniform(120, 260), r.uniform(16, 40), (1, .97, .9, .35))
    p = P.blur(arr(s)[..., :3], 5)
    s, c = surf()
    for k in range(170):
        ell(c, r.uniform(-20, W), 600 - r.uniform(0, 110), r.uniform(30, 70), r.uniform(26, 56), mix(hx("#6f9a5a"), hx("#c9b86a"), r.random() * .6))
    poly(c, [(980, 330), (1330, 170), (1700, 330)], lg(980, 170, 1700, 330, (0, hx("#d8765a")), (1, hx("#9a4438"))))
    rect(c, 1020, 330, 640, 420, lg(1020, 0, 1660, 0, (0, hx("#fff0d4")), (1, hx("#d9b490"))))
    rect(c, 1290, 450, 130, 300, hx("#8a5636"))
    ell(c, 1400, 610, 8, 8, hx("#ffe08a"))
    for x in (1080, 1480):
        rect(c, x - 8, 432, 146, 146, hx("#fffaf0"))
        rect(c, x, 440, 130, 130, lg(0, 440, 0, 570, (0, hx("#8fc0d8")), (1, hx("#ffe0a8"))))
        rect(c, x + 61, 440, 8, 130, hx("#fffaf0"))
        for q in range(7):
            ell(c, x + q * 21, 590, 15, 13, hx(("#f08a9a", "#7fae5a", "#ffd06a")[q % 3]))
    rect(c, 0, 740, W, 340, lg(0, 740, 0, HH, (0, hx("#d9b48a")), (1, hx("#8f6a55"))))
    for x in range(-10, W, 64):          # รั้วไม้ขาว
        if 860 < x < 1240:
            continue
        poly(c, [(x, 640), (x + 20, 616), (x + 40, 640), (x + 40, 800), (x, 800)], lg(x, 0, x + 40, 0, (0, hx("#fffaf0")), (1, hx("#d3b9a0"))))
    for x0, x1 in ((0, 860), (1254, W)):
        for y in (670, 750):
            rect(c, x0, y, x1 - x0, 16, hx("#f3e2cc"))
    for x in (846, 1240):
        rr(c, x, 560, 46, 250, 8, lg(x, 0, x + 46, 0, (0, hx("#fff4e2")), (1, hx("#b98f78"))))
    rect(c, 250, 250, 40, 560, hx("#7a5240"))
    for k in range(130):
        a, q = r.uniform(0, 6.3), r.random() ** .5
        ell(c, 270 + 290 * q * math.cos(a), 250 + 190 * q * math.sin(a), r.uniform(26, 52), r.uniform(22, 44), mix(hx("#5f8f4c"), hx("#e8cf72"), r.random() * .7))
    p = P.over(p, arr(s))
    return finish(p, L, [(620, 240, 1000, "#ffe0a0", .5)], 3, None)


def kitchen(L):
    """ห้องครัวบ้านลูกตอนดึก: โต๊ะ หน้าต่างแสงจันทร์ ตู้เย็น"""
    s, c = surf()
    w = hx("#24424a")
    rect(c, 0, 0, W, 800, lg(0, 0, 0, 800, (0, mul(w, .5)), (1, mul(w, 1.1))))
    rr(c, 760, 110, 420, 360, 8, mul(w, 2.4))
    rect(c, 782, 132, 376, 316, lg(0, 132, 0, 448, (0, hx("#16304a")), (1, hx("#5f93a8"))))
    ell(c, 1070, 210, 40, 40, hx("#e8f4ee"))
    rect(c, 964, 132, 12, 316, mul(w, 2.4))
    rect(c, 782, 284, 376, 10, mul(w, 2.4))
    rr(c, 120, 170, 300, 660, 16, lg(120, 0, 420, 0, (0, mul(w, 2.3)), (1, mul(w, 1.2))))      # ตู้เย็น
    rect(c, 120, 420, 300, 6, mul(w, .7))
    rr(c, 388, 300, 10, 90, 4, mul(w, .8))
    rr(c, 388, 450, 10, 120, 4, mul(w, .8))
    rect(c, 1330, 200, 520, 190, mul(w, 1.7))                                                   # ตู้ลอย
    for x in (1344, 1600):
        rr(c, x, 214, 236, 162, 6, mul(w, 2.0))
    rect(c, 1330, 600, 590, 24, mul(w, 2.7))
    rect(c, 1330, 624, 590, 220, mul(w, 1.4))
    rr(c, 1450, 520, 90, 80, 10, mul(w, 2.4))
    rect(c, 0, 830, W, 250, lg(0, 830, 0, HH, (0, mul(w, .9)), (1, mul(w, .35))))
    rect(c, 640, 700, 660, 30, lg(0, 700, 0, 730, (0, hx("#a07a5a")), (1, hx("#5a4236"))))       # โต๊ะ
    for x in (670, 1240):
        rect(c, x, 730, 28, 260, hx("#4a372e"))
    p = arr(s)[..., :3]
    return finish(p, dict(L, fog="#3f7a80"), [(970, 290, 620, "#9fe0e8", .5), (970, 700, 380, "#9fe0e8", .25)], 9, None)


ALL = {"pump_d": lambda: pump(dict(DAWN, wall="#8f7a70")), "room_x": lambda: room(ROOM, True, False), "kitchen": lambda: kitchen(ROOM), "pump": lambda: pump(FOG), "pump_n": lambda: pump(NEON), "pump_red": lambda: pump(FOG, "red"), "pump_off": lambda: pump(DARK, "off", False),
       "room": lambda: room(ROOM), "room_n": lambda: room(ROOM, True), "gate": lambda: gate(DAWN), "floor": lambda: S0.floor(dict(FOG, wall="#2a4a4e"))}
DIR = os.path.join(HERE, "..", "..", "build", "pump_0200", "bg")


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
        q.map(bake, sys.argv[1:] or list(ALL))
