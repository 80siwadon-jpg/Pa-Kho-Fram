"""ฉากคืนที่ 2 จนจบเรื่อง"""
import math

from kit import *  # noqa: F401,F403
from kit import B, K, N, S, rp


# ================================================================ คืนที่ 2
def night2(g, t, L, d):
    def a(g, t, lt, D):          # ข้ามไหล่: รถเก๋งขาวเลี้ยวเข้ามาจอดเทียบตู้
        z = 1.3 + .05 * u_(lt, 5)
        bg(g, "pump", z, 1010, 600)
        k = 1 - (1 - u_(lt - .4, 2.6)) ** 3
        X = 2500 - 1090 * k
        car(g.c, X, 900, 1.12, hx("#eef1f5"), t, True)
        lamps(g, X, 900, 1.12, True)
        N.ots(g, TA, 380 - 14 * u_(lt), 650, 1.75, t, l="hide", r="hide", **DARKF)
        rain(g, t, .4, 70)
        hud(g, 2, 1)

    def b(g, t, lt, D):          # ใกล้: เหรียญเปียกหล่นในถาด ไฟท้ายรถผ่านไปด้านหลัง
        bg(g, "pump", 1.7 + .05 * u_(lt), 900, 560, True)
        X = 700 + 260 * max(0, lt - .6) ** 1.7
        car(g.c, X, 900, 1.25, hx("#dfe5ee"), t)
        lamps(g, X, 900, 1.25)
        big_kiosk(g, 1290, 1300, 2.3, shake=2 * max(0, 1 - abs(lt - 1.5) * 3), t=t)
        v = lt - 1.5
        y = 1300 - 206 * 2.3
        if v > 0:
            h = abs(math.cos(v * 9)) * math.exp(-v * 4) if v > .17 else 1 - v / .17
            coin(g.c, 1270, y - 80 * h, 27)
        r = move(lt, (2.3, 118, 454), (3.3, 224, 300))
        N.fig(g, rp(TA, turn=.4, gx=.6 if lt > 1.6 else -.2, gy=.6 if lt > 1.6 else 0, mood="worry"), 760, 420, 1.3, t, l=(-118, 454), r=r, hr="grip", tilt=3 * S1(lt, 1.6), **TEAL)
        beam(g, 1270, y, 170, (.7, 1, .95), .3 if v > 0 else 0)
        rain(g, t, .4, 70)
        hud(g, 2, 1)

    def c_(g, t, lt, D):         # เต็มตัว: คุยโทรศัพท์หน้าป้ายราคา
        z, x, y = cam(lt, 1.1, 1.15)
        bg(g, "pump", z, 740, 520)
        r = move(lt, (-.4, 118, 454), (.4, 112, 60))
        N.fig(g, rp(TA, turn=-.25, gx=-.5, mood="smile"), 800, 440, .52, t, l=move(lt, (1.4, -118, 454), (2.1, -160, 300), (3.2, -118, 454)), r=r, hl="open", hr="grip", tilt=4, shadow=.4,
              held=lambda c: K.phone(c, r[0] + 4, r[1] - 26, .78, .12, True), **NIGHT)
        k = pop(lt, .3)
        if k > .1:
            with g.at(1610, 430, k):
                rr(g.c, -230, -150, 460, 300, 34, (.05, .08, .12, .9))
                ell(g.c, 0, -52, 54, 54, hx("#4b8fae"))
                g.text("ปั๊มโน้น", 0, -52, 30, "kanitsb", (1, 1, 1, 1))
                g.text("เพื่อนต่างปั๊ม", 0, 40, 46, "kanitsb", (1, 1, 1, 1))
                for i in range(9):
                    h = 6 + 24 * abs(math.sin(t * 8 + i * 1.3))
                    rr(g.c, -84 + i * 20, 100 - h / 2, 9, h, 4, hx("#7fe8c8"))
        hud(g, 2, 1)

    def d_(g, t, lt, D):         # มุมต่ำ: ไฟท้ายแดงหายเข้าปากซอยมืด
        z = 2.0 + .25 * u_(lt, 5)
        bg(g, "pump", z, 1440, 570, rot=-3)
        u = u_(lt, 3.2)
        k = 1.25 - .85 * u
        X, Y = 1010 + 130 * u, 780 - 120 * u
        c = g.c
        with g.alpha(1 - .9 * S1(lt, 2.3, .9)):
            rr(c, X - 150 * k, Y - 190 * k, 300 * k, 110 * k, 40 * k, hx("#c9d2de"))
            rr(c, X - 120 * k, Y - 180 * k, 240 * k, 78 * k, 24 * k, hx("#1d2c3a"))
            rr(c, X - 190 * k, Y - 110 * k, 380 * k, 120 * k, 28 * k, lg(0, Y - 110 * k, 0, Y, (0, hx("#eef1f5")), (1, hx("#7d8898"))))
            for sx in (-1, 1):
                rr(c, X + sx * 150 * k - 30 * k, Y - 86 * k, 60 * k, 30 * k, 8, hx("#ff3b30"))
                rr(c, X + sx * 130 * k - 24 * k, Y, 48 * k, 26 * k, 8, hx("#14151b"))
            rr(c, X - 50 * k, Y - 40 * k, 100 * k, 30 * k, 5, hx("#f5f0dc"))
        for sx in (-1, 1):
            beam(g, X + sx * 150 * k, Y - 70 * k, 190 * k, (1, .2, .15), .75 * (1 - .85 * S1(lt, 2.6, .9)))
        N.fig(g, rp(TA, turn=.5, gx=.8), 330, 400, 1.32, t, **REST, **DARKF)
        rain(g, t, .4, 70)
        hud(g, 2, 1)

    e1 = ecu(rp(TA, mood="worry"), gx=(-.2, .8), gy=0, ga=.3)

    def e(g, t, lt, D):          # ใกล้มาก: ม่านตามองซอย + นาฬิกาเดิน
        e1(g, t, lt, D)
        k = pop(lt, .3)
        if k > .1:
            m = min(10, int(lt / max(D - .5, 1) * 11))
            with g.at(1570, 760, k):
                g.text(f"02:{m + 4:02d}", 0, 0, 120, "kanit", hx("#ffd27a"), stroke=9, stroke_color=(.02, .05, .08, .85))
        hud(g, 2, 1)

    def f(g, t, lt, D):          # ครึ่งตัว: ส่องไฟฉายดูรอยล้อหน้าปากซอย
        bg(g, "pump", 1.75, 1330, 610, False, .1)
        for q in range(2):       # รอยล้อ
            path(g.c, [(1000 + q * 130, 900), (1100 + q * 100, 800, 1230 + q * 60, 760, 1290 + q * 40, 730)])
            g.c.set_line_width(24)
            g.c.set_source_rgba(.01, .02, .03, .5)
            g.c.stroke()
        r = move(lt, (.2, 118, 380), (1.0, 172, 300), (2.6, 186, 280))
        X, Y, s = 640, 400, 1.3
        a = .35 - .5 * S1(lt, 1.8, 1)
        cone(g, X + (r[0] + 60) * s, Y + r[1] * s + 10, a, 800, 210)
        N.fig(g, rp(TA, turn=.5, gx=.7, gy=.5 - .5 * S1(lt, 1.8), mood="worry"), X, Y, s, t, l=(-118, 452), r=r, hr="grip", tilt=5, lean=3, held=lambda c: torch(c, r[0] + 22, r[1] + 4, a), **NIGHT)
        clue(g, lt, 1, 1120, 250, 1.6)
        hud(g, 2, 2 if lt > 1.6 else 1, lt, 1.6)

    def h(g, t, lt, D):          # สองคน: พี่วินชี้เข้าซอยแล้วโบกมือ
        bg(g, "pump_d", 1.4 + .04 * u_(lt), 1080, 540, True)
        c = g.c
        rr(c, 1500, 160, 330, 120, 16, hx("#e8693a"))
        g.text("วินปากซอย", 1665, 220, 58, "kanit", (1, 1, 1, 1))
        rr(c, 1655, 280, 20, 800, 4, hx("#5a4a44"))
        N.fig(g, rp(TA, turn=.4, gx=.6, mood="worry" if lt > 2.6 else "calm"), 610, 420, 1.24, t, l=(-116, 452), r=(44, 330), hr="rest", tilt=2, **SUN)
        r = move(lt, (1.4, 40, 330), (2.2, 236, 180), (3.3, 236, 180), (4.0, 150, 120), (4.4, 200, 116), (4.8, 150, 120), (5.4, 110, 440))
        N.fig(g, rp(WIN, turn=-.4, gx=-.6), 1270, 420, 1.24, t, l=(-50, 340), r=r, hr="point" if 1.8 < lt < 3.5 else "open", seed=3, talk=1.2 < lt < D - .4, tilt=2 * math.sin(lt * 2), **SUN)
        dust(g, t)
        tagc(g, lt, "พี่วิน", "วินมอเตอร์ไซค์หน้าปากซอย")
        hud(g, 2, 2)

    def i(g, t, lt, D):          # ไกลมาก: เดินกลับเข้าปั๊มคนเดียว
        z, x, y = cam(lt, 1.12, 1.02, 0, 0, 0, 0, 6)
        bg(g, "pump_n", z, 960, 560)
        X = 1420 - 95 * lt
        N.fig(g, rp(TA, turn=-.4, mood="worry", gx=.6 * S1(lt, 1.6) - .4), CX + (X - CX) * z, 632 + 4 * abs(math.sin(lt * 4.4)), .34 * z, t, shadow=.4, **gait(lt * 4.4, .8), **dict(NIGHT, tint=(.8, .8, 1)))
        hud(g, 2, 2)
    run(g, t, L, [a, b, c_, d_, e, f, h, i])


# ================================================================ คืนที่ 3
def umbrella(c, x, y, k, col="#c8553a"):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    path(c, [(-330, 0), (-300, -190, -130, -260, 0, -262), (130, -260, 300, -190, 330, 0)])
    for i in range(6, 0, -1):
        a, b = 330 - (i - 1) * 110, 330 - i * 110
        c.curve_to(a - 25, -34, b + 25, -34, b, 0) if i else None
    c.close_path()
    c.set_source(lg(-330, -200, 330, 0, (0, mul(hx(col), 1.3)), (.5, hx(col)), (1, mul(hx(col), .45))))
    c.fill()
    c.set_line_width(4)
    c.set_source_rgba(*mul(hx(col), .5))
    for q in (-110, 110):
        path(c, [(0, -262), (q * .7, -220, q, -100, q, -10)])
        c.stroke()
    c.restore()


