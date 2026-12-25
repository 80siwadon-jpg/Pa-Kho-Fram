"""ตัวละคร/ฉาก/พร็อพตอน order_317 (ออเดอร์ตีสามสิบเจ็ด) — ต่อยอดจาก episodes/funeral_photo/chars.py สไตล์ sigma"""
import importlib.util
import math
import os
import sys

import cairo

_FP = os.path.join(os.path.dirname(__file__), "..", "funeral_photo", "chars.py")
_spec = importlib.util.spec_from_file_location("fp_chars", _FP)
_fp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_fp)
globals().update({k: v for k, v in vars(_fp).items() if not k.startswith("__")})

from gfx import INK, WHITE, H, W, hexc, hn, lerp  # noqa: E402,F401
from people import Look, _rr, _shade, _smooth_path, _stroke, person  # noqa: E402,F401

head = _fp.flat_head
_fp.STYLE = "sigma"

# ---------------------------------------------------------------- palette
VEST = hexc("#3f8f4e")          # เสื้อกั๊กไรเดอร์สีเขียว (ของพ่อ)
VEST_D = hexc("#2c6a38")
REFL = hexc("#e9e6c8")          # แถบสะท้อนแสง
TEE_D = hexc("#2a2d33")
SOOT = hexc("#1a1716")
FIRE = hexc("#ff8a2a")
FIRE2 = hexc("#ffd36a")
NOTE_RED = hexc("#c9524a")      # แบงก์ร้อยสีแดง
STYRO = hexc("#f4f1ea")
CONCRETE = hexc("#6f6c66")
PINK = hexc("#f2a0b8")
APP = hexc("#1f9e5a")           # สีแอปส่งอาหาร (สมมติ ไม่ใช่แบรนด์จริง)

# ---------------------------------------------------------------- looks
OAT = Look(hair="crew", hair_col=hexc("#17130f"), skin=hexc("#c98f63"), outfit="tee", suit=VEST, pants=hexc("#3a3f48"),
           shoes=hexc("#2a2a2a"), w=56, jaw=0.3, age=0.05, build=0.9, stubble=0.15)
FATHER = Look(hair="part", hair_col=hexc("#1e1a16"), skin=hexc("#b97f54"), outfit="tee", suit=VEST, pants=hexc("#4a4238"),
              shoes=hexc("#2a2a2a"), w=58, jaw=0.5, age=0.45, build=0.95, facial="mustache", stubble=0.3)
DAENG = Look(hair="bun", hair_col=hexc("#4a3f38"), skin=hexc("#d29a6c"), outfit="tee", suit=hexc("#c8443a"),
             pants=hexc("#3a3a40"), w=60, jaw=0.4, age=0.7, build=1.15, height=0.9)
NUAN = Look(hair="long", hair_col=hexc("#121012"), skin=hexc("#c3cccc"), outfit="dress", suit=hexc("#e6e8e4"),
            w=52, jaw=0.1, age=0.1, build=0.8, height=0.95)
NUAN_ALIVE = Look(hair="long", hair_col=hexc("#1a1512"), skin=hexc("#d8a57c"), outfit="dress", suit=hexc("#9fb8c9"),
                  w=52, jaw=0.1, age=0.1, build=0.8, height=0.95)
PUN_KID = Look(hair="bun", hair_col=hexc("#1a1512"), skin=hexc("#d8a57c"), outfit="dress", suit=hexc("#f2b8c8"),
               w=50, height=0.6, headsc=1.4, build=0.7, jaw=0.05, age=0.0)
PUN = Look(hair="long", hair_col=hexc("#1a1512"), skin=hexc("#cf9a70"), outfit="tee", suit=hexc("#e8e4dc"),
           pants=hexc("#3e4a6a"), w=52, height=0.9, build=0.78, jaw=0.05, age=0.0)
MOM = Look(hair="short", hair_col=hexc("#6a6560"), skin=hexc("#c99168"), outfit="tee", suit=hexc("#9a8ab0"),
           pants=hexc("#5a5068"), w=54, age=0.65, build=0.88, jaw=0.2, height=0.93)
CHERD = Look(hair="bald", hair_col=hexc("#d8d6d0"), skin=hexc("#b07a52"), outfit="tee", suit=hexc("#6a6a52"),
             pants=hexc("#4a4a3a"), w=58, age=1.0, brow=1.4, jowls=0.25, build=0.95, height=0.9, glasses="round")
for _lk in (OAT, FATHER):
    _lk.gvest = True
DAENG.apron = True


# ---------------------------------------------------------------- ตัวละคร + ชุด
def _vest_marks(g, c, bw, y0=-722, y1=-440, w=110):
    """ทับลำตัว (พิกัด person): เสื้อยืดดำตรงกลาง + แถบสะท้อนแสง"""
    g.poly([(-30, y0 + 4), (30, y0 + 4), (26, y1), (-26, y1)], TEE_D, 0, amp=0)
    for sx in (-1, 1):
        _rr(c, sx * 34 - (0 if sx > 0 else w * bw - 46), -585, w * bw - 46, 20, 4)
        c.set_source_rgba(*REFL)
        c.fill()


def P(g, x, y, look, sc, **kw):
    """person + ชุดเฉพาะตอน (เสื้อกั๊กไรเดอร์ / ผ้ากันเปื้อน)"""
    person(g, x, y, look, sc, **kw)
    lean = kw.get("lean", 0.0)
    c = g.c
    with g.at(x, y, sc * look.height, lean):
        bw = look.build
        if getattr(look, "gvest", False):
            _vest_marks(g, c, bw)
        if getattr(look, "apron", False):
            _rr(c, -56 * bw, -560, 112 * bw, 250, 14)
            _shade(c, hexc("#f0ece2"), 3, 0.15)
            _stroke(c, [(-44 * bw, -560), (-30, -712)], 5, hexc("#f0ece2"), 1.0)
            _stroke(c, [(44 * bw, -560), (30, -712)], 5, hexc("#f0ece2"), 1.0)


def torso(g, look, t=0.0):
    """ภาพใกล้: ใช้ไหล่พองของ sigma + เสื้อกั๊กเปิดหน้า/ผ้ากันเปื้อน"""
    _fp.torso(g, look, t)
    c = g.c
    if getattr(look, "gvest", False):
        g.poly([(-38, 96), (38, 96), (30, 380), (-30, 380)], TEE_D, 0, amp=0)
        _stroke(c, [(-46, 100), (-22, 118), (0, 122), (22, 118), (46, 100)], 4, hexc("#1a1c20"), 0.9)
        for sx in (-1, 1):
            _rr(c, sx * 40 - (0 if sx > 0 else 96), 250, 96, 22, 4)
            c.set_source_rgba(*REFL)
            c.fill()
    if getattr(look, "apron", False):
        _rr(c, -86, 200, 172, 200, 14)
        _shade(c, hexc("#f0ece2"), 3, 0.15)
        for sx in (-1, 1):
            _stroke(c, [(sx * 70, 205), (sx * 44, 110)], 6, hexc("#f0ece2"), 1.0)


