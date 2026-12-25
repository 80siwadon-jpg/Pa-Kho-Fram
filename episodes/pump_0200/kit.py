"""ชิ้นส่วนใช้ซ้ำของตอน pump_0200: ช็อตสำเร็จรูป พร็อพ HUD เบาะแส"""
import math
from dataclasses import replace as rp

import board as B
import pcast as N
import psets as S
from armtest import mug  # noqa: F401
from board import GREEN, K, SUN, TEAL, WARM, bear, bg, coin  # noqa: F401
from cast import ell, gait, move, rr  # noqa: F401
from gfx import H, W, e_io, e_out  # noqa: F401
from heads import hx, lg, mul, path, rg  # noqa: F401

CX, CY = W / 2, H / 2
u_, cam, rain, beam, dust, pop, run = K.u_, K.cam, K.rain, K.beam, K.dust, K.pop, K.run
TA, TA0, GIRL, UNCLE, SHADE, LIVE, BEER, WIN, CUST = N.TA, N.TA0, N.GIRL, N.UNCLE, N.SHADE, N.LIVE, N.BEER, N.WIN, N.CUST
NIGHT = dict(tint=(.74, .86, .94), warm=(1, .75, .5), cool=(.45, .95, 1))
RED = dict(tint=(1, .8, .76), warm=(1, .3, .22), cool=(.5, .7, 1))
GOLD = dict(tint=(1, .93, .8), warm=(1, .85, .5), cool=(1, .8, .5))
DARKF = dict(tint=(.42, .5, .58), warm=(1, .75, .5), cool=(.45, .95, 1))
GDARK = dict(tint=(.34, .5, .45), warm=(.4, 1, .65), cool=(.4, 1, .65))
REST = dict(l=(-118, 454), r=(118, 454))
S1 = lambda lt, a, d=.6: e_io(u_(lt - a, d))


def two(a, b, f=.5, at=None):
    """บรรทัดยาว = 2 มุมกล้อง ตัดที่สัดส่วน f ของช็อต"""
    def sh(g, t, lt, D):
        c = at if at is not None else D * f
        a(g, t, lt, c) if lt < c else b(g, t, lt - c, D - c)
    return sh


def ecu(w, name="pump", glow=(.45, 1, .85), gx=(-.3, .3), gy=.1, k=None, z=1.7, tears=0, at=.5, ga=.4, dim=.2):
    """ใกล้มากที่ดวงตา"""
    def sh(g, t, lt, D):
        bg(g, name, z + .05 * lt, 960, 500, True, dim)
        q = gx[0] + (gx[1] - gx[0]) * S1(lt, at, .7)
        N.fig(g, rp(w, gx=q, gy=gy, blink=max(0, 1 - abs(lt - .25) / .1)), CX, 500, 4.1 + .16 * lt, t, body=False, l="hide", r="hide", rk=.8, **(k or TEAL))
        if tears:
            tear(g, CX, 500, 4.1 + .16 * lt, t, tears)
        beam(g, CX, 1080, 1000, glow, ga + .06 * math.sin(t * 6))
    return sh


def tear(g, x, y, sc, t, n=1.0):
    for sx in (-1, 1):
        for i in range(2):
            u = (t * .42 + i * .5 + sx * .13) % 1
            X, Y = x + sc * sx * (47 + 7 * u), y + sc * (26 + 66 * u)
            r = sc * 3.1 * n * math.sin(math.pi * min(1, u + .12))
            if r > .3:
                ell(g.c, X, Y, r * .8, r * 1.25, (.82, .95, 1, .85))
                ell(g.c, X - r * .2, Y - r * .4, r * .25, r * .3, (1, 1, 1, .95))
        ell(g.c, x + sc * sx * 43, y + sc * 23, sc * 13, sc * 2.4, (.85, .96, 1, .5 * n))


def big_kiosk(g, x, y, k, scr="idle", shake=0.0, t=0.0):
    c = g.c
    c.save()
    c.translate(x + shake * math.sin(t * 61), y)
    c.scale(k, k)
    S.kiosk(c, scr)
    c.restore()


def kscr(g, x, y, k, s, size=52, col="#0c2a24"):
    """ข้อความบนจอตู้ (พิกัดเดียวกับ big_kiosk)"""
    g.text(s, x, y - 478 * k, size * k, "kanit", hx(col))