def monitor(g, t, x, y, k, lt, red=False):
    """จอกล้องวงจรปิด: เงาคลุมเสื้อกันฝนหน้าตู้"""
    c = g.c
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    rr(c, -500, -300, 1000, 590, 26, hx("#14161c"))
    rr(c, -474, -276, 948, 530, 8)
    c.clip()
    c.save()
    c.translate(-CX, -CY)
    bg(g, "pump", .98, 980, 545)
    N.fig(g, SHADE, 760, 560, .34, t, l=(-118, 454), r=move(lt, (.6, 118, 454), (1.8, 210, 250)), hr="grip", tint=(.14, .17, .2), warm=(.8, .9, .9), cool=(.7, .95, 1), rk=1.6)
    c.restore()
    c.set_source_rgba(.25, .36, .36, .45)
    c.paint()
    c.set_source_rgba(0, 0, 0, .16)
    for i in range(0, 530, 6):
        c.rectangle(-474, -276 + i, 948, 2)
    c.fill()
    v = (t * 190) % 620 - 300
    c.rectangle(-474, v, 948, 26)
    c.set_source_rgba(1, 1, 1, .06)
    c.fill()
    g.text("CAM 02", -450, -238, 40, "kanitsb", (.9, 1, .95, .95), anchor="l")
    g.text(f"02:00:{int(lt * 3) % 60:02d}", 250, -238, 40, "kanitsb", (.9, 1, .95, .95), anchor="l")
    if t % 1 < .6:
        ell(c, 222, -238, 9, 9, hx("#ff4a3d"))
    c.restore()


def night3(g, t, L, d):
    def a(g, t, lt, D):          # มุมต่ำ เต็มตัว: กางร่มเดินตรวจตู้กลางฝน ไฟกะพริบ
        z = 1.3 + .06 * u_(lt)
        bg(g, "pump", z, 900, 580)
        fl = .35 if (lt * 1.0) % 1.9 < .12 or 1.3 < lt % 2.7 < 1.4 else 0
        G = gait(lt * 4, .7)
        X, Y, k = 520 + 34 * lt, 396, .58
        hy = 262 + 4 * math.sin(lt * 8)
        G["r"] = (96, hy)
        c = g.c
        hx0, hy0 = X + 96 * k, Y + hy * k
        N.fig(g, rp(TA, mood="worry", turn=.35, gx=.6), X, Y, k, t, hr="grip", shadow=.4, held=lambda c: rr(c, 91, -250, 10, hy + 300, 4, hx("#c9ccd4")), **G, **NIGHT)
        umbrella(c, hx0 - 26, Y - 96, .82)
        for i in range(14):      # วงน้ำกระเพื่อมบนพื้น
            u = (t * 1.3 + i * .37) % 1
            c.save()
            c.translate((i * 397) % 1900, 885 + (i * 53) % 170)
            c.scale(1, .28)
            c.arc(0, 0, 8 + 46 * u, 0, 7)
            c.restore()
            c.set_line_width(2)
            c.set_source_rgba(.8, .95, 1, .35 * (1 - u))
            c.stroke()
        rain(g, t, 1.7, 260)
        if fl:
            c.set_source_rgba(0, .01, .03, fl)
            c.paint()
        hud(g, 3, 2)

    def b1(g, t, lt, D):         # ข้ามไหล่: หยิบแบงก์จากตู้
        bg(g, "pump", 1.6 + .05 * u_(lt), 1000, 540, True)
        big_kiosk(g, 1230, 1260, 2.1, t=t)
        N.ots(g, TA, 520, 610, 1.6, t, l="hide", r="hide", **DARKF)
        rain(g, t, 1, 150)
        hud(g, 3, 2)

    def b2(g, t, lt, D):         # ใกล้: แบงก์ 20 มีรอยนิ้วมือ
        bg(g, "pump", 1.75, 900, 520, True, .15)
        N.fig(g, rp(TA, turn=.3, gx=.5, gy=.8, mood="worry"), 700, 400, 1.42, t, l=(-60, 300), r=(150, 262), hl="grip", hr="grip", tilt=5, held=lambda c: note20(c, 60, 236, .58, -.12), **TEAL)
        with g.at(1460, 560, pop(lt, .2) * (1 + .03 * lt), 5):
            note20(g.c, 0, 0, 1.55)
        rain(g, t, .6, 80)
        hud(g, 3, 2)

    def c_(g, t, lt, D):         # เต็มตัว: ยืนกลางสายฝนส่องไฟฉาย -> ใกล้รอยดำ
        if lt < D * .42:
            bg(g, "pump", 1.22 + .04 * u_(lt), 860, 580)
            X, Y, s = 800, 455, .55
            r = (150, 270)
            cone(g, X + 190 * s, Y + 262 * s, -.12, 620, 130, a=.4)
            N.fig(g, rp(TA, turn=.5, gx=.6, gy=.4, mood="worry"), X, Y, s, t, l=(-96, 330), r=r, hr="grip", hl="grip", shadow=.4, held=lambda c: torch(c, 172, 272, -.12), **NIGHT)
            rain(g, t, 1.6, 240)
            if .5 < lt < .62:
                g.c.set_source_rgba(.85, .95, 1, .35)
                g.c.paint()
            hud(g, 3, 2)
        else:
            q = lt - D * .42
            bg(g, "pump", 1.9, 900, 520, True, .45)
            beam(g, 960 + 40 * math.sin(q), 480, 620, (1, .95, .75), .5)
            note20(g.c, 960, 480, 2.3 + .08 * q, -.05, .35 + .6 * S1(q, .2, .8))
            clue(g, q, 2, 1610, 760, .8)
            hud(g, 3, 3 if q > .8 else 2, q, .8)

    def d_(g, t, lt, D):         # มุมต่ำ: เงยหน้ามองกล้องวงจรปิด
        bg(g, "pump", 1.75, 760, 380, True, .2, rot=4)
        c = g.c
        rr(c, 1330, 60, 26, 170, 4, hx("#3a4450"))
        with g.at(1343, 250, 1, 16 + 9 * math.sin(lt * .9)):
            rr(c, -190, -58, 300, 116, 20, lg(0, -58, 0, 58, (0, hx("#e8edf2")), (1, hx("#7f8a98"))))
            rr(c, -230, -44, 60, 88, 12, hx("#1b1f28"))
            ell(c, -226, 0, 26, 32, hx("#0a0c12"))
            ell(c, -232, -8, 9, 11, hx("#5a86a8"))
            ell(c, 80, -30, 9, 9, hx("#ff3b30") if t % 1 < .5 else hx("#5a1a18"))
        N.fig(g, rp(TA, turn=.45, gx=.6, gy=-.8, mood="worry"), 660, 470, 1.4, t, head=.9, squash=1.12, l=(-116, 452), r=move(lt, (.2, 116, 452), (1.5, 40, 150)), hr="rest", tilt=-7, talk=.4 < lt < D - .5, **GREEN)
        rain(g, t, 1, 150)
        hud(g, 3, 3)

    def e1(g, t, lt, D):         # ข้ามไหล่: ภาพในกล้อง
        bg(g, "room_x", 1.5, 1300, 560, True, .4)
        monitor(g, t, 1160, 440 , .98 + .04 * u_(lt), lt)
        N.ots(g, TA, 330, 640, 1.6, t, l="hide", r="hide", **DARKF)
        hud(g, 3, 3)

    e2_ = ecu(rp(TA, mood="shock"), "room_x", (.6, .9, 1), (.1, 0), 0, ga=.5)

    def e2(g, t, lt, D):
        e2_(g, t, lt, D)
        hud(g, 3, 3)

    def f(g, t, lt, D):          # ครึ่งตัว: วิ่งออกมาหอบ เห็นถุงกาแฟกลิ้ง
        bg(g, "pump", 1.35, 860, 580)
        k = 1 - (1 - u_(lt, .9)) ** 3
        q = max(0, lt - .9)
        p = abs(math.sin(q * 5)) * math.exp(-q * .3) if q else 0
        G = gait(lt * 11, 1 - k) if lt < .85 else dict(l=(-62, 420 + 5 * p), r=(64, 420 + 5 * p))
        N.fig(g, rp(TA, turn=.4, gx=.7 * S1(lt, 1.3), gy=.3, mood="shock", talk=.5 * p), 360 + 330 * k, 440 + 8 * p, .95, t, lean=5 * k, **G, **NIGHT)
        X = 1950 - 260 * lt if lt < 4 else 910
        X = 1900 - 230 * lt
        with g.at(X, 860 - 26 * abs(math.sin(lt * 4)), 1, -lt * 160):
            rr(g.c, -48, -62, 96, 124, 10, lg(-48, 0, 48, 0, (0, hx("#d9a870")), (1, hx("#8a5a34"))))
            rr(g.c, -30, -24, 60, 46, 8, hx("#5a3220"))
            g.text("กาแฟ", 0, -1, 22, "kanitsb", hx("#ffe9c8"))
        rain(g, t, 1.6, 240)
        hud(g, 3, 3)

    def h(g, t, lt, D):          # ข้ามไหล่: ไม้แขวนว่างเปล่า
        z = 1.62 + .2 * u_(lt, 5)
        bg(g, "room_x", z, 960, 440)
        N.ots(g, rp(TA), 420 - 14 * u_(lt), 650, 1.7, t, l="hide", r="hide", tint=(.45, .52, .62), warm=(1, .78, .45), cool=(1, .85, .5))
        x, y = CX + (915 - 960) * z, CY + (420 - 440) * z
        a = pop(lt, .7)
        if a > .1:               # โครงเส้นประ = ที่ที่เสื้อเคยอยู่
            c = g.c
            c.save()
            c.translate(x, y)
            c.scale(z, z)
            c.set_dash([12, 10], t * 14)
            c.set_line_width(4)
            c.set_source_rgba(1, .85, .4, .75 * min(1, a))
            path(c, [(0, -194), (70, -158), (105, 100), (55, 116), (49, 220), (-49, 220), (-55, 116), (-105, 100), (-70, -158), (0, -194)])
            c.stroke()
            c.restore()
        hud(g, 3, 3)

    def i(g, t, lt, D):          # เงาบนผนัง: ต้ากับเงาที่ใหญ่กว่าตัว
        bg(g, "room_x", 1.35, 1300, 420, True, .35)
        k = S1(lt, 1.2, 2.2)
        shadow_man(g.c, 1330 - 50 * k, 560, 1.15 + .3 * k, .62)
        a = move(lt, (.2, 118, 454), (1.2, 40, 300))
        N.fig(g, rp(TA, turn=-.3 + .8 * S1(lt, 1.8, .4), gx=-.6 + 1.4 * S1(lt, 1.7, .4), mood="worry" if lt < 2 else "shock"), 680, 410, 1.3, t, l=(-44, 318), r=a, tilt=2, **dict(NIGHT, warm=(1, .8, .5)))
        hud(g, 3, 3)
    run(g, t, L, [a, two(b1, b2, .42), c_, d_, two(e1, e2, .62), f, h, i])


# ================================================================ คืนที่ 4: เบียร์
def can(c, x, y, k=1.0):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    rr(c, -20, -46, 40, 78, 8, lg(-20, 0, 20, 0, (0, hx("#ff6a5a")), (1, hx("#a01f2c"))))
    rr(c, -18, -51, 36, 8, 4, hx("#e4e6ea"))
    rr(c, -20, -16, 40, 12, 0, hx("#ffe9d0"))
    c.restore()


