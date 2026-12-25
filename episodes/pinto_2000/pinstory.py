"""ฉาก 6-12 ตอน pinto_2000"""
import math

from pinkit import *  # noqa: F401,F403
from pinkit import K, S, rp

sin = math.sin
F3, F5, F6 = (0, 1, 2), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4, 5)


def _s():
    import scenes
    return scenes


def redeye(g, x, y, sc, k):
    """ขอบตาแดง"""
    for sx in (-1, 1):
        X, Y = x + sx * 46 * sc, y + 26 * sc
        g.c.save()
        g.c.translate(X, Y)
        g.c.scale(1, .45)
        ell(g.c, 0, 0, 36 * sc, 36 * sc, rg(0, 0, 0, 36 * sc, (0, (.9, .15, .15, .42 * k)), (1, (.9, .15, .15, 0))))
        g.c.restore()


def ticket(c, x, y, k, rot=0.0, half=0):
    """สลาก (สมมุติ) · half -1/1 = ชิ้นที่ฉีกแล้ว"""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    if half:
        path(c, [(0, -60)] + [(9 * (-1) ** i, -48 + i * 13) for i in range(9)] + [(0, 60), (half * 130, 60), (half * 130, -60)])
        c.close_path()
        c.clip()
    rr(c, -120, -56, 240, 112, 8, lg(-120, 0, 120, 0, (0, hx("#ffd9e4")), (.5, hx("#fff3c4")), (1, hx("#c9e8d4"))))
    rr(c, -106, -42, 90, 84, 6, hx("#e8889c", .7))
    for i in range(6):
        rr(c, 0 + i * 18, -30, 13, 26, 3, hx("#3a3a5a", .75))
    rr(c, 0, 12, 104, 8, 3, hx("#3a3a5a", .4))
    rr(c, 0, 28, 70, 8, 3, hx("#3a3a5a", .4))
    c.restore()


# ================================================================ 6 RISE
def rise(g, t, L, d):
    H3, H4 = "คืนที่ 3", "คืนที่ 4"

    def a(g, t, lt, D):          # มุมต่ำ: ปิ่นโตเรียงข้างประตู
        z, x, _ = cam(lt, 1.5, 1.6, 0, -40)
        bg(g, "way_p", z, 1060 + x * .3, 600, True, .05, -2)
        for i in range(3):
            k = pop(lt, .1 + i * .35)
            if k > .05:
                X = 430 + i * 480 + x * .6
                pinto(g.c, X, 930 + (1 - k) * -60, 1.35, wilt=(.8, .4, 0)[i])
                slips(g, X + 10, 620, .62 * min(1, k), i, rot=(-5, 3, -2)[i])
        steam(g, t, 1390, 420, 7)
        beam(g, 960, 300, 900, (.75, .5, 1), .3)
        hud(g, H3, F5)

    def b(g, t, lt, D):          # ข้ามไหล่: แปะกระดาษเรียงบนผนัง
        bg(g, "room_p", 1.8, 1130, 300, True, .1)
        r = move(lt, (0, 150, 240), (.7, 222, -40), (1.6, 222, -44), (2.4, 170, 300))
        for i in range(3):
            x = (440, 780, 1490)[i]
            if i < 2 or lt > .9:
                slips(g, x, 400 + 12 * (i % 2), 1.15, i, rot=(-4, 3, -3)[i], tape=True)
        c = g.c
        c.set_source_rgba(1, .4, .45, .8)
        c.set_line_width(6)
        c.move_to(572, 400)
        c.curve_to(600, 380, 620, 420, 648, 402)
        c.stroke()
        fig(g, rp(TONL), 1130, 610, 1.6, t, l="hide", r=r, hr="open", back=True, body=False, **BACK(PUR))
        if lt < .9:
            slips(g, 1130 + r[0] * 1.6 + 5, 610 + r[1] * 1.6 - 140, 1.15, 2, rot=-3)
        hud(g, H3, F5)

    def c_(g, t, lt, D):         # ครึ่งตัว: เกาหัว เครื่องหมายคำถาม
        bg(g, "room_p", 1.45, 1000, 420, True)
        q = 8 * sin(lt * 15) * (lt > .4)
        r = move(lt, (0, 118, 452), (.5, 82, -84), (9, 82, -84))
        r2 = (r[0] + q, r[1])
        fig(g, rp(TON, turn=-.15, gx=-.4, gy=-.4, mood="worry"), 960, 430, 1.32, t, l=(-116, 452), r=r2, hr="open", tilt=-5, **PUR)
        for i, (x, y, s) in enumerate(((560, 330, 190), (1420, 260, 230), (1590, 560, 150))):
            k = pop(lt, .15 + i * .25)
            if k > .1:
                with g.at(x, y + 10 * sin(t * 2 + i), k, (-12, 10, 16)[i]):
                    g.text("?", 0, 0, s, "kanit", hx("#ffd27a"), stroke=10, stroke_color=(.1, .05, .2, .85))
        hud(g, H3, F5)

    def d_(g, t, lt, D):         # สองคน: ลุงฉีกลอตเตอรี่หน้าเศร้า
        bg(g, "way_p", 1.4, 1010, 500, True)
        fig(g, rp(TON, turn=.4, gx=.6, gy=.3), 610, 420, 1.28, t, **REST, seed=1, **PUR)
        s = S1(lt, .8, .5)
        l, r = (-46 - 66 * s, 300 + 30 * s), (46 + 66 * s, 300 + 30 * s)

        def tk(c):
            if s < .05:
                ticket(c, 0, 276, .95)
            else:
                ticket(c, -14 - 62 * s, 276 + 26 * s, .95, -.3 * s, -1)
                ticket(c, 14 + 62 * s, 276 + 26 * s, .95, .3 * s, 1)
        fig(g, rp(CHOM, turn=-.15, gx=-.2, gy=.5, mood="sad"), 1290, 420, 1.28, t, l=l, r=r, hl="grip", hr="grip", seed=2, tilt=-4, held=tk, talk=lt < D - .4, **PUR)
        for i in range(9):
            u = max(0, lt - 1.1 - i * .04)
            if u > 0:
                g.c.save()
                g.c.translate(1290 + (i - 4) * 22 * (1 + u), 800 + 60 * u * u * 3 - 60 * u)
                g.c.rotate(i + u * 5)
                rr(g.c, -9, -6, 18, 12, 2, hx(("#ffd9e4", "#fff3c4", "#c9e8d4")[i % 3]))
                g.c.restore()
        hud(g, H3, F5)

    def e(g, t, lt, D):          # ใกล้มาก: ช้อนตักไข่เจียวเข้าปาก
        bg(g, "room_p", 1.9, 1000, 480, True, .15)
        k = S1(lt, .7, .9)
        op = .85 * S1(lt, .8, .4) * (1 - S1(lt, 1.75, .3))
        X, Y, s = 960, 270, 4.0
        fig(g, rp(TONL, mood="sad", talk=op, gy=.8, blink=.75 * S1(lt, 1.7, .3)), X, Y, s, t, body=False, l="hide", r="hide", **PUR)
        x, y = 1640 - 370 * k + 330 * S1(lt, 2.0, .7), 1190 - 350 * k + 320 * S1(lt, 2.0, .7)
        spoon(g.c, x, y, -.98, 3.3, lt < 1.9)
        hand(g.c, x + 60, y + 60, 2.3, "grip", TON.skin, 1, 3.4)
        hud(g, H4, F5)

    def f(g, t, lt, D):          # ครึ่งตัว: ตาค่อย ๆ แดง
        z = 1.75 + .16 * u_(lt)
        bg(g, "room_p", z, 1000, 440, True)
        fig(g, rp(TON, mood="sad" if lt > .7 else "shock", gy=.2), 960, 400, z, t, l=(-72, 262), r=(112, 226), hl="grip", hr="grip", held=lambda c: (tray(c, -10, 250, .74, "egg", 0), spoon(c, 110, 222, .3, 1)), **PUR)
        redeye(g, 960, 400, z, S1(lt, .8, 1.4))
        hud(g, H4, F5)

    def h(g, t, lt, D):          # เต็มตัว: นั่งนิ่งบนพื้น ถือช้อนค้าง
        z, _, _ = cam(lt, 1.12, 1.0)
        at = bg(g, "room_p", z, 940, 590)
        X, Y = at(900, 400)
        k = .98 * z
        ell(g.c, X + 60 * k, Y + 520 * k, 300 * k, 34 * k, (0, 0, .05, .45))
        fig(g, rp(TON, turn=.25, gx=.3, gy=.5, mood="sad"), X, Y, k, t, l=(36, 330), r=(150, 250), hl="grip", hr="grip", feet=Sit.at(1, True), tilt=5, held=lambda c: spoon(c, 148, 246, .35, .95), **PUR)
        c = g.c
        for i in range(2):
            tray(c, X + 330 * k + i * 190 * k, Y + 500 * k, .62 * k, "egg" if not i else "rice")
        pinto(c, X + 740 * k, Y + 520 * k, .6 * k, tiers=1)
        beam(g, X, Y + 160, 640, (.8, .6, 1), .22)
        hud(g, H4, F5)

    def callots(scr):
        def sh(g, t, lt, D):
            bg(g, "room_p", 1.8, 900, 420, True, .3)
            beam(g, 1130, 470, 700, (.55, .75, 1), .34)
            phone_ui(g, 1130, 470, .98 + .04 * u_(lt), scr, t, 3)
            r = (196, 254)
            fig(g, rp(TONL), 620, 620, 1.6, t, l="hide", r="hide", back=True, body=False, **BACK(PUR))
            hand(g.c, 1000, 850, .9, "grip", mul(TON.skin, .75), -1, 2.0)
            hud(g, H4, F5)
        return sh

    def j(g, t, lt, D):          # ใกล้มาก: ไม่สามารถติดต่อได้
        bg(g, "room_p", 2.2, 900, 420, True, .45)
        beam(g, 960, 500, 760, (1, .5, .5), .25)
        phone_ui(g, 960, 500, 1.24 + .06 * u_(lt), "fail", t, -3)
        hud(g, H4, F5)
    run(g, t, L, [a, b, c_, d_, e, f, h, callots("call"), j])


