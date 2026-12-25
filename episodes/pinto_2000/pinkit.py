"""พร็อพ / HUD / ตัวช่วยช็อต ตอน pinto_2000"""
import math
import os
import sys
from dataclasses import replace as rp  # noqa: F401

import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
_p = list(sys.path)
import pincast as Q  # noqa: E402
import pinsets as S  # noqa: E402
sys.path.insert(0, os.path.join(HERE, "..", "pump_0200"))
import kit as PK  # noqa: E402
sys.path[:] = _p + [q for q in (os.path.join(HERE, "..", "pump_0200"), os.path.join(HERE, "..", "note_317")) if q not in _p]
from cast import ell, gait, hand, limb, move, rr  # noqa: E402,F401
from gfx import H, W, e_io, e_out  # noqa: E402,F401
from heads import hx, lg, mul, path, rg  # noqa: E402,F401

K = PK.K
CX, CY = W / 2, H / 2
u_, cam, beam, dust, pop, run, steam = PK.u_, PK.cam, PK.beam, PK.dust, PK.pop, PK.run, K.steam
torch, cone, tear, S1 = PK.torch, PK.cone, PK.tear, PK.S1
fig, Sit, yai, flower = Q.fig, Q.Sit, Q.yai, Q.flower
TON, CHOM, PORN, PORN0, YAI = Q.TON, Q.CHOM, Q.PORN, Q.PORN0, Q.YAI
TONL = rp(TON, phones=False)


def ots(g, w, *a, **k):
    Q.ots(g, rp(w, phones=False), *a, **k)


lk = lambda t, w, c: dict(tint=t, warm=w, cool=c)
BLU = lk((.55, .66, .9), (1, .62, .3), (.4, .65, 1))
SCR = lk((.82, .92, 1), (.6, .85, 1), (.5, .8, 1))
YEL = lk((1, .92, .78), (1, .82, .45), (1, .72, .4))
CLD = lk((.8, .9, .96), (1, .85, .6), (.55, .85, 1))
GRN = lk((.72, .95, .8), (.5, 1, .7), (.4, 1, .65))
OLD = lk((.95, .85, .7), (1, .8, .5), (.9, .7, .5))
PUR = lk((.78, .7, .98), (.95, .55, 1), (.5, .6, 1))
GRY = lk((.76, .79, .84), (.85, .88, .95), (.8, .85, .95))
DRK = lk((.38, .46, .62), (.5, .75, 1), (.45, .7, 1))
FIRE = lk((.95, .82, .72), (1, .6, .25), (.35, .5, 1))
SEP = lk((1, .9, .72), (1, .85, .5), (1, .75, .4))
GOLD = lk((1, .92, .8), (1, .78, .4), (1, .7, .35))
DAY = lk((1, .97, .92), (1, .88, .6), (1, .8, .5))
NGT = lk((.6, .7, .9), (1, .75, .4), (.4, .65, 1))
BACK = lambda d: dict(d, tint=tuple(q * .55 for q in d["tint"]))
REST = dict(l=(-118, 454), r=(118, 454))


def bg(g, name, z=1.1, fx=CX, fy=CY, blur=False, dim=0.0, rot=0.0, mult=None):
    """วาดฉาก คืนฟังก์ชันแปลงพิกัดฉาก -> จอ"""
    c = g.c
    c.save()
    c.translate(CX, CY)
    c.rotate(math.radians(rot))
    c.scale(z, z)
    c.translate(-fx, -fy)
    c.set_source_surface(S.get(name, blur), 0, 0)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    c.restore()
    if mult:
        c.save()
        c.set_operator(cairo.OPERATOR_MULTIPLY)
        c.set_source_rgb(*mult)
        c.paint()
        c.restore()
    if dim:
        c.set_source_rgba(.01, .02, .05, dim)
        c.paint()
    r = math.radians(rot)

    def at(x, y):
        a, b = (x - fx) * z, (y - fy) * z
        return CX + a * math.cos(r) - b * math.sin(r), CY + a * math.sin(r) + b * math.cos(r)
    at.z = z
    return at


def two(a, b, f=.5):
    return PK.two(a, b, f)


def ecu(w, name="room", glow=(.5, .8, 1), gx=(-.3, .3), gy=.1, k=None, z=1.7, tears=0, at=.5, ga=.35, dim=.2, over=None, sc=4.1, y=500, fx=960, talk=False, x=CX, sy=1080):
    """ใกล้มากที่ดวงตา"""
    def sh(g, t, lt, D):
        bg(g, name, z + .05 * u_(lt), fx, 500, True, dim)
        q = gx[0] + (gx[1] - gx[0]) * S1(lt, at, .7)
        s = sc + .16 * u_(lt, 4)
        fig(g, rp(w, gx=q, gy=gy, blink=max(w.blink, max(0, 1 - abs(lt - .3) / .1))), x, y, s, t, body=False, l="hide", r="hide", rk=.8, talk=talk, **(k or SCR))
        if tears:
            tear(g, x, y, s, t, tears)
        beam(g, CX, sy, 1000, glow, ga + .04 * math.sin(t * 3))
        if over:
            over(g, t, lt, D, s)
    return sh