def ghost_pass(g, a=0.35):
    """ผีโปร่ง: ใช้กับ g.alpha"""
    return g.alpha(a)


# ---------------------------------------------------------------- พร็อพ
def bowl(g, x, y, sc=1.0, coriander=True, steam=0.0, t=0.0, small=False):
    """ข้าวต้มกุ้งในถ้วยโฟม มองเฉียงจากบน (x,y = กลางปากถ้วย)"""
    c = g.c
    k = 0.8 if small else 1.0
    with g.at(x, y, sc * k):
        g.poly([(-150, 0), (150, 0), (110, 120), (-110, 120)], STYRO, 3, amp=0)
        c.save()
        c.scale(1, 0.36)
        g.circle(0, 0, 150, hexc("#e8e2d2"), 3)
        g.circle(0, 0, 132, hexc("#f2ead6"), 0)
        c.restore()
        for i in range(7):   # เมล็ดข้าว
            g.blob(-90 + i * 30, -6 + 10 * hn(i, 3), 16, 6, hexc("#fbf6ea"), 0, i)
        for i, (px, py) in enumerate(((-55, -14), (40, 6), (5, -30))):   # กุ้ง
            with g.at(px, py, 1.0, 20 * i):
                c.arc(0, 0, 24, math.pi * 0.1, math.pi * 1.4)
                c.set_line_width(14)
                c.set_source_rgba(*hexc("#f08a5a"))
                c.stroke()
        if coriander:
            for i in range(6):
                g.blob(-70 + i * 28, -26 + 14 * hn(i, 9), 10, 6, hexc("#4f9a46"), 0, i)
        g.blob(80, -4, 18, 9, hexc("#d9c27a"), 0, 4)   # กระเทียมเจียว
        if steam > 0:
            for i in range(3):
                u = (t * 0.35 + i / 3) % 1.0
                _stroke(c, [(-40 + i * 40, -20 - u * 60), (-50 + i * 40 + 20 * math.sin(t * 2 + i), -80 - u * 140),
                            (-38 + i * 40, -140 - u * 200)], 8, (1, 1, 1, 0.25 * steam * (1 - u)), 1.0)


def food_bag(g, x, y, sc=1.0, rot=0):
    """ถุงพลาสติกใส่ถ้วยข้าวต้มสองถ้วย (x,y = ตรงหูหิ้ว = ที่มือกำ)"""
    c = g.c
    with g.at(x, y, sc, rot):
        _smooth_path(c, [(-40, 0), (40, 0), (110, 90), (120, 260), (-120, 260), (-110, 90)])
        c.set_source_rgba(0.95, 0.95, 0.93, 0.85)
        c.fill_preserve()
        c.set_source_rgba(0.3, 0.3, 0.3, 0.6)
        c.set_line_width(3)
        c.stroke()
        for k, (bx, by) in enumerate(((-45, 170), (50, 190))):
            _rr(c, bx - 55, by - 40, 110, 80, 14)
            c.set_source_rgba(*STYRO[:3], 0.95)
            c.fill()
        g.text("507", 0, 120, 26, "kanit", hexc("#c8443a"))
        _stroke(c, [(-40, 0), (-20, -40), (20, -40), (40, 0)], 6, (0.95, 0.95, 0.93, 0.9), 1.0)


def burnt_note(g, x, y, sc=1.0, rot=0, burn=1.0):
    """แบงก์ร้อยสีแดง ขอบไหม้ดำ (ไม่วาดลายจริงของธนบัตร)"""
    c = g.c
    with g.at(x, y, sc, rot):
        pts = [(-150, -70), (150, -70), (150, 70), (-150, 70)]
        _smooth_path(c, [(-150, -70), (60, -70), (110, -50), (150, -10), (140, 40), (150, 70), (-150, 70)])
        _shade(c, NOTE_RED, 2.5, 0.2)
        g.text("100", -95, -38, 30, "kanit", hexc("#7a2a24"))
        g.circle(-10, 4, 40, hexc("#b0463f"), 0)
        _stroke(c, [(-140, 52), (40, 52)], 3, hexc("#a03c35"), 0.8)
        if burn > 0:
            rg = cairo.RadialGradient(150, 10, 10, 150, 10, 150)
            rg.add_color_stop_rgba(0, 0.05, 0.03, 0.02, 0.95 * burn)
            rg.add_color_stop_rgba(0.45, 0.15, 0.08, 0.04, 0.8 * burn)
            rg.add_color_stop_rgba(1, 0.2, 0.1, 0.05, 0.0)
            c.set_source(rg)
            _smooth_path(c, [(-150, -70), (60, -70), (110, -50), (150, -10), (140, 40), (150, 70), (-150, 70)])
            c.fill()
        del pts


def sandals(g, x, y, sc=1.0):
    c = g.c
    with g.at(x, y, sc):
        for sx in (-1, 1):
            with g.at(sx * 40, 0, 1.0, sx * 6):
                _rr(c, -26, -70, 52, 140, 24)
                _shade(c, PINK, 2.5, 0.2)
                _stroke(c, [(-20, -30), (0, -10), (20, -30)], 7, hexc("#e2789a"), 1.0)
                g.circle(0, -12, 7, hexc("#fff2a0"), 0)