def car(c, x, y, k, col, t, flip=False):
    """รถเก๋งด้านข้าง หันขวา (flip = หันซ้าย)"""
    c.save()
    c.translate(x, y)
    c.scale(-k if flip else k, k)
    ell(c, 0, 4, 300, 20, (0, 0, 0, .5))
    path(c, [(-280, -40), (-292, -100, -270, -126, -200, -134), (-150, -200, -110, -214, -20, -214), (70, -214, 110, -190, 160, -136), (240, -128, 284, -110, 286, -40)])
    c.close_path()
    c.set_source(lg(0, -214, 0, -30, (0, mul(col, 1.25)), (.5, col), (1, mul(col, .45))))
    c.fill()
    for p in ([(-176, -136), (-136, -190, -110, -200, -40, -200), (-40, -136)], [(-26, -200), (56, -200, 90, -182, 132, -136), (-26, -136)]):
        path(c, p)
        c.close_path()
        c.set_source(lg(0, -200, 0, -136, (0, hx("#9fd0e0")), (1, hx("#1f3444"))))
        c.fill()
    rr(c, -290, -112, 26, 24, 6, hx("#ff3b30"))
    rr(c, 262, -108, 24, 22, 6, hx("#fff3c4"))
    rr(c, -40, -118, 34, 6, 3, mul(col, .5))
    for q in (-172, 176):
        ell(c, q, -36, 46, 46, hx("#14151b"))
        ell(c, q, -36, 26, 26, hx("#aeb5c4"))
        c.set_line_width(5)
        c.set_source_rgba(*hx("#4a505e"))
        for z in range(5):
            a = z * 1.2566 + x * .02 * (-1 if flip else 1)
            c.move_to(q, -36)
            c.line_to(q + 24 * math.cos(a), -36 + 24 * math.sin(a))
            c.stroke()
    c.restore()


def lamps(g, x, y, k, flip=False, a=1.0):
    s = -1 if flip else 1
    beam(g, x + s * 330 * k, y - 98 * k, 260 * k, (1, .95, .8), .45 * a)
    beam(g, x - s * 280 * k, y - 100 * k, 120 * k, (1, .25, .2), .5 * a)


def torch(c, x, y, rot=0.0, k=1.0):
    """ไฟฉาย หัวหันไปทาง +x"""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    rr(c, -50, -13, 84, 26, 9, lg(0, -13, 0, 13, (0, hx("#5a6172")), (1, hx("#1d2029"))))
    path(c, [(32, -14), (58, -24), (58, 24), (32, 14)])
    c.set_source(lg(0, -24, 0, 24, (0, hx("#8a93a5")), (1, hx("#3a3f4d"))))
    c.fill()
    rr(c, 55, -23, 7, 46, 3, hx("#fff8d8"))
    c.restore()


def cone(g, x, y, rot, ln, spread, col=(1, .95, .75), a=.32):
    """ลำแสงไฟฉาย"""
    c = g.c
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    path(c, [(0, -14), (ln, -spread), (ln, spread), (0, 14)])
    c.close_path()
    c.set_source(lg(0, 0, ln, 0, (0, (*col, a)), (1, (*col, 0))))
    c.fill()
    c.restore()


def note20(c, x, y, k, rot=0.0, dark=0.0):
    """แบงก์ 20 + รอยนิ้วมือ"""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    rr(c, -196, -88, 400, 184, 12, (0, 0, 0, .35))
    rr(c, -200, -94, 400, 184, 12, lg(-200, 0, 200, 0, (0, hx("#9fd49a")), (.5, hx("#cfeab8")), (1, hx("#5f9f6a"))))
    rr(c, -186, -80, 372, 156, 8)
    c.set_source_rgba(1, 1, 1, .55)
    c.set_line_width(4)
    c.stroke()
    ell(c, -110, -2, 52, 60, (1, 1, 1, .28))
    for i, (px, py, r) in enumerate(((60, -30, .1), (112, -8, .3), (76, 40, -.2), (138, 40, .5))[:4 if dark else 2]):
        c.save()
        c.translate(px, py)
        c.rotate(r)
        for q in range(5):
            c.save()
            c.scale(1, 1.35)
            c.arc(0, 0, 5 + q * 5, .3 * q, 5.6 + .2 * q)
            c.restore()
            c.set_source_rgba(.08, .07, .12, .35 + .5 * dark)
            c.set_line_width(2.6 + dark)
            c.stroke()
        if dark:
            ell(c, 0, 0, 27, 36, rg(0, 0, 2, 36, (0, (.05, .04, .1, .5 * dark)), (1, (.05, .04, .1, .1 * dark))))
        c.restore()
    c.restore()


def paper(g, x, y, k, lines, rot=0.0, size=60, w=460, h=300, col="#1c1a2a", a=1.0):
    c = g.c
    with g.alpha(a):
        with g.at(x, y, k, rot):
            rr(c, -w / 2 + 10, -h / 2 + 14, w, h, 8, (0, 0, 0, .35))
            rr(c, -w / 2, -h / 2, w, h, 8, lg(0, -h / 2, 0, h / 2, (0, hx("#fffdf4")), (1, hx("#d8d3c4"))))
            for i, s in enumerate(lines):
                g.text(s, 0, (i - (len(lines) - 1) / 2) * size * 1.25, size, "kanit", hx(col))