# ================================================================ 7 MISTAKE
def mistake(g, t, L, d):
    D5, H5 = "วันที่ 5", "คืนที่ 5"

    def a(g, t, lt, D):          # ครึ่งตัว: กดโทรซ้ำ มือสั่น
        bg(g, "room_g", 1.5, 1000, 430, True)
        j = 2.5 * sin(t * 37)
        fig(g, rp(TON, turn=.2, gx=.35, gy=.6, mood="worry"), 760, 410, 1.34, t, l=(-34 + j, 296), r=(70 + j, 286 + 8 * abs(sin(t * 6))), hl="grip", hr="point", held=lambda c: K.phone(c, -14 + j, 262, 1.0, -.06, True), **GRY)
        n = min(3, 1 + int(lt / (D / 3)))
        for i in range(n):
            k = pop(lt, i * D / 3)
            if k > .1:
                with g.at(1420, 330 + i * 150, k):
                    rr(g.c, -250, -56, 500, 112, 26, (.12, .14, .18, .88))
                    ell(g.c, -196, 0, 30, 30, hx("#d8504a"))
                    handset(g.c, -196, 0, 2.35, .14, "#ffffff")
                    g.text("แม่ · ไม่ติด", 30, 0, 48, "kanitsb", (1, 1, 1, 1))
        hud(g, D5, F5)

    def b(g, t, lt, D):          # กดเฉียง: เดินวนในห้องแคบ
        z, _, _ = cam(lt, 1.12, 1.24)
        at = bg(g, "room_g", z, 960, 620, False, 0, 5)
        u = lt * 1.1
        x = 960 + 330 * sin(u)
        X, Y = at(x, 520 + 34 * math.cos(u))
        m = math.cos(u)
        fig(g, rp(TON, turn=.55 * m, gx=.6 * m, gy=.6, mood="worry"), X, Y, .5 * z, t, head=1.1, squash=.93, shadow=.4, **gait(lt * 5, .8), **GRY)
        shade(g.c, (.1, .11, .14), .12)
        hud(g, D5, F5)

    def c_(g, t, lt, D):         # ใกล้มาก: ดอกแก้วเริ่มเหี่ยว
        bg(g, "room_g", 1.9, 900, 480, True, .05)
        w = .35 + .55 * u_(lt, D)
        pinto(g.c, 800, 1230, 3.3, wilt=w)
        u = max(0, lt - 1.0)     # กลีบร่วง
        if u:
            g.c.save()
            g.c.translate(1080 + 60 * sin(u * 3), 420 + 230 * u)
            g.c.rotate(u * 2)
            ell(g.c, 0, 0, 20, 38, hx("#d9ceae"))
            g.c.restore()
        tint(g, (.86, .87, .92))
        hud(g, D5, F5)

    def d_(g, t, lt, D):         # เต็มตัว: ภาพในหัว บ้านมืด ต้นแก้วร่วง
        z, _, _ = cam(lt, 1.0, 1.14, d=5)
        at = bg(g, "house", z, 900, 560)
        X, Y = at(985, 640)      # เงาแม่ในประตู
        with g.alpha(.75 * S1(lt, .9, 1.2)):
            fig(g, rp(PORN, mood="sad"), X, Y - 60 * z, .26 * z, t, **REST, tint=(.34, .38, .46), warm=(.6, .7, .8), cool=(.6, .7, .8))
        for i in range(26):
            q = (t * .22 + i * .137) % 1
            x, y = at(300 + (i * 83) % 420 + 90 * q + 24 * sin(t * 2 + i), 330 + 560 * q)
            g.c.save()
            g.c.translate(x, y)
            g.c.rotate(t * 2 + i)
            ell(g.c, 0, 0, 5 * z, 10 * z, (.93, .92, .86, .9))
            g.c.restore()
        tint(g, (.86, .88, .9))
        hud(g, D5, F5)

    def e(g, t, lt, D):          # ข้ามไหล่: ข้อความเก่าที่ยังไม่ตอบ
        bg(g, "room_g", 1.8, 900, 420, True, .3)
        beam(g, 1130, 470, 700, (.9, .95, 1), .25)
        phone_ui(g, 1130, 470, .98 + .04 * u_(lt), "chat", t, 3, lt)
        fig(g, rp(TONL), 620, 620, 1.6, t, l="hide", r="hide", back=True, body=False, **BACK(GRY))
        hand(g.c, 1000, 850, .9, "grip", mul(TON.skin, .75), -1, 2.0)
        hud(g, D5, F5)

    def f(g, t, lt, D):          # ใกล้มาก: ตัวหนังสือ
        bg(g, "room_g", 2.2, 900, 420, True, .5)
        z = 2.05 + .1 * u_(lt)
        phone_ui(g, 960, 480 - 190 * z, z, "chat", t, 0, 9)
        hud(g, D5, F5)

    def h(g, t, lt, D):          # มุมต่ำ: ทรุดนั่งพิงประตู
        c = g.c
        bg(g, "room_g", 1.5, 1000, 640, True, .1, -2)
        s = 1 - (1 - S1(lt, 0, .9))
        rr(c, 640, -40, 660, 1010, 10, lg(640, 0, 1300, 0, (0, hx("#6c6660")), (1, hx("#403c3c"))))
        for y0, hh in ((40, 330), (420, 440)):
            rr(c, 710, y0, 520, hh, 10, hx("#565250"))
        ell(c, 1236, 470, 24, 24, hx("#b8a888"))
        rr(c, -60, 960, W + 120, 200, 0, hx("#4a4a4e"))
        Y = 330 + 70 * s
        br = 6 * sin(t * 4.5)
        fig(g, rp(TON, turn=.1, gy=.5, mood="sad"), 930, Y + br * .4, 1.1, t, l=(-20, 330 + br), r=(150, 330 + br), hl="rest", feet=Sit.at(1, True), tilt=-4, head=.95, squash=1.02, **GRY)
        hud(g, D5, F5)

    def i(g, t, lt, D):          # ครึ่งตัว: เข็มนาฬิกาถึงสองทุ่ม
        bg(g, "room_g", 1.45, 1060, 420, True, .25)
        k = lt / max(D - .7, 1)
        clock(g, 1330, 430, 230, 7 if k < .9 else 8, 59 if k < .9 else 0, sec=(48 + 12 * min(1, k / .9)) % 60, dim=(.86, .9, .96))
        fig(g, rp(TON, turn=.4, gx=.75, gy=-.15, mood="worry"), 660, 420, 1.32, t, **REST, **GRY)
        hud(g, H5, F5)

    def j(g, t, lt, D):          # ใกล้มาก: ประตูสั่นหลังหัว
        s = max(0, 1 - abs(lt - .4) / .25) + max(0, 1 - abs(lt - .95) / .25)
        dx = 9 * s * sin(t * 62)
        knob_door(g, "#5c5856", 1660 + dx, 640, 1.2, s, t)
        fig(g, rp(TON, mood="shock", gx=.8 * S1(lt, .5, .3), gy=0), 900 + dx * .3, 560, 2.7, t, body=False, l="hide", r="hide", tilt=3 * s, **GRY)
        for q, (x, y) in ((.2, (330, 300)), (.8, (1450, 250))):
            k = pop(lt, q)
            if k > .1:
                with g.at(x, y, k, -8 if x < 900 else 8):
                    g.text("ก๊อก", 0, 0, 140, "kanit", hx("#f0f2f6"), stroke=10, stroke_color=(.08, .08, .12, .85))
        hud(g, H5, F5)

    def k_(g, t, lt, D):         # สองคน: คั่นด้วยประตู
        c = g.c
        c.save()
        c.rectangle(0, 0, 930, H)
        c.clip()
        bg(g, "room_g", 1.4, 1100, 470, True, .15)
        fig(g, rp(TON, turn=.5, gx=.8, mood="sad"), 560, 430, 1.28, t, l=(-116, 452), r=move(lt, (0, 118, 452), (.8, 214, 210)), hr="open", talk=lt < .9, **GRY)
        c.restore()
        c.save()
        c.rectangle(930, 0, W, H)
        c.clip()
        bg(g, "way_d", 1.4, 700, 500, True)
        beam(g, 1500, 560, 620, (.6, .72, 1), .32)
        yai(g, 1440, 1120, 1.18, t, "side", tint=(.16, .19, .27), warm=(.6, .75, 1), cool=(.5, .65, 1), hand=(150, -400), flip=True)
        c.restore()
        rr(c, 890, -20, 86, 1200, 0, lg(890, 0, 976, 0, (0, hx("#8a8480")), (.5, hx("#5a5654")), (1, hx("#23252c"))))
        hud(g, H5, F5)

    def m(g, t, lt, D):          # กดเฉียง: กระดาษแผ่นสุดท้ายสอดใต้ประตู
        z, _, _ = cam(lt, 1.06, 1.24)
        at = bg(g, "fl_in", z, 960, 480)
        s = S1(lt, .5, 1.6)
        c = g.c
        for sx in (-1, 1):       # เงาเท้าใต้ประตู
            rr(c, *at(960 + sx * 60 - 34, 178), 68 * z, 12 * z, 3, (.04, .04, .06, .9 * (1 - S1(lt, 2.4, .6))))
        x, y = at(960 + 30 * s, 150 + 330 * s)
        c.save()
        c.rectangle(0, at(0, 212)[1], W, H)
        c.clip()
        c.translate(x, y)
        c.scale(1, .72)
        c.translate(-x, -y)
        slip(g, x, y, 1.15 * z, "4", "7", bb=True, rot=6 * s)
        c.restore()
        beam(g, *at(960, 230), 620, (.95, .95, 1), .25)
        hud(g, H5, F5)
    run(g, t, L, [a, b, c_, d_, e, f, h, i, j, k_, m])