def phone_ui(kind, k=1.0, t=0.0):
    """เนื้อหาจอมือถือ (พิกัด -96..96 x -196..196) kind: order / call / notfound / done / map / clock / hosp"""
    def scr(g):
        c = g.c
        fill_rect(c, -96, -196, 192, 392, hexc("#f4f5f2"))
        fill_rect(c, -96, -196, 192, 18, hexc("#e2e4e0"))
        g.text("03:17", -70, -187, 11, "kanit", INK, anchor="l")
        if kind == "clock":
            fill_rect(c, -96, -196, 192, 392, hexc("#0e1216"))
            g.text("03:17", 0, -40, 56, "kanit", WHITE)
            g.text("วันศุกร์", 0, 10, 16, "kanitm", hexc("#a9b0b8"))
            return
        if kind == "call":
            fill_rect(c, -96, -196, 192, 392, hexc("#1b2430"))
            g.circle(0, -80, 40, hexc("#6a7480"), 0)
            g.text("แม่น้องข้าวปุ้น", 0, -16, 16, "kanit", WHITE)
            g.text("กำลังโทร...", 0, 10, 12, "kanitm", hexc("#a9b0b8"))
            g.circle(0, 140, 22, hexc("#d8463a"), 0)
            return
        if kind == "map":
            fill_rect(c, -96, -178, 192, 374, hexc("#e4e8e0"))
            for i in range(6):
                _stroke(c, [(-96, -150 + i * 60), (96, -170 + i * 64)], 6, WHITE, 1.0)
                _stroke(c, [(-80 + i * 40, -178), (-60 + i * 36, 196)], 5, WHITE, 1.0)
            _stroke(c, [(-60, 140), (-40, 60), (10, 20), (30, -60)], 6, APP, 1.0)
            g.circle(30, -80, 14, hexc("#d8463a"), 0)
            g.circle(30, -80, 5, WHITE, 0)
            return
        # ส่วนหัวแอป
        fill_rect(c, -96, -178, 192, 40, APP)
        g.text("ไรเดอร์", -84, -158, 15, "kanit", WHITE, anchor="l")
        if kind == "order":
            with g.alpha(k):
                _rr(c, -86, -126, 172, 252, 12)
                _shade(c, WHITE, 1.5, 0.05)
                g.text("ออเดอร์ใหม่!", 0, -106, 17, "kanit", APP)
                g.text("ข้าวต้มกุ้ง x2", -76, -74, 15, "kanit", INK, anchor="l")
                g.text("ร้าน: ป้าแดงโต้รุ่ง", -76, -50, 12, "kanitm", hexc("#5a5e66"), anchor="l")
                g.text("ส่ง: แฟลต ห้อง 507", -76, -30, 12, "kanitm", hexc("#5a5e66"), anchor="l")
                _rr(c, -76, -14, 152, 54, 6)
                c.set_source_rgba(*hexc("#fff4cc"))
                c.fill()
                g.text("ถ้วยเล็กไม่ใส่ผักชีนะคะ", -70, 2, 11, "kanitm", INK, anchor="l")
                g.text("ลูกไม่ชอบ", -70, 22, 11, "kanitm", INK, anchor="l")
                g.text("ทิป ฿500", -76, 62, 16, "kanit", hexc("#c87a1a"), anchor="l")
                g.text("แม่น้องข้าวปุ้น", -76, 88, 12, "kanitm", hexc("#5a5e66"), anchor="l")
            _rr(c, -86, 140, 172, 44, 22)
            c.set_source_rgba(*APP)
            c.fill()
            g.text("รับงาน", 0, 162, 17, "kanit", WHITE)
        elif kind == "notfound":
            _rr(c, -86, -100, 172, 160, 12)
            _shade(c, WHITE, 1.5, 0.05)
            g.circle(0, -56, 22, hexc("#d8463a"), 0)
            g.text("!", 0, -56, 26, "kanit", WHITE)
            g.text("ไม่พบข้อมูลลูกค้า", 0, -4, 15, "kanit", INK)
            g.text("ออเดอร์ #0317", 0, 24, 12, "kanitm", hexc("#8a8e96"))
        elif kind == "forced":
            _rr(c, -86, -100, 172, 190, 12)
            _shade(c, WHITE, 1.5, 0.05)
            g.text("ระบบมอบหมายงาน", 0, -70, 14, "kanit", INK)
            g.text("อัตโนมัติ", 0, -48, 14, "kanit", INK)
            g.text("ปฏิเสธเกินกำหนด", 0, -10, 12, "kanitm", hexc("#d8463a"))
            g.text("บัญชีอาจถูกระงับ", 0, 12, 12, "kanitm", hexc("#d8463a"))
            g.text("★ 4.2", 0, 52, 18, "kanit", hexc("#c87a1a"))
        elif kind == "done":
            g.circle(0, -60, 44, APP, 0)
            _stroke(c, [(-20, -60), (-5, -44), (24, -78)], 9, WHITE, 1.0)
            g.text("ส่งสำเร็จ", 0, 10, 22, "kanit", INK)
            for i in range(5):
                g.star(-60 + i * 30, 56, 13 * min(1.0, max(0.0, k * 5 - i)), hexc("#f2b632"), 0)
            g.text("ลูกค้าให้คะแนน 5 ดาว", 0, 92, 12, "kanitm", hexc("#5a5e66"))
        elif kind == "hosp":
            with g.alpha(k):
                _rr(c, -86, -126, 172, 252, 12)
                _shade(c, WHITE, 1.5, 0.05)
                g.text("ออเดอร์ใหม่!", 0, -106, 17, "kanit", hexc("#d8463a"))
                g.text("ส่ง: โรงพยาบาลเก่า", -76, -74, 13, "kanit", INK, anchor="l")
                g.text("ท้ายซอย ตึก 2", -76, -52, 12, "kanitm", hexc("#5a5e66"), anchor="l")
                _rr(c, -76, -30, 152, 76, 6)
                c.set_source_rgba(*hexc("#fff4cc"))
                c.fill()
                g.text("ได้ยินว่าพี่ส่งของ", -70, -12, 11, "kanitm", INK, anchor="l")
                g.text("ให้คนตายได้...", -70, 8, 11, "kanitm", INK, anchor="l")
                g.text("ช่วยมาส่งหน่อยนะ", -70, 28, 11, "kanitm", INK, anchor="l")
    return scr


def big_phone(g, x, y, sc, kind, k=1.0, rot=0, skin=None):
    """มือถือในมือ (ภาพใกล้) — มือ+นิ้วจาก funeral_photo.phone"""
    _fp.phone(g, x, y, sc, rot, phone_ui(kind, k, g.t), True, skin or OAT.skin)


def motorbike(g, x, y, sc=1.0, box=True, face=1, lamp=1.0, part="all"):
    """มอเตอร์ไซค์มองข้าง + กล่องส่งอาหาร (x,y = พื้นกลางรถ) face=1 หันขวา"""
    c = g.c
    with g.at(x, y, sc, sx=sc * face, sy=sc):
        if part in ("all", "box") and box:
            _rr(c, -330, -470, 240, 240, 18)
            _shade(c, VEST, 4, 0.2)
            _rr(c, -310, -420, 200, 30, 6)
            c.set_source_rgba(*REFL)
            c.fill()
        if part == "box":
            return
        for wx in (-210, 220):
            g.circle(wx, -80, 80, hexc("#1c1c1e"), 4)
            g.circle(wx, -80, 34, hexc("#8a8e96"), 3)
        _smooth_path(c, [(-260, -150), (-60, -170), (40, -250), (170, -260), (230, -170), (170, -120), (-200, -110)])
        _shade(c, hexc("#c9ccd2"), 4, 0.25)
        _rr(c, -200, -230, 220, 50, 20)   # เบาะ
        _shade(c, hexc("#2a2a2e"), 3, 0.2)
        _stroke(c, [(170, -260), (210, -380), (170, -400)], 12, hexc("#2a2a2e"), 1.0)   # คอแฮนด์
        _rr(c, 200, -330, 60, 40, 10)
        _shade(c, hexc("#e9e6d6"), 3, 0.1)
        if lamp > 0:
            glow(g, 260, -310, 260, LAMP, 0.35 * lamp)