def shadow_man(c, x, y, k, a=.6, ln=1.0):
    """เงาคนคลุมฮู้ดทอดบนพื้น/ผนัง"""
    c.save()
    c.translate(x, y)
    c.scale(k, k * ln)
    path(c, [(0, -330), (74, -330, 92, -240, 74, -170), (130, -140, 150, 60, 160, 330), (-160, 330), (-150, 60, -130, -140, -74, -170), (-92, -240, -74, -330, 0, -330)])
    c.close_path()
    c.set_source(lg(0, -330, 0, 330, (0, (0, .01, .02, a)), (1, (0, .01, .02, a * .55))))
    c.fill()
    c.restore()


# ---------------------------------------------------------------- HUD เบาะแส
CLUES = ["เหรียญบาทเปียก", "รถหายในซอยตัน", "รอยนิ้วมือดำ", "อย่าลืมกด 0", "พวงกุญแจหมี", "เสียงลูกในวิทยุ", "สมุดกะดึก"]


def icon(c, i, x, y, k):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    ink = hx("#3a1d08")
    if i == 0:
        coin(c, 0, 0, 11)
    elif i == 1:
        c.scale(.043, .043)
        car(c, 0, 110, 1, hx("#ffffff"), 0)
    elif i == 2:
        c.set_source_rgba(*ink)
        c.set_line_width(1.8)
        for q in range(4):
            c.save()
            c.scale(1, 1.3)
            c.arc(0, 0, 2 + q * 2.2, .5 * q, 5.4 + .2 * q)
            c.restore()
            c.stroke()
    elif i == 3:
        c.save()
        c.scale(.8, 1)
        c.arc(0, 0, 8, 0, 7)
        c.restore()
        c.set_source_rgba(*ink)
        c.set_line_width(3.6)
        c.stroke()
    elif i == 4:
        bear(c, 0, 1, .13)
    elif i == 5:
        rr(c, -11, -6, 22, 15, 3, ink)
        ell(c, -4, 2, 4, 4, hx("#ffd98a"))
        c.set_source_rgba(*ink)
        c.set_line_width(1.8)
        c.move_to(4, -6)
        c.line_to(10, -13)
        c.stroke()
    else:
        rr(c, -9, -10, 18, 21, 2, ink)
        for q in range(3):
            rr(c, -5, -6 + q * 5, 10, 2, 1, hx("#ffd98a"))
    c.restore()


def POST(g, t):
    h, cd = getattr(g, "hud", None), getattr(g, "card", None)
    g.hud = g.card = None
    K.POST(g, t)
    if h:
        n, f, lt, new, solved = h
        c = g.c
        rr(c, 1404, 36, 460, 84, 24, (.03, .05, .08, .74))
        g.text(n if isinstance(n, str) else f"คืนที่ {n}", 1430, 78, 36 if not isinstance(n, str) else 30, "kanit", hx("#ffd27a"), anchor="l")
        for i in range(7):
            q, on = 1584 + i * 38, i < f
            p = 1 + (.6 * max(0, 1 - abs(lt - new - .25) / .25) if new is not None and i == f - 1 else 0)
            rr(c, q - 14 * p, 78 - 14 * p, 28 * p, 28 * p, 7, (hx("#7fe8a8") if i in solved else hx("#ffb84a")) if on else (1, 1, 1, .14))
            if on:
                icon(c, i, q, 78, p)
    if cd:
        K._card(g, *cd)


def hud(g, n, f, lt=9.0, new=None, solved=()):
    g.hud = (n, f, lt, new, solved)


def clue(g, lt, i, x, y, t0, ok=False):
    """ป้ายเบาะแสใหม่ / ไขแล้ว"""
    k = pop(lt, t0, .5)
    if k > .1:
        with g.at(x, y, k):
            w = 410
            rr(g.c, -w / 2, -66, w, 132, 24, (.03, .05, .08, .86))
            g.text("ไขแล้ว" if ok else f"เบาะแสชิ้นที่ {i + 1}", 0, -26, 32, "kanitm", hx("#7fe8a8" if ok else "#ffd27a"))
            g.text(CLUES[i], 0, 24, 46, "kanit", (1, 1, 1, 1))


def tagc(g, lt, name, role):
    rr(g.c, 40, 112, 390, 128, 18, (.05, .04, .05, .8 * e_io(u_(lt - .1, .4)) * (1 - e_io(u_(lt - 3.6, .4)))))
    K.tagc(g, lt, name, role)