# ================================================================ 8 CODE
def code(g, t, L, d):
    H5 = "คืนที่ 5"

    def a(g, t, lt, D):          # ใกล้มาก: เลขคู่ที่ห้า
        bg(g, "room_k", 2, 960, 500, True, .4)
        beam(g, 960, 470, 760, (.6, .82, 1), .42)
        slips(g, 960, 460, 3.0 + .12 * u_(lt), 4, rot=-3)
        for sx in (-1, 1):
            hand(g.c, 960 + sx * 400, 640, -sx * 2.2, "grip", mul(TON.skin, .7), sx, 3.0)
        hud(g, H5, F5)

    def b(g, t, lt, D):          # ข้ามไหล่: กระดาษห้าแผ่นต่อกัน
        bg(g, "room_k", 1.7, 1000, 420, True, .3)
        beam(g, 1160, 440, 900, (.6, .82, 1), .4)
        for i in range(5):
            k = e_out(u_(lt - .15 - i * .28, .5))
            if k > .02:
                slips(g, 590 + i * 262, 420 + (1 - k) * 260, 1.02, i, rot=(-3, 2, -2, 3, -2)[i] * (2 - k), al=k)
        ots(g, TON, 330, 690, 1.45, t, l="hide", r="hide", **BACK(DRK))
        k = pop(lt, 1.9)
        if k > .1:
            with g.at(1160, 640, k):
                g.text("5 คืน x 2 ตัว = 10 ตัว", 0, 0, 74, "kanit", hx("#ffd27a"), stroke=9, stroke_color=(.02, .04, .1, .9))
        hud(g, H5, F5)

    def c_(g, t, lt, D):         # ครึ่งตัว: กดตัวเลขทีละตัว
        bg(g, "room_k", 1.5, 1000, 430, True, .2)
        n = max(0, min(8, int((lt - .1) / max(D - .6, 1) * 9)))
        fig(g, rp(TON, turn=.3, gx=.4, gy=.65, mood="worry"), 640, 410, 1.34, t, l=(-30, 296), r=(74, 280 + 10 * abs(sin(lt * 7))), hl="grip", hr="point", held=lambda c: K.phone(c, -12, 262, 1.0, -.06, True), **dict(SCR, tint=(.6, .72, .9)))
        beam(g, 640, 720, 560, (.55, .82, 1), .45)
        phone_ui(g, 1370, 545, .94, "dial", t, 3, 9, n)
        hud(g, H5, F5)

    def e(g, t, lt, D):          # ใกล้มาก: ชื่อ แม่ เด้งขึ้นมา
        bg(g, "room_k", 2.2, 900, 420, True, .5)
        u = lt - D * .42
        beam(g, 960, 480, 900, (1, .75, .5) if u > 0 else (.6, .82, 1), .35 + .5 * max(0, 1 - abs(u) * 3))
        phone_ui(g, 960 + (5 * sin(t * 60) if 0 < u < .4 else 0), 480, 1.12 + .1 * pop(u, 0), "name" if u > 0 else "dial", t, -2, 9, 8)
        if u > 0:
            clue(g, u, 2, 1560, 480, .4, True)
        hud(g, H5, F5, max(u, 0), (2, .4), (2,) if u > .4 else ())

    def f(g, t, lt, D):          # ครึ่งตัว: ตัวแข็ง แสงจอส่องหน้า
        z = 1.7 + .3 * u_(lt, 2)
        bg(g, "room_k", z, 980, 440, True, .3)
        fig(g, rp(TON, mood="shock", gy=.5), 960, 450, z, t, l=(-34, 300), r=(60, 306), hl="grip", hr="grip", talk=lt < .6, held=lambda c: K.phone(c, 10, 270, 1.0, 0, True), **dict(SCR, tint=(.66, .78, .95)))
        beam(g, 960, 1000, 900, (.55, .82, 1), .5)
        hud(g, H5, F5, solved=(2,))

    def h(g, t, lt, D):          # มุมต่ำ: ไฟดับ เหลือแสงจอ
        on = lt < .35 or .5 < lt < .6
        bg(g, "room_p" if False else ("room_g" if on else "room_k"), 1.6, 1000, 330, True, 0 if on else .45, 2)
        fig(g, rp(TON, turn=.1, gy=-.6, mood="shock"), 960, 370, 1.42, t, l=(-34, 300), r=(110, 440), hl="grip", head=.92, squash=1.06, held=lambda c: K.phone(c, -16, 268, 1.0, 0, True),
            **(GRY if on else dict(DRK, tint=(.36, .48, .68))))
        beam(g, 930, 760, 620, (.5, .8, 1), .2 if on else .5)
        hud(g, H5, F5, solved=(2,))

    def i(g, t, lt, D):          # ไกลมาก: หอมืด ไฟดวงเดียวที่ครัว
        z, _, _ = cam(lt, 1.0, 1.32, d=5)
        at = bg(g, "dorm_k", z, 960 + 170 * (z - 1) / .32, 540 + 110 * (z - 1) / .32)
        shade(g.c, (.01, .02, .05), .22)
        beam(g, *at(1210, 700), 300 * z, (1, .6, .25), .5 + .08 * sin(t * 7) * sin(t * 3))
        X, Y = at(1165, 736)
        hud(g, H5, F5, solved=(2,))
    run(g, t, L, [a, b, c_, e, f, h, i])


# ================================================================ 9 TWIST
def pan(g, at, t, egg=True):
    """กระทะไข่เจียวบนเตา + ไฟ"""
    c, z = g.c, at.z
    x, y = at(400, 606)
    for i in range(7):
        h = (26 + 12 * sin(t * 13 + i * 2)) * z
        q = x + (i - 3) * 24 * z
        path(c, [(q - 11 * z, y + 8 * z), (q - 9 * z, y - h * .4, q, y - h * .6, q, y - h), (q, y - h * .6, q + 9 * z, y - h * .4, q + 11 * z, y + 8 * z)])
        c.set_source(lg(0, y - h, 0, y + 8 * z, (0, hx("#ffd86a", .2)), (.5, hx("#ff9a3a")), (1, hx("#5f9fff"))))
        c.fill()
    ell(c, x, y - 34 * z, 112 * z, 26 * z, hx("#1c1a1e"))
    ell(c, x, y - 40 * z, 104 * z, 20 * z, hx("#3a363c"))
    rr(c, x + 96 * z, y - 46 * z, 120 * z, 13 * z, 6, hx("#4a2e1e"))
    if egg:
        ell(c, x, y - 42 * z, 78 * z, 14 * z, hx("#f2b13c"))
        for i in range(9):
            ell(c, x + (i - 4) * 15 * z, y - (42 + 3 * sin(t * 12 + i)) * z, 5 * z, 3 * z, hx("#ffe9a0"))


def opened(g, at, t, k=1.0):
    """ประตูครัวเปิดอ้า เห็นแสงเตา"""
    c, z = g.c, at.z
    x0, y0 = at(1260, 180)
    x1, y1 = at(1620, 810)
    c.save()
    c.rectangle(x0, y0, x1 - x0, y1 - y0)
    c.clip()
    c.translate(x0, y0)
    s = (y1 - y0) / 760
    c.scale(s, s)
    c.translate(-180, -120)
    c.set_source_surface(S.get("kit"), 0, 0)
    c.paint()
    c.restore()
    w = (1 - .74 * k) * (x1 - x0)
    path(c, [(x0, y0), (x0 + w, y0 - 14 * z * k), (x0 + w, y1 + 22 * z * k), (x0, y1)])
    c.close_path()
    c.set_source(lg(x0, 0, x0 + w, 0, (0, hx("#26382e")), (1, hx("#5a7a60"))))
    c.fill()
    beam(g, (x0 + x1) / 2, (y0 + y1) / 2, 640 * z, (1, .6, .25), .5 * k)
    c.save()
    c.set_operator(cairo_screen())
    path(c, [(x0 + w, y1), (x1, y1), (x1 - 160 * z, H + 60), (x0 - 520 * z, H + 60)])
    c.close_path()
    c.set_source(lg(0, y1, 0, H, (0, (1, .6, .25, .4 * k)), (1, (1, .5, .2, 0))))
    c.fill()
    c.restore()


def cairo_screen():
    import cairo
    return cairo.OPERATOR_SCREEN


SOL = (2,)