def door507(g, x, y, sc=1.0, open_k=0.0, light=1.0, number=True, char=0.0):
    """ประตูห้อง 507 (x,y = กลางล่าง) open_k: 0 ปิด, 1 แง้ม (มีแสงทีวีลอด)"""
    c = g.c
    with g.at(x, y, sc):
        fill_rect(c, -150, -520, 300, 520, hexc("#2a241e"))   # กรอบ/ช่องประตู
        if open_k > 0:
            gap = 70 * open_k
            fill_rect(c, -140, -510, gap + 10, 510, lerp_col(hexc("#101418"), hexc("#7fb0d8"), light * 0.7))
            glow(g, -120 + gap / 2, -260, 260, (0.55, 0.75, 1.0, 1), 0.35 * light)
        dx = 70 * open_k
        _rr(c, -140 + dx, -510, 280 - dx * 0.4, 510, 6)
        _shade(c, lerp_col(hexc("#8a6a4a"), SOOT, char), 3, 0.25)
        g.circle(100, -250, 12, GOLD, 2)
        if number:
            _rr(c, -50 + dx * 0.8, -440, 100, 50, 6)
            _shade(c, hexc("#d9d2be"), 2, 0.1)
            g.text("507", dx * 0.8, -415, 32, "kanit", INK)
        if char > 0:
            for i in range(5):
                g.blob(-80 + i * 40, -500 + 60 * hn(i, 2), 60, 90, (0.05, 0.04, 0.03, 0.5 * char), 0, i)


def crayon_drawing(g, x, y, sc=1.0, k=1.0, t=0.0):
    """รูปวาดสีเทียนเด็กบนผนัง: แม่ ลูก และคนใส่เสื้อเขียวถือถุงข้าวต้ม (เผยทีละส่วนตาม k)"""
    c = g.c

    def kid_fig(px, col, hh=1.0, hair=True, bag=False):
        g.circle(px, -150 * hh, 34 * hh, (0, 0, 0, 0), 0)
        c.set_line_width(6)
        c.set_source_rgba(0.15, 0.12, 0.1, 0.85)
        c.arc(px, -150 * hh, 34 * hh, 0, 2 * math.pi)
        c.stroke()
        g.poly([(px - 40 * hh, -20), (px + 40 * hh, -20), (px + 22 * hh, -110 * hh), (px - 22 * hh, -110 * hh)], col, 0, amp=3)
        _stroke(c, [(px - 20, -20), (px - 26, 30)], 6, (0.15, 0.12, 0.1, 0.85), 1.0)
        _stroke(c, [(px + 20, -20), (px + 26, 30)], 6, (0.15, 0.12, 0.1, 0.85), 1.0)
        if hair:
            _stroke(c, [(px - 34 * hh, -160 * hh), (px - 44 * hh, -80 * hh)], 10, (0.1, 0.08, 0.08, 0.9), 1.0)
            _stroke(c, [(px + 34 * hh, -160 * hh), (px + 44 * hh, -80 * hh)], 10, (0.1, 0.08, 0.08, 0.9), 1.0)
        _stroke(c, [(px - 12, -158 * hh), (px - 10, -150 * hh)], 5, (0.1, 0.1, 0.1, 0.9), 1.0)
        _stroke(c, [(px + 12, -158 * hh), (px + 10, -150 * hh)], 5, (0.1, 0.1, 0.1, 0.9), 1.0)
        c.arc(px, -140 * hh, 12 * hh, 0.2, math.pi - 0.2)
        c.stroke()
        if bag:
            _stroke(c, [(px + 40, -80), (px + 90, -60)], 6, (0.15, 0.12, 0.1, 0.85), 1.0)
            g.blob(px + 100, -30, 34, 36, (0.97, 0.97, 0.95, 0.9), 0, 4)
    with g.at(x, y, sc):
        _rr(c, -330, -300, 660, 380, 6)
        c.set_source_rgba(0.95, 0.92, 0.85, 0.12)
        c.fill()
        if k > 0.05:
            kid_fig(-200, (0.85, 0.45, 0.6, 0.85), 1.25)
        if k > 0.35:
            kid_fig(-60, (0.95, 0.65, 0.75, 0.85), 0.8)
        if k > 0.65:
            kid_fig(140, (0.3, 0.65, 0.35, 0.9), 1.3, hair=False, bag=True)
        g.circle(250, -250, 30, (0.95, 0.8, 0.2, 0.8), 0)   # พระอาทิตย์
        for i in range(4):   # รอยไหม้ทับ
            g.blob(-300 + i * 200, 60 + 20 * hn(i, 5), 120, 40, (0.05, 0.04, 0.03, 0.45), 0, i)


def receipt(g, x, y, sc=1.0, rot=0, hl=0.0):
    """ใบรับออเดอร์ลายมือพ่อ ไหม้ไปครึ่งใบ (มุมขวาล่าง)"""
    c = g.c
    with g.at(x, y, sc, rot):
        _smooth_path(c, [(-200, -260), (200, -260), (200, 60), (150, 120), (90, 160), (40, 260), (-200, 260)])
        _shade(c, hexc("#f2ecd8"), 2.5, 0.15)
        g.text("ใบรับออเดอร์", 0, -220, 26, "kanit", INK)
        g.text("ข้าวต้มกุ้ง 2 ถ้วย", -176, -150, 28, "kanitm", hexc("#2a3a7a"), anchor="l")
        g.text("ห้อง 507", -176, -95, 28, "kanitm", hexc("#2a3a7a"), anchor="l")
        g.text("ถ้วยเล็กไม่ใส่ผักชี", -176, -40, 26, "kanitm", hexc("#2a3a7a"), anchor="l")
        g.text("03:10 น.", -176, 20, 24, "kanitm", hexc("#2a3a7a"), anchor="l")
        if hl > 0:
            _rr(c, -186, -180, 300 * hl, 60, 8)
            c.set_source_rgba(0.95, 0.75, 0.2, 0.0)
            c.fill()
            c.set_line_width(4)
            c.set_source_rgba(0.85, 0.3, 0.2, 0.9 * hl)
            _rr(c, -190, -182, 380, 64, 10)
            c.stroke()
        rg = cairo.RadialGradient(200, 260, 30, 200, 260, 320)
        rg.add_color_stop_rgba(0, 0.05, 0.03, 0.02, 0.95)
        rg.add_color_stop_rgba(0.5, 0.25, 0.15, 0.06, 0.55)
        rg.add_color_stop_rgba(1, 0.3, 0.2, 0.1, 0.0)
        c.set_source(rg)
        _smooth_path(c, [(-200, -260), (200, -260), (200, 60), (150, 120), (90, 160), (40, 260), (-200, 260)])
        c.fill()


def father_photo(g, x, y, sc=1.0, rot=0, t=0.0):
    """รูปถ่ายพ่อ ใส่เสื้อกั๊กเขียว ยิ้ม (รูปสี่เหลี่ยมขอบขาว)"""
    c = g.c
    with g.at(x, y, sc, rot):
        _rr(c, -160, -200, 320, 400, 6)
        _shade(c, hexc("#f4f1e8"), 2.5, 0.15)
        fill_rect(c, -140, -180, 280, 300, hexc("#a9c2cf"))
        c.save()
        c.rectangle(-140, -180, 280, 300)
        c.clip()
        with g.at(0, -10, 1.0):
            _fp.torso(g, FATHER, 0)
            g.poly([(-38, 96), (38, 96), (30, 380), (-30, 380)], TEE_D, 0, amp=0)
            _flat = _fp._flat_head
            _flat(g, FATHER, "smile", 0.0, 0.0, (0, 0), 7, 4.5, 0.0)
        c.restore()
        g.text("พ่อ", 0, 160, 30, "kanitm", hexc("#5a5a5a"))