def slip_paper(g, x, y, k, rot=0.0, back=False, ink=1.0, cut=1.0):
    """สลิป: หน้า = รายการ / หลัง = ลายมือปากกาเคมี"""
    c = g.c
    with g.at(x, y, k, rot):
        rr(c, -152, -212, 320, 440, 4, (0, 0, 0, .35))
        rr(c, -160, -220, 320, 440, 4, lg(0, -220, 0, 220, (0, hx("#fffef8")), (1, hx("#d9d6cc"))))
        if back:
            for i, w in enumerate(("อย่าลืม", "กด 0")):
                a = min(1, max(0, ink * 2 - i))
                if a > .02:
                    c.save()
                    c.rectangle(-160, -220, 320 * a, 440)
                    c.clip()
                    g.text(w, 0, -60 + i * 120, 88 if i else 72, "kanit", hx("#1b1830"), rot=-4)
                    c.restore()
        else:
            g.text("ใบเสร็จ", 0, -170, 44, "kanit", hx("#3a3f4d"))
            for i in range(6):
                rr(c, -120, -120 + i * 44, 130 - (i * 37) % 50, 10, 4, hx("#8d919c"))
                rr(c, 60, -120 + i * 44, 56, 10, 4, hx("#8d919c"))
            g.text("ทอน 1 บาท", 0, 170, 42, "kanit", hx("#3a3f4d"))


def beer(g, t, L, d):
    def a(g, t, lt, D):          # ไกลมาก: รถเบียร์จอดหน้าปั๊ม โบกมือทัก
        z, x, y = cam(lt, 1.04, 1.12, 0, 0, 0, 0, 6)
        bg(g, "pump", z, 960, 560)
        X = 2300 - 860 * (1 - (1 - u_(lt - .2, 2.2)) ** 3)
        w = move(lt, (.3, -118, 454), (1.2, -178, 90), (1.6, -196, 70), (2.0, -166, 78), (2.4, -196, 70), (3.6, -118, 454))
        N.fig(g, rp(TA, turn=.4, gx=.6, mood="smile"), 660, 610, .37 * z, t, l=(-118, 454), r=(-w[0], w[1]), hr="open", shadow=.4, **NIGHT)
        car(g.c, X, 912, .95, hx("#d8574a"), t, True)
        lamps(g, X, 912, .95, True)
        hud(g, 4, 3)

    def b(g, t, lt, D):          # มุมต่ำ สองคน: เปิดกระป๋องแล้วยื่นให้
        bg(g, "pump", 1.5, 900, 470, True, .1, rot=2)
        q = move(lt, (0, -20, 300), (1.7, -20, 300), (2.7, -196, 262), (3.6, -196, 262), (4.3, -120, 400))
        r = move(lt, (1.7, 118, 454), (2.8, 236, 262), (3.4, 236, 262), (4.3, 90, 300))
        own = lt < 3.1
        N.fig(g, rp(TA, turn=.4, gx=.6, mood="smile"), 660, 430, 1.22, t, head=.94, squash=1.06, l=(-118, 454), r=r, hr="grip", tilt=-2, held=(lambda c: can(c, r[0], r[1])) if not own else None, **WARM)
        N.fig(g, rp(BEER, turn=-.4, gx=-.6), 1240, 420, 1.26, t, head=.94, squash=1.06, l=q, r=(20, 330) if lt < 1.3 else move(lt, (1.3, 20, 330), (2.2, 122, 450)), hl="grip", tilt=2, seed=3, held=(lambda c: can(c, q[0], q[1])) if own else None, **WARM)
        if .5 < lt < 1.4:        # ฟองซ่าตอนเปิด
            for i in range(9):
                u = (lt - .5) / .9
                ell(g.c, 1240 - 25 + (i - 4) * 16 * u, 420 + 318 - 120 * u + 30 * abs(i - 4) * u * u, 5 * (1 - u) + 1, 5 * (1 - u) + 1, (1, 1, 1, .8 * (1 - u)))
        tagc(g, lt, "เบียร์", "เพื่อนสนิทของต้า")
        hud(g, 4, 3)

    def c_(g, t, lt, D):         # ข้ามไหล่ต้า: เบียร์หัวเราะ
        bg(g, "pump", 1.55 + .04 * u_(lt), 1040, 540, True)
        r = move(lt, (0, 90, 300), (1.0, 150, 200), (1.8, 176, 210), (2.6, 150, 200), (3.6, 90, 300))
        N.fig(g, rp(BEER, turn=-.25, gx=-.5, mood="smile", blink=1 if 3.0 < lt < 4.2 else 0), 1180, 400, 1.36, t, l=(-50, 320), r=r, hl="grip", hr="open", talk=lt < D - .8, tilt=4 * math.sin(lt * 2.2), seed=3, held=lambda c: can(c, -50, 320), **WARM)
        N.ots(g, TA, 420, 660, 1.7, t, l="hide", r="hide", **DARKF)
        hud(g, 4, 3)

    def d_(g, t, lt, D):         # เต็มตัว: นั่งม้านั่งคุย เวลาเดินเร็ว
        z = 1.12 + .06 * u_(lt)
        bg(g, "pump", z, 700, 540)
        c = g.c
        ky = .66
        Y = 890 - ky * N.SIT_Y
        sy = Y + 512 * ky
        ell(c, 730, 890, 420, 20, (0, 0, .03, .35))
        for x in (380, 1050):
            rr(c, x, sy + 20, 30, 890 - sy - 22, 4, hx("#5a3a28"))
        rr(c, 330, sy - 2, 800, 30, 8, lg(0, sy, 0, sy + 28, (0, hx("#c98f5e")), (1, hx("#7d4f33"))))
        for w, x, g_, sd in ((TA0, 520, .5, 0), (BEER, 940, -.5, 3)):
            k = 1 if w is BEER else -1
            p = move(lt + (0 if k > 0 else 1.2), (0, 40 * k, 330), (.8, 26 * k, 200), (1.5, 26 * k, 200), (2.3, 40 * k, 330), (3.2, 40 * k, 330), (4, 26 * k, 200), (4.7, 40 * k, 330))
            o = move(lt, (1.0, -112 * k, 440), (1.7, -190 * k, 290), (2.6, -112 * k, 440))
            kw = dict(l=o, r=p) if k > 0 else dict(l=p, r=o)
            N.fig(g, rp(w, turn=g_ * .8, gx=g_, mood="smile"), x, Y, ky, t, feet=N.Sit.at(-k), talk=(lt % 3 < 1.5) == (k > 0), seed=sd, hl="grip" if k < 0 else "open", hr="grip" if k > 0 else "open", held=lambda c, p=p: can(c, p[0], p[1]), **kw, **WARM)
        m = int(23 * 60 + 40 + min(139, 139 * u_(lt - .3, max(D - .8, 1))))
        k = pop(lt, .3)
        if k > .1:
            with g.at(1500, 520, k):
                rr(c, -200, -86, 400, 172, 26, (.03, .05, .08, .82))
                g.text(f"{m // 60 % 24:02d}:{m % 60:02d}", 0, 0, 120, "kanit", hx("#ffd27a"))
        hud(g, 4, 3)

    def e(g, t, lt, D):          # มุมต่ำ: สลิปไหลออกจากตู้
        bg(g, "pump", 1.8, 1000, 460, True, .2, rot=-3)
        big_kiosk(g, 1100, 1190, 2.35, shake=3 * (lt > .8) * max(0, 1 - (lt - .8) / 2), t=t)
        kscr(g, 1100, 1190, 2.35, "02:00")
        k = S1(lt, 1.1, 1.6)
        c = g.c
        c.save()
        c.rectangle(0, 602, W, 480)
        c.clip()
        if k > .02:
            slip_paper(g, 1100, 602 - 200 * .8 + 340 * k * .8, .8, 1.5 * math.sin(t * 2) * k)
        c.restore()
        N.fig(g, rp(TA, turn=.4, gx=.6, gy=.5 * k, mood="shock"), 380, 430, 1.25, t, **REST, **TEAL)
        N.fig(g, rp(BEER, turn=-.4, gx=-.6, gy=.5 * k, mood="shock"), 1690, 430, 1.2, t, seed=3, **REST, **TEAL)
        hud(g, 4, 3)
    run(g, t, L, [a, b, c_, d_, e])


