"""ฉากตอน pinto_2000 (ปิ่นโตตอนสองทุ่ม) — 1 ช็อตต่อ 1 บรรทัด ตามมุมกล้องในบท · "โดรน 60°" = กล้องกดเฉียง ไม่มองตรงลงจากบนหัว"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pinkit import *  # noqa: E402,F401,F403
from pinkit import K, POST, S, rp  # noqa: E402,F401

SUB_COLOR, SUB_PHRASES, SUB_TOP, SUB_SIZE = (1, 1, 1, 1), True, 960, 42
SUB_STROKE, SUB_SHADOW = None, 1.0
SUB_EDGE = ((5, .10), (3, .22))
BG = (.02, .02, .04, 1)
AMBIENCE = None
_names = ["hook", "ton", "first", "cctv", "clues", "rise", "mistake", "code", "twist", "reveal", "warm", "end"]
CAMERA = {n: "still" for n in _names}
TRANSITIONS = {n: "fade" for n in _names}
NO_IRIS = set()
sin = math.sin


# ================================================================ 1 HOOK
def s_hook(g, t, L, d):
    a = ecu(rp(TON, mood="shock"), "room_k", (1, .5, .2), (-.2, .2), .3, DRK | dict(warm=(1, .55, .25)), ga=.42)

    def b(g, t, lt, D):          # กดเฉียง: ปิ่นโตหน้าห้อง 207
        z, _, _ = cam(lt, 1.02, 1.16)
        at = bg(g, "fl_b", z, 960, 520)
        x, y = at(960, 640)
        mat(g.c, x, y + 30 * z, 1.15 * z)
        tint(g, (.62, .7, 1))
        beam(g, x, y - 60, 620, (1, .55, .2), .62)
        rr(g.c, *at(890, 70), 140 * z, 74 * z, 8, hx("#e9dcb8"))
        g.text("207", *at(960, 106), 54 * z, "kanit", hx("#3a2418"))
        pinto60(g.c, x, y, 1.35 * z)
        beam(g, x, y - 80, 420, (1, .6, .25), .3)
        steam(g, t, x, y - 190, 7)

    def c_(g, t, lt, D):         # มุมต่ำ: ไอร้อนลอยจากฝา ทางเดินว่าง
        z, _, _ = cam(lt, 1.5, 1.62)
        bg(g, "way_b", z, 1060, 560, True, .1, -3)
        beam(g, 760, 700, 760, (1, .52, .18), .55)
        pinto(g.c, 760, 900, 1.85 + .1 * u_(lt))
        steam(g, t, 740, 420, 12)
        steam(g, t + 3, 800, 440, 9)
        dust(g, t, (1, .7, .4))
    run(g, t, L, [a, b, c_])


# ================================================================ 2 TON
def typing(t, x=70, y=392, dx=0):
    return (-x + dx + 7 * sin(t * 13), y + 5 * sin(t * 17)), (x + dx + 7 * sin(t * 15 + 1), y + 5 * sin(t * 19 + 2))


def s_ton(g, t, L, d):
    def a(g, t, lt, D):          # เต็มตัว: นั่งตัดต่อ ถ้วยบะหมี่ซ้อน
        z, _, _ = cam(lt, 1.0, 1.06)
        at = bg(g, "room", z, 940, 560)
        k = .88 * z
        X, Y = at(740, 320)
        c = g.c
        rr(c, X - 150 * k, Y + 190 * k, 70 * k, 330 * k, 26, hx("#2b3448"))       # พนักเก้าอี้
        rr(c, X - 130 * k, Y + 500 * k, 290 * k, 40 * k, 16, hx("#34405a"))
        rr(c, X - 10 * k, Y + 536 * k, 24 * k, 150 * k, 6, hx("#1c2130"))
        rr(c, X - 100 * k, Y + 680 * k, 210 * k, 22 * k, 10, hx("#1c2130"))
        l, r = typing(t, 44, 390, 190)
        fig(g, rp(TON, turn=.5, gx=.8, gy=.25), X, Y, k, t, l=l, r=r, feet=Sit.at(1), lean=3, **SCR)
        x0, y0 = X + 120 * k, Y + 418 * k
        rr(c, x0, y0, 760 * k, 26 * k, 8, lg(0, y0, 0, y0 + 26 * k, (0, hx("#c79a6a")), (1, hx("#7a5438"))))
        for q in (640, 710):
            rr(c, x0 + q * k, y0 + 26 * k, 26 * k, 270 * k, 4, hx("#4a3426"))
        rr(c, x0 + 66 * k, y0 - 12 * k, 170 * k, 14 * k, 5, hx("#2a3040"))
        path(c, [(x0 + 330 * k, y0 - 300 * k), (x0 + 380 * k, y0 - 310 * k), (x0 + 380 * k, y0 - 40 * k), (x0 + 330 * k, y0 - 50 * k)])
        c.close_path()
        c.set_source_rgba(*hx("#23283a"))
        c.fill()
        rr(c, x0 + 324 * k, y0 - 298 * k, 9 * k, 246 * k, 3, hx("#cfeaff"))
        rr(c, x0 + 350 * k, y0 - 44 * k, 20 * k, 44 * k, 3, hx("#1c2030"))
        for i in range(4):
            cup(c, x0 + 520 * k + 5 * (i % 2), y0 - i * 52 * k, .8 * k, ("#d8503a", "#e8a03a", "#4f9a6a", "#d8503a")[i])
        cup(c, x0 + 640 * k, y0, .8 * k, "#e8a03a")
        beam(g, x0 + 320 * k, y0 - 170 * k, 520, (.6, .85, 1), .5 + .05 * sin(t * 7))
        tagc(g, lt, "ต้น", "ฟรีแลนซ์ตัดต่อวิดีโอ 27 ปี")

    def b(g, t, lt, D):          # ข้ามไหล่: ไทม์ไลน์เต็มจอ
        bg(g, "room", 1.7, 960, 420, True, .3)
        q = 10 * u_(lt)
        monitor(g.c, 640 - q, 110 - q, 1130 + 2 * q, 640 + q)
        editor(g, 640 - q, 110 - q, 1130 + 2 * q, 640 + q, t)
        rr(g.c, -60, 900, W + 120, 240, 0, lg(0, 900, 0, H, (0, hx("#5a4636")), (1, hx("#2a2230"))))
        beam(g, 1200, 430, 800, (.6, .85, 1), .22)
        ots(g, rp(TON), 380 - 14 * u_(lt), 610, 1.75, t, l="hide", r="hide", **BACK(SCR))

    def c_(g, t, lt, D):         # ใกล้มาก: จอมือถือ แม่โทรเข้า
        bg(g, "room", 1.9, 900, 560, True, .25)
        beam(g, 960, 480, 700, (.55, .8, 1), .35)
        phone_ui(g, 960 + 4 * sin(t * 50) * max(0, sin(t * 5)), 480, 1.1 + .05 * u_(lt), "mom", t, -4)

    def talkshot(low):
        def sh(g, t, lt, D):
            c = g.c
            if not low:          # ครึ่งตัว: หนีบมือถือกับไหล่ มือยังพิมพ์
                bg(g, "room", 1.55 + .05 * u_(lt), 1000, 440, True)
                l, r = typing(t, 78, 352)
                fig(g, rp(TON, turn=-.15, gx=-.2, gy=.5), 900, 400, 1.36, t, l=l, r=r, tilt=15, held=lambda c: K.phone(c, 122, 70, .92, .2, True), **SCR)
                rr(c, -60, 842, W + 120, 290, 0, lg(0, 842, 0, H, (0, hx("#6d5240")), (1, hx("#2a2230"))))
                keyboard(c, 900, 885, .84)
                with g.at(1470, 380, pop(lt, .15)):
                    path(c, [(-250, -60), (-330, 40, -330, 40, -236, 30)])
                    c.set_source_rgba(1, 1, 1, .95)
                    c.fill()
                    rr(c, -270, -110, 560, 210, 60, (1, 1, 1, .95))
                    g.text("แม่", 10, -58, 40, "kanitm", hx("#d86a7a"))
                    g.text("กินข้าวยังลูก", 10, 20, 74, "kanit", hx("#2b2430"))
            else:                # มุมต่ำ: นิ้วรัวคีย์บอร์ดอยู่หน้ากล้อง
                bg(g, "room", 1.7, 980, 300, True, .1, -2)
                l, r = typing(t * 1.2, 84, 338)
                fig(g, rp(TON, turn=.15, gx=.4, gy=.3, mood="worry"), 960, 330, 1.42, t, l=l, r=r, head=.9, squash=1.06, tilt=12, talk=lt < D - .4,
                    held=lambda c: K.phone(c, 116, 84, .85, .2, True), **SCR)
                rr(c, -60, 812, W + 120, 320, 0, lg(0, 812, 0, H, (0, hx("#7a5c46")), (1, hx("#2a2230"))))
                keyboard(c, 960, 872, 1.15)
                for sx, h in ((-1, l), (1, r)):
                    hand(c, 960 + h[0] * 1.42, 330 + h[1] * 1.46 + 10, 0, "rest", TON.skin, sx, 1.42)
            beam(g, 960, 980, 900, (.55, .82, 1), .3)
        return sh

    e0 = ecu(rp(TONL, mood="sad"), "room", (.5, .8, 1), (.1, -.8), .35, SCR, at=.7, ga=.3)

    def e(g, t, lt, D):          # ใกล้มาก: เหลือบมองจอที่ดับ
        e0(g, t, lt, D)
        phone_ui(g, 260, 800, .62, "off" if lt > .9 else "mom", t, 12)
        shade(g.c, (.01, .02, .06), .3 * S1(lt, .9, .3))

    def f(g, t, lt, D):          # ไกลมาก: หอเก่า ไฟเปิดห้องเดียว
        z, _, _ = cam(lt, 1.35, 1.03, d=5)
        at = bg(g, "dorm", z, 960 + 140 * (z - 1.03), 540 - 330 * (z - 1.03))
        beam(g, *at(1130, 320), 200 * z, (1, .8, .45), .35 + .05 * sin(t * 6))
    run(g, t, L, [a, b, c_, talkshot(0), talkshot(1), e, f])


# ================================================================ 3 FIRST
def food_hands(g, w, x, y, s, t, k, lt=9.0, eaten=0.0, **kw):
    """ถือชั้นปิ่นโตเปิดสองมือ"""
    yy = 318 + 4 * sin(t * 1.4)
    fig(g, w, x, y, s, t, l=(-106, yy), r=(106, yy), hl="grip", hr="grip", held=lambda c: tray(c, 0, yy - 16, .98, "egg", eaten), **kw)


def s_first(g, t, L, d):
    H1 = "คืนที่ 1"

    def a(g, t, lt, D):          # ครึ่งตัว + นาฬิกาสองทุ่ม
        bg(g, "room_y", 1.45 + .04 * u_(lt), 1060, 420, True)
        clock(g, 1370, 400, 190, 7 if lt < D * .55 else 8, 59 if lt < D * .55 else 0, sec=(56 + lt / D * 8) % 60)
        l, r = typing(t, 70, 420)
        fig(g, rp(TON, turn=.45, gx=.75 * S1(lt, .8), gy=-.1), 690, 410, 1.32, t, l=l, r=r, tilt=2, **YEL)
        hud(g, H1)

    def b(g, t, lt, D):          # ใกล้มาก: ลูกบิดสั่น
        s = max(0, 1 - abs(lt - .5) / .28) + max(0, 1 - abs(lt - 1.15) / .28)
        knob_door(g, "#8a6238", 1150, 520, 1.9, s, t)
        beam(g, 1000, 200, 1100, (1, .8, .45), .22)
        for i, q in enumerate((.32, .98)):
            k = pop(lt, q)
            if k > .1:
                with g.at(430 + i * 90, 380 + i * 210, k, -8 + i * 12):
                    g.text("ก๊อก", 0, 0, 150, "kanit", hx("#ffe3a0"), stroke=10, stroke_color=(.1, .05, .02, .85))
        hud(g, H1)

    def c_(g, t, lt, D):         # ข้ามไหล่: แง้มประตู ทางเดินว่าง
        o = S1(lt, .1, .9)
        at = bg(g, "way", 1.8, 420, 520, True, .05)
        dust(g, t, k=.6)
        c = g.c
        rr(c, *at(184, 210), 132 * 1.8, 78 * 1.8, 14, hx("#d9c7a0"))
        g.text("214", *at(250, 249), 90, "kanit", hx("#5a4230"))
        w = 1500 * (1 - o * .86)
        x0 = 1840 - w
        rr(c, x0, -20, w, 1200, 0, lg(x0, 0, x0 + w, 0, (0, hx("#6e4c2e")), (1, hx("#3a2618"))))
        rr(c, x0, -20, 16, 1200, 0, hx("#a87a4c"))
        ell(c, x0 + 60, 560, 30, 30, hx("#e0b45a"))
        rr(c, 1840, -20, 200, 1200, 0, hx("#2a1c14"))
        rr(c, -20, -20, 200, 1200, 0, hx("#2a1c14"))
        beam(g, 800, 400, 900, (1, .82, .5), .2 * o)
        ots(g, rp(TON), 520, 640, 1.7, t, l="hide", r="hide", tilt=5 * sin(max(0, lt - .9) * 1.6), **BACK(YEL))
        hud(g, H1)

    def d_(g, t, lt, D):         # กดเฉียง: ปิ่นโตเขียวที่พื้น
        z, _, _ = cam(lt, 1.0, 1.2)
        at = bg(g, "fl", z, 960, 540)
        x, y = at(960, 650)
        mat(g.c, x, y + 30 * z, 1.15 * z)
        pinto60(g.c, x, y, 1.35 * z)
        steam(g, t, x, y - 190, 6)
        hud(g, H1)

    def e(g, t, lt, D):          # ใกล้มาก: ดอกแก้วที่หูหิ้ว
        bg(g, "way", 1.9, 1000, 560, True, .05)
        k = 3.3 + .2 * u_(lt)
        pinto(g.c, 800, 1240, k)
        beam(g, 1000, 380, 460, (1, .95, .7), .3)
        dust(g, t)
        clue(g, lt, 0, 1540, 420, 1.0)
        hud(g, H1, (0,), lt, (0, 1.0))

    def f(g, t, lt, D):          # ครึ่งตัว: เปิดชั้นบน
        bg(g, "room_y", 1.4 + .04 * u_(lt), 1000, 440, True)
        food_hands(g, rp(TON, turn=.05, gy=.8, mood="shock" if lt < 1 else "smile"), 860, 400, 1.36, t, 1, tilt=2, **YEL)
        steam(g, t, 860, 780, 9)
        clue(g, lt, 1, 1480, 420, 1.4)
        hud(g, H1, (0, 1), lt, (1, 1.4))

    def h(g, t, lt, D):          # ใกล้มาก: กระดาษใต้ชั้นล่าง 0 8
        bg(g, "fl", 1.5, 960, 700, True, .15)
        c = g.c
        k = S1(lt, .2, .8)
        slip(g, 960, 560, 2.5, "0", "8", rot=-4)
        c.save()                 # ก้นปิ่นโตเลื่อนขึ้นเผยกระดาษ
        c.translate(960 + 60 * k, 470 - 520 * k)
        rr(c, -520, -420, 1040, 520, 90, lg(-520, 0, 520, 0, (0, mul(hx("#3f9a6c"), .85)), (.25, mul(hx("#3f9a6c"), 1.45)), (.6, hx("#3f9a6c")), (1, mul(hx("#3f9a6c"), .42))))
        rr(c, -530, 80, 1060, 34, 14, hx("#dfe6ea"))
        c.restore()
        clue(g, lt, 2, 1600, 780, 1.8)
        hud(g, H1, (0, 1, 2), lt, (2, 1.8))

    F1 = (0, 1, 2)

    def i(g, t, lt, D):          # สองคน: ยื่นปิ่นโตให้ลุงชมดู
        bg(g, "way", 1.35, 1010, 520, True)
        r = move(lt, (0, 110, 400), (.8, 170, 330))
        fig(g, rp(TON, turn=.45, gx=.7, mood="worry"), 600, 410, 1.3, t, l=(r[0] - 112, r[1] + 6), r=r, hl="grip", hr="grip", talk=lt < D - .4, held=lambda c: pinto(c, r[0] - 40, r[1] + 122, .72), **YEL)
        fig(g, rp(CHOM, turn=-.35, gx=-.6, gy=.5, mood="shock" if lt > 1 else "calm"), 1330, 420, 1.26, t, l=(-128, 430), r=(100, 330), hr="grip", seed=2, held=lambda c: torch(c, 90, 330, -2.6), **YEL)
        tagc(g, lt, "ลุงชม", "ยามหอบุญรักษา 60 ปี")
        hud(g, H1, F1)

    def j(g, t, lt, D):          # มุมต่ำ: ลุงยิ้มกว้าง คว้าช้อน
        bg(g, "way", 1.5, 1000, 380, True, 0, 3)
        r = move(lt, (.3, 176, 330), (1.1, 150, 168), (9, 150, 168))
        fig(g, rp(CHOM, turn=.1, gx=.2, gy=.2, mood="smile"), 900, 380, 1.5, t, l=(-104, 360), r=r, hl="grip", hr="grip", head=.92, squash=1.06, talk=lt < D - .3, tilt=3 * sin(lt * 2.4),
            held=lambda c: (spoon(c, r[0], r[1] - 8, .12, 1.25), pinto(c, -76, 486, .62)), **YEL)
        hud(g, H1, F1)

    def k_(g, t, lt, D):         # เต็มตัว: ลุงนั่งกินบนบันได
        z, _, _ = cam(lt, 1.0, 1.05)
        at = bg(g, "steps", z, 960, 560, mult=(.55, .5, .62))
        k = .92 * z
        X, Y = at(1000, 270)
        r = move(lt % 1.9, (0, 60, 372), (.6, 34, 176), (.95, 34, 176), (1.5, 60, 372), lag=.05)
        beam(g, X, Y, 700, (1, .8, .45), .4)
        fig(g, rp(CHOM, turn=.15, gy=.6, mood="smile", talk=.4 * abs(sin(t * 7))), X, Y, k, t, l=(-40, 400), r=r, hl="grip", hr="grip", feet=Sit.at(1),
            held=lambda c: (tray(c, 30, 378, .72), spoon(c, r[0] - 6, r[1] + 4, -.5, .9, .3 < lt % 1.9 < 1.0)), **YEL)
        fig(g, rp(TON, turn=.35, gx=.8, mood="worry"), *at(520, 220), .8 * z, t, **REST, seed=2, shadow=.4, **YEL)
        hud(g, H1, F1)

    m0 = ecu(rp(CHOM, mood="sad"), "way", (1, .75, .4), (0, .2), -.1, YEL, tears=1, ga=.25, sc=3.0, y=560)

    def m(g, t, lt, D):
        m0(g, t, lt, D)
        hud(g, H1, F1)
    run(g, t, L, [a, b, c_, d_, e, f, h, i, j, k_, m])


# ================================================================ 4 CCTV
def s_cctv(g, t, L, d):
    H2, F = "คืนที่ 2", (0, 1, 2)

    def pair(m1, m2, spoon_y=None, gz=0.0):
        """สองคนหน้าจอในป้อม (จอหันหลังให้กล้อง)"""
        def sh(g, t, lt, D):
            bg(g, "booth", 1.3 + .03 * u_(lt), 960, 440, True)
            fig(g, rp(TON, turn=.2, gx=.3 + gz, gy=.55, mood=m1), 660, 400, 1.26, t, l=(-116, 452), r=(116, 452), tilt=3, **GRN)
            r = spoon_y(lt) if spoon_y else (112, 250)
            fig(g, rp(CHOM, turn=-.25, gx=-.4 + gz, gy=.55, mood=m2), 1180, 410, 1.26, t, l=(-126, 452), r=r, hr="grip", seed=2, tilt=-3, held=lambda c: spoon(c, r[0], r[1] - 4, .1, 1.05), **GRN)
            c = g.c
            rr(c, -60, 880, W + 120, 300, 0, lg(0, 880, 0, H, (0, hx("#6a5a3e")), (1, hx("#22261a"))))
            rr(c, 730, 660, 420, 236, 18, lg(0, 660, 0, 896, (0, hx("#2f3a38")), (1, hx("#121816"))))
            for i in range(5):
                rr(c, 860, 708 + i * 22, 160, 8, 4, hx("#0c100e"))
            beam(g, 940, 640, 620, (.4, 1, .65), .42 + .06 * sin(t * 9))
        return sh

    p1 = pair("calm", "smile")

    def a(g, t, lt, D):
        p1(g, t, lt, D)
        hud(g, H2, F)

    def big(tm, state, sh_=None, heads=1):
        def sh(g, t, lt, D):
            bg(g, "booth", 1.6, 900, 420, True, .35)
            st = state(lt, D) if callable(state) else state
            q = 14 * u_(lt)
            x, y, w, h = 470 - q, 130 - q * .6, 1000 + 2 * q, 640 + q
            monitor(g.c, x, y, w, h)
            cctv(g, x, y, w, h, t, tm(lt, D) if callable(tm) else tm, st, sh_(lt, D) if sh_ else None)
            beam(g, 970, 450, 900, (.4, 1, .65), .2 if st != "dark" else .06)
            if heads:
                ots(g, TON, 250, 690, 1.45, t, l="hide", r="hide", **BACK(GRN))
                ots(g, CHOM, 1690, 720, 1.4, t, l="hide", r="hide", seed=2, **BACK(GRN))
            hud(g, H2, F)
        return sh
    b = big("19:59", "on")
    e0 = ecu(rp(TONL, mood="worry"), "booth", (.4, 1, .6), (-.1, .1), 0, GRN, ga=.3)

    def c_(g, t, lt, D):         # ใกล้มาก: ตาจ้องตัวเลขเวลา
        e0(g, t, lt, D)
        n = 57 + min(2, int(lt / (D * .32)))
        u = lt % (D * .32)
        with g.at(960, 830, 1 + .18 * max(0, 1 - u / .25)):
            g.text(f"19:59:{n}", 0, 0, 130, "kanit", hx("#b8ffd0"), stroke=9, stroke_color=(0, .08, .04, .85))
        hud(g, H2, F)
    f_ = big("20:00", lambda lt, D: "dark" if lt > .9 or .35 < lt < .5 or .6 < lt < .72 else "on")

    def e(g, t, lt, D):          # กดเฉียง: ไฟติด ปิ่นโตอยู่แล้ว
        z, _, _ = cam(lt, 1.06, 1.2)
        on = lt > .75 or .3 < lt < .42
        at = bg(g, "fl_g", z, 960, 540, dim=0 if on else .86)
        x, y = at(960, 650)
        if on:
            mat(g.c, x, y + 30 * z, 1.15 * z)
            pinto60(g.c, x, y, 1.3 * z)
            tint(g, (.72, 1, .8))
            beam(g, x, y - 80, 640, (.7, 1, .8), .25 + .5 * max(0, 1 - abs(lt - .8) / .3))
            steam(g, t, x, y - 180, 6)
        hud(g, H2, F)
    p2 = pair("shock", "worry", lambda lt: move(lt, (.5, 112, 250), (1.9, 104, 440)))

    def f(g, t, lt, D):
        p2(g, t, lt, D)
        hud(g, H2, F)

    def h(g, t, lt, D):          # มุมต่ำ: เงาหลังค่อมผ่านขอบจอ
        big("20:01", "box", lambda lt, D: u_(lt - .5, D - .6), 0)(g, t, lt, D)
        fig(g, rp(TON, turn=.4, gx=.8, mood="shock"), 230, 470, 1.35, t, **REST, **GRN)
        hud(g, H2, F)
    run(g, t, L, [a, b, c_, f_, e, f, h])


# ================================================================ 5 CLUES
def old_photo(g, x, y, k, rot, t, fade=1.0):
    """รูปเก่า: ยายบัวถือปิ่นโต + เด็กสาวหน้าจาง ติดกิ๊บดอกแก้ว"""
    c = g.c
    with g.at(x, y, k, rot):
        rr(c, -392, -300, 800, 620, 10, (0, 0, .02, .45))
        rr(c, -400, -310, 800, 620, 10, lg(-400, -310, 400, 310, (0, hx("#a8744a")), (1, hx("#4f2f1c"))))
        rr(c, -352, -262, 704, 524, 4, hx("#efe2c4"))
        c.save()
        c.rectangle(-326, -236, 652, 472)
        c.clip()
        rr(c, -326, -236, 652, 472, 0, lg(0, -236, 0, 236, (0, hx("#e8d2a0")), (1, hx("#b8925c"))))
        for i in range(9):
            rr(c, -326 + i * 76, -236, 3, 380, 0, hx("#a8844f", .6))
        h = dict(warm=None, cool=None, tint=(1, .9, .72))
        fig(g, rp(PORN0, turn=-.1, mood="smile"), 128, -70, .82, .5, l=(-96, 450), r=(100, 440), **h)
        if fade:
            ell(c, 128, -52, 94, 112, rg(128, -56, 20, 112, (0, (.93, .85, .68, .97 * fade)), (.72, (.92, .83, .65, .9 * fade)), (1, (.9, .8, .6, 0))))
        q = 128 + 88 * .82
        flower(c, q, -70 - 78 * .82, 24)
        fig(g, YAI, -122, -44, .82, .5, l=(-90, 440), r=(20, 330), hr="grip", tilt=5, lean=3, held=lambda c: pinto(c, 20, 438, .62), **h)
        c.set_source_rgba(.75, .5, .2, .16)
        c.paint()
        path(c, [(-326, 60), (-150, -236), (-40, -236), (-300, 236), (-326, 236)])
        c.close_path()
        c.set_source_rgba(1, 1, 1, .13)
        c.fill()
        c.restore()


def kit_dress(g, at, t, mm=0.0, ring=0.0, up=False, sec=None, dim=(1, 1, 1), hh=8, live=False):
    """นาฬิกา + โทรศัพท์สายขาดในครัว"""
    z = at.z
    clock(g, *at(1500, 250), 96 * z, hh, mm, not live, sec, dim)
    landline(g.c, *at(1560, 640), .78 * z, up, ring, t)


def s_clues(g, t, L, d):
    H2, F = "คืนที่ 2", (0, 1, 2)

    def a(g, t, lt, D):          # ไกลมาก: ยืนคนเดียวในโถง
        z, _, _ = cam(lt, 1.12, 1.0)
        at = bg(g, "hall", z, 960, 560)
        lock(g.c, *at(1590, 532), .5 * z)
        X, Y = at(980, 548)
        fig(g, rp(TON, turn=.4, gx=.7, mood="worry"), X, Y, .42 * z, t, l=(-130, 460), r=(130, 380), hr="grip", shadow=.45, held=lambda c: K.phone(c, 130, 360, .9, .2), **OLD)
        beam(g, X + 60, Y + 150, 160, (.8, .92, 1), .35)
        hud(g, H2, F)

    def b(g, t, lt, D):          # ข้ามไหล่: ส่องมือถือดูผนังรูป
        q = u_(lt, 4)
        bg(g, "hall", 1.9, 420 + 170 * q, 330, False, .5)
        beam(g, 1080, 420, 620, (1, .93, .78), .62)
        N_ = move(lt, (0, 150, 210), (3, 176, 190))
        fig(g, rp(TONL), 560, 640, 1.6, t, l="hide", r=N_, hr="grip", back=True, body=False, held=lambda c: K.phone(c, N_[0], N_[1] - 40, 1.1, .1), **BACK(OLD))
        hud(g, H2, F)

    def c_(g, t, lt, D):         # ใกล้มาก: รูปยายกับเด็กสาวหน้าจาง
        z, x, y = cam(lt, 1.0, 1.22, 0, -90, 0, 10, D)
        bg(g, "hall", 2.4, 560, 330, True, .2)
        old_photo(g, 960 + x, 490 + y, 1.18 * z, -1.5, t)
        beam(g, 900, 420, 800, (1, .9, .65), .2)
        dust(g, t, k=.6)
        hud(g, H2, F)

    def d_(g, t, lt, D):         # ครึ่งตัว: เดินผ่านรูปไป ไม่สังเกตกิ๊บ
        bg(g, "hall", 1.7, 560, 380, True, .2)
        old_photo(g, 1330, 400, .92, 1, t)
        beam(g, 1330 + 92, 325, 130, (1, 1, .9), .35 + .2 * sin(t * 4))
        X = 900 - 130 * lt
        p = lt * 4.4
        fig(g, rp(TON, turn=-.5, gx=.4 - 1.1 * S1(lt, .5), mood="calm"), X, 430 + 6 * abs(sin(p)), 1.32, t, **gait(p, .7), **OLD)
        hud(g, H2, F)

    def e(g, t, lt, D):          # กดเฉียง: ประตูครัวคล้องกุญแจสนิม
        z, _, _ = cam(lt, 1.7, 2.0)
        at = bg(g, "hall", z, 1470, 520, False, .12, -4)
        lock(g.c, *at(1590, 540), .74 * z)
        x, y = at(1440, 580)
        c = g.c
        c.set_line_width(9 * z)  # โซ่
        for i in range(9):
            c.set_source_rgba(*hx("#8a6a50" if i % 2 else "#5a4234"))
            q = at(1420 + i * 21, 536 + 5 * sin(i))
            c.save()
            c.translate(*q)
            c.scale(1.5, 1)
            c.arc(0, 0, 7 * z, 0, 7)
            c.restore()
            c.set_line_width(4 * z)
            c.stroke()
        dust(g, t, k=.8)
        hud(g, H2, F)

    e0 = ecu(rp(TONL, mood="worry"), "hall", (1, .8, .5), (-.4, .4), .1, dict(OLD, tint=(.7, .6, .5)), ga=.15, x=960)

    def f(g, t, lt, D):          # ใกล้มาก: ตาแนบช่องประตู
        e0(g, t, lt, D)
        c = g.c
        for y0, h in ((-20, 330), (700, 400)):
            rr(c, -20, y0, W + 40, h, 0, lg(0, y0, 0, y0 + h, (0, hx("#3a4c3e")), (1, hx("#26332a"))))
        for x in range(0, W, 240):
            rr(c, x, -20, 6, 330, 0, hx("#1a241e"))
            rr(c, x, 700, 6, 400, 0, hx("#1a241e"))
        rr(c, -20, 304, W + 40, 10, 0, hx("#6f8a72"))
        rr(c, -20, 696, W + 40, 10, 0, hx("#6f8a72"))
        hud(g, H2, F)

    def slot(g):
        c = g.c                  # มองผ่านช่องประตู
        c.set_source(lg(0, 0, 330, 0, (0, (.03, .05, .04, 1)), (.75, (.03, .05, .04, .96)), (1, (.03, .05, .04, 0))))
        c.paint()
        c.set_source(lg(W, 0, W - 260, 0, (0, (.03, .05, .04, 1)), (.75, (.03, .05, .04, .96)), (1, (.03, .05, .04, 0))))
        c.paint()

    def h(g, t, lt, D):          # เต็มตัว: ในครัว นาฬิกาหยุดสองทุ่ม
        z, _, _ = cam(lt, 1.0, 1.18)
        at = bg(g, "kit_k", z, 1100, 470)
        kit_dress(g, at, t, dim=(.62, .72, .9))
        tint(g, (.95, .88, .74))
        beam(g, *at(1500, 250), 300, (1, .95, .8), .4)
        dust(g, t, (.8, .9, 1), .7)
        slot(g)
        clue(g, lt, 3, *at(960, 640), 1.3)
        hud(g, H2, F + (3,), lt, (3, 1.3))

    def i(g, t, lt, D):          # ใกล้มาก: โทรศัพท์ครีม สายขาด
        bg(g, "kit_k", 2.2, 1500, 520, True)
        rr(g.c, -60, 760, W + 120, 400, 0, lg(0, 760, 0, H, (0, hx("#5f5a58")), (1, hx("#24242e"))))
        z = 2.4 + .14 * u_(lt)
        landline(g.c, 800, 800, z, t=t)
        tint(g, (.8, .84, .92))
        beam(g, 1270, 860, 300, (1, .9, .7), .35 * S1(lt, .8))
        clue(g, lt, 4, 1590, 420, 1.2)
        hud(g, H2, F + (3, 4), lt, (4, 1.2))

    def j(g, t, lt, D):          # สองคน: ลุงกระซิบ
        bg(g, "hall", 1.5, 1330, 420, True, .05)
        fig(g, rp(TON, turn=.3, gx=.5, mood="shock" if lt > D * .5 else "worry"), 690, 420, 1.3, t, **REST, tilt=4, **OLD)
        r = (-40, 176)
        fig(g, rp(CHOM, turn=-.45, gx=-.6, mood="worry"), 1160, 410, 1.26, t, l=(-60, 170), r=(120, 450), hl="open", seed=2, lean=-5, tilt=-5, talk=lt < D - .4, **OLD)
        hud(g, H2, F + (3, 4))
    run(g, t, L, [a, b, c_, d_, e, f, h, i, j])


from pinstory import STORY  # noqa: E402

SCENES = {"hook": s_hook, "ton": s_ton, "first": s_first, "cctv": s_cctv, "clues": s_clues, **STORY}