def ladle(g, x, y, sc=1.0, rot=0):
    """กระบวย (x,y = จุดจับ)"""
    c = g.c
    with g.at(x, y, sc, rot):
        _stroke(c, [(0, 0), (0, -200)], 12, hexc("#b8bcc2"), 1.0)
        c.save()
        c.scale(1, 0.6)
        g.circle(0, -380, 60, hexc("#c9ccd2"), 3)
        c.restore()


def broom(g, x, y, sc=1.0, rot=0):
    c = g.c
    with g.at(x, y, sc, rot):
        _stroke(c, [(0, 80), (0, -260)], 12, hexc("#a07a4a"), 1.0)
        g.poly([(-60, 80), (60, 80), (90, 260), (-90, 260)], hexc("#c9a85a"), 3, amp=2)


def amulets(g, x, y, sc=1.0):
    """พระเครื่องสามองค์ห้อยสร้อย"""
    c = g.c
    with g.at(x, y, sc):
        _stroke(c, [(-90, -60), (0, 30), (90, -60)], 4, GOLD, 1.0)
        for i in (-1, 0, 1):
            _rr(c, i * 50 - 18, 10 + abs(i) * -20, 36, 50, 10)
            _shade(c, GOLD, 2, 0.2)


def time_card(g, txt, k=1.0, sub=None):
    """การ์ดเวลาเต็มจอแบบคลิปต้นแบบ: พื้นดำ ตัวเลขใหญ่"""
    c = g.c
    fill_rect(c, -1500, -1500, W + 3000, H + 3000, (0.03, 0.035, 0.045, 1))
    with g.alpha(k):
        g.text(txt, W / 2, H / 2 - 60, 220, "kanit", (0.94, 0.94, 0.92, 1))
        if sub:
            g.text(sub, W / 2, H / 2 + 110, 44, "kanitm", (0.7, 0.72, 0.76, 1))


def newspaper(g, hl=0.0, hl2=0.0):
    """หนังสือพิมพ์เก่าเต็มจอ (ตัวหนังสืออยู่เหนือ y≈880)"""
    c = g.c
    fill_rect(c, -1500, -1500, W + 3000, H + 3000, hexc("#2a2520"))
    with g.at(W / 2, 470, 1.0, -1.5):
        _rr(c, -760, -440, 1520, 900, 4)
        _shade(c, hexc("#e6dcc2"), 3, 0.15)
        g.text("ข่าวท้องถิ่น", -700, -395, 30, "kanitm", hexc("#5a5040"), anchor="l")
        g.text("ไฟไหม้แฟลตกลางดึก ตีสามสิบเจ็ด", 0, -320, 64, "kanit", INK)
        _stroke(c, [(-720, -270), (720, -270)], 4, hexc("#3a3430"), 1.0)
        fill_rect(c, -720, -240, 520, 360, hexc("#4a4642"))   # ภาพข่าวขาวดำ: ตึกควันขึ้น
        for i in range(5):
            fill_rect(c, -660 + i * 90, -150, 70, 260, hexc("#2a2826"))
        for i in range(6):
            g.blob(-460 + i * 40, -220 - i * 10, 90, 50, (0.75, 0.75, 0.72, 0.6), 0, i)
        g.text("ผู้เสียชีวิต 2 ราย", -140, -200, 44, "kanit", INK, anchor="l")
        g.text("แม่ห้อง 507 และวินมอเตอร์ไซค์ 1 คน", -140, -140, 34, "kanitm", hexc("#2a2622"), anchor="l")
        for i in range(4):
            _stroke(c, [(-140, -80 + i * 40), (700, -80 + i * 40)], 10, hexc("#bdb39c"), 1.0)
        g.text("เด็กหญิงอายุ 6 ขวบรอดชีวิต", -720, 190, 40, "kanit", INK, anchor="l")
        g.text("มีผู้อุ้มออกมาส่งให้กู้ภัย ก่อนวิ่งกลับเข้าไปในอาคาร", -720, 245, 32, "kanitm", hexc("#2a2622"), anchor="l")
        g.text("ยังไม่ทราบว่าเป็นใคร", -720, 295, 32, "kanitm", hexc("#2a2622"), anchor="l")
        for i in range(2):
            _stroke(c, [(-720, 350 + i * 40), (700, 350 + i * 40)], 10, hexc("#bdb39c"), 1.0)
        for kk, (yy, ww) in enumerate(((-176, 640), (220, 1000))):
            h = hl if kk == 0 else hl2
            if h > 0:
                c.set_line_width(6)
                c.set_source_rgba(0.85, 0.2, 0.15, 0.9)
                _rr(c, (-160 if kk == 0 else -740), yy - 44, ww * h, (110 if kk == 0 else 140), 14)
                c.stroke()


def fire_fx(g, t, k=1.0, y0=700, seed=3):
    """เปลวไฟ/ถ่านปลิว/แสงส้มทั้งจอ (ไม่มีภาพความรุนแรง)"""
    c = g.c
    if k <= 0:
        return
    c.save()
    c.set_operator(cairo.OPERATOR_SCREEN)
    lg = cairo.LinearGradient(0, H, 0, 0)
    lg.add_color_stop_rgba(0, 1.0, 0.45, 0.1, 0.55 * k)
    lg.add_color_stop_rgba(0.6, 1.0, 0.35, 0.05, 0.12 * k)
    lg.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(lg)
    c.rectangle(-1500, -1500, W + 3000, H + 3000)
    c.fill()
    for i in range(40):   # ถ่านไฟลอย
        u = (t * (0.2 + 0.15 * (hn(i, seed) * 0.5 + 0.5)) + hn(i, seed + 1)) % 1.0
        px = (hn(i, seed + 2) * 0.5 + 0.5) * (W + 400) - 200 + 60 * math.sin(t * 2 + i)
        py = H + 50 - u * (H + 200)
        g.circle(px, py, 3 + 3 * (hn(i, 7) * 0.5 + 0.5), (1.0, 0.75, 0.3, 0.8 * k * (1 - u)), 0)
    c.restore()
    for i in range(9):   # ลิ้นไฟด้านล่าง
        fx = -100 + i * 260 + 40 * math.sin(t * 3 + i)
        hh = (140 + 80 * math.sin(t * 6 + i * 1.7)) * k
        g.poly([(fx - 90, H + 40), (fx - 30, y0 + 320 - hh), (fx, y0 + 260 - hh * 1.3), (fx + 40, y0 + 330 - hh),
                (fx + 90, H + 40)], (1.0, 0.5, 0.15, 0.55 * k), 0, amp=0)
        g.poly([(fx - 50, H + 40), (fx, y0 + 380 - hh * 0.8), (fx + 50, H + 40)], (1.0, 0.85, 0.4, 0.6 * k), 0, amp=0)