def slip(g, t, L, d):
    def a(g, t, lt, D):          # ใกล้: พลิกหลังสลิป
        bg(g, "pump", 1.7, 960, 520, True, .3)
        N.fig(g, rp(TA, turn=.3, gx=.6, gy=.5, mood="worry"), 520, 410, 1.36, t, l=(-30, 300), r=(116, 280), hl="grip", hr="grip", tilt=4, held=lambda c: rr(c, -30, 190, 146, 190, 4, hx("#f4f1e6")), **RED)
        slip_paper(g, 1250, 500, 1.5 + .02 * lt, -3, True, S1(lt, .5, 2.0))
        clue(g, lt, 3, 1640, 800, 2.6)
        hud(g, 4, 4 if lt > 2.6 else 3, lt, 2.6)

    def b(g, t, lt, D):          # ครึ่งตัว: เบียร์หน้าซีด ถอยหนึ่งก้าว
        bg(g, "pump", 1.45 + .05 * u_(lt), 1000, 540, True, .15)
        big_kiosk(g, 1480, 1200, 1.85, t=t)
        X = 960 - 110 * S1(lt, .4, .7)
        r = move(lt, (.9, 118, 454), (1.8, 236, 230), (3.6, 236, 230), (4.4, 118, 440))
        N.fig(g, rp(BEER, skin=hx("#cdb7a4"), turn=.4, gx=.6, mood="shock"), X, 400, 1.32, t, l=(-122, 450), r=r, hr="point" if lt > 1.2 else "open", talk=1.0 < lt < D - .3, seed=3, lean=-3 * S1(lt, .4), **TEAL)
        hud(g, 4, 4)

    def c_(g, t, lt, D):         # สองคนมองตู้ จากด้านหลัง
        bg(g, "pump", 1.5 + .06 * u_(lt), 990, 520, True, .1)
        big_kiosk(g, 960, 1010, 1.55, t=t)
        N.ots(g, TA, 370, 640, 1.55, t, l="hide", r="hide", **DARKF)
        N.ots(g, BEER, 1560, 650, 1.5, t, l="hide", r="hide", **DARKF)
        if lt > .8:
            kscr(g, 960, 1010, 1.55, "0 = กับดัก ?", 34, "#7a1420")
        hud(g, 4, 4)

    def d1(g, t, lt, D):         # ใกล้มือ: กดเลข 0
        bg(g, "pump", 1.8, 960, 520, True, .3)
        k = 5.2
        big_kiosk(g, 1330, 2360, k, t=t)
        p = S1(lt, .5, .7)
        kx, ky = 1330 - 49 * k, 2360 - 345 * k
        g.text("0", kx, ky, 66, "kanit", hx("#7a2a1a"))
        N.arm_over(g, TA, (300, 1000), (560, 900), (kx - 150 + 78 * p, ky + 120 - 54 * p), 2.6, "point", -2.35, 1, **TEAL)
        hud(g, 4, 4)

    def d2(g, t, lt, D):         # ไกลมาก: แสงแดงสาดทั่วลาน
        z = 1.3 - .16 * u_(lt)
        bg(g, "pump_red", z, 960, 540)
        beam(g, 990, 440, 900, (1, .15, .1), .3 + .2 * math.sin(t * 9))
        for w, x, k, sd in ((TA, 720, .4, 0), (BEER, 560, -.4, 3)):
            N.fig(g, rp(w, turn=.4, gx=.7, mood="shock"), CX + (x - 960) * z, 590, .4 * z, t, l=(-100, 330), r=(100, 330), seed=sd, shadow=.4, **RED)
        hud(g, 4, 4)

    def e(g, t, lt, D):          # ครึ่งตัว: กดยกเลิกรัว ๆ จอแดง ERROR
        bg(g, "pump_red", 1.6 + .04 * u_(lt), 1000, 520, True, .1)
        k = 2.3
        j = 3 * math.sin(lt * 40) * max(0, 1 - lt)
        big_kiosk(g, 1290 + j, 1290, k, "off", t=t)
        on = t % .5 < .3
        g.text("ERROR", 1290 + j, 1290 - 478 * k, 88, "kanit", hx("#ff5a48" if on else "#8a2a22"))
        beam(g, 1290, 1290 - 478 * k, 420, (1, .2, .15), .45 if on else .25)
        kx, ky = 1290 - 49 * k, 1290 - 345 * k
        s, X, Y = 1.18, 850, 420
        q = max(0, math.sin(lt * 15))
        r = ((kx - X) / s - 46 - 12 * q, (ky - Y) / s + 44 + 3 * q)
        N.fig(g, rp(TA, turn=.4, gx=.6, mood="shock"), X, Y, s, t, l=(-104, 400), r=r, hr="point", lean=2, talk=lt < 1.8, **RED)
        hud(g, 4, 4)

    def f(g, t, lt, D):          # ข้ามไหล่ต้า: เบียร์คว้ากุญแจ วิ่งขึ้นรถ
        z = 1.25
        bg(g, "pump", z, 1080, 560)
        if lt < 2.6:
            car(g.c, 1500, 905, 1.0, hx("#d8574a"), t)
            r = move(lt, (0, 118, 440), (.5, 150, 230), (2.4, 150, 230))
            k = S1(lt, 1.6, 1.0)
            G = gait(lt * 11, .9) if lt > 1.6 else dict(l=(-118, 440))
            G["r"] = r
            N.fig(g, rp(BEER, turn=.3 if lt > 1.6 else -.3, gx=-.6 if lt < 1.6 else .6, mood="worry"), 900 + 330 * k, 452, .52, t, talk=lt < 1.6, seed=3, shadow=.4, hr="grip", held=lambda c: (ell(c, r[0], r[1] + 26, 9, 15, hx("#ffcf4a")), ell(c, r[0] + 10, r[1] + 30, 6, 14, hx("#c9ced8"))), **G, **NIGHT)
        else:
            X = 1500 + 330 * max(0, lt - 3.0) ** 2
            car(g.c, X, 905, 1.0, hx("#d8574a"), t)
            lamps(g, X, 905, 1.0)
        N.ots(g, TA, 360, 660, 1.65, t, l="hide", r="hide", **DARKF)
        hud(g, 4, 4)

    def h(g, t, lt, D):          # เต็มตัว: ต้ายืนหน้าตู้คนเดียว
        z = 1.35 - .22 * u_(lt, 5)
        bg(g, "pump_n", z, 960, 560, dim=.12)
        c = g.c
        for i in range(4):       # คลื่นเสียงคราง
            u = (t * .5 + i / 4) % 1
            c.set_line_width(5 * (1 - u))
            c.set_source_rgba(1, .8, .55, .4 * (1 - u))
            c.arc(CX + 30 * z, CY - 100 * z, 90 + 330 * u, 0, 7)
            c.stroke()
        N.fig(g, rp(TA, turn=.4, gx=.7, mood="worry"), CX - 300 * z, CY + 62 * z, .36 * z, t, l=(-40, 320), r=(40, 326), shadow=.4, **dict(NIGHT, tint=(.8, .8, 1)))
        hud(g, 4, 4)
    run(g, t, L, [a, b, c_, two(d1, d2, .45), e, f, h])