def twist(g, t, L, d):
    H5 = "คืนที่ 5"
    kd = lambda g, at, t, **k: _s().kit_dress(g, at, t, **k)

    def a(g, t, lt, D):          # เต็มตัว: กุญแจหลุด ประตูเปิดเอง
        z, _, _ = cam(lt, 1.12, 1.28)
        at = bg(g, "hall_k", z, 1290, 580)
        opened(g, at, t, S1(lt, .5, 1.3))
        fig(g, rp(TON, turn=.5, gx=.8, mood="shock"), *at(940, 500), .5 * z, t, **REST, shadow=.5, **dict(DRK, cool=(1, .62, .3), tint=(.5, .55, .7)))
        u = min(1, lt / .4)
        h = abs(math.cos(lt * 9)) * math.exp(-lt * 3.4) * 60 if u >= 1 else 260 * (1 - u * u)
        x, y = at(1180, 900)
        lock(g.c, x, y - (40 + h) * z * .9, .8 * z, 1.35 * min(1, lt / .6), True)
        hud(g, H5, F5, solved=SOL)

    def b(g, t, lt, D):          # ข้ามไหล่: เงายายหันหลังหน้าเตา
        z, _, _ = cam(lt, 1.34, 1.46)
        at = bg(g, "kit", z, 620, 520)
        kd(g, at, t)
        pan(g, at, t)
        steam(g, t, *at(400, 540), 9)
        yai(g, *at(560, 880), .92 * z, t, "back", cook=True, tint=(.34, .3, .42))
        beam(g, *at(400, 560), 520, (1, .58, .2), .3 + .06 * sin(t * 11))
        ots(g, TON, 1530, 640, 1.6, t, l="hide", r="hide", tint=(.3, .32, .48), warm=(1, .6, .25), cool=(.35, .5, 1))
        hud(g, H5, F5, solved=SOL)

    def c_(g, t, lt, D):         # ใกล้มาก: มือเหี่ยวชี้โทรศัพท์
        bg(g, "kit", 2.0, 1440, 470, True, .15)
        rr(g.c, 1000, 700, 1000, 60, 8, hx("#a87a50"))
        landline(g.c, 1500, 704, 1.35, t=t)
        k = S1(lt, .2, .9)
        c = g.c
        X, Y = 200 + 420 * k, 560 - 40 * k + 5 * sin(t * 6)
        limb(c, (X - 700, Y + 220), (X - 230, Y + 66), 250, 210, mul(YAI.cloth, .55))
        limb(c, (X - 260, Y + 76), (X, Y), 120, 96, mul(YAI.skin, .86))
        for q in range(4):       # ริ้วรอย
            c.set_source_rgba(.35, .18, .12, .4)
            c.set_line_width(4)
            c.move_to(X - 190 + q * 34, Y + 24 - q * 10)
            c.curve_to(X - 178 + q * 34, Y + 44 - q * 10, X - 172 + q * 34, Y + 60 - q * 10, X - 176 + q * 34, Y + 80 - q * 10)
            c.stroke()
        hand(c, X + 36, Y - 8, -math.pi / 2 + .06, "point", mul(YAI.skin, .92), 1, 3.1)
        beam(g, 100, 500, 900, (1, .58, .2), .35)
        hud(g, H5, F5, solved=SOL)

    def d_(g, t, lt, D):         # มุมต่ำ: โทรศัพท์สั่นกระดิ่งดัง
        r = 1 if (lt * 1.0) % 1.5 < 1.0 else 0
        bg(g, "kit", 1.8, 1420, 330, True, .1, 3)
        rr(g.c, -60, 830, W + 120, 80, 0, lg(0, 830, 0, 910, (0, hx("#c98a54")), (1, hx("#5a3a24"))))
        rr(g.c, -60, 910, W + 120, 200, 0, hx("#2a1e1c"))
        landline(g.c, 900, 834, 2.4, False, r, t)
        c = g.c
        if r:
            for i in range(3):
                for sx in (-1, 1):
                    c.set_line_width(12 - 2 * i)
                    c.set_source_rgba(1, .85, .45, .85 - .25 * i)
                    R = 480 + i * 70 + 12 * sin(t * 30)
                    a0 = -.5 if sx > 0 else math.pi - .1
                    c.new_path()
                    c.arc(900, 520, R, a0, a0 + .6)
                    c.stroke()
            with g.at(330, 260, 1 + .05 * sin(t * 40), -8):
                g.text("กริ๊งงง", 0, 0, 130, "kanit", hx("#ffd27a"), stroke=10, stroke_color=(.1, .04, .02, .85))
        beam(g, 200, 500, 1000, (1, .58, .2), .22)
        hud(g, H5, F5, solved=SOL)

    def e(g, t, lt, D):          # ครึ่งตัว: ยกหูช้า ๆ
        at = bg(g, "kit", 1.5, 1330, 440, True)
        r = move(lt, (.2, 210, 400), (2.0, 118, 60))
        k = S1(lt, .2, 1.8)
        fig(g, rp(TON, turn=.2, gx=.5 - .3 * k, gy=.5 - .4 * k, mood="worry"), 860, 420, 1.34, t, l=(-116, 452), r=r, hr="grip", held=lambda c: handset(c, r[0] - 8, r[1] - 4, math.pi / 2 * (1 - k) + .12 * k + math.pi * k * 0, .62), **FIRE)
        beam(g, 200, 700, 900, (1, .58, .2), .3)
        hud(g, H5, F5, solved=SOL)

    def f(g, t, lt, D):          # ใกล้มาก: หูแนบโทรศัพท์
        bg(g, "kit", 2.1, 1100, 440, True, .2)
        s = 3.3 + .16 * u_(lt, 4)
        sad = lt > D * .45
        fig(g, rp(TON, turn=-.35, gx=-.5, gy=.2, mood="shock" if not sad else "sad"), 840, 510, s, t, body=False, l="hide", r="hide", tilt=4, **FIRE)
        handset(g.c, 1216, 640, .14, 1.9)
        hand(g.c, 1330, 680, 1.7, "grip", mul(TON.skin, .96), 1, 3.0)
        for i in range(3):
            c = g.c
            c.set_line_width(8)
            c.set_source_rgba(1, .9, .6, (.7 - .2 * i) * (.5 + .5 * sin(t * 8 - i)))
            c.new_path()
            c.arc(1300, 440, 90 + i * 46, -1.2, .1)
            c.stroke()
        hud(g, H5, F5, solved=SOL)

    def busmom(g, x, y, s, t, talk, r=None):
        PK.S if False else None
        S.seat(g.c, x, y - 190 * s, s * 1.15)
        ph = (112, 74)
        fig(g, rp(PORN, turn=-.15, gx=-.3, mood="smile"), x, y, s, t, l=(-70, 400), r=ph, hl="grip", hr="grip", talk=talk, tilt=3, held=lambda c: (K.phone(c, 112, 48, .8, .1, True), pinto(c, -36, 520, .62)), **dict(SCR, tint=(.86, .88, 1), warm=(1, .8, .5)))

    def h(g, t, lt, D):          # สองคน: แบ่งจอ
        c = g.c
        q = 980 + 60 * (1 - e_out(u_(lt, .5)))
        c.save()
        c.move_to(0, 0), c.line_to(q + 60, 0), c.line_to(q - 60, H), c.line_to(0, H), c.close_path()
        c.clip()
        bg(g, "kit", 1.5, 900, 440, True)
        fig(g, rp(TON, turn=.15, gx=.4, mood="sad"), 480, 420, 1.3, t, l=(-116, 452), r=(116, 62), hr="grip", held=lambda c: handset(c, 110, 58, .12, .62), **FIRE)
        c.restore()
        c.save()
        c.move_to(q + 60, 0), c.line_to(W, 0), c.line_to(W, H), c.line_to(q - 60, H), c.close_path()
        c.clip()
        bg(g, "bus", 1.35, 960 + 30 * lt, 450, True)
        busmom(g, 1450, 430, 1.24, t, True)
        c.restore()
        c.set_line_width(12)
        c.set_source_rgba(1, .95, .85, .95)
        c.move_to(q + 60, 0)
        c.line_to(q - 60, H)
        c.stroke()
        hud(g, H5, F5, solved=SOL)

    def i(g, t, lt, D):          # ข้ามไหล่: แม่ถือปิ่นโตใบใหม่บนตัก
        bg(g, "bus", 1.4, 900 + 34 * lt, 440, True)
        y = 420 + 5 * sin(t * 5)
        busmom(g, 1010, y, 1.3, t, lt < D - .4)
        S.seat(g.c, 260, 400 + 6 * sin(t * 5 + 1), 1.5)
        c = g.c                  # สายชาร์จ
        c.set_line_width(7)
        c.set_source_rgba(1, 1, 1, .85)
        path(c, [(1010 + 112 * 1.3, y + 110 * 1.3), (1190, 760, 1440, 640, 1500, 900)])
        c.stroke()
        with g.at(1560, 330, pop(lt, D * .5)):
            rr(c, -120, -56, 240, 112, 22, (.05, .07, .12, .85))
            rr(c, -84, -28, 120, 56, 10)
            c.set_source_rgba(1, 1, 1, .9)
            c.set_line_width(6)
            c.stroke()
            rr(c, 40, -12, 12, 24, 4, (1, 1, 1, .9))
            rr(c, -76, -20, 26, 40, 5, hx("#ff6a5a"))
            path(c, [(82, -34), (62, 6), (78, 6), (70, 36), (98, -8), (82, -8), (92, -34)])
            c.close_path()
            c.set_source_rgba(*hx("#ffd27a"))
            c.fill()
        hud(g, H5, F5, solved=SOL)

    j0 = ecu(rp(TONL, mood="sad"), "kit", (1, .6, .25), (0, .6), .1, FIRE, tears=1.1, at=1.0, ga=.3, talk=True)

    def j(g, t, lt, D):
        j0(g, t, lt, D)
        hud(g, H5, F5, solved=SOL)
    run(g, t, L, [a, b, c_, d_, e, f, h, i, j])