# ---------------------------------------------------------------- ปิ่นโต
GR = hx("#3f9a6c")


def pinto(c, x, y, k, tiers=3, fl=1.0, wilt=0.0, lid=True):
    """ปิ่นโตเคลือบเขียว มุมระดับตา · จุดกำเนิด = กลางก้น สูง ~330"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    top = -tiers * 66 - 8
    ell(c, 0, 2, 122, 14, (0, 0, .02, .4))
    c.set_line_width(12)                                    # โครงหูหิ้ว
    c.set_source(lg(-108, 0, 108, 0, (0, hx("#e8edf0")), (.5, hx("#8f9aa2")), (1, hx("#5a646c"))))
    path(c, [(-104, -10), (-104, top + 4), (-104, top - 100, 104, top - 100, 104, top + 4), (104, -10)])
    c.stroke()
    rr(c, -36, top - 88, 72, 20, 10, lg(0, top - 88, 0, top - 68, (0, hx("#c98a54")), (1, hx("#6a3f24"))))
    for i in range(tiers):
        y0 = -66 * (i + 1)
        rr(c, -92, y0, 184, 64, 13, lg(-92, 0, 92, 0, (0, mul(GR, .85)), (.22, mul(GR, 1.45)), (.5, GR), (1, mul(GR, .42))))
        rr(c, -96, y0 - 5, 192, 11, 5, lg(-96, 0, 96, 0, (0, hx("#cfd8dc")), (.25, hx("#ffffff")), (1, hx("#5f6a70"))))
        for q in range(3):                                  # ลายดอกบนเคลือบ
            flower(c, -44 + q * 40, y0 + 34, 10, 0, q + i)
        c.save()
        c.rectangle(-66, y0 + 10, 9, 44)
        c.set_source_rgba(1, 1, 1, .3)
        c.fill()
        c.restore()
    if lid:
        path(c, [(-94, top + 6), (-88, top - 26, -40, top - 38, 0, top - 38), (40, top - 38, 88, top - 26, 94, top + 6)])
        c.close_path()
        c.set_source(lg(-92, 0, 92, 0, (0, GR), (.25, mul(GR, 1.6)), (.5, mul(GR, 1.05)), (1, mul(GR, .45))))
        c.fill()
        ell(c, 0, top - 40, 13, 9, hx("#d9e0e4"))
    for sx in (-1, 1):                                      # คลิปล็อก
        rr(c, sx * 104 - 8, top + 4, 16, 34, 5, hx("#b8c2c8"))
    if fl:
        c.set_line_width(5)
        c.set_source_rgba(*(hx("#4f8a44") if wilt < .5 else hx("#7a6a3c")))
        path(c, [(40, top - 66), (52, top - 84, 60, top - 92 + 22 * wilt, 66, top - 100 + 40 * wilt)])
        c.stroke()
        for q in (-1, 1):
            c.save()
            c.translate(52 + 10 * q, top - 82 + 26 * wilt)
            c.rotate(q * .9 + wilt * .8)
            ell(c, 0, -14, 8, 19, hx("#5f9a4c") if wilt < .5 else hx("#7f7240"))
            c.restore()
        flower(c, 68, top - 106 + 44 * wilt, 31, wilt, .3)
    c.restore()


def pinto60(c, x, y, k, fl=1.0, clean=False):
    """ปิ่นโตมองเฉียงลง 60 องศา: เห็นฝาเป็นวงรี ตัวเถาสั้นลง"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.save()
    c.translate(34, 30)
    c.scale(1, .55)
    c.set_source(rg(0, 0, 40, 210, (0, (0, 0, .02, .55)), (1, (0, 0, .02, 0))))
    c.arc(0, 0, 210, 0, 7)
    c.fill()
    c.restore()
    rx, ry, h = 118, 92, 40
    for i in range(3):
        yb = -i * h
        path(c, [(-rx, yb - h), (-rx, yb), (-rx, yb + ry * 1.2, rx, yb + ry * 1.2, rx, yb), (rx, yb - h)])
        c.close_path()
        c.set_source(lg(-rx, 0, rx, 0, (0, mul(GR, .8)), (.25, mul(GR, 1.35)), (.55, GR), (1, mul(GR, .4))))
        c.fill()
        c.save()
        c.translate(0, yb - h)
        c.scale(1, ry / rx * 1.0)
        c.arc(0, 0, rx + 3, 0, 3.1416)
        c.restore()
        c.set_source_rgba(*hx("#dfe6ea"))
        c.set_line_width(8)
        c.stroke()
    yt = -3 * h
    c.save()
    c.translate(0, yt)
    c.scale(1, ry / rx)
    c.arc(0, 0, rx, 0, 7)
    c.set_source(rg(-40, -50, 10, 190, (0, mul(GR, 1.75)), (.5, mul(GR, 1.1)), (1, mul(GR, .5))))
    c.fill()
    c.arc(0, 0, rx * .74, 0, 7)
    c.set_source_rgba(1, 1, 1, .2)
    c.set_line_width(5)
    c.stroke()
    c.restore()
    for q in range(5):
        a = q * 1.2566 + .4
        flower(c, 58 * math.cos(a), yt + 44 * math.sin(a), 11, 0, q)
    c.set_line_width(13)                                    # หูหิ้วเอนพาด
    c.set_source(lg(-120, 0, 120, 0, (0, hx("#f2f5f7")), (1, hx("#6a747c"))))
    path(c, [(-rx - 6, 8), (-rx - 6, yt - 6), (-rx, yt - 128, rx, yt - 128, rx + 6, yt - 6), (rx + 6, 8)])
    c.stroke()
    rr(c, -38, yt - 110, 76, 22, 11, lg(0, yt - 110, 0, yt - 88, (0, hx("#d99a60")), (1, hx("#6a3f24"))))
    if fl:
        ell(c, 66, yt - 84, 20, 9, hx("#5f9a4c"))
        flower(c, 56, yt - 106, 34, 0, .4)
    c.restore()