def thick_smoke(g, t, k=1.0, top=True, seed=5):
    """ควันดำม้วนจากเพดาน"""
    if k <= 0:
        return
    for i in range(14):
        sx = -200 + i * 170 + 50 * math.sin(t * 0.7 + i)
        sy = (-60 if top else 900) + 110 * math.sin(t * 0.5 + i * 1.3) + (hn(i, seed) * 0.5 + 0.5) * 220 * k
        g.blob(sx, sy, 230, 150, (0.08, 0.075, 0.07, 0.55 * k), 0, seed + i)


# ---------------------------------------------------------------- sets (ฉากหลัง เบลอผ่าน bg())
def set_stall(g):
    """ร้านข้าวต้มโต้รุ่งริมถนนกลางดึก: รถเข็น หลอดไฟห้อย หม้อข้าวต้ม โต๊ะพลาสติก"""
    c = g.c
    fill_rect(c, -800, -800, W + 1600, H + 1600, hexc("#161c24"))
    for k in range(7):   # ตึกแถวด้านหลัง
        fill_rect(c, -600 + k * 430, 60 + 60 * (k % 3), 380, 800, hexc("#20262e"))
        for r in range(3):
            fill_rect(c, -560 + k * 430, 140 + 60 * (k % 3) + r * 170, 90, 90,
                      hexc("#e8c878") if (k + r) % 4 == 0 else hexc("#2a323c"))
    fill_rect(c, -800, 780, W + 1600, 900, hexc("#2e3034"))
    g.poly([(380, 300), (1540, 300), (1600, 400), (320, 400)], hexc("#c8443a"), 3, amp=0)   # กันสาด
    for k in range(8):
        g.poly([(380 + k * 145, 300), (452 + k * 145, 300), (470 + k * 145, 400), (396 + k * 145, 400)], hexc("#f0ece2"), 0, amp=0)
    _rr(c, 420, 520, 1080, 300, 14)   # รถเข็น
    _shade(c, hexc("#b8bcc2"), 4, 0.25)
    _rr(c, 480, 430, 480, 120, 8)   # ตู้กระจก
    c.set_source_rgba(0.8, 0.9, 0.95, 0.35)
    c.fill()
    for k, px in enumerate((1100, 1320)):   # หม้อข้าวต้ม
        _rr(c, px - 100, 420, 200, 120, 20)
        _shade(c, hexc("#c9ccd2"), 3, 0.2)
        smoke(g, px, 410, 1.0 + k, 4, 0.3, k)
    _stroke(c, [(960, 300), (960, 360)], 3, INK, 1.0)
    glow(g, 960, 370, 700, LAMP, 0.55)
    g.circle(960, 372, 18, hexc("#fff4c8"), 0)
    for k in range(3):   # โต๊ะพลาสติก
        _rr(c, 100 + k * 620, 880, 260, 30, 8)
        _shade(c, hexc("#2f6fb0"), 3, 0.2)
        g.circle(60 + k * 620, 960, 40, hexc("#c8443a"), 2)


def set_flat_ext(g, lit=False, w507=0.0):
    """แฟลตห้าชั้นไฟไหม้ มืดสนิท รั้วสังกะสี (w507 = ไฟห้อง 507 ติด)"""
    c = g.c
    fill_rect(c, -800, -800, W + 1600, H + 1600, hexc("#0e131a"))
    for k in range(40):
        g.circle((hn(k, 1) * 0.5 + 0.5) * 2600 - 300, (hn(k, 2) * 0.5 + 0.5) * 260 - 40, 2, (1, 1, 1, 0.35), 0)
    fill_rect(c, 260, 40, 1400, 800, hexc("#4b5157"))   # ตัวตึกคอนกรีต
    fill_rect(c, 260, 40, 1400, 26, hexc("#3a3f44"))
    for fl in range(5):
        y = 90 + fl * 145
        for r in range(8):
            x = 310 + r * 168
            lit507 = fl == 0 and r == 6
            fill_rect(c, x - 6, y - 6, 122, 102, hexc("#3a3f44"))   # กรอบหน้าต่าง
            col = lerp_col(hexc("#15181b"), hexc("#ffd88a"), w507) if lit507 else hexc("#15181b")
            fill_rect(c, x, y, 110, 90, col)
            _stroke(c, [(x + 55, y), (x + 55, y + 90)], 3, hexc("#2a2e32"), 1.0)
            if lit507 and w507 > 0:
                glow(g, x + 55, y + 45, 220, LAMP, 0.6 * w507)
            if not lit507 and (fl * 3 + r) % 3 != 1:   # คราบเขม่าเป็นริ้วขึ้นจากหน้าต่าง
                g.poly([(x + 10, y), (x + 100, y), (x + 80 + 10 * hn(fl, r), y - 46), (x + 30, y - 50)],
                       (0.06, 0.05, 0.05, 0.75), 0, amp=0)
        fill_rect(c, 260, y + 104, 1400, 10, hexc("#2e3236"))   # ขอบระเบียง
        for k in range(40):
            _stroke(c, [(270 + k * 35, y + 104), (270 + k * 35, y + 126)], 2, hexc("#2e3236"), 1.0)
    fill_rect(c, -800, 840, W + 1600, 800, hexc("#1e2024"))
    for k in range(14):   # รั้วสังกะสี
        fill_rect(c, -300 + k * 190, 720, 180, 200, lerp_col(hexc("#5a5c60"), hexc("#7a6a58"), (k % 3) / 3))
        for s_ in range(6):
            _stroke(c, [(-290 + k * 190 + s_ * 30, 720), (-290 + k * 190 + s_ * 30, 920)], 3, hexc("#3a3c40"), 0.7)
    _stroke(c, [(150, 900), (150, 300), (220, 280)], 10, hexc("#2a2c30"), 1.0)   # เสาไฟดับ


def set_stairwell(g, fire=0.0):
    """บันไดคอนกรีตในแฟลต ผนังดำเขม่า"""
    c = g.c
    fill_rect(c, -800, -800, W + 1600, H + 1600, lerp_col(hexc("#1c1e22"), hexc("#3a1e10"), fire))
    for k in range(9):   # ขั้นบันไดขึ้นไปทางขวา
        x = 200 + k * 170
        y = 980 - k * 95
        fill_rect(c, x, y, 900, 95, lerp_col(hexc("#55534e"), hexc("#6a4a32"), fire))
        _stroke(c, [(x, y), (x + 900, y)], 4, hexc("#2a2826"), 1.0)
    _stroke(c, [(220, 820), (1700, -20)], 10, hexc("#3a3c40"), 1.0)   # ราวบันได
    for k in range(6):
        g.blob(200 + k * 330, 140 + 60 * (k % 2), 260, 160, (0.05, 0.04, 0.035, 0.6), 0, k)
    _rr(c, 120, 120, 200, 90, 6)   # ป้ายชั้น
    _shade(c, hexc("#c9c4b6"), 3, 0.1)
    g.text("ชั้น 5", 220, 165, 44, "kanit", INK)