# ================================================================ 10 REVEAL
def wai(c, x, y, k, skin):
    """มือพนม ประกบฝ่ามือ ปลายนิ้วชี้ขึ้น (x,y = โคนข้อมือ)"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    for sx in (-1, 1):
        c.save()
        c.scale(sx, 1)
        path(c, [(0, 34), (0, -92), (9, -104, 17, -98, 18, -84), (20, -58, 28, -34, 28, -6), (28, 14, 22, 28, 16, 38)])
        c.close_path()
        c.set_source(lg(0, 0, 28, 0, (0, mul(skin, .86)), (.35, mul(skin, 1.06)), (1, mul(skin, .8))))
        c.fill()
        c.restore()
    c.set_line_width(2.4)
    c.set_source_rgba(*mul(skin, .5))
    c.move_to(0, -90)
    c.line_to(0, 32)
    c.stroke()
    path(c, [(4, 24), (6, 4, 10, -14, 14, -34), (20, -38, 24, -30, 22, -22), (20, -4, 18, 12, 12, 28)])
    c.close_path()
    c.set_source_rgba(*mul(skin, 1.12))
    c.fill()
    c.restore()


def reveal(g, t, L, d):
    HP = "ความหลัง"

    def sep(g, t):
        tint(g, (1, .95, .84))
        dust(g, t, (1, .9, .6), .7)

    def a(g, t, lt, D):          # ไกลมาก: หอสมัยใหม่ ต้นแก้วเพิ่งปลูก
        z, _, _ = cam(lt, 1.2, 1.03)
        at = bg(g, "dorm_n", z, 860, 620)
        X, Y = at(620 + 46 * lt, 654)
        fig(g, rp(PORN0, turn=.4, gx=.5), X, Y + 3 * abs(sin(lt * 5)), .32 * z, t, shadow=.35, **gait(lt * 5, .7), held=lambda c: rr(c, 90, 430, 90, 110, 12, hx("#8a5a3c")), **SEP)
        sep(g, t)
        tagc(g, lt, "แม่พร", "แม่ของต้น สมัยเรียน")
        hud(g, HP, F5, solved=(2,))

    def b(g, t, lt, D):          # สองคน: ยายป้อนข้าวแม่วัยสาว
        at = bg(g, "kit_s", 1.4, 860, 430, True)
        r = move(lt, (.2, 120, 330), (1.3, 246, 146), (2.1, 246, 146), (3.0, 150, 320))
        fig(g, rp(PORN0, turn=-.35, gx=-.5, mood="smile", talk=.8 * S1(lt, .9, .3) * (1 - S1(lt, 1.7, .3)), blink=.7 * S1(lt, 1.7, .2) * (1 - S1(lt, 2.4, .3))), 1130, 430, 1.28, t, l=(-60, 440), r=(96, 446), **SEP)
        fig(g, rp(YAI, turn=.4, gx=.6), 720, 470, 1.22, t, l=(-40, 372), r=r, hl="grip", hr="grip", seed=2, lean=5, tilt=4,
            held=lambda c: (tray(c, -24, 356, .72), spoon(c, r[0] + 4, r[1] - 2, .95, 1.0, lt < 1.6)), **SEP)
        rr(g.c, -60, 900, W + 120, 200, 0, lg(0, 900, 0, H, (0, hx("#b8824e")), (1, hx("#5a3a24"))))
        sep(g, t)
        clue(g, lt, 0, 1610, 330, 2.0, True)
        hud(g, HP, F5, lt, (0, 2.0), (2, 0) if lt > 2 else (2,))
        if lt < 2.4:
            tagc(g, lt, "ยายบัว", "คนทำกับข้าวประจำหอ")

    def c_(g, t, lt, D):         # ใกล้มาก: มือตอกไข่ใส่ใบกะเพรา
        bg(g, "kit_s", 2.1, 420, 560, True)
        c = g.c
        rr(c, -60, 780, W + 120, 400, 0, lg(0, 780, 0, H, (0, hx("#d9b48a")), (1, hx("#7a5438"))))
        path(c, [(560, 640), (600, 900, 820, 930, 960, 930), (1100, 930, 1320, 900, 1360, 640)])
        c.close_path()
        c.set_source(lg(560, 0, 1360, 0, (0, hx("#ffffff")), (.5, hx("#e9e4da")), (1, hx("#a89c8a"))))
        c.fill()
        ell(c, 960, 640, 402, 92, hx("#f8f4ea"))
        ell(c, 960, 652, 368, 76, hx("#cfc6b4"))
        k = S1(lt, .7, .5)
        ell(c, 960, 664, 300 * max(k, .02), 56 * max(k, .02), hx("#ffe9b0", .85))
        ell(c, 930, 652, 86 * max(k, .02), 40 * max(k, .02), rg(910, 640, 4, 90, (0, hx("#ffc84a")), (1, hx("#f09a1f"))))
        o = 20 + 90 * k
        for sx in (-1, 1):       # มือสองข้าง + เปลือกไข่
            X, Y = 960 + sx * (o + 30), 420 - 20 * k
            c.save()
            c.translate(X, Y)
            c.rotate(sx * (.2 + .6 * k))
            c.rectangle(-140 if sx < 0 else 0, -120, 140, 240)
            c.clip()
            ell(c, 0, 0, 74, 92, rg(-20, -30, 6, 120, (0, hx("#fff0dc")), (1, hx("#d9a878"))))
            c.restore()
            sk = YAI.skin if sx < 0 else PORN0.skin
            cl = YAI.cloth if sx < 0 else PORN0.cloth
            limb(c, (X + sx * 620, Y - 200), (X + sx * 270, Y - 70), 200, 180, cl)
            limb(c, (X + sx * 300, Y - 80), (X + sx * 100, Y - 6), 108, 84, sk)
            hand(c, X + sx * 78, Y, sx * 1.35, "grip", sk, sx, 2.6)
        if k > .05 and lt < 1.7:
            rr(c, 948, 470, 24, 170, 12, hx("#fff0c8", .8))
        for i in range(9):       # ใบกะเพราโปรย
            u = lt - 1.1 - i * .09
            if u > 0:
                x = 760 + (i * 97) % 420
                y = min(160 + 520 * u * u + 160 * u, 640 + (i % 3) * 16)
                c.save()
                c.translate(x, y)
                c.rotate(i + (u * 4 if y < 630 else 0))
                ell(c, 0, 0, 34, 15, hx("#3f7a3c"))
                ell(c, -4, -2, 22, 3, hx("#7fb85a"))
                c.restore()
        sep(g, t)
        clue(g, lt, 1, 1620, 800, 1.7, True)
        hud(g, HP, F5, lt, (1, 1.7), (2, 0, 1) if lt > 1.7 else (2, 0))

    def d_(g, t, lt, D):         # ครึ่งตัว: ยายนั่งเฝ้าโทรศัพท์ ไข่เจียวเย็นชืด
        at = bg(g, "kit_e", 1.45, 1280, 420, True)
        c = g.c
        clock(g, 1480, 260, 120, 7, 40 + lt * 3, sec=(t * 6) % 60)
        fig(g, rp(YAI, turn=.4, gx=.7, gy=.4, mood="sad"), 760, 430, 1.3, t, l=(20, 372), r=(130, 376), tilt=6, lean=4, **SEP)
        rr(c, 560, 846, W, 60, 8, lg(0, 846, 0, 906, (0, hx("#c99360")), (1, hx("#7a4e30"))))
        rr(c, 560, 906, W, 300, 0, hx("#4a3022"))
        landline(c, 1370, 850, 1.35, t=t, cord=False)
        tray(c, 1020, 790, .95)
        sep(g, t)
        clue(g, lt, 4, 330, 640, 2.2, True)
        hud(g, HP, F5, lt, (4, 2.2), (2, 0, 1, 4) if lt > 2.2 else (2, 0, 1))

    def e(g, t, lt, D):          # กดเฉียง: ฟุบหลับข้างโทรศัพท์ นาฬิกาสองทุ่ม
        z, _, _ = cam(lt, 1.0, 1.08, d=6)
        bg(g, "kit_e", 1.7 * z, 1400, 380, True, .08, -4)
        c = g.c
        q = u_(lt - D * .45, 2)
        clock(g, 1290, 300, 150, 8, 0, q > .1, sec=min(30, lt * 9) if q < 1 else 30)
        br = 5 * sin(t * 1.3) * (1 - q)
        fig(g, rp(YAI, mood="calm", blink=1, turn=.1), 700, 545 + br, 1.5, t, l=(-116, 440), r=(110, 440), tilt=58, lean=-3, **SEP)
        path(c, [(-60, 800), (W + 60, 720), (W + 60, H + 60), (-60, H + 60)])
        c.close_path()
        c.set_source(lg(0, 730, 0, H, (0, hx("#c08a58")), (1, hx("#5a3a26"))))
        c.fill()
        sk = mul(YAI.skin, .94)
        limb(c, (470, 840), (820, 850), 104, 92, mul(YAI.cloth, .95))
        limb(c, (790, 850), (980, 822), 74, 58, sk)
        hand(c, 1000, 818, -1.5, "rest", sk, 1, 1.7)
        landline(c, 1420, 850, 1.45, t=t, cord=False)
        tray(c, 1110, 880, .8) if False else None
        sep(g, t)
        shade(c, (.04, .05, .12), .34 * q)
        clue(g, lt, 3, 1680, 480, 1.4, True)
        hud(g, HP, F5, lt, (3, 1.4), (2, 0, 1, 4, 3) if lt > 1.4 else (2, 0, 1, 4))
    AL = (0, 1, 2, 3, 4)

    def portrait(g, x, y, k):
        c = g.c
        rr(c, x - 130 * k, y - 160 * k, 260 * k, 320 * k, 8, lg(x - 130 * k, 0, x + 130 * k, 0, (0, hx("#c99a54")), (1, hx("#6a4424"))))
        c.save()
        c.rectangle(x - 104 * k, y - 134 * k, 208 * k, 268 * k)
        c.clip()
        rr(c, x - 104 * k, y - 134 * k, 208 * k, 268 * k, 0, hx("#e8d8b4"))
        fig(g, YAI, x, y - 12 * k, .62 * k, .5, **REST, tint=(1, .95, .85), warm=None, cool=None)
        c.restore()

    def altar(g, x, y, k, t):
        c = g.c
        rr(c, x - 300 * k, y, 600 * k, 30 * k, 6, hx("#a8743f"))
        rr(c, x - 270 * k, y + 30 * k, 540 * k, 400 * k, 4, hx("#6a4428"))
        portrait(g, x, y - 170 * k, k)
        ell(c, x + 200 * k, y - 30 * k, 46 * k, 34 * k, hx("#e9dcc0"))
        for i in range(3):
            q = x + (186 + i * 14) * k
            rr(c, q, y - 170 * k, 4 * k, 130 * k, 2, hx("#b8503a"))
            ell(c, q + 2 * k, y - 172 * k, 5 * k, 5 * k, hx("#ffb04a"))
            for j in range(9):
                u = (t * .25 + j / 9 + i * .1) % 1
                ell(c, q + 22 * sin(u * 7 + i) * k, y - 180 * k - 260 * u * k, 9 * k * (1 + 2 * u), 9 * k * (1 + u), (1, 1, 1, .16 * (1 - u)))
        flower(c, x - 200 * k, y - 26 * k, 34 * k)
        flower(c, x - 150 * k, y - 16 * k, 26 * k, 0, 1)

    WAI = dict(l=(-12, 262), r=(12, 262))

    def f(g, t, lt, D):          # เต็มตัว: แม่จุดธูปหน้ารูปยาย
        z, _, _ = cam(lt, 1.0, 1.1)
        at = bg(g, "hall_s", z, 900, 560)
        altar(g, *at(1090, 620), .72 * z, t)
        X, Y = at(660, 330)
        fig(g, rp(PORN, turn=.45, gx=.6, gy=.2, mood="sad"), X, Y, .64 * z, t, **WAI, hl="grip", hr="grip", shadow=.35, tilt=4, **SEP)
        q = .64 * z
        for i in range(3):
            rr(g.c, X + (-8 + i * 7) * q, Y + 60 * q, 3 * q, 160 * q, 1, hx("#b8503a"))
        wai(g.c, X, Y + 256 * q, 1.0 * q, mul(PORN.skin, .92))
        sep(g, t)
        clue(g, lt, 5, *at(1500, 330), 1.6, True)
        hud(g, "เดือนก่อน", F5 + ((5,) if lt > 1.6 else ()), lt, (5, 1.6), AL + ((5,) if lt > 1.6 else ()))

    def h(g, t, lt, D):          # ใกล้มาก: ปากแม่ขยับ พนมมือ
        bg(g, "hall_s", 2.0, 900, 420, True, .05)
        s = 2.5 + .14 * u_(lt, 4)
        fig(g, rp(PORN, turn=.12, gy=.5, mood="sad" if lt < D * .6 else "smile", blink=.9), 930, 400, s, t, l=(-13, 236), r=(13, 236), hl="grip", hr="grip", talk=lt < D - .3, tilt=5, body=False, **SEP)
        wai(g.c, 930, 400 + 228 * s, 1.05 * s, mul(PORN.skin, .94))
        for i in range(8):
            u = (t * .2 + i / 8) % 1
            ell(g.c, 1500 + 70 * sin(u * 6 + i), 900 - 760 * u, 40 + 70 * u, 40 + 50 * u, (1, 1, 1, .08 * (1 - u)))
        sep(g, t)
        hud(g, "เดือนก่อน", F6, solved=F6)

    def i(g, t, lt, D):          # ข้ามไหล่: แม่เขียนเบอร์ลงสมุด
        bg(g, "hall_s", 1.9, 820, 480, True, .12)
        c = g.c
        rr(c, -60, 760, W + 120, 400, 0, lg(0, 760, 0, H, (0, hx("#b07a48")), (1, hx("#5a3a24"))))
        with g.at(780, 560, 1.0, -4):
            path(c, [(-430, -300), (430, -300), (500, 280), (-500, 280)])
            c.close_path()
            c.set_source(lg(-450, 0, 450, 0, (0, hx("#fff4d8")), (.49, hx("#e9d8b0")), (.5, hx("#c9b48a")), (.52, hx("#f4e6c4")), (1, hx("#fff4d8"))))
            c.fill()
            for q in range(6):
                rr(c, -400, -190 + q * 78, 370, 3, 1, hx("#8fa0b8", .5))
                rr(c, 40, -190 + q * 78, 380, 3, 1, hx("#8fa0b8", .5))
            g.text("สมุดยายบัว", -215, -228, 46, "kanitsb", hx("#6a4428"))
            for q, s in enumerate(("ไข่ 2 แผง", "ข้าวสาร", "ใบกะเพรา")):
                g.text(s, -390, -140 + q * 78, 42, "kanitm", hx("#5a5a72"), anchor="l")
            g.text("แม่ของต้น", 230, -150, 48, "kanitsb", hx("#24305c"))
            n = min(10, int(lt / max(D - .9, 1) * 11))
            number(g, 232, -64, 52, hx("#24305c"), n)
        x = 890 + 34 * min(10, n) + 5 * sin(t * 21)
        y = 540 - 2 * n + 4 * sin(t * 25)
        c.set_line_width(13)
        c.set_source_rgba(*hx("#2f5a9a"))
        c.move_to(x - 40, y)
        c.line_to(x + 60, y - 130)
        c.stroke()
        limb(c, (1420, 900), (x + 60, y + 40), 116, 80, PORN.skin)
        hand(c, x + 44, y + 16, 2.2, "grip", PORN.skin, 1, 2.2)
        ots(g, PORN, 1580, 620, 1.7, t, l="hide", r="hide", **BACK(SEP))
        sep(g, t)
        hud(g, "เดือนก่อน", F6, solved=F6)
    run(g, t, L, [a, b, c_, d_, e, f, h, i])


# ================================================================ 11 WARM
def songthaew(c, x, y, k, t):
    """รถสองแถวแดง ด้านข้าง หันซ้าย"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    ell(c, 0, 4, 360, 22, (0, 0, 0, .35))
    r = hx("#d8443a")
    rr(c, -110, -250, 430, 22, 8, hx("#f4ead4"))
    for q in (-90, 40, 170, 300):
        rr(c, q, -232, 10, 130, 2, hx("#d9d2c4"))
    rr(c, -80, -150, 380, 30, 6, hx("#4a6a9a"))
    rr(c, -110, -112, 436, 78, 10, lg(0, -112, 0, -34, (0, mul(r, 1.2)), (1, mul(r, .6))))
    rr(c, -110, -84, 436, 10, 0, hx("#ffe0a0"))
    path(c, [(-110, -34), (-110, -228), (-190, -228, -210, -210, -240, -130), (-330, -118, -346, -90, -346, -34)])
    c.close_path()
    c.set_source(lg(0, -228, 0, -34, (0, mul(r, 1.25)), (1, mul(r, .6))))
    c.fill()
    path(c, [(-126, -132), (-126, -212), (-176, -212, -192, -190, -214, -132)])
    c.close_path()
    c.set_source(lg(0, -212, 0, -132, (0, hx("#cfeaf4")), (1, hx("#5f8f9f"))))
    c.fill()
    ell(c, -334, -84, 12, 14, hx("#fff3c4"))
    for q in (-226, 206):
        ell(c, q, -36, 46, 46, hx("#1c1c22"))
        ell(c, q, -36, 24, 24, hx("#b8bcc8"))
    c.restore()


