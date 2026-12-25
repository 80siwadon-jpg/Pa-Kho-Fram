"""ฉากตอน note_317 — กำกับแบบหนัง/ซีรีส์: 1 ช็อตต่อ 1 บรรทัด ขนาดภาพ+มุมกล้องเปลี่ยนทุกช็อต โทนสีตามอารมณ์
(ECU/CU/MCU/MS/WS/ELS · OTS ข้ามไหล่ · 2S · มุมต่ำ · มุมสูง/bird's-eye) เห็นตัวละครในช็อตเสมอ มือสองข้างอยู่หน้าลำตัว"""
import math
import os
import sys
from dataclasses import replace as rp

import cairo

sys.path.insert(0, os.path.dirname(__file__))
import cast as C  # noqa: E402
import sets  # noqa: E402
from cast import ell, limb, rr  # noqa: E402
from gfx import H, W, e_back, e_io, e_out, hn  # noqa: E402
from heads import hx, lg, mul, path, rg  # noqa: E402

CX, CY = W / 2, H / 2
SUB_COLOR, SUB_PHRASES, SUB_TOP, SUB_SIZE = (1, 1, 1, 1), True, 940, 52
SUB_STROKE, SUB_SHADOW = None, 1.0
BG = (.02, .02, .04, 1)
AMBIENCE = {"rain": 0.012, "drone": 0.09}
_names = ["hook", "oat", "stall", "night1"]
CAMERA = {n: "still" for n in _names}          # กล้องกำกับเองในแต่ละช็อต
TRANSITIONS = {n: "fade" for n in _names}
NO_IRIS = set()
OAT, DAENG, FON, NUAN, FATHER, KID = C.OAT, C.DAENG, C.FON, C.NUAN, C.FATHER, C.KID

# โทนสีต่ออารมณ์: (ย้อมตัวละคร, ขอบแสงซ้าย, ขอบแสงขวา)
MOOD = {
    "neon": dict(tint=(.84, .82, 1.0), warm=(1, .36, .66), cool=(.25, .8, 1)),
    "gold": dict(tint=(1, .95, .88), warm=(1, .78, .42), cool=(1, .55, .3)),
    "teal": dict(tint=(.72, .88, .95), warm=(.55, .95, .95), cool=(.4, .7, 1)),
    "door": dict(tint=(.8, .88, .92), warm=(.45, .8, .95), cool=(1, .82, .45)),
    "dark": dict(tint=(.5, .62, .72), warm=(.4, .75, .9), cool=(.4, .7, 1)),
    "ember": dict(tint=(.82, .74, .84), warm=(.6, .55, .9), cool=(1, .5, .2)),
}


# ---------------------------------------------------------------- กล้อง/แสง
def u_(lt, d=4.0):
    return min(max(lt / d, 0), 1)


def cam(lt, z0, z1, x0=0, x1=0, y0=0, y1=0, d=4.5):
    """กล้องเคลื่อนนุ่ม ๆ ตลอดช็อต (ไม่กระตุก)"""
    k = u_(lt, d)
    k = k * (1.6 - .6 * k)
    return z0 + (z1 - z0) * k, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k


def plate(g, name, z, dx=0, dy=0, blur=False, fx=CX, fy=CY, dim=0.0, rot=0.0):
    c = g.c
    c.save()
    c.translate(CX + dx, CY + dy)
    c.rotate(math.radians(rot))
    c.scale(z, z)
    c.translate(-fx, -fy)
    c.set_source_surface(sets.get(name, blur), 0, 0)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    c.restore()
    if dim:
        c.set_source_rgba(.01, .01, .04, dim)
        c.paint()


def rain(g, t, k=1.0, n=130):
    c = g.c
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        v = 1500 + 700 * abs(hn(i, 3))
        ln = 26 + 46 * abs(hn(i, 5))
        y = (abs(hn(i, 1)) * 1300 + t * v) % 1300 - 120
        x = (abs(hn(i, 2)) * 2100 - 80 + y * .14) % 2000
        c.set_source_rgba(.8, .88, 1, k * (.1 + .2 * abs(hn(i, 7))))
        c.set_line_width(1 + 1.4 * abs(hn(i, 4)))
        c.move_to(x, y)
        c.line_to(x + ln * .14, y + ln)
        c.stroke()


def dust(g, t, col=(1, .85, .6), k=1.0, n=34):
    for i in range(n):
        x = (abs(hn(i, 1)) * W + 30 * math.sin(t * .4 + i)) % W
        y = (abs(hn(i, 2)) * H - t * (8 + 14 * abs(hn(i, 3)))) % H
        r = 2 + 4 * abs(hn(i, 4))
        ell(g.c, x, y, r, r, (*col, k * (.12 + .25 * abs(math.sin(t * .7 + i)))))


def beam(g, x, y, r, col, a):
    c = g.c
    c.save()
    c.set_operator(cairo.OPERATOR_SCREEN)
    c.rectangle(x - r, y - r, 2 * r, 2 * r)
    c.set_source(rg(x, y, 0, r, (0, (*col, a)), (.4, (*col, a * .35)), (1, (*col, 0))))
    c.fill()
    c.restore()


def pop(lt, t0=0.0, d=.4):
    return max(0.0, e_back(min(max((lt - t0) / d, 0), 1), 1.4)) if lt > t0 else 0.0


# ---------------------------------------------------------------- พร็อพ
def phone(c, x, y, k=1.0, rot=0.0, back=False):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    rr(c, -34, -66, 68, 132, 12, hx("#14161d"))
    if not back:
        rr(c, -29, -58, 58, 114, 6, lg(0, -58, 0, 56, (0, hx("#dff4ff")), (1, hx("#a9dcff"))))
        rr(c, -29, -58, 58, 18, 5, hx("#1f9e5a"))
        rr(c, -22, 26, 44, 16, 8, hx("#1f9e5a"))
    else:
        ell(c, -18, -48, 9, 9, hx("#3a3f4d"))
    c.restore()


