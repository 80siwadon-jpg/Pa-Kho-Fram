"""ฉากตอน pump_0200 — 1 ช็อตต่อ 1 บรรทัด (ยาวแบ่ง 2 ภาพ) มุมกล้องตามบทของเจ้าของช่อง · แขนใช้ move()/gait() ทั้งหมด"""
import math
import os
import sys
from dataclasses import replace as rp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import board as B  # noqa: E402
import pcast as N  # noqa: E402
import psets as S  # noqa: E402
from armtest import mug  # noqa: E402
from board import GREEN, K, TEAL, WARM, bear, bg, coin  # noqa: E402,F401
from cast import ell, gait, move, rr  # noqa: E402
from gfx import H, W, e_io, e_out  # noqa: E402
from heads import hx, lg, mul, path, rg  # noqa: E402

CX, CY = W / 2, H / 2
SUB_COLOR, SUB_PHRASES, SUB_TOP, SUB_SIZE = (1, 1, 1, 1), True, 940, 52
SUB_STROKE, SUB_SHADOW = None, 1.0
BG = (.02, .02, .04, 1)
AMBIENCE = {"rain": 0.013, "drone": 0.09}
_names = ["hook", "ta", "night1"]
CAMERA = {n: "still" for n in _names}
TRANSITIONS = {n: "fade" for n in _names}
NO_IRIS = set()
u_, cam, rain, beam, dust, pop, run = K.u_, K.cam, K.rain, K.beam, K.dust, K.pop, K.run
TA, TA0, GIRL = N.TA, N.TA0, N.GIRL
NIGHT = dict(tint=(.74, .86, .94), warm=(1, .75, .5), cool=(.45, .95, 1))
CUST = N.Man(skin=hx("#d8a27c"), hair=hx("#3a2c2a"), iris=hx("#5a3a28"), cut="short", wear="tee", cloth=hx("#8a93a8"), mood="worry", wide=1.02)


# ---------------------------------------------------------------- HUD เบาะแส
def icon(c, i, x, y, k):
    if i == 0:
        coin(c, x, y, 11 * k)
    elif i == 4:
        bear(c, x, y + 1, .13 * k)


def POST(g, t):
    h, cd = getattr(g, "hud", None), getattr(g, "card", None)
    g.hud = g.card = None
    K.POST(g, t)
    if h:
        n, f, lt, new = h
        c = g.c
        rr(c, 1404, 36, 460, 84, 24, (.03, .05, .08, .74))
        g.text(f"คืนที่ {n}", 1430, 78, 36, "kanit", hx("#ffd27a"), anchor="l")
        for i in range(7):
            q, on = 1584 + i * 38, i < f
            p = 1 + (.6 * max(0, 1 - abs(lt - new - .25) / .25) if new is not None and i == f - 1 else 0)
            rr(c, q - 14 * p, 78 - 14 * p, 28 * p, 28 * p, 7, hx("#ffb84a") if on else (1, 1, 1, .14))
            if on:
                icon(c, i, q, 78, p)
    if cd:
        K._card(g, *cd)


def hud(g, n, f, lt=9.0, new=None):
    g.hud = (n, f, lt, new)


def big_kiosk(g, x, y, k, scr="idle", shake=0.0, t=0.0):
    c = g.c
    c.save()
    c.translate(x + shake * math.sin(t * 61), y)
    c.scale(k, k)
    S.kiosk(c, scr)
    c.restore()


def broom(c, a, b):
    """ไม้กวาด: a = มือบน b = มือล่าง (พิกัดตัว) ยาวต่อจนถึงพื้น"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    ux, uy = dx / n, dy / n
    p, q = (a[0] - ux * 70, a[1] - uy * 70), (a[0] + ux * (780 - a[1]) / uy, 780)
    c.set_line_cap(1)
    c.set_line_width(15)
    c.set_source(lg(p[0] - 8, 0, p[0] + 60, 0, (0, hx("#e9b878")), (1, hx("#8a5a34"))))
    c.move_to(*p)
    c.line_to(*q)
    c.stroke()
    path(c, [(q[0] - 24, q[1] - 14), (q[0] - 40, q[1] + 40, q[0] - 66, q[1] + 60, q[0] - 74, q[1] + 78), (q[0] + 60, q[1] + 78), (q[0] + 50, q[1] + 50, q[0] + 36, q[1] + 20, q[0] + 24, q[1] - 14)])
    c.close_path()
    c.set_source(lg(0, q[1] - 14, 0, q[1] + 78, (0, hx("#c8553a")), (.2, hx("#f0c878")), (1, hx("#a8783c"))))
    c.fill()


def car(c, x, y, k, col, t, on=True):
    """รถเก๋งด้านข้าง หันขวา"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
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
            a = z * 1.2566 + x * .02
            c.move_to(q, -36)
            c.line_to(q + 24 * math.cos(a), -36 + 24 * math.sin(a))
            c.stroke()
    c.restore()