def warm(g, t, L, d):
    H5 = "คืนที่ 5"
    kd = lambda g, at, t, **k: _s().kit_dress(g, at, t, **k)
    YT = dict(tint=(.42, .36, .46), warm=(1, .62, .28), cool=(1, .8, .5))
    A = F6

    def a(g, t, lt, D):          # ครึ่งตัว: วางหู หันไปหาเงายาย
        bg(g, "kit", 1.5, 1180, 440, True)
        c = g.c
        r = move(lt, (0, 116, 80), (.9, 206, 330), (1.5, 120, 440))
        yai(g, 420, 1190, 1.24, t, "side", alpha=S1(lt, .5, .8), flip=False, **YT)
        fig(g, rp(TON, turn=.3 - .8 * S1(lt, .9), gx=.4 - 1.1 * S1(lt, .8), gy=.3 - .3 * S1(lt, .9), mood="sad"), 1080, 420, 1.32, t, l=(-116, 452), r=r, hr="grip" if lt < 1 else "rest",
            held=lambda c: handset(c, r[0] - 6, r[1] - 4, .12, .62) if lt < .95 else None, **FIRE)
        rr(c, 1330, 860, 700, 40, 6, hx("#a87a50"))
        rr(c, 1330, 900, 700, 200, 0, hx("#3a2822"))
        landline(c, 1560, 862, 1.05, lt < .95, t=t)
        hud(g, H5, A, solved=A)

    def b(g, t, lt, D):          # สองคน: ยืนข้างเตา
        z, _, _ = cam(lt, 1.2, 1.3)
        at = bg(g, "kit", z, 640, 520)
        kd(g, at, t, up=False)
        pan(g, at, t)
        steam(g, t, *at(400, 540), 7)
        yai(g, *at(610, 890), .86 * z, t, "back", cook=True, **YT)
        fig(g, rp(TON, turn=-.4, gx=-.6, gy=.3, mood="sad"), *at(960, 330), .66 * z, t, **REST, shadow=.4, **dict(GOLD, tint=(.95, .85, .75)))
        beam(g, *at(420, 560), 620, (1, .68, .3), .3)
        hud(g, H5, A, solved=A)

    c0 = ecu(rp(TONL, mood="smile"), "kit", (1, .72, .35), (-.2, .1), .1, GOLD, tears=.7, ga=.35, talk=True)

    def c_(g, t, lt, D):
        c0(g, t, lt, D)
        redeye(g, CX, 500, 4.1 + .16 * u_(lt, 4), .8)
        hud(g, H5, A, solved=A)

    def d_(g, t, lt, D):         # มุมต่ำ: ยายเอื้อมมือลูบหัว
        bg(g, "kit", 1.6, 760, 330, True, 0, -2)
        beam(g, 700, 300, 1000, (1, .75, .4), .4)
        yai(g, 520, 1330, 1.62, t, "side", hand=(190, -480), alpha=0 + .98, **YT)
        w = 14 * sin(lt * 2.6)
        fig(g, rp(TON, turn=-.15, gy=.5, mood="smile", blink=.95), 1130, 520, 1.32, t, **REST, tilt=-5 + w * .1, head=.95, **GOLD)
        c = g.c
        X, Y = 1040 + w, 320 - abs(w) * .2      # แขนยาวจากไหล่ถึงหัวต้น
        sl, sk = mul(YAI.cloth, .42, (1.0, .85, 1.05)), mul(YAI.skin, .52)
        limb(c, (560, 600), (800, 500), 116, 96, sl)
        limb(c, (800, 500), (X - 20, Y + 10), 74, 56, sk)
        hand(c, X + 14, Y + 6, -1.1, "open", sk, -1, 1.9)
        beam(g, X, Y, 260, (1, .9, .6), .45)
        hud(g, H5, A, solved=A)

    def e(g, t, lt, D):          # เต็มตัว: ครัวว่าง นาฬิกาเริ่มเดิน
        z, _, _ = cam(lt, 1.02, 1.2)
        at = bg(g, "kit_e", z, 1180, 460)
        kd(g, at, t, mm=1 + lt * .5, sec=(int(t) % 60) + e_out(min(1, (t % 1) * 5)) - 1, live=True)
        fig(g, rp(TON, turn=.4, gx=.6, gy=-.5, mood="shock" if lt < 1.2 else "smile"), *at(900, 330), .66 * z, t, **REST, shadow=.4, **GOLD)
        for i in range(26):      # ละอองแสงลอยขึ้นตรงที่ยายยืน
            u = (t * .25 + i * .173) % 1
            x, y = at(560 + 110 * sin(i * 1.37 + t * .6) * (.4 + .6 * ((i * .61) % 1)), 860 - 640 * u)
            ell(g.c, x, y, 5, 5, (1, .88, .55, .8 * (1 - u)))
        hud(g, H5, A, solved=A)

    def f(g, t, lt, D):          # ไกลมาก: เช้า แม่ลงจากรถ ต้นยืนรอ
        z, _, _ = cam(lt, 1.02, 1.12)
        at = bg(g, "dorm_d", z, 1020, 600)
        songthaew(g.c, *at(1560, 960), .92 * z, t)
        k = u_(lt - .3, 3)
        X, Y = at(1290 - 70 * k, 594 + 4 * abs(sin(lt * 5)))
        fig(g, rp(PORN, turn=-.4, gx=-.6), X, Y, .44 * z, t, shadow=.35, **dict(gait(lt * 5, .7), r=(120, 430)), hr="grip", held=lambda c: pinto(c, 122, 560, .5), **DAY)
        fig(g, rp(TON, turn=.4, gx=.6, mood="smile"), *at(860, 560), .48 * z, t, shadow=.35, l=(-118, 452), r=(196, 60 + 14 * sin(lt * 9)), hr="open", **DAY)
        dust(g, t, k=.5)
        hud(g, "เช้าวันใหม่", A, solved=A)

    def h(g, t, lt, D):          # ข้ามไหล่: แม่ยกปิ่นโต ติดกิ๊บ
        bg(g, "dorm_d", 1.6, 1150, 560, True)
        r = move(lt, (0, 116, 420), (.9, 160, 268), (9, 160, 268))
        fig(g, rp(PORN, turn=-.2, gx=-.4, mood="smile"), 1120, 410, 1.4, t, l=(84, 300), r=r, hl="open", hr="grip", tilt=-4, held=lambda c: pinto(c, r[0] - 6, r[1] + 114, .74), **DAY)
        beam(g, 1120 + 90 * 1.4, 410 - 88 * 1.4, 150, (1, 1, .8), .55 * S1(lt, 1.0) * (.8 + .2 * sin(t * 5)))
        ots(g, TON, 470, 650, 1.6, t, l="hide", r="hide", tint=(.72, .7, .74), warm=(1, .88, .6), cool=(1, .8, .5))
        if lt > 1.7:             # เทียบกับรูปบนผนัง
            k = pop(lt, 1.7)
            if k > .1:
                _s().old_photo(g, 1590, 560, .42 * k, 5, t, .0 + .9 * (1 - S1(lt, 2.1, .7)))
        hud(g, "เช้าวันใหม่", A, solved=A)

    def eat(g, at, k, t, lt, close=False):
        pass

    def i(g, t, lt, D):          # สองคน: แม่ลูกนั่งกินบนบันได
        z, _, _ = cam(lt, 1.0, 1.06)
        at = bg(g, "steps", z, 960, 560)
        k = 1.02 * z
        X, Y = at(660, 224)
        fig(g, rp(TON, turn=.4, gx=.6, mood="smile"), X, Y, k, t, l=(24, 400), r=(118, 300), hl="grip", hr="grip", feet=Sit.at(1), held=lambda c: (tray(c, 74, 384, .66), spoon(c, 116, 296, -.4, .9, True)), **DAY)
        X, Y = at(1230, 236)
        fig(g, rp(PORN, turn=-.4, gx=-.6, mood="smile"), X, Y, k * .97, t, l=(-110, 366), r=(-24, 392), feet=Sit.at(-1), seed=2, talk=lt < D - .5, tilt=-4, **DAY)
        pinto(g.c, *at(950, 742), .5 * z, tiers=2)
        dust(g, t, k=.6)
        hud(g, "เช้าวันใหม่", A, solved=A)

    def j(g, t, lt, D):          # ครึ่งตัว: คว่ำมือถือ ตักข้าว
        bg(g, "steps", 1.7, 960, 430, True)
        c = g.c
        fig(g, rp(PORN, turn=-.35, gx=-.6, mood="smile"), 1430, 440, 1.22, t, l=(-80, 440), r=(90, 446), seed=2, **DAY)
        q = S1(lt, .1, .7)
        l = move(lt, (.1, -120, 300), (.8, -200, 372), (1.2, -200, 372), (1.8, -44, 380))
        r = move(lt, (1.0, 96, 400), (1.7, 70, 356), (2.6, 34, 170), (9, 34, 170))
        fig(g, rp(TON, turn=.25, gx=.6 if lt > .9 else -.6, gy=.1 if lt > .9 else .5, mood="smile"), 760, 410, 1.34, t, l=l, r=r, hl="grip" if lt < 1 or lt > 1.8 else "rest", hr="grip", talk=lt < D - .8,
            held=lambda c: (tray(c, 20, 400, .8), spoon(c, r[0] - 4, r[1], -.5, 1, lt > 1.6), K.phone(c, l[0], l[1] + 6, .9 , 1.2 * q, q > .4) if lt < .95 else None), **DAY)
        rr(c, -60, 912, W + 120, 200, 0, lg(0, 912, 0, H, (0, hx("#d9b98a")), (1, hx("#8a6844"))))
        if lt >= .95:
            c.save()
            c.translate(492, 934)
            c.scale(1, .3)
            c.rotate(1.2)
            K.phone(c, 0, 0, 1.35, 0, True)
            c.restore()
        dust(g, t, k=.6)
        hud(g, "เช้าวันใหม่", A, solved=A)
    run(g, t, L, [a, b, c_, d_, e, f, h, i, j])