def order_card(g, lt, x, y, sc=1.0, hot=None, note=True, t0=.15):
    """จอออเดอร์ลอยข้างตัว (ไม่บังตัวละคร) hot = บรรทัดที่ไฮไลต์ด้วยกรอบเส้น"""
    k = pop(lt, t0)
    if k < .02:
        return
    c = g.c
    with g.at(x, y + 5 * math.sin(lt * 1.3), sc * (.85 + .15 * k)):
        with g.alpha(min(1, k)):
            rr(c, -262, -312, 536, 640, 40, (0, 0, .03, .35))
            rr(c, -268, -320, 536, 640, 40, hx("#12141b"))
            rr(c, -250, -302, 500, 604, 26, hx("#f7f6f1"))
            rr(c, -250, -302, 500, 92, 26, hx("#1f9e5a"))
            c.rectangle(-250, -240, 500, 30)
            c.fill()
            g.text("ออเดอร์ใหม่", -222, -256, 34, "kanit", (1, 1, 1, 1), anchor="l")
            g.text("03:17", 222, -256, 38, "kanit", (1, 1, 1, 1), anchor="r")
            for i, (a, b) in enumerate((("รายการ", "ข้าวต้มกุ้ง  x2"), ("ส่งที่", "แฟลตเก่า ห้อง 507"))):
                yy = -160 + i * 100
                g.text(a, -222, yy - 18, 22, "kanitm", hx("#7c7f88"), anchor="l")
                g.text(b, -222, yy + 18, 34, "kanitsb", hx("#1c1e25"), anchor="l")
            rr(c, -226, 24, 452, 150, 16, hx("#e6f5ec"))
            g.text("หมายเหตุถึงไรเดอร์", -204, 54, 22, "kanitm", hx("#1f824e"), anchor="l")
            if note:
                g.text("ปุ้นไม่กินผักชี", -204, 94, 32, "kanitsb", hx("#1c1e25"), anchor="l")
                g.text("ถ้วยเล็กไม่ต้องใส่", -204, 138, 32, "kanitsb", hx("#1c1e25"), anchor="l")
            else:
                for i, w in enumerate((330, 250)):
                    rr(c, -204, 84 + i * 40, w, 18, 9, hx("#b9d8c6"))
            rr(c, -226, 204, 452, 72, 36, hx("#1f9e5a"))
            g.text("รับงาน", 0, 240, 34, "kanit", (1, 1, 1, 1))
            box = {"menu": (-236, -204, 472, 92), "to": (-236, -104, 472, 92), "note": (-236, 14, 472, 170)}.get(hot)
            if box:
                a = .55 + .45 * math.sin(lt * 5)
                rr(c, *box, 18)
                c.set_source_rgba(1, .42, .2, a)
                c.set_line_width(6)
                c.stroke()


def bag(c, x, y, k=1.0):
    """ถุงหิ้วข้าวต้ม (x,y) = จุดที่มือจับหูถุง"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.set_source_rgba(.95, .95, 1, .9)
    c.set_line_width(5)
    for sx in (-1, 1):
        c.move_to(0, 0)
        c.curve_to(sx * 12, 30, sx * 34, 40, sx * 38, 62)
        c.stroke()
    path(c, [(-52, 58), (-62, 100, -62, 150, -50, 176), (50, 176), (62, 150, 62, 100, 52, 58)])
    c.close_path()
    c.set_source(lg(-60, 0, 60, 0, (0, (1, 1, 1, .92)), (.5, (.93, .95, 1, .8)), (1, (.72, .76, .86, .92))))
    c.fill()
    for i, (yy, w) in enumerate(((146, 42), (102, 32))):
        rr(c, -w, yy - 18, 2 * w, 36, 10, hx("#f6b26b", .85))
        rr(c, -w - 3, yy - 22, 2 * w + 6, 10, 5, hx("#ffffff", .95))
    c.restore()


def bowl(c, x, y, k, t, herb=0):
    """ชามมองเฉียงบน"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    path(c, [(-90, 0), (-84, 62, -44, 82, 0, 82), (44, 82, 84, 62, 90, 0)])
    c.close_path()
    c.set_source(lg(-90, 0, 90, 0, (0, hx("#ffffff")), (.6, hx("#d9e4ee")), (1, hx("#93a5ba"))))
    c.fill()
    ell(c, 0, 0, 90, 26, hx("#f7fbff"))
    ell(c, 0, 2, 80, 21, hx("#f3dcae"))
    for i, q in enumerate((-36, 4, 42)):
        ell(c, q, 0 + (i % 2) * 4, 15, 7, hx("#f2875a"))
    c.restore()


def scooter_front(c, w_):
    """มอเตอร์ไซค์มุมหน้าตรง (จุดกำเนิด = กลางหน้าคนขี่)"""
    dk = hx("#1c1e28")
    rr(c, -150, 210, 300, 200, 20, lg(-150, 0, 150, 0, (0, hx("#3dbb78")), (1, hx("#19603f"))))


def scooter_nose(c, lamp=1.0):
    ell(c, 0, 905, 48, 130, hx("#15161d"))
    ell(c, 0, 905, 26, 104, hx("#3b3f4d"))
    path(c, [(-150, 500), (-172, 640, -120, 800, -64, 880), (64, 880), (120, 800, 172, 640, 150, 500), (80, 452, -80, 452, -150, 500)])
    c.close_path()
    c.set_source(lg(-160, 460, 160, 860, (0, hx("#ffffff")), (.5, hx("#c5cbdb")), (1, hx("#6a7390"))))
    c.fill()
    path(c, [(-54, 660), (-40, 780, -30, 840, 0, 872), (30, 840, 40, 780, 54, 660)])
    c.close_path()
    c.set_source_rgba(*hx("#2f9a62"))
    c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*hx("#20222d"))
    c.set_line_width(24)
    c.move_to(-226, 448)
    c.curve_to(-120, 462, 120, 462, 226, 448)
    c.stroke()
    for sx in (-1, 1):
        c.set_line_width(7)
        c.move_to(sx * 170, 452)
        c.line_to(sx * 206, 336)
        c.stroke()
        rr(c, sx * 214 - 36, 290, 72, 48, 18, hx("#2a2d39"))
        rr(c, sx * 214 - 28, 297, 56, 34, 13, lg(0, 297, 0, 331, (0, hx("#ff7aa8")), (1, hx("#5a5fae"))))
        ell(c, sx * 116, 560, 20, 13, hx("#ffb347"))
    ell(c, 0, 566, 58, 42, hx("#fffbe6"))
    ell(c, 0, 566, 44, 31, hx("#ffffff"))


def sandal(c, x, y, k, rot, col=hx("#ff8fb4")):
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(rot))
    c.scale(k, k)
    path(c, [(0, -104), (52, -104, 56, -40, 42, 8), (34, 44, 50, 104, 0, 106), (-50, 104, -34, 44, -42, 8), (-56, -40, -52, -104, 0, -104)])
    c.set_source_rgba(0, 0, 0, .35)
    c.save()
    c.translate(12, 14)
    c.fill_preserve()
    c.restore()
    c.set_source(lg(-50, -100, 50, 100, (0, hx("#ffc4d8")), (.5, col), (1, mul(col, .7))))
    c.fill()
    path(c, [(0, -92), (40, -92, 44, -40, 32, 6), (26, 44, 38, 92, 0, 94), (-38, 92, -26, 44, -32, 6), (-44, -40, -40, -92, 0, -92)])
    c.set_source_rgba(*mul(col, 1.12))
    c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(15)
    c.set_source_rgba(*hx("#e8557f"))
    for sx in (-1, 1):
        c.move_to(0, -62)
        c.curve_to(sx * 30, -42, sx * 42, -16, sx * 40, 16)
        c.stroke()
    for i in range(5):
        a = i * 1.257
        ell(c, 13 * math.cos(a), -56 + 13 * math.sin(a), 10, 10, hx("#fff3f7"))
    ell(c, 0, -56, 8, 8, hx("#ffd24a"))
    c.restore()