# ================================================================ 1 HOOK
def s_hook(g, t, L, d):
    def a(g, t, lt, D):
        if lt < D * .42:         # ใกล้มาก: แสงตู้สะท้อนในตา
            bg(g, "pump", 1.7 + .05 * lt, 960, 500, True, .25)
            N.fig(g, rp(TA0, mood="worry", gx=-.25 + .5 * e_io(u_(lt - .4, .7)), gy=.35, blink=max(0, 1 - abs(lt - .3) / .1)), CX, 500, 4.1 + .16 * lt, t, body=False, l="hide", r="hide", rk=.8, **TEAL)
            beam(g, CX, 1080, 1000, (.45, 1, .85), .4 + .1 * math.sin(t * 8))
            rain(g, t, .5, 60)
        else:                    # ถาดทอน: เหรียญเกินหล่นลงมา ต้ายืนดูอยู่ข้างตู้
            q = lt - D * .42
            z = 1 + .05 * u_(q)
            bg(g, "pump", 1.6 * z, 960, 520, True)
            big_kiosk(g, 1180, 1170 + 60 * (z - 1), 2.05 * z, shake=2.2 * max(0, 1 - q / .6), t=t)
            N.fig(g, rp(TA, turn=.45, gx=.6, gy=.7, mood="worry"), 560, 420, 1.3, t, l=(-116, 456), r=(116, 452), tilt=4, **TEAL)
            v = max(0, q - .35)
            b = abs(math.cos(v * 9)) * math.exp(-v * 4) if v > .17 else 1 - v / .17
            if v > 0:
                coin(g.c, 1180 + 20 * min(v, .5), 762 - 96 * b, 24)
            beam(g, 1180, 750, 300, (.6, 1, .9), .35)
            k = pop(q, .95)
            if k > .02:
                with g.at(1580, 560, k, -4):
                    g.text("+1 บาท", 0, 0, 96, "kanit", hx("#ffd27a"), stroke=9, stroke_color=(.02, .05, .08, .9))
            rain(g, t, .6)

    def b(g, t, lt, D):          # มุมสูงจากบนหัว: ก้มมองเหรียญ
        z, _, _ = cam(lt, 1.15, 1.32)
        bg(g, "floor", z, 960, 540, dim=.1, rot=2 * u_(lt))
        c = g.c
        c.save()
        c.translate(CX, CY)
        c.scale(z / 1.2, z / 1.2)
        c.translate(-CX, -CY)
        c.save()
        c.translate(1230, 470)
        rr(c, -230, -150, 460, 320, 26, (0, 0, 0, .4))
        rr(c, -240, -170, 460, 320, 26, lg(-240, -170, 220, 150, (0, hx("#ff9a5c")), (1, hx("#9a3d2c"))))
        rr(c, -205, -90, 390, 200, 22, hx("#181b23"))
        rr(c, -190, -76, 360, 172, 18, lg(0, -76, 0, 96, (0, hx("#07080c")), (1, hx("#454b5b"))))
        c.restore()
        coin(c, 1220, 480, 58)
        for i in range(3):       # หยดน้ำไหลจากเหรียญ
            u = (t * .5 + i * .33) % 1
            ell(c, 1200 + i * 20, 535 + 46 * u, 6 * (1 - u * .4), 8, (.8, .96, 1, .8 * (1 - u)))
        N.top(g, TA, 690 + 26 * e_io(u_(lt, 2)), 470, 1.9, -90, t, prop=lambda c: None, warm=(1, .75, .5), cool=(.45, .95, 1), tint=(.8, .92, .95))
        c.restore()
        beam(g, 1260, 470, 320, (.6, 1, .95), .3)
        rain(g, t, .4, 60)
    run(g, t, L, [a, b])