def set_corridor(g, fire=0.0):
    """ทางเดินชั้นห้า มุมมองเปอร์สเปคทีฟ ประตูเรียงทั้งสองข้าง"""
    c = g.c
    vp = (900, 470)
    fill_rect(c, -800, -800, W + 1600, H + 1600, lerp_col(hexc("#23252a"), hexc("#4a2414"), fire))
    g.poly([(-800, 1600), (2700, 1600), (vp[0] + 90, vp[1] + 70), (vp[0] - 90, vp[1] + 70)],
           lerp_col(hexc("#3a3834"), hexc("#5a3018"), fire), 0, amp=0)   # พื้น
    g.poly([(-800, -800), (2700, -800), (vp[0] + 90, vp[1] - 90), (vp[0] - 90, vp[1] - 90)],
           lerp_col(hexc("#18191c"), hexc("#2a120a"), fire), 0, amp=0)   # เพดาน
    fill_rect(c, vp[0] - 90, vp[1] - 90, 180, 160, hexc("#0a0b0c"))
    for side in (-1, 1):
        for i in range(5):
            u0, u1 = 0.12 + i * 0.17, 0.2 + i * 0.17
            x0 = lerp(W / 2 + side * 1300, vp[0] + side * 90, u0)
            x1 = lerp(W / 2 + side * 1300, vp[0] + side * 90, u1)
            y0t = lerp(-200, vp[1] - 90, u0)
            y1t = lerp(-200, vp[1] - 90, u1)
            y0b = lerp(1400, vp[1] + 70, u0)
            y1b = lerp(1400, vp[1] + 70, u1)
            g.poly([(x0, y0t + (y0b - y0t) * 0.25), (x1, y1t + (y1b - y1t) * 0.25), (x1, y1b), (x0, y0b)],
                   lerp_col(hexc("#4a3a2c"), SOOT, 0.5 + 0.1 * i), 2, amp=0)
    for i in range(4):   # หลอดไฟเพดาน
        u = 0.15 + i * 0.2
        lx = lerp(W / 2, vp[0], u)
        ly = lerp(-100, vp[1] - 90, u)
        g.blob(lx, ly, 60 * (1 - u), 12 * (1 - u), hexc("#d8d6cc"), 0, i)
    for k in range(8):
        g.blob(-200 + k * 300, 60 + 50 * (k % 2), 240, 140, (0.04, 0.035, 0.03, 0.55), 0, k + 20)


def set_home(g):
    """ห้องเช่าเล็ก ๆ ของแม่: ทีวีเก่า ตู้ไม้ กองผ้า หน้าต่างแสงเช้า"""
    c = g.c
    fill_rect(c, -800, -800, W + 1600, H + 1600, hexc("#c4b496"))
    for k in range(30):
        _stroke(c, [(-800 + k * 110, -800), (-800 + k * 110, 900)], 3, hexc("#b0a080"), 0.5)
    _rr(c, 1260, 140, 420, 380, 6)   # หน้าต่าง
    _shade(c, hexc("#e8eef0"), 6, 0.1)
    _stroke(c, [(1470, 140), (1470, 520)], 6, hexc("#8a7a60"), 1.0)
    _rr(c, 160, 220, 380, 620, 8)   # ตู้ไม้
    _shade(c, WOOD, 4, 0.25)
    _stroke(c, [(350, 230), (350, 830)], 4, WOOD2, 1.0)
    _rr(c, 700, 520, 300, 240, 16)   # ทีวีเก่า
    _shade(c, hexc("#3a3a3c"), 4, 0.2)
    fill_rect(c, 730, 550, 240, 170, hexc("#5a7080"))
    fill_rect(c, 660, 760, 380, 100, WOOD2)
    fill_rect(c, -800, 860, W + 1600, 800, hexc("#8a6a4a"))
    _rr(c, 380, 140, 160, 200, 4)   # รูปพ่อบนผนัง (เล็ก)
    _shade(c, hexc("#f2ecdc"), 3, 0.1)
    fill_rect(c, 396, 156, 128, 150, VEST)


def set_country(g):
    """บ้านไม้ต่างจังหวัดตอนกลางวัน: ใต้ถุนบ้าน ต้นไม้ ทุ่งนา"""
    c = g.c
    fill_rect(c, -800, -800, W + 1600, H + 1600, hexc("#b8d4dc"))
    fill_rect(c, -800, 620, W + 1600, 400, hexc("#8ab070"))
    for k in range(8):
        g.blob(-300 + k * 340, 560, 220, 200, hexc("#4f7a46"), 0, k)
    _rr(c, 700, 160, 1000, 420, 8)   # ตัวบ้านไม้
    _shade(c, WOOD3, 4, 0.25)
    g.poly([(640, 170), (1760, 170), (1500, 20), (900, 20)], hexc("#7a3a2a"), 3, amp=0)
    for k in range(5):
        fill_rect(c, 760 + k * 220, 580, 26, 300, WOOD2)   # เสาใต้ถุน
    fill_rect(c, -800, 880, W + 1600, 800, hexc("#b89a70"))
    _rr(c, 300, 760, 500, 120, 16)   # แคร่
    _shade(c, WOOD3, 3, 0.2)


def set_hospital_old(g):
    """โรงพยาบาลเก่าร้างท้ายซอย (ตอนจบปล่อยปม)"""
    c = g.c
    fill_rect(c, -800, -800, W + 1600, H + 1600, hexc("#0c1016"))
    fill_rect(c, 200, 120, 1500, 720, hexc("#3e4446"))
    for r in range(3):
        for k in range(9):
            fill_rect(c, 260 + k * 160, 180 + r * 200, 100, 120, hexc("#121618"))
    g.text("โรงพยาบาล", 950, 150, 60, "kanit", hexc("#7a8486"))
    _rr(c, 860, 600, 180, 240, 6)
    _shade(c, hexc("#1a1e20"), 3, 0.1)
    glow(g, 1340, 420, 120, (0.7, 0.9, 1.0, 1), 0.4)   # หน้าต่างบานเดียวมีแสง
    fill_rect(c, 1300, 380, 100, 120, hexc("#a8c8d8"))
    fill_rect(c, -800, 840, W + 1600, 800, hexc("#1a1c1e"))


_fp._people.POSES.update({
    "phone_look": ((6, 2), (14, -128), "open", "fist"),   # ถือมือถือ/ของไว้หน้าอก ก้มมอง (มือขวาจอ)
})


def phone_card(g, x, y, sc, kind, k=1.0, t=0.0):
    """จอมือถือลอยข้างตัวละคร (มุมมองบุคคลที่ 3 แบบคลิปต้นแบบ) — ไม่มีมือ"""
    _fp.phone(g, x, y, sc, 0, phone_ui(kind, k, t), False)