# ---------------------------------------------------------------- HUD เกม + โพสต์
ITEMS = 7


def hud(g, night, found, lt=9.0, new=None):
    g.hud = (night, found, lt, new)


def _hud(g, night, found, lt, new):
    c = g.c
    x0 = 1404
    rr(c, x0, 36, 460, 84, 24, (.03, .04, .08, .72))
    g.text(f"คืนที่ {night}", x0 + 26, 78, 36, "kanit", hx("#ffd27a"), anchor="l")
    for i in range(ITEMS):
        q = x0 + 180 + i * 38
        on = i < found
        p = 1 + (.5 * max(0, 1 - abs(lt - new - .25) / .25) if new is not None and i == found - 1 else 0)
        s = 14 * p
        rr(c, q - s, 78 - s, 2 * s, 2 * s, 7, hx("#ffb84a") if on else (1, 1, 1, .14))
        if on:
            c.save()
            c.rectangle(q - s, 78 - s, 2 * s, 2 * s)
            c.clip()
            sandal(c, q, 78, .115 * p, 20, hx("#e8557f"))
            c.restore()


def tagc(g, lt, name, role):
    g.card = (lt, name, role)


def _card(g, lt, name, role):
    k = e_out(min(max(lt - .3, 0) / .4, 1)) * (1 - e_io(min(max(lt - 3.6, 0) / .4, 1)))
    if k < .01:
        return
    with g.alpha(k):
        with g.at(56 - 40 * (1 - k), 118):
            rr(g.c, 0, 0, 8, 104, 4, hx("#ffb84a"))
            g.text(name, 28, 32, 52, "kanit", (1, 1, 1, 1), anchor="l", stroke=5, stroke_color=(.02, .02, .05, .9))
            g.text(role, 28, 84, 28, "kanitm", (1, .92, .8, 1), anchor="l", stroke=4, stroke_color=(.02, .02, .05, .9))


_V = {}


def POST(g, t):
    c = g.c
    if "v" not in _V:
        _V["v"] = rg(CX, CY, 560, 1180, (0, (0, 0, .02, 0)), (1, (0, 0, .02, .62)))
        _V["b"] = lg(0, 800, 0, H, (0, (0, 0, .02, 0)), (1, (0, 0, .02, .55)))
    for k in ("v", "b"):
        c.set_source(_V[k])
        c.paint()
    g.text("โกสป่ะ", 56, 58, 42, "kanitsb", (1, 1, 1, 1), a=.92, anchor="l", stroke=5, stroke_color=(.04, .04, .06, 1))
    if getattr(g, "hud", None):
        _hud(g, *g.hud)
    if getattr(g, "card", None):
        _card(g, *g.card)


def run(g, t, L, shots):
    i = 0
    for k, s in enumerate(L):
        if t >= s - .2:
            i = k
    i = min(i, len(shots) - 1)
    lt = t - (L[i] - .2) if i else t + .2
    dur = (L[i + 1] if i + 1 < len(L) else L[i] + 5) - L[i]
    shots[i](g, t, max(lt, 0), dur)