# ================================================================ คืนที่ 5: พวงกุญแจ
def stool(c, x, y, k=1.0, h=150):
    """เก้าอี้พลาสติก: y = ผิวเบาะ, h = ความสูงถึงพื้น"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    for q, dy, col in ((-.62, -16, "#7e251f"), (.62, -16, "#7e251f"), (-1, 0, "#c2402f"), (1, 0, "#a8352c")):
        path(c, [(q * 92, 6), (q * 112, h + dy), (q * 112 - 24 * (1 if q > 0 else -1), h + dy), (q * 92 - 34 * (1 if q > 0 else -1), 6)])
        c.close_path()
        c.set_source_rgba(*hx(col))
        c.fill()
    rr(c, -112, -4, 224, 34, 14, lg(0, -4, 0, 30, (0, hx("#ff7a62")), (1, hx("#c2402f"))))
    c.restore()


def night4(g, t, L, d):
    def a(g, t, lt, D):          # ไกล: นั่งเก้าอี้เฝ้าห่าง ๆ มือวางบนเข่า
        z = 1.2 + .05 * u_(lt)
        bg(g, "pump", z, 960, 530)
        k, X, gy = .78, 400, 888
        Y = gy - k * N.SIT_Y
        ell(g.c, X + 40, gy, 170, 22, (0, 0, .03, .4))
        stool(g.c, X - 4, Y + 512 * k, k, (N.SIT_Y - 512))
        N.fig(g, rp(TA, turn=.45, gx=.8, mood="worry"), X, Y, k, t, l=(58, 452), r=(150, 446), lean=2, feet=N.Sit.at(1), **NIGHT)
        g.c.set_dash([18, 16])
        g.c.set_line_width(4)
        g.c.set_source_rgba(1, .85, .5, .6 * S1(lt, 1.2))
        g.c.move_to(620, 880)
        g.c.line_to(620 + 200 * S1(lt, 1.2, 1), 880)
        g.c.stroke()
        g.c.set_dash([])
        if lt > 1.8:
            g.text("5 เมตร", 730, 842, 38, "kanitsb", hx("#ffd27a"), a=S1(lt, 1.8), stroke=5, stroke_color=(.02, .04, .07, .8))
        rain(g, t, 1.1, 170)
        hud(g, 5, 4)

    def b1(g, t, lt, D):         # ใกล้มาก: ช่องหยอดเหรียญมีของแดงโผล่
        k = 6.4 + .25 * lt
        bg(g, "pump", 1.8, 960, 520, True, .3)
        big_kiosk(g, 960 - 63 * k, 540 + 378 * k, k, shake=4 * max(0, 1 - lt), t=t)
        q = S1(lt, .5, 1.2)
        c = g.c
        for sx in (-1, 1):
            path(c, [(960, 560), (960 + sx * 34 * q, 540 - 26 * q, 960 + sx * 84 * q, 540 - 26 * q, 960 + sx * 78 * q, 574), (960 + sx * 84 * q, 620, 960 + sx * 34 * q, 620, 960, 580)])
            c.set_source(lg(960 - 80, 0, 960 + 80, 0, (0, hx("#ff5a68")), (1, hx("#a8182a"))))
            c.fill()
        beam(g, 960, 570, 330, (1, .3, .3), .45 * q)
        hud(g, 5, 4)
    b2_ = ecu(rp(TA, mood="worry"), glow=(1, .35, .3), gx=(.1, .5), gy=.2)

    def b2(g, t, lt, D):
        b2_(g, t, lt, D)
        hud(g, 5, 4)

    def c_(g, t, lt, D):         # ครึ่งตัว: คีมคีบพวงกุญแจออกมา
        bg(g, "pump", 1.6, 1000, 520, True, .12)
        big_kiosk(g, 1400, 1210, 2.0, t=t)
        r = move(lt, (0, 330, 72), (.7, 330, 72), (2.0, 170, 180), (5, 176, 176))
        X, Y, s = 740, 410, 1.3

        def held(c):
            c.set_line_cap(1)
            for q in (-1, 1):
                c.set_line_width(9)
                c.set_source_rgba(*hx("#c9ced8" if q > 0 else "#8a93a5"))
                c.move_to(r[0] - 6, r[1] + q * 6)
                c.curve_to(r[0] + 30, r[1] + q * 16, r[0] + 50, r[1] + q * 10, r[0] + 76, r[1] + q * 2)
                c.stroke()
            if lt > .7:
                bear(c, r[0] + 76, r[1] + 118, .62)
        N.fig(g, rp(TA, turn=.45, gx=.7, gy=.1, mood="worry" if lt < 1.8 else "shock"), X, Y, s, t, l=(-118, 452), r=r, hr="grip", tilt=2, held=held, **TEAL)
        clue(g, lt, 4, 1610, 800, 2.4)
        hud(g, 5, 5 if lt > 2.4 else 4, lt, 2.4)

    def d_(g, t, lt, D):         # ภาพสะท้อนในกระจก
        bg(g, "room_x", 1.5, 1400, 420, True, .35)
        c = g.c
        rr(c, 560, 130, 860, 740, 16, hx("#6d8fa8"))
        c.save()
        rr(c, 584, 154, 812, 692, 8)
        c.clip()
        bg(g, "pump", 1.5, 1000, 520, True, .35)
        N.fig(g, rp(TA, turn=-.1, gx=.1, gy=.8, mood="sad"), 990, 400, 1.12 + .02 * lt, t, l=(-24, 330), r=(40, 316), hl="grip", hr="grip", tilt=5, held=lambda c: bear(c, 10, 330, .62), **dict(NIGHT, tint=(.66, .8, .95)))
        for q in range(3):
            path(c, [(700 + q * 230, 100), (800 + q * 230, 100), (560 + q * 230, 900), (460 + q * 230, 900)])
            c.set_source_rgba(1, 1, 1, .05)
            c.fill()
        c.restore()
        N.ots(g, TA, 270, 680, 1.6, t, l="hide", r="hide", **DARKF)
        hud(g, 5, 5)

    def e(g, t, lt, D):          # ไกล: นั่งพื้นชันเข่า หลังพิงตู้ กลางฝน ก้มมองพวงกุญแจ
        z = 1.42 - .1 * u_(lt)
        bg(g, "pump", z, 900, 610)
        k, gy = .5 * z, 540 + (888 - 610) * z
        X, Y = CX - 88 * z, gy - 512 * k
        ell(g.c, X - 60, gy + 4, 210, 24, (0, 0, .03, .45))
        N.fig(g, rp(TA, turn=-.35, gx=-.5, gy=.9, mood="sad"), X, Y, k, t, l=(-122, 316), r=(-66, 330), hl="grip", hr="grip", tilt=-7 * S1(lt, .2, 1.2), lean=3,
              talk=1.0 < lt < D - .4, feet=N.Sit.at(-1, True), held=lambda c: bear(c, -98, 334, .66), **NIGHT)
        beam(g, X - 40, Y + 330 * k, 300, (1, .8, .5), .25)
        rain(g, t, 1.7, 250)
        hud(g, 5, 5)

    def f(g, t, lt, D):          # ภาพย้อน (ทองซีด): เด็กหญิงสะพายกระเป๋า พวงกุญแจแกว่ง
        z = 1.35 + .05 * u_(lt)
        bg(g, "pump_d", z, 860, 580)
        X = 1330 - 420 * (1 - (1 - u_(lt, 2.2)) ** 2)
        G = gait(lt * 9, .8 * (1 - S1(lt, 1.6, .5)))
        w = S1(lt, 1.8, .7)
        a0 = G["l"]
        G["l"] = (a0[0] + (-150 - a0[0]) * w - 40 * math.sin(math.pi * w), a0[1] + (200 + 10 * math.sin(lt * 9) - a0[1]) * w)
        N.fig(g, rp(GIRL, turn=-.35, gx=-.5, mood="smile"), X, 560, .55, t, talk=1.8 < lt < 3.4, hl="open", shadow=.25, seed=1, **G, **GOLD)
        c = g.c
        with g.at(X + 74, 800, .72, 9 * math.sin(lt * 6)):
            rr(c, -52, -58, 104, 118, 24, lg(0, -58, 0, 60, (0, hx("#7fb0e8")), (1, hx("#3f6aa8"))))
            rr(c, -36, 0, 72, 46, 12, hx("#5f90cc"))
        with g.at(X + 104, 836, .44, 16 * math.sin(lt * 6 + 1)):
            bear(c, 0, 96, 1)
        beam(g, X + 104, 880, 170, (1, .85, .4), .6)
        K.dust(g, t, k=1.4)
        c.set_source_rgba(1, .9, .68, .14)
        c.paint()
        hud(g, "2 ปีก่อน", 5)

    def h(g, t, lt, D):          # ข้ามไหล่เด็ก: พ่อก้มเช็กสต็อก ไม่หันมามอง
        bg(g, "room", 1.45, 1150, 500, True)
        r = move(lt, (0, 24, 330), (.6, 50, 326), (1.2, 24, 330), (1.8, 50, 326), (2.4, 24, 330), (3, 50, 326), (3.6, 24, 330), (4.2, 50, 326), (5, 24, 330))
        N.fig(g, rp(TA0, turn=.35, gx=.4, gy=1, mood="calm"), 1230, 390, 1.3, t, l=(-70, 340), r=r, hl="grip", hr="grip", tilt=6, held=lambda c: (rr(c, -84, 240, 170, 210, 8, hx("#8a5a36")), rr(c, -74, 254, 150, 188, 4, hx("#fff8e8")), [rr(c, -60, 276 + i * 26, 100 - (i * 31) % 40, 6, 3, hx("#a7a294")) for i in range(6)]), **GOLD)
        N.ots(g, GIRL, 520, 760 - 10 * abs(math.sin(lt * 2)), 1.35, t, l="hide", r="hide", tint=(.8, .72, .66), warm=(1, .85, .5), cool=(1, .8, .5))
        g.c.set_source_rgba(1, .88, .64, .12)
        g.c.paint()
        hud(g, "2 ปีก่อน", 5)

    def i(g, t, lt, D):          # เต็มตัว: ลุกเดินกลับห้องพัก ตู้อยู่ด้านหลัง
        z = 1.18
        bg(g, "pump", z, 860, 560)
        X = 960 - 95 * lt
        N.fig(g, rp(TA, turn=-.35, gx=-.3 + .9 * S1(lt, 1.8), gy=.5 - .5 * S1(lt, 1.8), mood="worry"), X, 480, .52, t, shadow=.4, held=lambda c: None, **gait(lt * 4.2, .7), **NIGHT)
        k = pop(lt, 1.0)
        if k > .1:
            with g.at(1500, 480, k):
                rr(g.c, -170, -190, 340, 380, 30, (.03, .05, .08, .85))
                bear(g.c, 0, 30, 1.0)
                g.text("?", 118, -110, 130, "kanit", hx("#ffd27a"))
        rain(g, t, .9, 140)
        hud(g, 5, 5)
    run(g, t, L, [a, two(b1, b2, .6), c_, d_, e, f, h, i])


# ================================================================ คืนที่ 6: วิทยุ
def notes(g, t, x, y, col=(1, .85, .5), dx=1):
    for i in range(6):
        u = (t * .28 + i / 6) % 1
        X, Y = x + dx * 420 * u, y - 120 * u + 34 * math.sin(u * 7 + i)
        a = .8 * math.sin(math.pi * u)
        c = g.c
        ell(c, X, Y, 13, 10, (*col, a))
        rr(c, X + 9, Y - 50, 4, 50, 1, (*col, a))
        rr(c, X + 9, Y - 50, 20, 7, 3, (*col, a))


def radio(g, t, L, d):
    def a(g, t, lt, D):          # มุมต่ำ: วิทยุบนชั้นสูง ไฟติดเอง
        z = 2.0 + .2 * u_(lt)
        bg(g, "room_x", z, 640, 330, rot=-3)
        f = 1 if lt > 1.6 else (.6 if lt % .4 < .14 and lt > .9 else 0)
        c = g.c
        if f < 1:
            c.set_source_rgba(.01, .02, .05, .5 * (1 - f))
            c.paint()
        beam(g, CX + (495 - 640) * z, CY + (180 - 330) * z, 420, (1, .8, .4), .55 * f)
        N.fig(g, rp(TA, turn=-.4, gx=-.6, gy=-.7, mood="shock"), 1330, 560, 1.25, t, head=.92, squash=1.1, tilt=-6, **REST, **dict(NIGHT, tint=(.6, .7, .88)))
        if f:
            notes(g, t, 900, 260, dx=.8)
        hud(g, 6, 5)

    def b(g, t, lt, D):          # ใกล้มาก: เอียงหูฟัง
        bg(g, "room_x", 1.8 + .05 * lt, 700, 400, True, .25)
        N.fig(g, rp(TA, turn=-.5, gx=-.7, gy=-.3, mood="worry", blink=max(0, 1 - abs(lt - 2.2) / .3)), 1080, 480, 3.0 + .06 * lt, t, body=False, l="hide", r="hide", tilt=-7, rk=.9, **dict(NIGHT, warm=(1, .8, .5)))
        notes(g, t, 180, 420)
        beam(g, 0, 400, 900, (1, .8, .45), .35)
        hud(g, 6, 5)

    def c_(g, t, lt, D):         # ครึ่งตัว + ความทรงจำเด็กกำลังพูดใส่โทรศัพท์
        bg(g, "room_x", 1.35, 720, 470, True, .2)
        N.fig(g, rp(TA, turn=.3, gx=.3, gy=.3, mood="sad"), 540, 400, 1.3, t, l=(-24, 336), r=(40, 322), hl="grip", hr="grip", tilt=4, held=lambda c: bear(c, 8, 330, .55), **dict(NIGHT, warm=(1, .8, .5)))
        k = S1(lt, .2, .9)
        c = g.c
        with g.alpha(k):
            c.save()
            c.arc(1360, 480, 330, 0, 7)
            c.set_source_rgba(1, .84, .5, .9)
            c.fill()
            c.arc(1360, 480, 318, 0, 7)
            c.clip()
            bg(g, "gate", 1.2, 900, 600, True)
            q = (104, 74)
            N.fig(g, rp(GIRL, turn=.1, gx=.1, mood="smile"), 1350, 440, 1.0, t, talk=.4 < lt < D - .4, l=(-20, 300), r=q, hr="grip", hl="rest", seed=1, tilt=3, held=lambda c: K.phone(c, q[0] + 8, q[1] - 34, .82, .12, True), **GOLD)
            c.restore()
        beam(g, 1360, 480, 460, (1, .85, .5), .25 * k)
        clue(g, lt, 5, 1360, 830, 1.8)
        hud(g, 6, 6 if lt > 1.8 else 5, lt, 1.8)

    e_ = ecu(rp(TA, mood="sad"), "room_x", (1, .8, .45), (-.4, 0), 0, tears=1)

    def d_(g, t, lt, D):         # ใกล้มาก: นิ่งงัน น้ำตาคลอ
        e_(g, t, lt, D)
        hud(g, 6, 6)
    run(g, t, L, [a, b, c_, d_])


# ================================================================ ไฟดับ ลุงปรากฏตัว
def fog(g, t, y=820, k=1.0, col=(.6, 1, .8)):
    for i in range(12):
        X = (i * 211 + t * (16 + 5 * (i % 3))) % 2300 - 190
        R = 260 + 60 * (i % 3)
        g.c.save()
        g.c.translate(X, y + 34 * math.sin(i * 2.1))
        g.c.scale(1, .32)
        ell(g.c, 0, 0, R, R, rg(0, 0, 10, R, (0, (*col, .17 * k)), (1, (*col, 0))))
        g.c.restore()


def dark(g, t, L, d):
    def a(g, t, lt, D):          # ไกลมาก: ไฟดับพรึบ
        z = 1.05 + .06 * u_(lt)
        off = lt > .75 and not .95 < lt < 1.05
        bg(g, "pump_off" if off else "pump", z, 960, 560)
        N.fig(g, rp(TA, mood="shock", turn=.3, gx=.5), CX - 300 * z, 632, .34 * z, t, l=(-100, 330), r=(100, 330), shadow=.4, **(dict(GDARK, tint=(.5, .7, .62)) if off else NIGHT))
        fog(g, t, 850, 1 if off else 0)
        hud(g, 6, 6)

    def b(g, t, lt, D):          # มุมต่ำ ระดับพื้น: เงายาวทาบมาก่อน แล้วร่างเดินออกจากมุมมืด
        z = 1.45 + .06 * u_(lt)
        bg(g, "pump_off", z, 1080, 600, dim=.1)
        k = u_(lt, max(D, 3))
        c = g.c
        X = 1560 - 250 * e_io(k)
        c.save()                 # เงาทอดบนพื้นไปหาต้า
        c.translate(X - 40, 905)
        c.transform(__import__("cairo").Matrix(.7, 0, 1.15, -.11, 0, 0))
        shadow_man(c, 0, -330, 1.0, .8, 1.0)
        c.restore()
        N.fig(g, rp(SHADE, turn=-.35, gx=-.4), X, 360, .64, t, shadow=.5, alpha=S1(lt, .1, .9), tint=(.2, .32, .28), rk=1.7, warm=(.4, 1, .65), cool=(.4, 1, .65), **gait(lt * 3, .5))
        N.fig(g, rp(TA, turn=.4, gx=.7, mood="shock"), 400, 380, .62, t, shadow=.4, l=(-90, 340), r=(90, 330), **dict(GDARK, tint=(.5, .7, .62)))
        fog(g, t, 900)
        hud(g, 6, 6)

    def c_(g, t, lt, D):         # ข้ามไหล่ลุง: ต้าตัวแข็งพิงกำแพง
        bg(g, "pump_off", 1.6 + .06 * u_(lt), 620, 560, True, .1)
        j = 2.2 * math.sin(t * 46)
        N.fig(g, rp(TA, turn=.25, gx=.5, mood="shock"), 760 + j, 410, 1.2, t, l=(-104, 350), r=(96, 340), hl="open", hr="open", lean=-4, **GREEN)
        N.ots(g, SHADE, 1500 - 30 * u_(lt), 660, 1.75, t, l="hide", r="hide", tint=(.12, .2, .18), rk=1.6, warm=(.4, 1, .65), cool=(.4, 1, .65))
        hud(g, 6, 6)

    def d_(g, t, lt, D):         # เต็มตัว: ลุงหยุดหน้าตู้
        z = 1.25 + .06 * u_(lt)
        bg(g, "pump_off", z, 960, 560)
        X = 1450 - 190 * (1 - (1 - u_(lt, 1.7)) ** 2)
        G = gait(lt * 4, max(0, .6 - lt * .36)) if lt < 1.7 else dict(REST)
        N.fig(g, rp(SHADE, turn=-.4), X, 470, .52, t, shadow=.5, tint=(.24, .4, .34), rk=1.6, warm=(.4, 1, .65), cool=(.4, 1, .65), **G)
        N.fig(g, rp(TA, turn=.4, gx=.7, mood="worry"), 520, 470, .52, t, shadow=.4, l=(-90, 340), r=(84, 330), **dict(GDARK, tint=(.5, .72, .64)))
        fog(g, t, 850)
        hud(g, 6, 6)

    def e(g, t, lt, D):          # มุมต่ำ: ลุงเปิดฮู้ด เผยใบหน้าใจดี
        bg(g, "pump_off", 1.7, 960, 400, True, .1, rot=2)
        k = S1(lt, .5, 1.0)
        h = lt > 1.0
        w = rp(UNCLE, turn=-.2, gx=-.4, gy=.2) if h else rp(SHADE, turn=-.2)
        r = move(lt, (0, 118, 440), (1.2, 104, 70), (1.5, 108, 90), (2.9, 118, 440))
        l_ = (-r[0], r[1])
        N.fig(g, w, 1000, 450, 1.4, t, head=.92, squash=1.1, l=l_, r=r, hl="grip", hr="grip", talk=h and lt < D - .4, tilt=2, seed=2, **dict(GREEN, tint=(.3 + .36 * k, .42 + .46 * k, .38 + .42 * k)))
        fog(g, t, 940)
        tagc(g, lt - .9, "ลุงคนเก่า", "คนเฝ้ากะดึกก่อนต้า")
        hud(g, 6, 6)

    e_ = ecu(rp(TA, mood="worry"), "pump_off", (.4, 1, .65), (.3, .5), -.1, GREEN, tears=.8)

    def f(g, t, lt, D):          # ใกล้มากแล้วตัดครึ่งตัว: กลั้นใจถาม
        if lt < D * .45:
            e_(g, t, lt, D)
        else:
            bg(g, "pump_off", 1.6, 700, 520, True)
            N.fig(g, rp(TA, turn=.4, gx=.6, mood="sad"), 880, 410, 1.36, t, l=(-60, 330), r=move(lt - D * .45, (0, 40, 330), (.8, 178, 270), (5, 184, 266)), hr="grip", talk=lt < D - .3, tilt=2, held=lambda c: bear(c, 184, 336, .42) if lt - D * .45 > .8 else None, **GREEN)
            fog(g, t, 940)
        hud(g, 6, 6)
    run(g, t, L, [a, b, c_, d_, e, f])


# ================================================================ เฉลย
def logbook(c, x, y, k=1.0, rot=0.0, fp=1.0):
    """สมุดกะดึกเปิดอยู่ หน้าขวามีรอยนิ้วมือหมึก"""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    rr(c, -236, -152, 472, 312, 14, hx("#5a2f22"))
    for sx in (-1, 1):
        rr(c, -222 if sx < 0 else 4, -140, 218, 284, 6, lg(-222 if sx < 0 else 4, 0, -4 if sx < 0 else 222, 0, (0, hx("#fff3d2")), (1, hx("#dcc796"))))
        for i in range(8):
            rr(c, (-204 if sx < 0 else 22), -112 + i * 31, 150 - (i * 47) % 60 if sx < 0 or i > 4 else 60, 5, 2, hx("#8a7a5c"))
    for i, (px, py) in enumerate(((120, -60), (166, -20), (112, 6))):
        c.save()
        c.translate(px, py)
        for q in range(5):
            c.save()
            c.scale(1, 1.35)
            c.arc(0, 0, 4 + q * 4.4, .3 * q, 5.6 + .2 * q)
            c.restore()
            c.set_source_rgba(.08, .07, .14, .85 * fp)
            c.set_line_width(3)
            c.stroke()
        c.restore()
    c.restore()


UG = dict(GREEN, tint=(.72, .92, .84))
SOL = [(), (2, 6), (2, 6), (2, 3, 6), (2, 3, 4, 6), (1, 2, 3, 4, 6), (1, 2, 3, 4, 6), (1, 2, 3, 4, 6), (1, 2, 3, 4, 5, 6), (0, 1, 2, 3, 4, 5, 6)]


def flash(g, lt, a=.5, d=.35):
    if lt < d:
        g.c.set_source_rgba(1, .95, .8, a * (1 - lt / d))
        g.c.paint()


def truth(g, t, L, d):
    def a(g, t, lt, D):          # ครึ่งตัว: ลุงเปิดสมุด เทียบรอยกับแบงก์
        bg(g, "pump_off", 1.5, 900, 520, True, .1)
        N.fig(g, rp(UNCLE, turn=.25, gx=.4, gy=.7), 560, 400, 1.32, t, l=(-104, 316), r=(132, 306), hl="grip", hr="grip", tilt=4, seed=2, held=lambda c: logbook(c, 14, 290, .5), **UG)
        k = pop(lt, .8)
        if k > .1:
            with g.at(1390, 380, k):
                logbook(g.c, 0, 0, 1.25)
        q = pop(lt, 1.9)
        if q > .1:
            note20(g.c, 1390, 720, 1.05 * q, -.05, 1)
        clue(g, lt, 6, 245, 210, 2.6)
        hud(g, 6, 7 if lt > 2.6 else 6, lt, 2.6)

    def b(g, t, lt, D):          # สองคน คนละฝั่งตู้: รอยหมึก = ของลุง
        bg(g, "pump_off", 1.5, 980, 540, True)
        big_kiosk(g, 960, 1190, 1.75, "off", t=t)
        l_ = move(lt, (.5, -118, 450), (1.4, -110, 200), (3.0, -110, 200), (3.9, -40, 320), (6, -40, 320))
        N.fig(g, rp(TA, turn=.4, gx=.7, mood="worry"), 480, 420, 1.2, t, l=(-118, 450), r=(40, 330), hr="grip", held=lambda c: bear(c, 40, 400, .42), **GREEN)
        N.fig(g, rp(UNCLE, turn=-.35, gx=-.6), 1440, 420, 1.22, t, l=l_, r=(118, 450), hl="open", talk=lt < D - .3, seed=2, **UG)
        if 1.2 < lt < 3.6:       # ปลายนิ้วเปื้อนหมึก
            for i in range(3):
                ell(g.c, 1440 + (l_[0] - 14 + i * 13) * 1.22, 420 + (l_[1] - 44 + abs(i - 1) * 6) * 1.22, 7, 9, (.07, .06, .12, .85))
        clue(g, lt, 2, 960, 220, 2.4, True)
        fog(g, t, 940)
        hud(g, 6, 7, lt, None, SOL[1] if lt > 2.4 else ())

    def b2(g, t, lt, D):         # ภาพความหลัง: ห้องพัก เก้าอี้ว่าง เสื้อกันฝนแขวนนิ่ง
        z = 1.2 + .1 * u_(lt, 6)
        bg(g, "room_x", z, 900, 520, dim=.08)
        w = S1(lt, .2, 1)
        with g.alpha(.92 * w):
            N.fig(g, rp(UNCLE, turn=-.1, gx=0, gy=.2, blink=1 if .8 < lt < 2.4 else 0), 960, 400, .86, t, l=(-44, 350), r=(44, 356), talk=lt < D - .3, tilt=5 * (1 - S1(lt, 2.4)), seed=2, **dict(NIGHT, tint=(.8, .92, 1), warm=(1, .85, .5)))
        g.c.set_source_surface(S.get("room_x"))
        c = g.c                  # เคาน์เตอร์บังครึ่งล่าง (ลุงนั่งหลังเคาน์เตอร์)
        c.save()
        c.translate(CX, CY)
        c.scale(z, z)
        c.translate(-900, -520)
        c.set_source_surface(S.get("room_x"))
        c.rectangle(-200, 690, 2400, 500)
        c.fill()
        c.restore()
        dust(g, t, (.8, .95, 1), .7)
        hud(g, 6, 7, lt, None, SOL[2])

    def c_(g, t, lt, D):         # ข้ามไหล่ต้า: ลุงชี้ปุ่ม 0
        bg(g, "pump_off", 1.6, 1000, 520, True, .1)
        k = 2.3
        big_kiosk(g, 1290, 1290, k, "off", t=t)
        kx, ky = 1290 - 49 * k, 1290 - 345 * k
        beam(g, kx, ky, 150, (1, .8, .3), .5 + .3 * math.sin(t * 5))
        g.text("0", kx, ky, 34, "kanit", hx("#7a2a1a"))
        s, X, Y = 1.18, 850, 420
        r = move(lt, (.2, 118, 440), (1.2, (kx - X) / s - 46, (ky - Y) / s + 44), (8, (kx - X) / s - 46, (ky - Y) / s + 44))
        N.fig(g, rp(UNCLE, turn=.3, gx=.5, gy=.1), X, Y, s, t, l=(-118, 450), r=r, hr="point", talk=lt < D - .3, seed=2, **UG)
        N.ots(g, TA, 300, 690, 1.5, t, l="hide", r="hide", **GDARK)
        clue(g, lt, 3, 1620, 800, 2.6, True)
        hud(g, 6, 7, lt, None, SOL[3] if lt > 2.6 else SOL[2])

    def d_(g, t, lt, D):         # 2 คนระดับสายตา: ลุงวางพวงกุญแจในมือต้า
        z = 1.55 + .06 * u_(lt)
        bg(g, "pump_off", z, 900, 540, True, .1)
        k = S1(lt, .6, 1.4)
        sc = 1.12
        Xt, Xu, Y = 600, 1300, 400
        Px, Py = 948, 742        # จุดรับของ (จอ)
        q = move(lt, (.3, 118, 440), (1.4, (Px - 34 - Xt) / sc, (Py - Y) / sc), (9, (Px - 34 - Xt) / sc, (Py - Y) / sc))
        ux = 1180 + (Px + 20 - 1180) * k
        uy = 700 - 60 * math.sin(math.pi * k) + (Py - 92 - 700) * k
        p = ((ux - Xu) / sc, (uy - Y) / sc)
        N.fig(g, rp(TA, turn=.4, gx=.6, gy=.5, mood="sad"), Xt, Y, sc, t, l=(-118, 452), r=q, hr="open", **GREEN)
        N.fig(g, rp(UNCLE, turn=-.35, gx=-.5, gy=.4), Xu, Y, sc, t, l=p, r=(118, 452), hl="grip", talk=lt < D - .3, seed=2, held=lambda c: bear(c, p[0], p[1] + 68, .52), **UG)
        beam(g, Px, Py, 300, (1, .85, .5), .5 * k)
        clue(g, lt, 4, 970, 250, 2.4, True)
        hud(g, 6, 7, lt, None, SOL[4] if lt > 2.4 else SOL[3])

    def e(g, t, lt, D):          # ไกล: ย้อนภาพคนขับหลับในรถ ซอยยามเช้า
        k = S1(lt, D * .45, .8)
        bg(g, "pump_n", 1.7, 1330, 560, True)
        with g.alpha(k):
            bg(g, "pump_d", 1.7, 1330, 560, True)
        car(g.c, 960, 860, 1.7, hx("#eef1f5"), 0)
        c = g.c                  # คนขับหลับในกระจกหน้า
        c.save()
        path(c, [(960 - 44, 860 - 340), (960 + 95, 860 - 340, 960 + 153, 860 - 309, 960 + 224, 860 - 231), (960 - 44, 860 - 231)])
        c.close_path()
        c.clip()
        N.fig(g, rp(CUST, fem=False, cut="short", hair=hx("#2a2526"), skin=hx("#e8b78f"), mole=False, wide=1.02, jaw=.66, lip=hx("#b0605a"), blink=1, turn=.3, mood="smile"), 1005, 588, .46, t, l="hide", r="hide", tilt=16, **(WARM if k > .5 else NIGHT))
        c.restore()
        for i in range(3):
            u = (t * .35 + i / 3) % 1
            g.text("z", 1090 + 90 * u, 510 - 190 * u, 50 + 40 * u, "kanit", (1, 1, 1, 1), a=math.sin(math.pi * u), stroke=5, stroke_color=(.05, .08, .12, .6))
        clue(g, lt, 1, 430, 260, 2.4, True)
        hud(g, 6, 7, lt, None, SOL[5] if lt > 2.4 else SOL[4])

    def f(g, t, lt, D):          # เต็ม→ครึ่งตัว: เช็ดน้ำตาด้วยแขนเสื้อ
        bg(g, "pump_off", 1.5 + .06 * u_(lt), 800, 520, True)
        r = move(lt, (.9, 60, 330), (1.8, 46, 64), (2.5, 62, 58), (3.2, 46, 64), (4.2, 60, 330))
        N.fig(g, rp(TA, turn=.1, gx=.2, gy=.4, mood="sad"), 960, 400, 1.42, t, l=(-40, 290), r=r, hl="grip", tilt=5, held=lambda c: bear(c, -40, 348, .42), **dict(GREEN, tint=(.72, .86, .78)))
        if lt < 1.8 or lt > 3.4:
            tear(g, 960, 408, 1.42, t, 1.2)
        beam(g, 1500, 500, 800, (1, .85, .5), .2 * u_(lt, 3))
        hud(g, 6, 7, lt, None, SOL[6])

    def h(g, t, lt, D):          # ภาพย้อน: เด็กยื่นขนมให้ลุงใต้ร่มหลังคา ฝนตก
        z = 1.3 + .05 * u_(lt)
        bg(g, "pump_d", z, 760, 525)
        r = move(lt, (.3, 100, 420), (1.3, 196, 150), (5, 196, 150))
        N.fig(g, rp(rp(N.LIVE) if hasattr(N, "LIVE") else UNCLE, turn=-.35, gx=-.6, gy=.7, mood="smile"), 1150, 440, .62, t, l=move(lt, (.8, -118, 440), (1.9, -210, 400), (5, -210, 400)), r=(118, 454), hl="open", tilt=-4, lean=-3, seed=2, shadow=.25, **GOLD)
        N.fig(g, rp(GIRL, turn=.35, gx=.5, gy=-.6, mood="smile"), 800, 590, .5, t, l=(-116, 440), r=r, hr="grip", seed=1, shadow=.25, talk=1.2 < lt < 2.6,
              held=lambda c: (rr(c, r[0] - 30, r[1] - 62, 76, 70, 8, hx("#ff8fb4")), rr(c, r[0] - 24, r[1] - 42, 64, 26, 4, hx("#fff3d8"))), **GOLD)
        if lt > .9:
            g.text("ห่อละ 1 บาท", 1590, 420, 60, "kanit", (1, 1, 1, 1), a=S1(lt, 1.6), stroke=6, stroke_color=(.3, .14, .05, .75))
        rain(g, t, .7, 110)
        g.c.set_source_rgba(1, .9, .68, .12)
        g.c.paint()
        flash(g, lt)
        hud(g, "2 ปีก่อน", 7, lt, None, SOL[7])

    def i(g, t, lt, D):          # มุมต่ำ: ลุงยิ้มอุ่น / วิทยุลอยเป็นเสียง
        bg(g, "pump_off", 1.6, 1000, 440, True, 0, rot=-2)
        beam(g, 960, 300, 1000, (1, .82, .45), .3 + .12 * u_(lt, 4))
        N.fig(g, rp(UNCLE, turn=-.15, gx=-.3, gy=.2), 960, 450, 1.42, t, head=.93, squash=1.08, l=move(lt, (.8, -118, 450), (1.7, -30, 270), (6, -30, 270)), r=(118, 450), hl="rest", talk=lt < D - .3, tilt=3, seed=2, **dict(UG, warm=(1, .85, .5), tint=(.9, .95, .88)))
        notes(g, t, 1240, 520, dx=1)
        clue(g, lt, 5, 420, 260, 2.4, True)
        hud(g, 6, 7, lt, None, SOL[8] if lt > 2.4 else SOL[7])

    def j(g, t, lt, D):          # ครึ่งตัว: ลุงตากฝนหยอดเหรียญคืนทีละบาท (มอนทาจ) + ใกล้เหรียญ
        if lt < D * .55:
            bg(g, "pump", 1.45, 1000, 540, True)
            big_kiosk(g, 1290, 1200, 1.9, t=t)
            n = min(5, int(lt / max(D * .55 / 5, .2)) + 1)
            r = move(lt, (0, 200, 170), (.7, 262, 120), (1.4, 200, 170), (2.1, 262, 120), (2.8, 200, 170), (3.5, 262, 120), (4.2, 200, 170))
            N.fig(g, rp(UNCLE, turn=.4, gx=.6), 780, 420, 1.25, t, l=(-118, 450), r=r, hr="grip", seed=2, held=lambda c: coin(c, r[0] + 22, r[1] - 22, 15), **dict(NIGHT, tint=(.8, .9, .95)))
            rain(g, t, 1.4, 220)
            for q in range(5):
                k = 1 if q < n else 0
                ell(g.c, 150 + q * 84, 300, 34, 34, (.02, .05, .08, .6))
                if k:
                    coin(g.c, 150 + q * 84, 300, 30)
            g.text(f"คืนที่ {n}", 320, 390, 48, "kanit", hx("#ffd27a"), stroke=6, stroke_color=(.02, .04, .07, .8))
        else:
            q = lt - D * .55
            bg(g, "pump", 1.8, 960, 560, True, .35)
            beam(g, 960, 500, 700, (1, .88, .5), .5)
            coin(g.c, 960, 480, 170 + 6 * q)
            g.text("1", 960, 480, 180, "kanit", hx("#6a7386"))
            for z in range(3):
                u = (q * .7 + z / 3) % 1
                ell(g.c, 900 + z * 60, 660 + 220 * u * u, 7, 10, (.85, .97, 1, .9 * (1 - u)))
            clue(g, q, 0, 1530, 480, .5, True)
        hud(g, 6, 7, lt, None, SOL[9] if lt > D * .55 + .5 else SOL[8])
    run(g, t, L, [a, b, b2, c_, d_, e, f, h, i, j])


ALLS = tuple(range(7))


def bye(g, t, L, d):
    def a(g, t, lt, D):          # ลุงเลือนหายกลายเป็นละอองแสง ต้ายกมือไหว้
        z = 1.25 - .07 * u_(lt, 5)
        bg(g, "pump_off", z, 960, 560)
        k = S1(lt, D * .4, D * .5)
        if k < .97:
            N.fig(g, rp(UNCLE, turn=-.3, gx=-.5), 1240, 460, .56, t, alpha=1 - k, l=(-118, 450), r=move(lt, (.6, 118, 450), (1.3, 170, 120), (1.7, 186, 110), (2.1, 158, 114), (2.5, 180, 112), (4, 176, 114)), hr="open", seed=2, **dict(UG, warm=(1, .9, .6)))
        c = g.c
        for i in range(46):
            u = max(0, min(1, k * 1.5 - (i % 9) * .05))
            if 0 < u < 1:
                X = 1240 + ((i * 53) % 150 - 75) + 90 * u * math.sin(i)
                Y = 420 + (i * 37) % 430 - 330 * u
                ell(c, X, Y, 5, 5, (1, .93, .65, .9 * math.sin(math.pi * u)))
        N.fig(g, rp(TA, turn=.4, gx=.6, gy=.2 + .5 * S1(lt, 1.6), mood="sad"), 620, 470, .54, t, l=move(lt, (.9, -100, 430), (1.7, -14, 214), (9, -14, 214)), r=move(lt, (.9, 100, 430), (1.7, 14, 214), (9, 14, 214)), tilt=9 * S1(lt, 1.6), shadow=.4, **dict(GDARK, tint=(.62, .8, .72)))
        fog(g, t, 850, 1.7, (.85, 1, .95))
        hud(g, 6, 7, 9, None, ALLS)

    def b1(g, t, lt, D):
        bg(g, "pump_off", 1.8, 960, 520, True, .2)
        k = 5.2
        big_kiosk(g, 1330, 2360, k, "off", t=t)
        p = S1(lt, .4, .7)
        kx, ky = 1330 - 49 * k, 2360 - 345 * k
        beam(g, kx, ky, 300, (1, .82, .35), .5)
        g.text("0", kx, ky, 66, "kanit", hx("#7a2a1a"))
        N.arm_over(g, TA, (300, 1000), (560, 900), (kx - 150 + 78 * p, ky + 120 - 54 * p), 2.6, "point", -2.35, 1, **GREEN)
        hud(g, 6, 7, 9, None, ALLS)

    def b2(g, t, lt, D):         # ไกลมาก: ปั๊มสว่างรับเช้า
        z = 1.2 - .14 * u_(lt)
        bg(g, "pump_d", z, 960, 560)
        N.fig(g, rp(TA, turn=.2, gx=.3, gy=-.4, mood="smile"), CX - 290 * z, 632, .34 * z, t, shadow=.3, **REST, **SUN)
        dust(g, t)
        flash(g, lt, .75, .6)
        hud(g, 6, 7, 9, None, ALLS)

    def c_(g, t, lt, D):         # มุมสูงเฉียง: กำพวงกุญแจแนบอก
        bg(g, "pump_d", 1.6 + .06 * u_(lt), 800, 560, True)
        k = S1(lt, .3, 1.1)
        y = 400 - 150 * k
        N.fig(g, rp(TA, gy=.5, mood="smile", blink=S1(lt, 1.5, .4)), 960, 400, 1.4, t, head=1.06, squash=.95, l=(-34, y + 14), r=(34, y), tilt=6 * k, held=lambda c: bear(c, 0, y + 20, .55), **SUN)
        beam(g, 960, 760, 420, (1, .88, .5), .4 * k)
        dust(g, t)
        hud(g, "เช้าแล้ว", 7, 9, None, ALLS)
    run(g, t, L, [a, two(b1, b2, .42), c_])


# ================================================================ บ้านลูก
def house_hug(g, t, lt, z=1.0, talk=False, girl=None):
    """พ่อย่อตัวกอดลูก (ท่าเดียวกับสตอรี่บอร์ดที่เจ้าของช่องอนุมัติ)"""
    b = 3 * math.sin(t * 1.7)
    c = g.c
    c.save()
    c.translate(CX, CY)
    c.scale(z, z)
    c.translate(-1000 * (z > 1) - CX * (z <= 1), -(560 if z > 1 else CY))
    N.fig(g, rp(TA0, turn=.35, blink=1, mood="smile"), 900, 395 + b, .72, t, feet=((-60, 850), (56, 850)), lean=7, tilt=10, l=(-124, 452), r="hide", talk=talk, shadow=.25, **SUN)
    N.arm_over(g, TA0, (948, 545 + b), (1050, 610 + b), (1092, 692 + b), .72, "rest", .7, 1, **SUN)
    N.fig(g, rp(GIRL, turn=-.4, blink=1, mood="smile"), 1010, 600 + b, .5, t, l=(-190, 190), r=(-40, 330), hl="rest", tilt=-9, lean=-5, shadow=.25, seed=1, **SUN)
    N.C._paint(g, lambda c: N.C.hand(c, 1070, 700 + b, .75, "rest", TA.skin, 1, .72), (1, .88, .6), (1, .8, .5), (1, .97, .92), 1, 1, None)
    c.restore()


def home(g, t, L, d):
    H_ = lambda: hud(g, "เช้าแล้ว", 7, 9, None, ALLS)

    def a(g, t, lt, D):          # วางหมวก+ป้ายชื่อ แล้วขับรถออก
        if lt < D * .48:
            bg(g, "room", 1.3, 700, 540, True)
            q = S1(lt, .4, 1.0)
            y = 230 + 56 * q
            N.fig(g, rp(TA0, turn=.2, gx=.3, gy=.7 - .6 * q, mood="smile"), 860, 400, 1.36, t, l=(-60, y), r=(60, y), hl="grip", hr="grip", tilt=3, held=lambda c: (ell(c, 0, y - 8, 78, 46, lg(0, y - 50, 0, y + 30, (0, hx("#3f8fd0")), (1, hx("#1f4f80")))), ell(c, 0, y + 22, 84, 16, hx("#17406a")), ell(c, 0, y - 12, 18, 15, hx("#fff6dc")), ell(c, 0, y - 11, 7, 10, hx("#e8693a"))), **SUN)
            dust(g, t)
        else:
            q = lt - D * .48
            z = 1.12
            c = g.c
            c.set_source(lg(0, 0, 0, 760, (0, hx("#7fb2e0")), (.7, hx("#ffd9a8")), (1, hx("#fff0c8"))))
            c.paint()
            ell(c, 1420, 330, 90, 90, (1, .97, .85, 1))
            for j, (sp, yy, col, hh) in enumerate(((40, 640, "#a9c2b4", 130), (120, 720, "#7fa97a", 100))):
                for i in range(12):
                    X = (i * 230 - q * sp * 2) % 2760 - 300
                    ell(c, X, yy, 190, hh, hx(col))
            c.rectangle(0, 730, W, 350)
            c.set_source(lg(0, 730, 0, H, (0, hx("#8f8f98")), (1, hx("#4a4a55"))))
            c.fill()
            for i in range(9):
                rr(c, (i * 300 - q * 900) % 2700 - 300, 958, 170, 14, 5, (1, .97, .85, .9))
            beam(g, 1420, 330, 700, (1, .9, .6), .5)
            car(c, 860 + 90 * u_(q, 3), 912 + 3 * math.sin(q * 21), 1.5, hx("#4f9fc4"), q)
            c.save()
            X = 860 + 90 * u_(q, 3)
            path(c, [(X - 39, 912 - 300), (X + 84, 912 - 300, X + 135, 912 - 273, X + 198, 912 - 204), (X - 39, 912 - 204)])
            c.close_path()
            c.clip()
            N.fig(g, rp(TA0, turn=.5, gx=.7, mood="smile"), X + 45, 912 - 244, .4, t, l="hide", r="hide", **SUN)
            c.restore()
        H_()

    def b(g, t, lt, D):          # วิ่งเข้าหา -> กอด
        bg(g, "gate", 1.12 + (.08 * S1(lt, 1.3, 2)), 1000, 560)
        if lt < 1.15:
            k = u_(lt, 1.15)
            N.fig(g, rp(TA0, turn=.35, mood="smile", gx=.6), 880, 420, .66, t, l=(-150, 330), r=(190, 330), hl="open", hr="open", lean=5 * k, shadow=.25, **SUN)
            G = gait(lt * 13, 1)
            G.update(l=(-170, 210), r=(120, 230))
            N.fig(g, rp(GIRL, turn=-.4, gx=-.6, mood="smile"), 1560 - 460 * k, 600, .5, t, lean=-6, talk=True, hl="open", hr="open", shadow=.25, seed=1, **G, **SUN)
        else:
            house_hug(g, t, lt)
            flash(g, lt - 1.15, .35, .3)
        dust(g, t)
        H_()

    def c_(g, t, lt, D):         # มุมต่ำ: ลูกเงยหน้ายิ้มมองพ่อ
        bg(g, "gate", 1.6 + .05 * u_(lt), 900, 470, True, rot=-2)
        N.fig(g, rp(GIRL, turn=-.3, gx=-.5, gy=-.6, mood="smile"), 1160, 400, 1.3, t, talk=lt < D - .8, l=(-60, 330), r=move(lt, (1.2, 112, 440), (2.0, 50, 300), (9, 50, 300)), tilt=-5, seed=1, **SUN)
        N.ots(g, rp(TA0), 460, 600, 1.7, t, l="hide", r="hide", tint=(.85, .74, .66), warm=(1, .88, .6), cool=(1, .8, .5))
        dust(g, t)
        H_()

    def d_(g, t, lt, D):         # สองคน ใกล้: พ่อก้มกระซิบ น้ำตาคลอยิ้ม
        bg(g, "gate", 1.7, 760, 520, True)
        q = move(lt, (.2, 118, 440), (1.2, 170, 330), (9, 170, 330))
        N.fig(g, rp(TA0, turn=.35, gx=.5, gy=.7, mood="smile"), 720, 390, 1.36, t, l=(-118, 450), r=q, talk=.6 < lt < D - .4, tilt=9, lean=4, **SUN)
        tear(g, 720 + 6, 402, 1.36, t, .7)
        N.fig(g, rp(GIRL, turn=-.35, gx=-.5, gy=-.6, mood="smile", blink=1 if lt > 2.2 else 0), 1160, 620, 1.05, t, l=(-60, 320), r=(60, 324), tilt=-5, seed=1, **SUN)
        dust(g, t)
        H_()

    def e(g, t, lt, D):          # เต็มตัว: จูงมือเดินเข้าบ้าน แสงเช้า
        z = 1.25 - .1 * u_(lt, 6)
        bg(g, "gate", z, 1050, 560)
        X = 760 + 34 * lt
        G1, G2 = gait(lt * 3.6, .5), gait(lt * 4.8, .5)
        G1["r"], G2["l"] = (178, 412), (-198, 250)
        N.fig(g, rp(TA0, turn=.35, gx=.6, gy=.5, mood="smile"), X, 430, .6, t, shadow=.25, **G1, **SUN)
        N.fig(g, rp(GIRL, turn=-.1, gx=-.5, gy=-.6, mood="smile"), X + 190, 575 - 2, .42, t, shadow=.25, seed=1, **G2, **SUN)
        beam(g, 960, 200, 1000, (1, .9, .6), .25 + .1 * u_(lt, 4))
        dust(g, t)
        H_()
    run(g, t, L, [a, b, c_, d_, e])


# ================================================================ ทิ้งปม
def cliff(g, t, L, d):
    def schoolbag(c, x, y, k):
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.set_line_width(12)
        c.set_source_rgba(*hx("#2c4f80"))
        c.arc(0, -96, 26, 3.14, 6.28)
        c.stroke()
        rr(c, -88, -100, 176, 200, 40, lg(0, -100, 0, 100, (0, hx("#6fa2dc")), (1, hx("#2f5590"))))
        rr(c, -62, 0, 124, 78, 18, hx("#4f80bc"))
        c.restore()
        bear(c, x + 74 * k, y + 74 * k, .4 * k)

    def a(g, t, lt, D):          # ไกลมาก: ห้องครัวมืด ลูกหยิบเหรียญจากกระเป๋า
        z = 1.0 + .22 * u_(lt, max(D * .55, 3))
        bg(g, "kitchen", z, 960, 560)
        sx = lambda x: CX + (x - 960) * z
        sy = lambda y: CY + (y - 560) * z
        N.fig(g, rp(GIRL, turn=.3, gx=.5, gy=.5, mood="worry"), sx(800), sy(540), .36 * z, t, l=(-90, 380), r=(170, 345), hr="open", seed=1, **dict(NIGHT, tint=(.6, .8, .88)))
        c = g.c                  # โต๊ะบังครึ่งล่าง
        c.save()
        c.translate(CX, CY)
        c.scale(z, z)
        c.translate(-960, -560)
        c.set_source_surface(S.get("kitchen"))
        c.rectangle(640, 700, 660, 32)
        c.fill()
        c.restore()
        schoolbag(c, sx(1010), sy(640), .6 * z)
        beam(g, sx(890), sy(690), 200, (.7, 1, .95), .5 * S1(lt, 1.2))
        coin(c, sx(884), sy(690), 9 * z)
        hud(g, "คืนถัดมา", 7, 9, None, ALLS)

    def b(g, t, lt, D):          # ใกล้: เหรียญเปียกบนโต๊ะ เงาเสื้อกันฝนพาดผ่าน
        bg(g, "kitchen", 1.9, 970, 420, True, .35)
        c = g.c
        rr(c, -60, 640, W + 120, 500, 0, lg(0, 640, 0, H, (0, hx("#6d5546")), (1, hx("#2a201e"))))
        k = S1(lt, .5, 2.2)
        c.save()
        c.rectangle(0, 0, W, 640)
        c.clip()
        shadow_man(c, 1700 - 420 * k, 420, 1.0, .85)
        c.restore()
        c.save()
        c.translate(820, 770)
        c.scale(1, .5)
        ell(c, 0, 20, 190, 170, (.5, .8, .9, .22))
        c.restore()
        coin(c, 820, 700, 100)
        g.text("1", 820, 700, 108, "kanit", hx("#6a7386"))
        beam(g, 820, 700, 360, (.7, 1, .95), .35 + .1 * math.sin(t * 5))
        u = (lt * .9) % 1
        ell(c, 1010, 200 + 560 * u * u, 6, 11, (.85, .97, 1, .8 * (u < .97)))
        hud(g, "คืนถัดมา", 7, lt + .001, .2, ALLS[1:])
        if lt > 1.6:
            g.text("ใครเอามาวาง ?", 430, 330, 76, "kanit", hx("#ffd27a"), a=S1(lt, 1.6), stroke=9, stroke_color=(.02, .05, .08, .85))
    run(g, t, L, [two(a, b, .5)])


STORY = {"night2": night2, "night3": night3, "beer": beer, "slip": slip, "night4": night4, "radio": radio, "dark": dark, "truth": truth, "bye": bye, "home": home, "cliff": cliff}