# ================================================================ มุมกล้องภาพยนตร์ (OTS / high / low / top-down)
def back_view(g, look, t=0.0, dark=0.72):
    """ด้านหลังศีรษะ+ไหล่ (พิกัดหัวแบบ torso) สำหรับช็อตข้ามไหล่ — คมชัด โทนเงา"""
    c = g.c
    col = _darker(look.suit, dark)
    br = 0.5 * math.sin(t * 2 * math.pi / 4.2)
    with g.at(0, br):
        _smooth_path(c, [(-50, 92), (50, 92), (104, 104), (132, 132), (140, 190), (142, 380), (-142, 380), (-140, 190), (-132, 132), (-104, 104)])
        _fill_grad(c, col, 0.85)
        if getattr(look, "gvest", False):
            fill_rect(c, -138, 250, 276, 22, _darker(REFL, dark + 0.1))
        _stroke(c, [(-46, 98), (0, 108), (46, 98)], 4, _darker(col, 0.7), 0.9)
    _rr(c, -28, 50, 56, 56, 14)   # ท้ายทอย/คอสั้น
    _shade(c, _darker(look.skin, dark), 2, 0.3)
    w = look.w * getattr(look, "headsc", 1.0)
    for sx in (-1, 1):
        g.blob(sx * w * 1.1, 4, 13, 22, _darker(look.skin, dark), 2, 3)
    c.save()
    c.translate(0, -8)
    c.scale(w * 1.12, 84)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    _shade(c, _darker(look.skin, dark), 3, 0.2)
    if look.hair == "bald":
        return
    hair = look.hair_col
    c.save()
    c.translate(0, -8)
    c.scale(w * 1.14, 86)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    c.save()
    c.clip()
    low = 46 if look.hair in ("crew", "buzz", "part", "short") else 140
    _smooth_path(c, [(-200, -200), (200, -200), (200, low - 20), (60, low), (-60, low), (-200, low - 20)])
    c.set_source_rgba(*hair)
    c.fill()
    c.restore()
    if look.hair == "long":
        _rr(c, -w * 1.12, -10, w * 2.24, 180, 30)
        _shade(c, hair, 2, 0.1)
    if look.hair == "bun":
        g.circle(0, -96, w * 0.42, hair, 2)


def ots_back(g, look, x, y, sc, t=0.0):
    """ช็อตข้ามไหล่: หลังตัวละครโฟร์กราวด์ (x,y = กลางหัว)"""
    with g.at(x, y, sc):
        back_view(g, look, t)


def low_person(g, x, y, look, sc, stretch=1.14, **kw):
    """มุมต่ำ (low angle): ตัวละครดูสูงใหญ่ — ยืดแนวตั้งจากปลายเท้า"""
    with g.at(x, y, 1.0, sx=1.0, sy=stretch):
        P(g, 0, 0, look, sc, **kw)


def top_person(g, x, y, sc, look, rot=0, phone_glow=0.0):
    """มุมบนลงล่าง (bird's-eye): เห็นหัว+ไหล่จากด้านบน"""
    c = g.c
    with g.at(x, y, sc, rot):
        g.blob(0, 0, 150, 62, _darker(look.suit, 0.9), 3, 4)
        for sx in (-1, 1):
            _stroke(c, [(sx * 120, 10), (sx * 130, 70), (sx * 60, 110)], 34, _darker(look.suit, 0.85), 1.0)
            g.circle(sx * 50, 115, 18, look.skin, 2)
        g.circle(0, -6, 62, look.hair_col, 3)
        g.blob(0, 52, 26, 10, look.skin, 0, 2)
        if phone_glow > 0:
            _rr(c, -26, 100, 52, 40, 6)
            c.set_source_rgba(0.75, 0.9, 1.0, 1)
            c.fill()
            glow(g, 0, 120, 160, (0.6, 0.85, 1.0, 1), 0.35 * phone_glow)


def top_bike(g, x, y, sc, rot=0):
    """มอเตอร์ไซค์มองจากด้านบน + กล่องส่งอาหาร"""
    c = g.c
    with g.at(x, y, sc, rot):
        _rr(c, -40, -260, 80, 520, 40)
        _shade(c, hexc("#c9ccd2"), 3, 0.2)
        _stroke(c, [(-150, -200), (150, -200)], 16, hexc("#2a2a2e"), 1.0)
        _rr(c, -110, 120, 220, 200, 16)
        _shade(c, VEST, 3, 0.2)
        fill_rect(c, -100, 200, 200, 24, REFL)
        glow(g, 0, -300, 260, LAMP, 0.4)


def set_street_top(g):
    """ถนนหน้าแฟลตมองจากด้านบน (ใช้กับ top_person / top_bike)"""
    c = g.c
    fill_rect(c, -800, -800, W + 1600, H + 1600, hexc("#2a2c30"))
    fill_rect(c, -800, -800, W + 1600, 600, hexc("#33353a"))   # ทางเท้า
    for k in range(40):
        _stroke(c, [(-800 + k * 90, -200), (-800 + k * 90, -190)], 2, hexc("#2a2c30"), 1.0)
    fill_rect(c, -800, -220, W + 1600, 40, hexc("#6a6c70"))   # รั้วสังกะสีจากด้านบน
    for k in range(12):
        fill_rect(c, -400 + k * 260, 640, 140, 18, hexc("#c9b46a"))
    glow(g, 200, 300, 500, LAMP, 0.15)


def set_flat_low(g):
    """มุมต่ำมองเงยแฟลต: ตึกบีบเข้าด้านบน ท้องฟ้ามืด"""
    c = g.c
    fill_rect(c, -800, -800, W + 1600, H + 1600, hexc("#0b0f15"))
    for k in range(50):
        g.circle((hn(k, 1) * 0.5 + 0.5) * 2600 - 300, (hn(k, 2) * 0.5 + 0.5) * 500 - 200, 2, (1, 1, 1, 0.35), 0)
    top_l, top_r, bot_l, bot_r = 620, 1300, 60, 1860
    g.poly([(bot_l, 1300), (bot_r, 1300), (top_r, -60), (top_l, -60)], hexc("#4b5157"), 0, amp=0)
    for fl in range(9):
        v0, v1 = fl / 9, (fl + 0.62) / 9
        y0, y1 = lerp(1250, -40, v0), lerp(1250, -40, v1)
        for r in range(6):
            def xx(v, u):
                return lerp(lerp(bot_l, top_l, v), lerp(bot_r, top_r, v), u)
            u0, u1 = 0.06 + r * 0.155, 0.06 + r * 0.155 + 0.1
            col = hexc("#15181b")
            g.poly([(xx(v0, u0), y0), (xx(v0, u1), y0), (xx(v1, u1), y1), (xx(v1, u0), y1)], col, 0, amp=0)
            if (fl + r) % 3 != 1:
                g.poly([(xx(v1, u0), y1), (xx(v1, u1), y1), (xx(v1 + 0.04, u1 - 0.02), y1 - 40), (xx(v1 + 0.04, u0 + 0.02), y1 - 40)],
                       (0.05, 0.05, 0.05, 0.7), 0, amp=0)