# ================================================================ 1 HOOK (นีออน: สงสัย)
def s_hook(g, t, L, d):
    def a(g, t, lt, D):   # MCU + จอออเดอร์ : อ่านหมายเหตุ
        z, x, y = cam(lt, 1.12, 1.22, 40, -20)
        plate(g, "road", z, x, y, True)
        w = rp(OAT, turn=.55, gx=.5, gy=.75, mood="calm")
        C.fig(g, w, 600 + x * .5, 440, 1.55 * (1 + .03 * u_(lt)), t, l=(-14, 296), r=(72, 312), hl="grip", hr="grip", tilt=4,
              held=lambda c: phone(c, 34, 240, 1.25, .08), **MOOD["neon"])
        beam(g, 660, 790, 420, (.55, .85, 1), .35)
        order_card(g, lt, 1360, 470, 1.12, "note" if lt > 1.6 else None, note=False)
        rain(g, t, .8)

    def b(g, t, lt, D):   # ECU ดวงตา สะท้อนจอ
        plate(g, "road", 1.7, 0, 0, True, dim=.35)
        z = 4.3 + .35 * u_(lt)
        C.fig(g, rp(OAT, mood="worry", gy=.35 - .35 * u_(lt, 1.6)), CX, 500, z, t, body=False, l="hide", r="hide", rk=.7, **MOOD["neon"])
        beam(g, CX, 1100, 900, (.5, .85, 1), .5)
        rain(g, t, .5, 60)

    def c_(g, t, lt, D):   # ELS มุมต่ำ : ตึกข่ม + เจ็ดข้อความลอยลงมา
        z, x, y = cam(lt, 1.18, 1.04, 0, 0, 60, -10, 6)
        plate(g, "flat_low", z, x, y)
        c = g.c      # พื้นถนนหน้าตึก (เงามืดโฟร์กราวด์)
        path(c, [(-50, 1100), (-50, 900), (500, 850, 1420, 850, 1970, 900), (1970, 1100)])
        c.close_path()
        c.set_source(lg(0, 860, 0, 1080, (0, hx("#2a2350")), (1, hx("#0a0a1c"))))
        c.fill()
        C.fig(g, OAT, 960, 625, .3, t, back=True, shadow=.5, tint=(.6, .6, .8), warm=(1, .36, .66), cool=(1, .8, .45), head=.9)
        for i in range(7):
            k = pop(lt, .5 + i * .22, .5)
            if k < .02:
                continue
            side = -1 if i % 2 == 0 else 1
            qx = 960 + side * (390 + 95 * (i // 2)) if i < 6 else 960
            qy = (250 + (i // 2) * 165 if i < 6 else 400) + 8 * math.sin(t * 1.4 + i)
            with g.at(qx, qy, (.9 if i < 6 else 1.25) * k, side * 3 if i < 6 else 0):
                rr(g.c, -118, -48, 236, 96, 20, (.97, .97, .94, .95))
                rr(g.c, -118, -48, 10, 96, 5, hx("#1f9e5a"))
                g.text(f"คืนที่ {i + 1}", -92, -20, 24, "kanitsb", hx("#1f824e"), anchor="l")
                rr(g.c, -92, 6, 176, 11, 5, hx("#c3c6cc"))
                rr(g.c, -92, 25, 120, 11, 5, hx("#c3c6cc"))
        rain(g, t)

    def d_(g, t, lt, D):   # OTS ข้ามไหล่ มองหน้าต่างที่มีคนยืนรอ + ช่องปริศนา 7 ช่อง
        z, x, y = cam(lt, 1.5, 1.95, 0, 0, 0, 0, 6)
        plate(g, "flat", z, 0, 0, False, 1200, 330)
        C.ots(g, OAT, 420 - 26 * u_(lt), 640, 1.75, t, l="hide", r="hide", tint=(.42, .4, .58), warm=(1, .36, .66), cool=(1, .8, .5))
        for i in range(7):
            k = pop(lt, .9 + i * .16, .35)
            if k > .02:
                with g.at(1000 + i * 118, 760, k):
                    rr(g.c, -46, -46, 92, 92, 18, (.03, .04, .08, .8))
                    rr(g.c, -46, -46, 92, 92, 18)
                    g.c.set_source_rgba(1, .78, .35, .95)
                    g.c.set_line_width(4)
                    g.c.stroke()
                    g.text("?", 0, 0, 54, "kanit", hx("#ffd27a"))
        rain(g, t)
    run(g, t, L, [a, b, c_, d_])


# ================================================================ 2 OAT
def s_oat(g, t, L, d):
    def a(g, t, lt, D):   # MS หน้าตรง ขี่รถฝ่าถนนนีออน
        z = 1.05 + .30 * ((lt * .22) % 1.0) * 0 + .16 * u_(lt, 6)
        plate(g, "road", z, 14 * math.sin(t * .8), 0, False, 960, 520)
        bob = 5 * math.sin(t * 8)
        sc = .74 + .05 * u_(lt, 5)
        oy = 330 + bob
        w = rp(OAT, mood="calm", turn=.12 * math.sin(t * .7), gx=.3 * math.sin(t * .7))

        def draw(c):
            c.translate(CX, oy)
            c.scale(sc, sc)
            scooter_front(c, 0)
        C._paint(g, draw, (1, .36, .66), (.25, .8, 1), (.84, .82, 1), 1, 1, None)
        C.fig(g, w, CX, oy, sc, t, l=(-206, 420), r=(206, 420), hl="grip", hr="grip", feet=((-120, 800), (120, 800)), lean=2 * math.sin(t * .8),
              held=scooter_nose, **MOOD["neon"])
        for i in range(26):    # แสงวิ่งผ่าน = ความเร็ว
            u = (abs(hn(i, 1)) + t * (.5 + .4 * abs(hn(i, 2)))) % 1
            an = hn(i, 3) * 3.14
            r0, r1 = 180 + 1100 * u * u, 180 + 1100 * (u + .05) ** 2
            g.c.set_source_rgba(*(hx("#ff6fa5") if i % 2 else hx("#6fdcff"))[:3], .35 * u)
            g.c.set_line_width(1 + 5 * u)
            g.c.move_to(CX + r0 * math.cos(an), 500 + r0 * .6 * math.sin(an))
            g.c.line_to(CX + r1 * math.cos(an), 500 + r1 * .6 * math.sin(an))
            g.c.stroke()
        beam(g, CX, oy + 566 * sc, 520, (1, .95, .8), .75)
        rain(g, t)

    def b(g, t, lt, D):   # MS มุมต่ำ : แตะเสื้อกั๊กพ่อ + ชื่อ
        z, x, y = cam(lt, 1.2, 1.1, -30, 30)
        plate(g, "road", z, x, 120, True)
        k = e_io(u_(lt - .5, 1.2))
        C.fig(g, rp(OAT, turn=-.25, gy=.5 * k, gx=-.1, mood="calm"), 1060, 330, 1.12, t, l=(-60 - 60 * (1 - k), 300 + 170 * (1 - k)), hl="rest",
              head=.86, squash=1.12, tilt=-3, **MOOD["neon"])
        tagc(g, lt, "โอ๊ต", "ไรเดอร์กะดึก 24 ปี")
        rain(g, t, .8)

    def c_(g, t, lt, D):   # อดีต WS แสงทอง : พ่อแอบดูลูกหาขนม -> CU คำใบ้
        if lt < D * .52:
            z, x, y = cam(lt, 1.08, 1.16, 30, -30)
            plate(g, "home", z, x, y)
            C.fig(g, rp(FATHER, turn=-.5, gx=-.8, gy=.3, mood="smile"), 1310 + x, 380, .68, t, l=(-34, 300), r=(34, 306), hl="grip", hr="grip", shadow=.3, seed=2, held=lambda c: rr(c, -34, 236, 68, 84, 12, lg(-34, 0, 34, 0, (0, hx("#ff7a6a")), (1, hx("#c23a4a")))), **MOOD["gold"])
            s = lt * 6
            C.fig(g, rp(KID, turn=-.6, gx=-.7, gy=.2, mood="smile"), 780 - 60 * u_(lt) + x, 540, .42, t, l=(-170, 250), r=(150, 330), hl="open",
                  feet=((-60, 850 - 40 * max(0, math.sin(s))), (60, 850 - 40 * max(0, -math.sin(s)))), head=1.18, shadow=.3, seed=5, **MOOD["gold"])
        else:
            q = lt - D * .52
            plate(g, "home", 1.5 + .06 * u_(q), 60, -60, True)
            C.fig(g, rp(KID, turn=.15, gy=.7, mood="smile"), CX, 330, 1.5, t, l=(-156, 330), r=(156, 330), hl="grip", hr="grip", head=1.1,
                  held=lambda c: (rr(c, -166, 196, 332, 166, 8, hx("#fff3cf")), rr(c, -166, 196, 332, 14, 6, hx("#f0d99a"))), **MOOD["gold"])
            g.text("คำใบ้ข้อที่ 1", CX, 330 + 252 * 1.5, 36, "kanitm", hx("#a9672c"))
            g.text("ใต้หมอนของคนขี้เซา", CX, 330 + 304 * 1.5, 40, "kanitsb", hx("#4a2c1c"))
        dust(g, t)

    def d_(g, t, lt, D):   # OTS เด็กรอหน้าเค้ก หน้าต่างแดงเพลิง
        z, x, y = cam(lt, 1.2, 1.36, 0, 0, 0, 0, 6)
        plate(g, "home_n", z, 0, 0, False, 1180, 500)
        c = g.c
        rect = lambda x, y, w, h, col: (c.rectangle(x, y, w, h), c.set_source(col), c.fill())
        rect(700, 800, 900, 400, lg(0, 800, 0, 1000, (0, hx("#6a4a52")), (1, hx("#2b2030"))))
        rect(680, 780, 940, 26, lg(700, 0, 1600, 0, (0, hx("#8a6266")), (1, hx("#c98058"))))
        ell(c, 1150, 780, 150, 20, hx("#e8e0ea"))      # เค้กวันเกิด
        rr(c, 1040, 660, 220, 118, 14, lg(1040, 0, 1260, 0, (0, hx("#c7a7b8")), (1, hx("#ffdcb8"))))
        rr(c, 1034, 644, 232, 40, 18, hx("#fff1ea"))
        for i in range(5):
            qx = 1070 + i * 40
            rr(c, qx - 4, 602, 8, 46, 3, hx("#7fc4e0") if i % 2 else hx("#ff9db4"))
            f = 1 + .15 * math.sin(t * 13 + i * 2)
            path(c, [(qx, 602), (qx - 10, 592, qx - 4, 578, qx, 570 - 6 * f), (qx + 4, 578, qx + 10, 592, qx, 602)])
            c.set_source_rgba(*hx("#ffd56a"))
            c.fill()
            beam(g, qx, 586, 90, (1, .75, .35), .4 * f)
        c.set_source_rgba(*hx("#4a3340"))       # เก้าอี้ว่าง
        rr(c, 1420, 600, 150, 180, 16, lg(1420, 0, 1570, 0, (0, hx("#3a2a38")), (1, hx("#7a4a3c"))))
        rr(c, 1445, 630, 100, 90, 10, hx("#2a1d2a"))
        beam(g, 1420, 330, 700 + 40 * math.sin(t * 6), (1, .4, .12), .3)
        C.ots(g, KID, 520, 660, 1.6, t, tint=(.5, .42, .55), warm=(.6, .55, .9), cool=(1, .55, .25), l="hide", r="hide")

    def e(g, t, lt, D):   # 2S ซุบซิบ ข้ามไหล่เด็ก (กล้องระดับเด็ก = มุมต่ำ)
        z, x, y = cam(lt, 1.25, 1.18, 30, -10)
        plate(g, "stall_n", z, x, 60, True)
        C.fig(g, rp(C.NB1, turn=.5, gx=.7), 930, 330, 1.0, t, r=(60, 90), hr="rest", talk=True, seed=3, head=.88, squash=1.1, **MOOD["neon"])
        C.fig(g, rp(C.NB2, turn=-.5, gx=-.8 + 1.0 * (lt > 1.7), gy=.5 * (lt > 1.7)), 1430, 310, 1.02, t, l=(-90, 330), r=(60, 350), hl="grip", hr="grip", seed=7,
              head=.88, squash=1.1, tilt=-4, **MOOD["neon"])
        C.ots(g, KID, 330, 780, 1.45, t, tint=(.4, .38, .52), warm=(1, .36, .66), cool=(.25, .8, 1), l="hide", r="hide")

    def f(g, t, lt, D):   # มุมสูง CU ก้มหน้า โกรธ/ผิดหวัง
        z, x, y = cam(lt, 1.3, 1.45)
        plate(g, "road", z, 0, -120, True, dim=.3, rot=-4 + 2 * u_(lt))
        C.fig(g, rp(OAT, mood="sad", gy=.8, blink=.25, turn=-.2), 960, 470, 1.62 + .06 * u_(lt), t, l=(-150, 440), r=(150, 440), hl="grip", hr="grip",
              head=1.22, squash=.72, tilt=-6, **MOOD["neon"])
        rain(g, t)

    def h(g, t, lt, D):   # MCU จับชายเสื้อขึ้นดู -> ปริศนาข้อแรก
        z, x, y = cam(lt, 1.15, 1.3, 40, 0)
        plate(g, "stall_n", z, x, 0, True, dim=.1)
        k = e_io(u_(lt - .3, 1.0))
        C.fig(g, rp(OAT, mood="worry", turn=.4, gx=.4, gy=.85 * k), 760, 400, 1.55, t, r=(96, 285 + 130 * (1 - k)), l=(-120, 440), hr="grip", tilt=5, **MOOD["neon"])
        beam(g, 960, 860, 420, (1, .85, .5), .25 + .1 * math.sin(t * 3))
        kk = pop(lt, 1.5, .5)
        if kk > .02:
            with g.at(1420, 470, kk, 2 * math.sin(t)):
                g.text("ทำไมถึง", 0, -70, 60, "kanitsb", (1, 1, 1, 1), stroke=8, stroke_color=(.04, .03, .1, .9))
                g.text("ไม่ไหม้?", 0, 34, 118, "kanit", hx("#ffd27a"), stroke=10, stroke_color=(.04, .03, .1, .9))
    run(g, t, L, [a, b, c_, d_, e, f, h])


# ================================================================ 3 STALL (ทองอุ่น: ขำ ๆ + วางเบาะแส)
def s_stall(g, t, L, d):
    def a(g, t, lt, D):   # WS เปิดร้าน โอ๊ตเดินเข้ามา
        z, x, y = cam(lt, 1.22, 1.04, 0, 0, 30, 0, 5)
        plate(g, "stall", z, x, y)
        g.c.save()      # ยืนหลังเคาน์เตอร์
        g.c.rectangle(0, 0, W, CY + y + (561 - CY) * z)
        g.c.clip()
        C.fig(g, rp(DAENG, turn=-.4, mood="smile"), CX + (1178 - CX) * z, CY + y + (452 - CY) * z, .43 * z, t, r=(150, 60 + 20 * math.sin(t * 7)), hr="rest", seed=4, **MOOD["gold"])
        g.c.restore()
        s = min(lt, 2.6) * 6.5
        px = 200 + 330 * e_out(u_(lt, 2.8))
        C.fig(g, rp(OAT, turn=.6, gx=.6, mood="smile"), px, 520, .5, t, feet=((-50 - 40 * math.cos(s), 850 - 44 * max(0, math.sin(s))), (50 + 40 * math.cos(s), 850 - 44 * max(0, -math.sin(s)))),
              l=(-150 - 40 * math.sin(s), 440), r=(150 - 40 * math.sin(s), 440), shadow=.35, **MOOD["gold"])
        steam(g, t, 960, 440)

    def b(g, t, lt, D):   # OTS ข้ามไหล่โอ๊ต ป้าชี้กระบวยตะโกน
        z, x, y = cam(lt, 1.35, 1.5)
        plate(g, "stall", z, 0, 60, True)
        j = 10 * math.sin(t * 13) * math.exp(-lt * .5)

        def ladle(c):
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_line_width(13)
            c.set_source(lg(-420, 0, -200, 0, (0, hx("#f4f6fa")), (1, hx("#8d95a8"))))
            c.move_to(-212, 262 + j)
            c.line_to(-356, 118 + j)
            c.stroke()
            ell(c, -378, 100 + j, 46, 36, lg(-420, 70, -330, 130, (0, hx("#ffffff")), (1, hx("#7f879a"))))
        C.fig(g, rp(DAENG, mood="shout", turn=-.45, gx=-.5), 1290, 390, 1.32, t, l=(-222, 270 + j), r=(150, 400), hl="grip", hr="grip", held=ladle, talk=True, tilt=-5, seed=4, **MOOD["gold"])
        C.ots(g, OAT, 330, 700, 1.7, t, tint=(.55, .45, .42), warm=(1, .6, .3), cool=(1, .78, .42), l="hide", r="hide")

    def c_(g, t, lt, D):   # MS แนะนำน้องฝน (เบาะแส)
        z, x, y = cam(lt, 1.3, 1.22, -50, 30)
        plate(g, "stall", z, x, 0, True)
        s = 14 * math.sin(t * 5)

        def dish(c):
            ell(c, 0, 372, 92, 34, lg(-90, 340, 90, 400, (0, hx("#ffffff")), (1, hx("#a9b9cc"))))
            ell(c, 0, 368, 70, 23, hx("#dfe8f0"))
        C.fig(g, rp(FON, turn=.3 - .5 * u_(lt - 1.2, .8), gy=.75 * (1 - u_(lt - 1.2, .6)), gx=-.2), 1000, 380, 1.28, t, l=(-88, 372), r=(20 + s, 356 + s * .3), hl="grip", hr="rest", held=dish, seed=9, **MOOD["gold"])
        c = g.c        # กะละมังล้างจาน + ฟอง
        path(c, [(640, 930), (660, 1040, 700, 1090, 720, 1100), (1290, 1100), (1310, 1090, 1350, 1040, 1370, 930)])
        c.close_path()
        c.set_source(lg(640, 0, 1370, 0, (0, hx("#69b7dd")), (.5, hx("#3f8fc4")), (1, hx("#255a8c"))))
        c.fill()
        ell(c, 1005, 930, 366, 40, hx("#8fd0ea"))
        for i in range(22):
            r = 14 + 22 * abs(hn(i, 2))
            ell(c, 1005 + 320 * hn(i, 1), 924 + 18 * hn(i, 3) + 3 * math.sin(t * 2 + i), r, r * .8, (1, 1, 1, .82))
        tagc(g, lt, "น้องฝน", "เด็กล้างชาม 16 ปี")

    def d_(g, t, lt, D):   # มุมสูงเขี่ยผักชี -> WS ยืนห่างเตา
        if lt < D * .58:
            z, x, y = cam(lt, 1.1, 1.2)
            plate(g, "table", z, 0, 0)
            c = g.c
            ell(c, 975, 570, 340, 330, (0, 0, 0, .3))
            ell(c, 960, 545, 330, 322, rg(860, 440, 60, 420, (0, hx("#ffffff")), (.7, hx("#dfe7ef")), (1, hx("#9fb0c4"))))
            ell(c, 960, 545, 270, 262, rg(900, 480, 40, 330, (0, hx("#fbe9bf")), (1, hx("#e9c888"))))
            for i in range(34):
                a, r = hn(i, 1) * 3.14, abs(hn(i, 2)) ** .5 * 230
                ell(c, 960 + r * math.cos(a), 545 + r * math.sin(a), 15, 7, (1, .98, .92, .75))
            for i in range(4):
                a = 1.0 + i * 1.5
                c.save()
                c.translate(960 + 130 * math.cos(a), 545 + 120 * math.sin(a))
                c.rotate(a)
                for k in range(5):
                    ell(c, 34 * math.cos(k * .62), 34 * math.sin(k * .62), 21 - 2 * k, 17 - 2 * k, hx("#ff9c6e") if k % 2 else hx("#f47c4f"))
                c.restore()
            u = e_io(min(1, ((lt * .75) % 1.0) * 1.15))
            n = int(lt * .75)
            leaf(c, *[(700, 330), (660, 420), (690, 250), (640, 500)][0], .9, 20)
            for q in range(min(n, 2)):
                leaf(c, 640 + q * 50, 430 + q * 90, .9, 70 * q)
            lx, ly = 960 - 270 * u, 470 - 90 * u + 60 * n
            leaf(c, lx, ly, .95, 40 + 60 * u)
            hxp, hyp = lx + 24, ly + 18
            c.set_line_cap(cairo.LINE_CAP_ROUND)        # ช้อน + มือ + แขนเสื้อชมพู เข้ามาจากขวาล่าง
            c.set_line_width(20)
            c.set_source(lg(hxp, 0, hxp + 420, 0, (0, hx("#ffffff")), (1, hx("#8f97a8"))))
            c.move_to(hxp + 30, hyp + 24)
            c.line_to(hxp + 330, hyp + 250)
            c.stroke()
            ell(c, hxp + 10, hyp + 10, 52, 36, lg(hxp - 40, 0, hxp + 60, 0, (0, hx("#ffffff")), (1, hx("#a4acbc"))))
            limb(c, (hxp + 340, hyp + 262), (hxp + 720, hyp + 600), 150, 190, FON.cloth)
            C.hand(c, hxp + 318, hyp + 244, 2.35, "grip", FON.skin, 1, 3.0)
        else:
            q = lt - D * .58
            z, x, y = cam(q, 1.12, 1.05, 0, 0)
            plate(g, "stall", z, 0, 0)
            C.fig(g, rp(FON, turn=-.5, gx=-.6, mood="worry"), 1560, 430, .56, t, l=(-50, 330), r=(50, 340), hl="grip", hr="grip", seed=9, lean=3, shadow=.35, **MOOD["gold"])
            c = g.c     # เส้นประบอกระยะห่างจากเตา
            k = e_out(u_(q - .2, .8))
            c.set_dash([18, 14])
            c.set_line_width(6)
            c.set_source_rgba(1, .82, .4, .95)
            c.move_to(1480, 640)
            c.line_to(1480 - 340 * k, 640)
            c.stroke()
            c.set_dash([])
            beam(g, 1010, 560, 330, (1, .5, .15), .5 + .1 * math.sin(t * 9))
            steam(g, t, 960, 440)

    def e(g, t, lt, D):   # 2S โอ๊ต+ป้า ยักไหล่
        z, x, y = cam(lt, 1.2, 1.28)
        plate(g, "stall", z, 0, 40, True)
        k = pop(lt, .5, .45) - pop(lt, 2.4, .4) * .8
        C.fig(g, rp(OAT, turn=.45, gx=.8, mood="smile"), 610, 420, 1.3, t, l=(-150 - 45 * k, 440 - 170 * k), r=(150 + 25 * k, 440 - 170 * k), hl="open", hr="open", tilt=5 * k, **MOOD["gold"])
        C.fig(g, rp(DAENG, turn=-.45, gx=-.8, mood="calm"), 1310, 420, 1.3, t, l=(-150 - 25 * k, 440 - 170 * k), r=(150 + 45 * k, 440 - 170 * k), hl="open", hr="open", tilt=-5 * k, seed=4, **MOOD["gold"])
    run(g, t, L, [a, b, c_, d_, e])


def leaf(c, x, y, k, rot):
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(rot))
    c.scale(k, k)
    c.set_source_rgba(*hx("#3f8a3e"))
    c.set_line_width(6)
    c.move_to(0, 60)
    c.line_to(0, 0)
    c.stroke()
    for dx, dy, r in ((0, -26, 24), (-26, -4, 21), (26, -4, 21), (-13, -15, 18), (13, -15, 18)):
        ell(c, dx, dy, r, r * .9, rg(dx - 6, dy - 8, 2, r, (0, hx("#8fd46a")), (1, hx("#4a9a43"))))
    c.restore()


def steam(g, t, x, y, n=9):
    for i in range(n):
        u = (t * .22 + i / n) % 1
        r = 26 + 80 * u
        ell(g.c, x + 70 * hn(i, 1) + 30 * math.sin(t + i), y - 230 * u, r, r, rg(x + 70 * hn(i, 1) + 30 * math.sin(t + i), y - 230 * u, 0, r, (0, (1, .96, .88, .2 * (1 - u))), (1, (1, .96, .88, 0))))


# ================================================================ 4 NIGHT 1 (เขียวหมอก: หลอน)
def s_night1(g, t, L, d):
    def a(g, t, lt, D):   # มุมสูง bird's-eye : โอ๊ตยืนคนเดียว จอเด้ง 03:17
        z, x, y = cam(lt, 1.0, 1.12)
        plate(g, "floor", 1.25 * z, 0, 0, True, dim=.1)
        c = g.c
        for i in range(-2, 6):        # เส้นถนน
            rr(c, i * 380 - 60 - 20 * u_(lt), 790, 210, 22, 6, hx("#d8b85a", .75))
        # มอเตอร์ไซค์มุมบน
        c.save()
        c.translate(1330, 450)
        c.rotate(math.radians(8))
        ell(c, 12, 20, 260, 90, (0, 0, 0, .35))
        rr(c, -250, -24, 80, 48, 22, hx("#15161d"))
        rr(c, 170, -22, 90, 44, 22, hx("#15161d"))
        path(c, [(-200, -44), (-60, -60, 60, -46, 190, -26), (220, -10, 220, 10, 190, 26), (60, 46, -60, 60, -200, 44)])
        c.close_path()
        c.set_source(lg(0, -50, 0, 50, (0, hx("#ffffff")), (1, hx("#7d88a4"))))
        c.fill()
        rr(c, -60, -30, 150, 60, 26, hx("#241d24"))
        rr(c, -250, -76, 170, 152, 18, lg(0, -76, 0, 76, (0, hx("#46c27f")), (1, hx("#1c6d49"))))
        c.rectangle(-180, -76, 16, 152)
        c.set_source_rgba(*hx("#f3efcf"))
        c.fill()
        rr(c, 120, -104, 20, 208, 10, hx("#20222d"))
        c.restore()
        beam(g, 1720, 480, 420, (1, .95, .8), .5)
        C.top(g, OAT, 800, 440, 1.45, 8, t, prop=lambda c: phone(c, 0, 150, .9), warm=(1, .36, .66), cool=(.4, .9, 1), tint=(.72, .8, .95))
        beam(g, 780, 660, 330, (.5, .85, 1), .55 * pop(lt, .6))
        k = pop(lt, .9, .45)
        if k > .02:
            with g.at(420, 330, k):
                g.text("03:17", 0, 0, 150, "kanit", (1, 1, 1, 1), stroke=10, stroke_color=(.03, .05, .1, .85))
        rain(g, t, .7)
        hud(g, 1, 0)

    def b(g, t, lt, D):   # 2S ป้าส่งถุง -> WS แฟลต
        if lt < D * .5:
            plate(g, "stall_n", 1.3 + .05 * u_(lt), 0, 40, True)
            k = e_io(u_(lt - .2, .8))
            hxp = 960 - 30 * k
            C.fig(g, rp(DAENG, turn=-.5, gx=-.7, mood="calm"), 1330, 420, 1.22, t, l=((hxp - 1330) / 1.22 + 14, 218), r=(150, 440), hl="grip", seed=4,
                  held=lambda c: bag(c, (hxp - 1330) / 1.22, 230, 1.15), **MOOD["neon"])
            C.fig(g, rp(OAT, turn=.5, gx=.7), 560, 420, 1.22, t, r=((hxp - 560) / 1.22 - 30 - 60 * (1 - k), 236), hr="grip", **MOOD["neon"])
            rain(g, t, .4)
        else:
            q = lt - D * .5
            z, x, y = cam(q, 1.06, 1.16, 0, 0, 0, 20)
            plate(g, "flat_t", z, x, y)
            C.fig(g, OAT, 1075, 575, .37, t, back=True, l=(-128, 470), r=(134, 440), hr="grip", held=lambda c: bag(c, 140, 440, .9), shadow=.4, tint=(.62, .78, .85), warm=(.7, .95, .9), cool=(1, .85, .5))
        hud(g, 1, 0)

    def c_(g, t, lt, D):   # OTS อ่านหมายเหตุ ข้อความเต็ม
        z, x, y = cam(lt, 1.35, 1.45)
        plate(g, "flat_t", z, 40, 0, True, dim=.15)
        C.ots(g, OAT, 460, 560, 1.75, t, l=(-60, 330), r=(140, 330), hl="grip", hr="grip", tint=(.45, .55, .62), warm=(.55, .95, .95), cool=(.5, .85, 1))
        order_card(g, lt, 1330, 540, 1.06, "note", t0=0)
        beam(g, 1290, 520, 620, (.5, .85, 1), .16)
        hud(g, 1, 0)

    def d_(g, t, lt, D):   # มุมต่ำบันได/ทางเดินลึก WS หลังโอ๊ต
        z, x, y = cam(lt, 1.02, 1.2, 0, -60, 0, -10, 6)
        plate(g, "corr", z, x, y)
        s = min(lt, 4) * 5
        C.fig(g, OAT, 800 + x * .4, 430, .57 - .04 * u_(lt), t, back=True, r=(134, 440), hr="grip", held=lambda c: bag(c, 140, 440, .9), shadow=.45,
              feet=((-46, 850 - 34 * max(0, math.sin(s))), (46, 850 - 34 * max(0, -math.sin(s)))), tint=(.55, .68, .74), warm=(.45, .8, .95), cool=(1, .82, .45), rk=1.4)
        dust(g, t, (.8, .95, 1), .7)
        hud(g, 1, 0)

    def e(g, t, lt, D):   # MCU มือขาวยื่นออกจากประตูรับถุง
        plate(g, "corr", 1.7, -420, 40, True, dim=.25)
        c = g.c
        rr(c, 1330, -60, 700, 1300, 4, lg(1330, 0, 1900, 0, (0, hx("#ffdf9a")), (1, hx("#f0a44a"))))
        rr(c, 1440, -60, 600, 1300, 4, lg(1440, 0, 1900, 0, (0, hx("#6a4030")), (1, hx("#8a5a3c"))))
        rr(c, 1296, -60, 40, 1300, 4, hx("#5a3a2a"))
        beam(g, 1390, 560, 760, (1, .8, .4), .6)
        k = e_io(u_(lt - .5, 1.5))
        bx = 1010
        C.fig(g, rp(OAT, turn=.6, gx=.8, gy=.35, mood="worry" if lt < 1.6 else "shock"), 610, 400, 1.35, t, r=((bx - 610) / 1.35 - 26, 222), hr="grip", l=(-130, 440),
              held=lambda c: bag(c, (bx - 610) / 1.35, 234, 1.2), **MOOD["door"])
        ax = 1390 - (1390 - bx - 66) * k
        limb(c, (1400 + 260 * (1 - k), 640), (ax + 40, 702 - 10 * k), 92, 62, mul(NUAN.cloth, .95))
        limb(c, (ax + 60, 692), (ax + 10, 702), 52, 44, NUAN.skin)
        C.hand(c, ax - 6, 700, 1.45, "open", NUAN.skin, 1, 1.75)
        rr(c, 1400, -60, 640, 1300, 4, lg(1400, 0, 1900, 0, (0, hx("#7a4c38")), (1, hx("#4a2c24"))))
        g.text("507", 1650, 300, 110, "kanit", hx("#e9c46a"), stroke=5, stroke_color=(.2, .1, .06, 1))
        hud(g, 1, 0)

    def f(g, t, lt, D):   # CU ผีผ่านช่องประตู ครึ่งหน้า
        z, x, y = cam(lt, 1.0, 1.06)
        c = g.c
        c.set_source(lg(600, 0, 1320, 0, (0, hx("#ffe3a8")), (1, hx("#e8a552"))))
        c.paint()
        C.fig(g, rp(NUAN, turn=-.15, mood="sad", gx=-.15), 985, 500, 2.25 * z, t, talk=True, seed=6, l="hide", r="hide", rk=1.3, tint=(.93, .97, 1.0), warm=(1, .82, .45), cool=(1, .7, .35))
        rr(c, -200, -60, 900, 1300, 4, lg(0, 0, 700, 0, (0, hx("#1b2c34")), (.86, hx("#3d5a64")), (1, hx("#7a5038"))))
        rr(c, 1130 - 26 * u_(lt), -60, 1000, 1300, 4, lg(1130, 0, 1920, 0, (0, hx("#9a6444")), (.1, hx("#6e4432")), (1, hx("#2c1c1a"))))
        ell(c, 1210, 640, 24, 24, rg(1202, 630, 2, 26, (0, hx("#ffe9b0")), (1, hx("#a8772e"))))
        for q in (0, 1):
            rr(c, 1290 + q * 0, 90 + q * 520, 500, 420, 10)
            c.set_source_rgba(0, 0, 0, .28)
            c.set_line_width(12)
            c.stroke()
        hud(g, 1, 0)

    def g_(g, t, lt, D):   # ไฟดับ : ห้องไหม้ โอ๊ตหันมา
        off = lt > .75
        fl = off and .75 < lt < 1.5 and int(lt * 18) % 3 == 0
        plate(g, "corr" if not off or fl else "corr_off", 1.12 + .08 * u_(lt), -60, 0)
        mood = MOOD["door"] if not off or fl else MOOD["dark"]
        C.fig(g, rp(OAT, mood="shock", turn=.5 if lt < 1.6 else .1, gx=.7), 700, 470, 1.0, t, l=(-205, 215), r=(205, 205), hl="open", hr="open", lean=-3 * u_(lt - .75, .4), **mood)
        if off and not fl:
            dust(g, t, (.7, .7, .75), .8, 50)
        hud(g, 1, 0)

    def h(g, t, lt, D):   # มุมสูงแสงไฟฉาย : รองเท้าแตะข้างเดียว
        z, x, y = cam(lt, 1.05, 1.22)
        plate(g, "floor", z, 0, 0)
        c = g.c
        k = e_out(u_(lt - .1, .9))
        sandal(c, 1120, 480, 1.35, 24)      # วาดก่อนความมืด = เห็นชัดเมื่อไฟฉายส่องถึง
        sx, sy = 700 + 420 * k, 380 + 100 * k
        c.save()
        c.rectangle(0, 0, W, H)
        c.arc_negative(sx, sy, 300, 2 * math.pi, 0)
        c.set_source_rgba(0, .01, .03, .74)
        c.fill()
        c.restore()
        beam(g, sx, sy, 420, (.95, .97, 1), .32)
        C.top(g, OAT, 520, 330, 1.35, -66, t, prop=lambda c: phone(c, 0, 150, .85, 0, True), tint=(.5, .6, .7), warm=(.5, .8, .95), cool=(.8, .9, 1))
        kk = pop(lt, 1.5, .5)
        if kk > .02:
            with g.at(1500, 480, kk):
                rr(c, -190, -62, 380, 124, 22, (.03, .04, .08, .82))
                g.text("เบาะแสชิ้นที่ 1", 0, -24, 32, "kanitm", hx("#ffd27a"))
                g.text("รองเท้าเด็ก", 0, 24, 46, "kanit", (1, 1, 1, 1))
        hud(g, 1, 1 if lt > 1.5 else 0, lt, 1.5)

    def i_(g, t, lt, D):   # bird's-eye ช่องบันได : วิ่งวนลงห้าชั้น
        plate(g, "stairtop", 1.05 + .22 * u_(lt, D), 0, 0, rot=5 * u_(lt, D))
        u = .32 + lt * .62      # เริ่มฝั่งขวากลางจอ ไม่ลอดใต้ HUD
        n = 0.78 ** (min(lt / max(D, 1), 1) * 3.4)
        hw, hh = 775 * n, 420 * n
        p = (u % 1) * 4
        seg, f = int(p), p - int(p)
        px, py = [(-1 + 2 * f, -1), (1, -1 + 2 * f), (1 - 2 * f, 1), (-1, 1 - 2 * f)][seg]
        rot = [-90, 0, 90, 180][seg]
        C.top(g, OAT, CX + px * hw, CY + py * hh, .95 * n, rot, t, walk=t * 17, tint=(.75, .85, .95), warm=(.55, .95, .95), cool=(.5, .8, 1))
        hud(g, 1, 1)
    run(g, t, L, [a, b, c_, d_, e, f, g_, h, i_])


SCENES = {n: globals()["s_" + n] for n in _names}