def tray(c, x, y, k, what="egg", eaten=0.0):
    """ชั้นปิ่นโตเปิด มองเฉียง: ข้าวสวย + ไข่เจียวใบกะเพรา"""
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    path(c, [(-120, 0), (-116, 56), (-90, 84, 90, 84, 116, 56), (120, 0)])
    c.close_path()
    c.set_source(lg(-120, 0, 120, 0, (0, mul(GR, .8)), (.25, mul(GR, 1.45)), (.5, GR), (1, mul(GR, .42))))
    c.fill()
    ell(c, 0, 0, 124, 52, hx("#e4eaec"))
    ell(c, 0, 3, 114, 45, hx("#c2cbce"))
    c.save()
    c.translate(0, 3)
    c.scale(1, .4)
    c.arc(0, 0, 112, 0, 7)
    c.restore()
    c.clip()
    for i in range(70):                                     # ข้าว
        a, r = i * 2.4, 112 * (i / 70) ** .5
        ell(c, r * math.cos(a), 6 + .38 * r * math.sin(a) - 6, 13, 7, hx("#fffdf6") if i % 3 else hx("#e9e4d8"))
    c.reset_clip() if False else None
    if what == "egg" and eaten < 1:
        path(c, [(-86, -2), (-78, -34, -30, -40, 6, -36), (50, -42, 88, -26, 84, 0), (80, 26, 30, 30, -4, 27), (-50, 32, -90, 22, -86, -2)])
        c.close_path()
        c.set_source(rg(-20, -16, 8, 110, (0, hx("#ffdf7a")), (.55, hx("#f2b13c")), (1, hx("#a8661e"))))
        c.fill()
        for i in range(22):
            a, r = i * 2.4, 70 * (i / 22) ** .5
            ell(c, r * math.cos(a), -4 + .34 * r * math.sin(a), 5, 3, hx("#b8701f", .55))
        for i in range(7):                                  # ใบกะเพรา
            a = i * 1.9
            c.save()
            c.translate(52 * math.cos(a) * (.4 + .1 * i), -5 + 16 * math.sin(a))
            c.rotate(a)
            ell(c, 0, 0, 16, 7, hx("#2f6a34"))
            ell(c, -2, -1, 10, 2, hx("#5f9f4c"))
            c.restore()
    c.restore()


def spoon(c, x, y, rot=0.0, k=1.0, food=False):
    """ช้อน: จุดกำเนิด = ด้ามที่มือจับ หัวช้อนอยู่ทาง -y"""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    m = lg(-14, 0, 14, 0, (0, hx("#ffffff")), (.5, hx("#b9c3cc")), (1, hx("#6a747e")))
    rr(c, -5, -80, 10, 120, 5, m)
    ell(c, 0, -104, 19, 28, m)
    if food:
        ell(c, -1, -108, 20, 17, hx("#f2b13c"))
        ell(c, 5, -112, 8, 4, hx("#2f6a34"))
        ell(c, -8, -102, 7, 5, hx("#ffe08a"))
    c.restore()


# ---------------------------------------------------------------- จอ / โทรศัพท์
def digit(g, s, x, y, size, col, blur=False, font="kanit"):
    """ตัวเลขเบอร์โทร · blur = เบลอไม่ให้ตรงกับเบอร์ใคร"""
    if not blur:
        return g.text(s, x, y, size, font, col)
    for i in range(26):
        a, r = i * 2.4, size * .2 * (i / 26) ** .5
        g.text(s, x + r * math.cos(a), y + r * math.sin(a), size, font, col, a=.075)


NUM = [("0", 0), ("8", 0), ("3", 1), ("6", 1), ("1", 1), ("5", 0), ("9", 1), ("2", 1), ("4", 0), ("7", 1)]


def number(g, x, y, size, col, n=10):
    """เบอร์โทรเต็ม เบลอ 6 หลัก"""
    st = size * .66
    w = 9 * st + 2 * st * .45
    q = x - w / 2
    for i, (s, b) in enumerate(NUM):
        if i in (3, 6):
            q += st * .45
        if i < n:
            digit(g, s, q, y, size, col, bool(b))
        q += st