# ================================================================ 2 TA
def s_ta(g, t, L, d):
    def a(g, t, lt, D):          # ครึ่งตัว: พิงเคาน์เตอร์ ยกกาแฟดื่ม + ป้ายชื่อ
        bg(g, "room", 1.18 + .04 * u_(lt), 1000 - 20 * u_(lt), 520)
        r = move(lt, (.5, 44, 292), (1.4, 30, 126), (2.3, 30, 126), (3.3, 50, 300))
        s = max(0, 1 - abs(lt - 1.85) / .7)
        N.fig(g, rp(TA, turn=.2 - .15 * s, gx=.3, mood="smile", blink=.85 * s), 960, 410, 1.25, t, l=(-118, 452), r=r, hr="grip", tilt=2 - 4 * s,
              held=lambda c: mug(c, r[0] - 6, r[1] + 8), **WARM)
        K.steam(g, t, 960 + r[0] * 1.25, 410 + r[1] * 1.25 - 40, 4)
        rr(g.c, 40, 112, 390, 128, 18, (.05, .04, .05, .8 * e_io(u_(lt - .1, .4)) * (1 - e_io(u_(lt - 3.6, .4)))))
        K.tagc(g, lt, "ต้า", "พนักงานปั๊มกะดึก 29 ปี")

    def b(g, t, lt, D):          # ไกลมาก: เดินคนเดียวกลางลานปั๊ม
        z, x, y = cam(lt, 1.14, 1.02, 0, 0, 0, 0, 6)
        bg(g, "pump_n", z, 960, 560)
        X = 560 + 60 * lt
        N.fig(g, TA, CX + (X - CX) * z, 640 + 4 * abs(math.sin(lt * 4.4)), .3 * z, t, shadow=.4, **gait(lt * 4.4, .8), **dict(NIGHT, tint=(.8, .8, 1)))
        for i in range(5):       # หมอกลอย
            q = (i * 460 + t * 34) % 2500 - 300
            ell(g.c, q, 800 + 30 * (i % 3), 380, 70, rg(q, 800, 0, 380, (0, (.6, .55, .85, .13)), (1, (.6, .55, .85, 0))))

    def c_(g, t, lt, D):         # ข้ามไหล่: มองเสื้อกันฝนลุง
        z = 1.62 + .16 * u_(lt, 5)
        bg(g, "room_n", z, 960, 440)
        beam(g, CX - 45 * z, 540, 420, (1, .85, .4), .16 + .05 * math.sin(t * 2))
        N.ots(g, rp(TA), 420 - 14 * u_(lt), 650, 1.7, t, l="hide", r="hide", tint=(.45, .52, .62), warm=(1, .78, .45), cool=(1, .85, .5))

    def d_(g, t, lt, D):         # สองคนในภาพ: รูปถ่ายพ่อลูก + ต้าตัวจริงเบลอหลัง
        bg(g, "room", 1.7, 700, 520, True, .1)
        N.fig(g, rp(TA0, turn=-.45, gx=-.7, gy=.45, mood="sad"), 1360, 410, 1.28, t, l=(-150, 330 + 6 * math.sin(t)), r=(118, 452), hl="grip", tilt=-5, **WARM)
        c = g.c
        c.save()
        c.translate(600 + 10 * u_(lt), 500)
        c.rotate(-.05)
        rr(c, -290, -330, 600, 690, 18, (0, 0, 0, .35))
        rr(c, -300, -345, 600, 690, 18, lg(-300, -345, 300, 345, (0, hx("#d49a5c")), (1, hx("#7a4a2c"))))
        rr(c, -258, -303, 516, 606, 6, lg(0, -303, 0, 303, (0, hx("#bfe0ea")), (.6, hx("#ffe9c0")), (1, hx("#f0c890"))))
        c.rectangle(-258, -303, 516, 606)
        c.clip()
        ell(c, 150, -210, 60, 60, hx("#fff6d0"))
        ell(c, 0, 420, 420, 220, hx("#9fc47a"))
        h = dict(warm=None, cool=None, tint=(1, .97, .9))
        N.fig(g, rp(TA0, turn=.2, mood="smile"), -70, -60, .86, .5, r=(150, 300), l=(-118, 452), **h)
        N.fig(g, rp(GIRL, turn=-.15, mood="smile"), 112, 118, .62, .5, r=(170, 40), l=(-110, 440), hr="open", **h)
        c.set_source_rgba(1, .85, .6, .12)
        c.paint()
        path(c, [(-258, 120), (-100, -303), (20, -303), (-200, 303), (-258, 303)])
        c.close_path()
        c.set_source_rgba(1, 1, 1, .14)
        c.fill()
        c.restore()

    def e(g, t, lt, D):          # ข้ามไหล่: หน้าจอแชต
        bg(g, "room_n", 1.5 + .09 * u_(lt, 5), 1100, 480, True, .25)
        k = pop(lt, .1)
        c = g.c
        with g.at(1330, 470, .88 + .1 * k + .04 * u_(lt, 5)):
            rr(c, -262, -392, 536, 780, 54, (0, 0, 0, .4))
            rr(c, -268, -400, 536, 780, 54, hx("#0f1118"))
            rr(c, -248, -380, 496, 740, 38, lg(0, -380, 0, 360, (0, hx("#dfeaf2")), (1, hx("#b9cbd9"))))
            rr(c, -248, -380, 496, 110, 38, hx("#4b6f8c"))
            ell(c, -190, -325, 32, 32, hx("#f4a3b5"))
            g.text("ลูกสาว", -140, -326, 38, "kanitsb", (1, 1, 1, 1), anchor="l")
            g.text("เมื่อวาน", 0, -225, 24, "kanitm", hx("#5d7383"))
            rr(c, -224, -190, 300, 74, 26, (1, 1, 1, 1))
            g.text("วันนี้พ่อมาไหมคะ", -200, -153, 32, "kanitm", hx("#23303b"), anchor="l")
            g.text("วันนี้", 0, -70, 24, "kanitm", hx("#5d7383"))
            q = pop(lt, .7, .35)
            if q > .02:
                with g.at(-224, -35, q):
                    rr(c, 0, 0, 392, 128, 28, hx("#ffe1ea"))
                    g.text("พ่อลืมวันเกิดหนู", 26, 40, 38, "kanitsb", hx("#3a2230"), anchor="l")
                    g.text("อีกแล้วนะ", 26, 88, 38, "kanitsb", hx("#3a2230"), anchor="l")
            if lt > 2.0 and lt % 1 < .6:
                rr(c, -224, 290, 380, 48, 24, (1, 1, 1, .9))
                rr(c, -200, 300, 3, 28, 1, hx("#23303b"))
            else:
                rr(c, -224, 290, 380, 48, 24, (1, 1, 1, .9))
        N.ots(g, TA0, 470 - 22 * u_(lt, 5), 580, 1.75 + .06 * u_(lt, 5), t, l="hide", r="hide", tint=(.42, .48, .58), warm=(1, .78, .45), cool=(.6, .85, 1))
        beam(g, 1330, 470, 620, (.7, .88, 1), .14)

    def f(g, t, lt, D):          # เต็มตัว: ปิดจอ แล้วเดินออกมาหน้าร้าน
        z, x, y = cam(lt, 1.3, 1.24)
        X = 470 + 95 * max(0, lt - 1.15)
        bg(g, "pump", z, 760 + 40 * u_(lt, 5), 600)
        w = min(1, max(0, (lt - 1.05) / .3))
        G = gait((lt - 1.15) * 5, w * .9)
        a = move(lt, (.0, 34, 300), (.45, 34, 300), (1.2, 132, 456))
        if lt < 1.25:
            G["r"] = a
        px = (X - 760 - 40 * u_(lt, 5)) * z + CX
        N.fig(g, rp(TA, mood="sad", gy=.8 * (1 - w), turn=.35 * w, gx=.4 * w), px, 455, .56, t, hr="grip" if lt < 1.1 else "rest", tilt=4 * (1 - w), shadow=.4,
              held=(lambda c: K.phone(c, a[0] - 6, a[1] - 36, .62, .1)) if lt < .75 else None, **G, **NIGHT)
        rain(g, t, .5)

    def h(g, t, lt, D):          # มุมต่ำ: เดินผ่านป้ายราคา
        z, x, y = cam(lt, 1.95, 1.85, 0, 0)
        bg(g, "pump", z, 760 + 14 * lt, 430, rot=-3)
        G = gait(lt * 4.6, .9)
        N.fig(g, rp(TA, turn=.4, gx=.5, gy=-.2), 800 + 70 * lt, 330 + 7 * abs(math.sin(lt * 4.6)), 1.02, t, head=.86, squash=1.14, **G, **NIGHT)
        rain(g, t, .8)
    run(g, t, L, [a, b, c_, d_, e, f, h])