# ================================================================ 12 END
def schoolbag(c, x, y, k):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.set_line_width(13)
    c.set_source_rgba(*hx("#5a3a2a"))
    c.arc(0, -92, 28, math.pi, 2 * math.pi)
    c.stroke()
    rr(c, -96, -92, 192, 190, 36, lg(0, -92, 0, 98, (0, hx("#c8604a")), (1, hx("#7a2f28"))))
    rr(c, -68, 6, 136, 74, 16, hx("#a8483a"))
    rr(c, -96, -30, 192, 14, 3, hx("#e9c46a"))
    rr(c, -14, -36, 28, 28, 5, hx("#f4e0a0"))
    rr(c, 26, 34, 34, 30, 3, hx("#d9b48a"))              # รอยปะ
    c.restore()


def end(g, t, L, d):
    HN = "คืนถัดมา"
    N9 = dict(tint=(.62, .7, .92), warm=(1, .75, .4), cool=(.4, .62, 1))

    def a(g, t, lt, D):          # กดเฉียง: ปิ่นโตล้างสะอาดหน้าครัว
        z, _, _ = cam(lt, 1.0, 1.22, d=6)
        at = bg(g, "fl_k", z, 960, 540)
        x, y = at(960, 640)
        pinto60(g.c, x, y, 1.35 * z)
        beam(g, x + 200, y - 260, 900, (1, .88, .6), .3)
        for i in range(4):       # ประกายสะอาด
            q = max(0, sin(t * 2.2 + i * 1.6))
            X, Y = x + (-120, 90, -40, 130)[i] * z, y + (-150, -190, 20, -40)[i] * z
            for r in (0, math.pi / 2):
                g.c.save()
                g.c.translate(X, Y)
                g.c.rotate(r)
                ell(g.c, 0, 0, 26 * q + .1, 3 * q + .1, (1, 1, 1, .9))
                g.c.restore()
        dust(g, t)

    def b(g, t, lt, D):          # ใกล้มาก: กระดาษ ผมกินหมดแล้วครับ
        bg(g, "fl_k", 1.9, 960, 700, True, .05)
        pinto(g.c, 520, 1010, 2.0)
        with g.at(1180, 520, 1 + .04 * u_(lt), 3):
            c = g.c
            rr(c, -400, -214, 820, 450, 8, (0, 0, .02, .3))
            rr(c, -410, -230, 820, 450, 8, lg(0, -230, 0, 220, (0, hx("#fffaf0")), (1, hx("#e9dcbc"))))
            for q in range(4):
                rr(c, -370, -110 + q * 88, 740, 3, 1, hx("#8fa0b8", .4))
            g.text("ผมกินหมดแล้วครับ", 0, -40, 92, "kanitsb", hx("#24305c"))
            g.text("ต้น ห้อง 207", 200, 110, 50, "kanitm", hx("#5a6a92"))
            flower(c, 340, -160, 44, 0, .3)
        dust(g, t)

    def c_(g, t, lt, D):         # เต็มตัว: ลุงชมนั่งหลับในป้อม
        z, _, _ = cam(lt, 1.0, 1.08)
        at = bg(g, "booth_n", z, 960, 540, mult=(.62, .7, 1))
        c = g.c
        clock(g, *at(1130, 250), 70 * z, 7, 58, sec=(t * 1) % 60, dim=(.7, .78, 1))
        k = .92 * z
        X, Y = at(860, 330)
        rr(c, X - 170 * k, Y + 170 * k, 80 * k, 360 * k, 26, hx("#2b3448"))
        rr(c, X - 140 * k, Y + 506 * k, 300 * k, 40 * k, 14, hx("#34405a"))
        rr(c, X - 110 * k, Y + 546 * k, 22 * k, 160 * k, 4, hx("#1c2130"))
        rr(c, X + 100 * k, Y + 546 * k, 22 * k, 160 * k, 4, hx("#1c2130"))
        nod = 7 * sin(t * 1.1)
        fig(g, rp(CHOM, turn=.15, blink=1, talk=.3 + .2 * sin(t * 1.1)), X, Y, k, t, l=(-34, 392), r=(44, 396), feet=Sit.at(1), tilt=14 + nod, **N9)
        for i in range(3):
            u = (t * .35 + i / 3) % 1
            g.text("z", X + (150 + 120 * u) * k, Y - (90 + 190 * u) * k, 50 + 40 * u, "kanit", (.9, .95, 1, 1), a=1 - u, stroke=5, stroke_color=(.05, .08, .2, .7))
        beam(g, X, Y, 600, (1, .8, .45), .22)
        hud(g, HN)

    def d_(g, t, lt, D):         # ข้ามไหล่: ปิ่นโตหน้าป้อม
        z, _, _ = cam(lt, 1.35, 1.6, d=5)
        at = bg(g, "boothx", z, 1200, 700)
        x, y = at(1240, 880)
        pinto(g.c, x, y, .62 * z)
        beam(g, x, y - 90, 330, (1, .75, .35), .5)
        steam(g, t, x, y - 170 * z, 5)
        ots(g, CHOM, 430 - 10 * u_(lt), 640, 1.6, t, l="hide", r="hide", **BACK(N9))
        hud(g, HN)

    def e(g, t, lt, D):          # ใกล้มาก: เลข 0 9
        bg(g, "boothx", 2.4, 1000, 700, True, .35)
        beam(g, 960, 480, 800, (1, .78, .4), .35)
        slip(g, 960, 450, 3.0 + .15 * u_(lt), "0", "9", rot=4)
        hud(g, HN)

    def f(g, t, lt, D):          # ครึ่งตัว: หน้าถอดสี ดันปิ่นโตออก
        bg(g, "booth_n", 1.45, 960, 430, True, .1, mult=(.62, .7, 1))
        c = g.c
        k = S1(lt, .8, 1.0)
        r = move(lt, (.2, 60, 352), (.8, 120, 392), (1.8, 214, 392))
        pale = rp(CHOM, skin=hx("#bfa08a"), turn=-.2 * k + .1, gx=.4 - .9 * k, gy=.4 - .3 * k, mood="sad", age=1.0)
        fig(g, pale, 820, 410, 1.32, t, l=(-100, 420), r=r, hr="open", talk=lt < D - 1.0, tilt=-4 * k, **N9)
        rr(c, -60, 930, W + 120, 200, 0, lg(0, 930, 0, H, (0, hx("#5a5f78")), (1, hx("#22242e"))))
        pinto(c, 820 + r[0] * 1.32 + 176, 946, 1.05)
        hud(g, HN)

    def h(g, t, lt, D):          # มุมต่ำ: ไฟกะพริบ เงายายยืนนิ่งข้างหลัง
        on = sin(t * 23) + sin(t * 9.3) > -.5
        bg(g, "booth_n", 1.6, 900, 350, True, .05 if on else .6, 2, mult=(.62, .7, 1))
        yai(g, 1390, 1130, 1.42, t * .2, "side", flip=True, tint=(.13, .15, .24), warm=(.6, .8, 1), cool=(.5, .7, 1), alpha=.96)
        lk2 = N9 if on else dict(DRK, tint=(.3, .36, .55))
        fig(g, rp(CHOM, skin=hx("#bfa08a"), turn=.15, gx=.9 * S1(lt, .7), mood="shock"), 700, 400, 1.4, t, **REST, head=.94, squash=1.05, **lk2)
        hud(g, HN)

    def i(g, t, lt, D):          # ใกล้มาก: ตาลุงสั่น กระเป๋าเด็กสะท้อนในตา
        c = g.c
        bg(g, "booth_n", 2, 960, 500, True, .45, mult=(.5, .6, 1))
        s = 7.2 + .5 * u_(lt, 5)
        sh = 3 * sin(t * 34)
        X = 1010 + sh
        fig(g, rp(CHOM, skin=hx("#bfa08a"), mood="shock", eyeh=.95, gx=0, gy=0), X, 450, s, t, body=False, l="hide", r="hide", **N9)
        k = S1(lt, .8, 1.2)
        for ex in (X - s * (106 * .46 + 4), X + s * 54.5):
          with g.alpha(max(k, .01) * .96):
            q = s * 15
            c.save()
            c.arc(ex, 450 + 8 * s, q, 0, 7)
            c.clip()
            ell(c, ex, 450 + 8 * s, q, q, rg(ex, 450 + 8 * s, 0, q, (0, hx("#6a7fb0")), (1, hx("#141a30"))))
            rr(c, ex - q, 450 + 8 * s + q * .55, 2 * q, q, 0, hx("#2a2f4a"))
            schoolbag(c, ex, 450 + 8 * s + q * .16, q / 190)
            c.restore()
            ell(c, ex - q * .42, 450 + 8 * s - q * .5, q * .17, q * .2, (1, 1, 1, .9))
        beam(g, CX, 1150, 900, (.4, .6, 1), .3)
        z = S1(lt, D - 1.6, 1.4)
        shade(c, (.0, .01, .03), .0 + .9 * z * (lt > D - 1.6))
        if lt > D - 1.6:
            g.text("โปรดติดตามตอนต่อไป", CX, 480, 92, "kanit", hx("#ffd27a"), a=z)
        else:
            hud(g, HN)
    run(g, t, L, [a, b, c_, d_, e, f, h, i])


STORY = {"rise": rise, "mistake": mistake, "code": code, "twist": twist, "reveal": reveal, "warm": warm, "end": end}