def phone_ui(g, x, y, k, scr, t, rot=0.0, lt=9.0, n=10):
    """มือถือจอใหญ่ 420x800 · scr: mom / off / dial / call / fail / chat / name"""
    c = g.c
    with g.at(x, y, k, rot):
        rr(c, -204, -384, 424, 800, 52, (0, 0, .03, .4))
        rr(c, -212, -400, 424, 800, 52, hx("#15171f"))
        on = scr != "off"
        rr(c, -196, -384, 392, 768, 40, lg(0, -384, 0, 384, *(((0, hx("#24405f")), (1, hx("#101a2c"))) if scr in ("mom", "call", "fail", "name") else ((0, hx("#eef3f6")), (1, hx("#dfe7ec"))) if on else ((0, hx("#07090e")), (1, hx("#10131a"))))))
        wh = (1, 1, 1, 1)
        if scr in ("mom", "call", "fail", "name"):
            c.save()
            c.arc(0, -150, 122, 0, 7)
            c.clip()
            ell(c, 0, -150, 124, 124, rg(-30, -190, 10, 160, (0, hx("#ffe3b8")), (1, hx("#d99a7a"))))
            m = c.get_matrix()
            fig(g, rp(PORN, mood="smile"), 0, -142, .74, .5, body=False, l="hide", r="hide", tint=(1, .97, .92), warm=None, cool=None)
            c.set_matrix(m)
            c.restore()
            c.arc(0, -150, 124, 0, 7)
            c.set_source_rgba(1, 1, 1, .9)
            c.set_line_width(7)
            c.stroke()
            g.text("แม่", 0, 28, 92, "kanit", wh)
            s = {"mom": "กำลังโทรเข้า...", "call": "กำลังโทร" + "." * (1 + int(t * 2.5) % 3), "fail": "ไม่สามารถติดต่อได้", "name": ""}[scr]
            g.text(s, 0, 108, 44, "kanitm", hx("#ff9d8f") if scr == "fail" else hx("#bfe0ff"))
            if scr == "name":
                number(g, 0, 108, 40, hx("#bfe0ff"))
            for sx, col in ((-1, "#e8504a"), (1, "#3fc47a")) if scr != "fail" else ((0, "#6a7488"),):
                X = sx * 100
                ell(c, X, 256 + (5 * math.sin(t * 9) if scr == "mom" else 0), 54, 54, hx(col))
                c.save()
                c.translate(X, 256 + (5 * math.sin(t * 9) if scr == "mom" else 0))
                c.rotate(2.35 if sx <= 0 else 0)
                handset(c, 0, 0, 0, .24, "#ffffff")
                c.restore()
        elif scr == "dial":
            rr(c, -196, -384, 392, 150, 40, hx("#ffffff"))
            number(g, 0, -290, 44, hx("#1c2a44"), n)
            for i in range(12):
                X, Y = -120 + (i % 3) * 120, -150 + (i // 3) * 112
                on2 = i < 10 and n and "1234567890"[i] == NUM[min(n, 10) - 1][0]
                ell(c, X, Y, 47, 47, hx("#ffb84a") if on2 and not NUM[min(n, 10) - 1][1] else hx("#ffffff"))
                g.text("123456789*0#"[i], X, Y, 50, "kanitsb", hx("#1c2a44"))
            ell(c, 0, 306, 50, 50, hx("#3fc47a"))
            handset(c, 0, 306, 0, .22, "#ffffff")
        elif scr == "chat":
            rr(c, -196, -384, 392, 116, 40, hx("#3f6f9f"))
            g.text("แม่", -150, -322, 50, "kanit", wh, anchor="l")
            for i, (s, w) in enumerate((("กินข้าวยังลูก", 270), ("นอนดึกไหมต้น", 270), ("แม่คิดถึงนะ", 250))):
                rr(c, -176, -236 + i * 96, w, 74, 26, hx("#ffffff"))
                g.text(s, -152, -199 + i * 96, 36, "kanitm", hx("#24324a"), anchor="l")
            g.text("5 วันก่อน", 0, 76, 30, "kanitm", hx("#6a7a8a"))
            k2 = pop(lt, .5)
            if k2 > .1:
                with g.at(-6, 190, k2):
                    rr(c, -172, -76, 348, 160, 26, hx("#ffe9b0"))
                    g.text("ว่างแล้วโทรหาแม่นะ", 0, -30, 34, "kanitsb", hx("#24324a"))
                    g.text("แม่มีเรื่องจะบอก", 0, 24, 34, "kanitsb", hx("#24324a"))
            g.text("ยังไม่ได้อ่าน", 0, 312, 32, "kanitm", hx("#d8504a"))


def hphone(c, x, y, rot=0.0, k=1.0, glow="#a9dcff"):
    """มือถือเล็กในมือ (เห็นหลังเครื่อง)"""
    K.phone(c, x, y, k, rot, True)


def handset(c, x, y, rot=0.0, k=1.0, col="#efe3c8"):
    """หูโทรศัพท์บ้าน แนวตั้ง ยาว ~260 (ส่วนโค้งหันไปทาง +x)"""
    q = hx(col)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    path(c, [(-34, -120), (34, -128, 58, -60, 58, 0), (58, 60, 34, 128, -34, 120)])
    c.set_line_width(38)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source(lg(-20, 0, 76, 0, (0, mul(q, .78)), (.6, q), (1, mul(q, .7))))
    c.stroke()
    for sy in (-1, 1):
        rr(c, -72, sy * 116 - 32, 62, 64, 18, lg(-72, 0, -10, 0, (0, mul(q, .6)), (1, mul(q, .95))))
    c.restore()


def landline(c, x, y, k, up=False, shake=0.0, t=0.0, cord=True):
    """โทรศัพท์บ้านสีครีมสายขาด · จุดกำเนิด = กลางฐาน"""
    q = hx("#efe3c8")
    c.save()
    c.translate(x + shake * 5 * math.sin(t * 70), y - abs(shake * 5 * math.sin(t * 47)))
    c.rotate(shake * .035 * math.sin(t * 58))
    c.scale(k, k)
    path(c, [(-150, 0), (-140, -70, -96, -110, -76, -122), (76, -122), (96, -110, 140, -70, 150, 0)])
    c.close_path()
    c.set_source(lg(-150, -120, 150, 0, (0, mul(q, 1.06)), (.5, mul(q, .92)), (1, mul(q, .55))))
    c.fill()
    ell(c, 0, -54, 62, 46, mul(q, .7))
    ell(c, 0, -57, 58, 43, hx("#f8f0dc"))
    for i in range(10):
        a = .7 + i * .54
        ell(c, 40 * math.cos(a), -57 + 29 * math.sin(a), 8, 6, hx("#5a4a3c"))
    ell(c, 0, -57, 18, 13, hx("#c9a65a"))
    for sx in (-1, 1):
        rr(c, sx * 62 - 14, -142, 28, 26, 7, mul(q, .8))
    if not up:
        c.save()
        c.translate(0, -(8 * abs(shake * math.sin(t * 60))))
        handset(c, 0, -150, -math.pi / 2, 1.08)
        c.restore()
    if cord:                                                # สายขาดห้อย
        c.set_line_width(9)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(*mul(q, .62))
        s = 6 * math.sin(t * 1.4)
        path(c, [(140, -16), (196, -6, 190, 40, 186, 90), (182, 130, 204 + s, 150, 196 + s, 196)])
        c.stroke()
        for i, col in enumerate(("#d85c3a", "#e9c46a", "#4f8fae")):
            c.set_line_width(3.5)
            c.set_source_rgba(*hx(col))
            c.move_to(196 + s, 194)
            c.line_to(186 + s + i * 11, 218 + (i % 2) * 8)
            c.stroke()
    c.restore()


def clock(g, x, y, r, hh=8, mm=0.0, dead=False, sec=None, dim=(1, 1, 1)):
    c = g.c
    T = lambda s: tuple(a * b for a, b in zip(hx(s)[:3], dim)) + (1,)
    ell(c, x + r * .06, y + r * .1, r * 1.12, r * 1.12, (0, 0, .02, .35))
    ell(c, x, y, r * 1.12, r * 1.12, lg(x - r, y - r, x + r, y + r, (0, T("#a8744a")), (1, T("#4a2c1c"))))
    ell(c, x, y, r * .96, r * .96, rg(x - r * .3, y - r * .3, r * .1, r * 1.3, (0, T("#fffaf0")), (1, T("#cfc2a4" if not dead else "#a89a7c"))))
    for i in range(12):
        a = i * math.pi / 6
        g.text(str(i or 12), x + r * .76 * math.sin(a), y - r * .76 * math.cos(a), r * .23, "kanitsb", T("#3a2a22"))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, ln, w in (((hh + mm / 60) * math.pi / 6, .46, .075), (mm * math.pi / 30, .68, .05)):
        c.set_line_width(r * w)
        c.set_source_rgba(*T("#2a1c18"))
        c.move_to(x - r * .1 * math.sin(a), y + r * .1 * math.cos(a))
        c.line_to(x + r * ln * math.sin(a), y - r * ln * math.cos(a))
        c.stroke()
    if sec is not None:
        a = sec * math.pi / 30
        c.set_line_width(r * .022)
        c.set_source_rgba(*T("#d8443a"))
        c.move_to(x - r * .16 * math.sin(a), y + r * .16 * math.cos(a))
        c.line_to(x + r * .74 * math.sin(a), y - r * .74 * math.cos(a))
        c.stroke()
    ell(c, x, y, r * .05, r * .05, T("#d8443a"))


def monitor(c, x, y, w, h, on="#9fd4ff"):
    """กรอบจอคอม (พื้นที่จอ x,y,w,h)"""
    rr(c, x + w / 2 - 60, y + h, 120, 90, 8, hx("#22252f"))
    rr(c, x + w / 2 - 170, y + h + 78, 340, 24, 10, hx("#2c303c"))
    rr(c, x - 20, y - 20, w + 40, h + 52, 20, lg(0, y, 0, y + h, (0, hx("#343a48")), (1, hx("#14161e"))))
    rr(c, x, y, w, h, 6, hx("#0c1018"))


def editor(g, x, y, w, h, t):
    """หน้าจอตัดต่อ: พรีวิว + ไทม์ไลน์"""
    c = g.c
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    rr(c, x, y, w, h, 0, hx("#161b26"))
    rr(c, x + w * .3, y + h * .05, w * .66, h * .43, 8, lg(x, y, x + w, y + h * .5, (0, hx("#4f8fae")), (.6, hx("#e8a86a")), (1, hx("#d86a5a"))))
    ell(c, x + w * .63, y + h * .27, h * .07, h * .07, (1, 1, 1, .85))
    path(c, [(x + w * .617, y + h * .225), (x + w * .663, y + h * .27), (x + w * .617, y + h * .315)])
    c.close_path()
    c.set_source_rgba(*hx("#24324a"))
    c.fill()
    for i in range(6):
        rr(c, x + w * .03 + (i % 2) * w * .13, y + h * .06 + (i // 2) * h * .145, w * .115, h * .12, 6, hx(("#5a7a9a", "#a8685a", "#6a8a5a", "#b89a5a", "#7a6a9a", "#4f8f8a")[i]))
    off = (t * 34) % 2000
    for r, col in enumerate(("#4f8fd8", "#d8894f", "#4fb88a", "#a87ad8", "#d8c24f")):
        yy = y + h * (.55 + r * .087)
        rr(c, x, yy, w, h * .076, 0, (1, 1, 1, .04))
        q = -off * .4 - r * 60
        i = 0
        while q < w:
            ln = 90 + 150 * abs(math.sin(i * 2.3 + r))
            rr(c, x + q, yy + 3, ln - 6, h * .065, 5, hx(col, .92))
            for z in range(int(ln / 14)):
                hh_ = h * .02 * (.3 + abs(math.sin(z * 1.7 + i * 3 + r)))
                rr(c, x + q + 8 + z * 13, yy + h * .035 - hh_, 5, 2 * hh_, 2, (1, 1, 1, .4))
            q += ln
            i += 1
    rr(c, x + w * .56, y + h * .52, 5, h * .48, 2, hx("#ff5a4a"))
    c.restore()


def keyboard(c, x, y, k):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    path(c, [(-250, -46), (250, -46), (290, 60), (-290, 60)])
    c.close_path()
    c.set_source(lg(0, -46, 0, 60, (0, hx("#3a4152")), (1, hx("#1a1d28"))))
    c.fill()
    for r in range(4):
        for i in range(13):
            u = (i - 6) * (37 + r * 1.9)
            rr(c, u - 15, -38 + r * 24, 31, 18, 4, hx("#8fb4d8" if (i * 7 + r * 3) % 11 else "#ffb84a", .85))
    c.restore()


def cup(c, x, y, k, col="#d8503a"):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    path(c, [(-46, -92), (46, -92), (34, 0), (-34, 0)])
    c.close_path()
    c.set_source(lg(-46, 0, 46, 0, (0, hx("#ffffff")), (.5, hx("#f0ece4")), (1, hx("#a8a29a"))))
    c.fill()
    path(c, [(-43, -70), (43, -70), (38, -30), (-38, -30)])
    c.close_path()
    c.set_source_rgba(*hx(col))
    c.fill()
    ell(c, 0, -92, 47, 10, hx("#d9d2c6"))
    c.restore()


def cctv(g, x, y, w, h, t, tm, state="on", shade=None):
    """จอกล้องวงจรปิด: ทางเดินหน้า 207 · state on/dark/box · shade 0..1 = เงายายเดินผ่านขอบจอ"""
    c = g.c
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    k = w / 1000
    c.save()
    c.translate(x + w / 2, y + h / 2)
    c.scale(k * .82, k * .82)
    c.translate(-1010, -610)
    c.set_source_surface(S.get("way_d" if state == "dark" else "way"), 0, 0)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    if state == "box":
        pinto(c, 960, 930, .62)
    c.restore()
    if shade is not None:
        yai(g, x + w * (.62 + .46 * shade), y + h * .98, w / 1000 * 1.02, t, "side", tint=(.05, .07, .07), warm=None, cool=(.3, .8, .5), alpha=.96)
    c.save()
    c.set_operator(cairo.OPERATOR_MULTIPLY)
    c.rectangle(x, y, w, h)
    c.set_source_rgb(.5, .95, .66)
    c.fill()
    c.restore()
    c.set_source_rgba(0, .05, .02, .2)
    for i in range(int(h / 6)):
        c.rectangle(x, y + i * 6, w, 2)
    c.fill()
    q = (t * 90) % (h + 160) - 80
    c.rectangle(x, y + q - 60, w, 120)
    c.set_source(lg(0, y + q - 60, 0, y + q + 60, (0, (.6, 1, .75, 0)), (.5, (.6, 1, .75, .1)), (1, (.6, 1, .75, 0))))
    c.fill()
    s = w / 1000
    g.text("กล้อง 2 · ชั้นสอง", x + 28 * s, y + 38 * s, 40 * s, "kanitsb", hx("#d8ffe4"), anchor="l", stroke=4 * s, stroke_color=(0, .1, .05, .8))
    g.text(tm, x + w - 28 * s, y + 44 * s, 64 * s, "kanit", hx("#d8ffe4"), anchor="r", stroke=5 * s, stroke_color=(0, .1, .05, .8))
    if math.sin(t * 5) > -.2:
        ell(c, x + w - 36 * s, y + 104 * s, 11 * s, 11 * s, hx("#ff4a3a"))
    c.restore()


def slip(g, x, y, k, a, b, rot=0.0, ba=False, bb=False, tape=False, al=1.0):
    """กระดาษเลขสองตัวลายมือ"""
    c = g.c
    with g.alpha(al):
        with g.at(x, y, k, rot):
            path(c, [(-114, -84), (122, -92), (126, 98), (-110, 104)])
            c.close_path()
            c.set_source_rgba(0, 0, .02, .35)
            c.fill()
            path(c, [(-122, -94), (116, -100), (120, 88), (-118, 94)])
            c.close_path()
            c.set_source(lg(-120, -94, 120, 94, (0, hx("#fff8e2")), (1, hx("#d9caa4"))))
            c.fill()
            for i in range(4):
                c.set_source_rgba(.4, .5, .7, .22)
                c.set_line_width(2.4)
                c.move_to(-112, -50 + i * 38)
                c.line_to(110, -54 + i * 38)
                c.stroke()
            digit(g, a, -44, -4, 142, hx("#24305c"), ba)
            digit(g, b, 46, -4, 142, hx("#24305c"), bb)
            if tape:
                c.save()
                c.translate(0, -98)
                c.rotate(-.05)
                rr(c, -44, -16, 88, 32, 3, (1, .9, .55, .75))
                c.restore()


SL = [("0", "8", 0, 0), ("3", "6", 1, 1), ("1", "5", 1, 0), ("9", "2", 1, 1), ("4", "7", 0, 1)]


def slips(g, x, y, k, i, **kw):
    a, b, p, q = SL[i]
    slip(g, x, y, k, a, b, ba=bool(p), bb=bool(q), **kw)


def lock(c, x, y, k, rot=0.0, opened=False):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k)
    c.set_line_width(13)
    c.set_source(lg(-30, 0, 30, 0, (0, hx("#b8a89a")), (1, hx("#5a4a40"))))
    c.new_path()
    c.move_to(-26, 0)
    c.line_to(-26, -38)
    c.arc(0, -38, 26, math.pi, 2 * math.pi)
    c.line_to(26, -26 if opened else 0)
    c.stroke()
    rr(c, -46, -6, 92, 78, 13, lg(-46, 0, 46, 70, (0, hx("#c8794a")), (.5, hx("#8a4a2a")), (1, hx("#4a2416"))))
    for i in range(9):
        ell(c, -34 + (i * 29) % 70, 8 + (i * 17) % 54, 6 + i % 3 * 3, 5, hx("#d99a5a", .5))
    ell(c, 0, 26, 9, 9, hx("#1c0e08"))
    rr(c, -4, 28, 8, 22, 2, hx("#1c0e08"))
    c.restore()


def knob_door(g, col, x, y, k, shake=0.0, t=0.0):
    """ประตูไม้ใกล้มาก + ลูกบิด"""
    c = g.c
    q = hx(col)
    dx = shake * 7 * math.sin(t * 60)
    c.set_source(lg(0, 0, W, H, (0, mul(q, 1.25)), (.6, q), (1, mul(q, .5))))
    c.paint()
    c.save()
    c.translate(dx, 0)
    rr(c, -300, 90, 1050, 1300, 24, mul(q, .66))
    rr(c, -290, 112, 1026, 1300, 20, lg(0, 112, 0, H, (0, mul(q, .85)), (1, mul(q, 1.05))))
    for i in range(26):
        c.set_source_rgba(*mul(q, .6)[:3], .4)
        c.set_line_width(3)
        a = (i * 137) % 1900
        path(c, [(a, -10), (a + 14, 300, a - 16, 700, a + 6, 1100)])
        c.stroke()
    rr(c, W - 170, -20, 400, 1200, 0, mul(q, .3))
    rr(c, x - 70 * k, y - 118 * k, 140 * k, 236 * k, 26 * k, lg(x - 70 * k, 0, x + 70 * k, 0, (0, hx("#e8c67a")), (1, hx("#7a5426"))))
    c.restore()
    c.save()
    c.translate(x + dx * 1.6, y)
    c.rotate(shake * .16 * math.sin(t * 41))
    ell(c, 10 * k, 14 * k, 84 * k, 84 * k, (0, 0, .02, .4))
    ell(c, 0, 0, 82 * k, 82 * k, rg(-28 * k, -30 * k, 6 * k, 112 * k, (0, hx("#fff6d0")), (.4, hx("#e0b45a")), (1, hx("#6a441c"))))
    ell(c, 0, 0, 34 * k, 34 * k, rg(-8 * k, -10 * k, 2 * k, 40 * k, (0, hx("#ffe9a8")), (1, hx("#a87834"))))
    rr(c, -5 * k, -17 * k, 10 * k, 34 * k, 4 * k, hx("#3a2410"))
    c.restore()


def mat(c, x, y, k):
    """พรมเช็ดเท้าหน้าห้อง มองเฉียง"""
    path(c, [(x - 250 * k, y - 70 * k), (x + 250 * k, y - 70 * k), (x + 290 * k, y + 80 * k), (x - 290 * k, y + 80 * k)])
    c.close_path()
    c.set_source(lg(0, y - 70 * k, 0, y + 80 * k, (0, hx("#6a4a44")), (1, hx("#94685a"))))
    c.fill_preserve()
    c.set_line_width(8 * k)
    c.set_source_rgba(*hx("#c9a07a", .6))
    c.stroke()


def shade(c, col, a):
    c.set_source_rgba(*col, a)
    c.paint()


def tint(g, col):
    c = g.c
    c.save()
    c.set_operator(cairo.OPERATOR_MULTIPLY)
    c.set_source_rgb(*col)
    c.paint()
    c.restore()


# ---------------------------------------------------------------- HUD เบาะแส 6 ชิ้น
CLUES = ["ดอกแก้ว", "ไข่เจียวใบกะเพรา", "เลขคืนละสองตัว", "นาฬิกาหยุดสองทุ่ม", "โทรศัพท์สายขาด", "หอที่แม่เลือก"]


def icon(c, i, x, y, k):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    ink = hx("#3a1d08")
    if i == 0:
        flower(c, 0, 0, 12)
    elif i == 1:
        ell(c, 0, 1, 12, 9, hx("#fff0b0"))
        ell(c, 0, 1, 5, 4, hx("#d8801f"))
    elif i == 3:
        ell(c, 0, 0, 11, 11, hx("#fffaf0"))
        c.set_source_rgba(*ink)
        c.set_line_width(2.4)
        c.move_to(0, -8)
        c.line_to(0, 0)
        c.line_to(-6, 4)
        c.stroke()
    elif i == 4:
        handset(c, 0, 0, -math.pi / 2 - .5, .085, "#3a1d08")
    elif i == 5:
        path(c, [(-12, 0), (0, -11), (12, 0), (8, 0), (8, 10), (-8, 10), (-8, 0)])
        c.close_path()
        c.set_source_rgba(*ink)
        c.fill()
    c.restore()


def POST(g, t):
    h, cd = getattr(g, "hud", None), getattr(g, "card", None)
    tg = getattr(g, "tag", None)
    g.hud = g.card = g.tag = None
    K.POST(g, t)
    if tg:
        _tag(g, *tg)
    if h:
        n, f, lt, new, solved = h
        c = g.c
        rr(c, 1384, 36, 480, 84, 24, (.03, .05, .08, .74))
        g.text(n, 1410, 78, 36 if len(n) < 9 else 30, "kanit", hx("#ffd27a"), anchor="l")
        for i in range(6):
            q, on = 1598 + i * 42, i in f
            p = 1 + (.6 * max(0, 1 - abs(lt - new[1] - .25) / .25) if new and i == new[0] else 0)
            if new and i == new[0] and lt < new[1] and i not in solved:
                on = False
            rr(c, q - 16 * p, 78 - 16 * p, 32 * p, 32 * p, 8, (hx("#7fe8a8") if i in solved else hx("#ffb84a")) if on else (1, 1, 1, .14))
            if on:
                icon(c, i, q, 78, p)
                if i == 2:
                    g.text("08", q, 78, 20 * p, "kanit", hx("#3a1d08"))
            elif i == 5:
                g.text("?", q, 78, 24, "kanit", (1, 1, 1, .55))
    if cd:
        K._card(g, *cd)


def hud(g, n, f=(), lt=9.0, new=None, solved=()):
    g.hud = (n, f, lt, new, solved)


def clue(g, lt, i, x, y, t0, ok=False):
    k = pop(lt, t0, .5)
    if k > .1:
        with g.at(x, y, k):
            w = 430
            rr(g.c, -w / 2, -66, w, 132, 24, (.03, .05, .08, .86))
            g.text("ไขแล้ว" if ok else "เบาะแสใหม่", 0, -26, 32, "kanitm", hx("#7fe8a8" if ok else "#ffd27a"))
            g.text(CLUES[i], 0, 24, 44, "kanit", (1, 1, 1, 1))




def tagc(g, lt, name, role):
    g.tag = (lt, name, role)


def _tag(g, lt, name, role):
    """ป้ายชื่อ · ชื่อที่มีสระล่าง (ลุง) เลื่อนลงไม่ให้ชิดขอบป้าย"""
    k = S1(lt, .2, .4) * (1 - S1(lt, 3.6, .4))
    if k < .01:
        return
    with g.alpha(k):
        with g.at(56 - 40 * (1 - k), 118):
            rr(g.c, -16, -6, 390, 128, 18, (.05, .04, .05, .8))
            rr(g.c, 0, 6, 8, 104, 4, hx("#ffb84a"))
            g.text(name, 28, 36 + 12 * any(q in name for q in "ุู"), 52, "kanit", (1, 1, 1, 1), anchor="l", stroke=5, stroke_color=(.02, .02, .05, .9))
            g.text(role, 28, 92, 28, "kanitm", (1, .92, .8, 1), anchor="l", stroke=4, stroke_color=(.02, .02, .05, .9))