# ================================================================ 3 คืนแรก
def s_night1(g, t, L, d):
    def a(g, t, lt, D):          # ใกล้: หรี่ตามองถาดทอน ตู้สั่น 02:00
        sh = 3 * max(0, math.sin(lt * 5)) if lt > 1 else 0
        bg(g, "pump", 1.75 + .06 * u_(lt), 1000, 500, True, .1)
        big_kiosk(g, 1420, 1470, 2.5, shake=sh, t=t)
        k = e_io(u_(lt - 1, .6))
        N.fig(g, rp(TA, turn=.2 + .35 * k, gx=.7 * k, gy=.5 * k, blink=.35 * k, mood="worry" if k > .5 else "calm"), 640, 470, 1.85 + .07 * u_(lt), t, tilt=5 * k, body=False, **TEAL)
        q = pop(lt, .3)
        if q > .02:
            with g.at(1420 + sh * math.sin(t * 61), 1470 - 478 * 2.5, q):
                g.text("02:00", 0, 0, 128, "kanit", hx("#0c2a24"))
        rain(g, t, .5, 80)
        hud(g, 1, 0)

    def b(g, t, lt, D):          # ครึ่งตัว: หยิบเหรียญเกินขึ้นมาดูใต้ไฟ
        bg(g, "pump", 1.45 + .05 * u_(lt), 960, 520, True)
        big_kiosk(g, 1330, 1160, 1.8, t=t)
        r = move(lt, (.5, 124, 456), (1.3, 290, 284), (1.55, 290, 284), (2.6, 56, 168))
        on = lt > 1.45
        up = e_io(u_(lt - 1.6, .8))
        N.fig(g, rp(TA, turn=.5 - .3 * up, gx=.6 - .4 * up, gy=.6 - .5 * up, mood="worry"), 850, 400, 1.28, t, l=(-118, 452), r=r, hr="grip", tilt=4 - 6 * up,
              held=(lambda c: coin(c, r[0] + 12 - 30 * up, r[1] + 10 - 52 * up, 20 + 4 * up)) if on else None, **TEAL)
        if not on:
            coin(g.c, 850 + 302 * 1.28, 400 + 294 * 1.28, 25.6)
        if up > .9:
            beam(g, 850 + 40 * 1.28, 400 + 128 * 1.28, 130, (1, 1, .9), .5 + .2 * math.sin(t * 6))
        k = pop(lt, .15) * (1 - e_io(u_(lt - 1.7, .4)))
        if k > .3:               # แบงก์ 500 ลูกค้า
            with g.at(420, 330, k, -7):
                rr(g.c, -190, -88, 380, 176, 12, lg(-190, 0, 190, 0, (0, hx("#c9a6d8")), (1, hx("#8f6bb0"))))
                rr(g.c, -176, -74, 352, 148, 8)
                g.c.set_source_rgba(1, 1, 1, .5)
                g.c.set_line_width(4)
                g.c.stroke()
                g.text("500", 0, 0, 92, "kanit", (1, 1, 1, 1))
        rain(g, t, .6)
        hud(g, 1, 0)

    def c_(g, t, lt, D):         # สองคน: เช็ดเหรียญ ลูกค้ามองงง ๆ
        bg(g, "pump", 1.5, 1000 - 20 * u_(lt), 520, True)
        s = math.sin(lt * 7) * e_io(u_(lt - .3, .4)) * (1 - e_io(u_(lt - 2.2, .4)))
        N.fig(g, rp(CUST, turn=-.45, gx=-.7, gy=.3), 1375, 420, 1.24, t, l=(-34, 352), r=move(lt, (1.5, 30, 338), (2.4, 44, 150)), seed=4, tilt=-3, **NIGHT)
        r = (26 + 22 * s, 292 + 7 * s)

        def hold(c):
            coin(c, -4, 286, 32, True)
            path(c, [(r[0] - 40, r[1] - 26), (r[0] + 10, r[1] - 44, r[0] + 54, r[1] - 18, r[0] + 46, r[1] + 20), (r[0] + 30, r[1] + 70, r[0] - 6, r[1] + 58, r[0] - 24, r[1] + 84), (r[0] - 34, r[1] + 40, r[0] - 56, r[1] + 10, r[0] - 40, r[1] - 26)])
            c.set_source(lg(r[0] - 40, r[1] - 40, r[0] + 40, r[1] + 80, (0, hx("#fff6e6")), (1, hx("#c9b8a4"))))
            c.save()
            c.translate(34, 0)
            c.fill()
            c.restore()
        N.fig(g, rp(TA, turn=.25, gx=0, gy=.85, mood="worry"), 590, 410, 1.28, t, l=(-44, 300), r=(r[0] + 44, r[1]), hl="grip", hr="grip", tilt=4, held=hold, **TEAL)
        for i in range(3):       # น้ำหยดจากเหรียญ
            u = (lt * .9 + i * .33) % 1
            ell(g.c, 578 + i * 7, 815 + 90 * u * u, 5, 8, (.8, .96, 1, .9 * (1 - u)))
        k = pop(lt, 1.7, .5)
        if k > .02:
            with g.at(985, 250, k):
                rr(g.c, -205, -66, 410, 132, 24, (.03, .05, .08, .84))
                g.text("เบาะแสชิ้นที่ 1", 0, -26, 32, "kanitm", hx("#ffd27a"))
                g.text("เหรียญบาทเปียก", 0, 24, 46, "kanit", (1, 1, 1, 1))
        rain(g, t, .5, 80)
        hud(g, 1, 1 if lt > 1.7 else 0, lt, 1.7)

    def d_(g, t, lt, D):         # ไกลมาก: รถขับออก เหลือต้ากวาดพื้นคนเดียว
        z, x, y = cam(lt, 1.16, 1.04, 0, 0, 0, 0, 6)
        bg(g, "pump", z, 960, 560)
        s = math.sin(lt * 3.2)
        A, Bm = (10 + 16 * s, 268), (66 + 52 * s, 372 - 6 * s)
        N.fig(g, rp(TA, gy=.7, turn=.2 * s), CX + (720 - CX) * z, 610, .36 * z, t, l=A, r=Bm, hl="grip", hr="grip", lean=2.5 * s, shadow=.4, held=lambda c: broom(c, A, Bm), **NIGHT)
        v = max(0, lt - .9)
        X = 1190 + 150 * v + 330 * v * v
        if X < 2500:
            car(g.c, X, 955 - 45, 1.0, hx("#8fa0b8"), t)
            beam(g, X + 330, 830, 260, (1, .95, .8), .45)
            beam(g, X - 280, 812, 120, (1, .25, .2), .5)
        k = pop(lt, .05, .3) * (1 - e_io(u_(lt - 1.7, .3)))
        if k > .35:
            with g.at(1200, 560, k):
                rr(g.c, -200, -48, 400, 96, 34, (1, 1, 1, .95))
                path(g.c, [(-20, 44), (0, 84), (36, 44)])
                g.c.close_path()
                g.c.fill()
                g.text("ช่างเถอะพี่ รีบไป", 0, 0, 44, "kanitsb", hx("#22303a"))
        rain(g, t, .7)
        hud(g, 1, 1)

    def e(g, t, lt, D):          # มุมสูง: พิงไม้กวาด หาว แล้วขำตัวเอง
        z, x, y = cam(lt, 1.35, 1.25)
        bg(g, "floor", z, 960, 540, True, rot=-4 + 2 * u_(lt))
        yw = e_io(u_(lt - .3, .5)) * (1 - e_io(u_(lt - 2.0, .5)))
        l = move(lt, (.1, -30, 300), (.8, -26, 104), (1.9, -26, 104), (2.7, -30, 300))
        A, Bm = (92, 250), (104, 356)
        N.fig(g, rp(TA, turn=-.1, gy=-.1, blink=.9 * yw, talk=.95 * yw, mood="smile" if lt > 2 else "calm"), 960, 400, 1.12, t, l=l, r=A, hl="rest", hr="grip", head=1.24, squash=.8,
              tilt=-5 * yw + 2 * math.sin(lt * 9) * (lt > 2.4) * max(0, 1 - (lt - 2.4)), lean=2, held=lambda c: broom(c, A, Bm), shadow=.4, **NIGHT)
        rain(g, t, .4, 60)
        hud(g, 1, 1)
    run(g, t, L, [a, b, c_, d_, e])


SCENES = {n: globals()["s_" + n] for n in _names}
