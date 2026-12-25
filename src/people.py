"""คนแบบกึ่งเสมือนจริง (ภาพประกอบสารคดี): สัดส่วนคนจริง ~6.5 หัว, หน้าตามีจมูก/คิ้ว/ตาจริง, แรเงานุ่ม ๆ
ใช้: from people import Look, person
    NIXON = Look(hair="nixon", jowls=1.0, nose=1.4, suit=hexc("#27324a"), ...)
    person(g, x, y, NIXON, sc=1.0, mood="angry", pose="point", talk=True, turn=0.3)
จุดกำเนิด = ปลายเท้า, ความสูงราว 900 หน่วยที่ sc=1 (หัวอยู่ราว y=-850)
mood: neutral, smile, smug, angry, shout, worry, shock, firm, sad
pose: down, point, fist, v, hold, stop, phone, cross, sign, think, wave
"""
import math
from dataclasses import dataclass

import cairo

from gfx import INK, WHITE, hexc, lerp

SKIN_R = hexc("#efc4a1")
SHADOW = (0.12, 0.09, 0.1)


@dataclass
class Look:
    hair: str = "short"            # nixon, crew, slick, part, full, bald, buzz, braids, bun, afro, long, edison, leia
    hair_col: tuple = hexc("#3a2f28")
    skin: tuple = SKIN_R
    suit: tuple = hexc("#30343c")
    shirt: tuple = WHITE
    tie: tuple = hexc("#7a2e2e")
    bowtie: bool = False
    w: float = 60.0                # ครึ่งความกว้างหัว
    jaw: float = 0.4               # 0 = คางแหลม, 1 = กรามใหญ่
    jowls: float = 0.0             # แก้มย้อย (นิกสัน)
    nose: float = 1.0              # ความยาว/ขนาดจมูก
    brow: float = 1.0              # ความหนาคิ้ว
    glasses: str = ""              # "" / thick / thin / round (กรอบกลมหนา) / roundthin (กลมบาง) / shades (แว่นดำ)
    stubble: float = 0.0
    age: float = 0.5               # ริ้วรอย
    build: float = 1.0             # ความกว้างลำตัว
    height: float = 1.0
    pin: bool = False              # เข็มกลัดธงชาติ
    outfit: str = "suit"           # suit / tee / hoodie / flannel / dress / naval / stripe / vest (เชิ้ต+กั๊ก)
    pants: tuple = None            # None = สีเดียวกับเสื้อสูท
    shoes: tuple = None            # None = รองเท้าหนังดำ
    facial: str = ""               # "" / mustache / goatee / beard (เคราเต็มคาง) / walrus (หนวดดกห้อย)
    headsc: float = 1.0            # ขนาดหัว (เด็ก ~1.4)
    print_txt: str = ""            # ตัวหนังสือบนอกเสื้อยืด
    hat: str = ""                  # "" / bicorne / tricorn / tophat / bowler / porkpie (ปีกกว้างทรงแบน) / beret
    hat_trim: tuple = None         # ขอบหมวกสีทอง (None = ไม่มี)
    epaulettes: bool = False       # อินทรธนูทอง
    stars: int = 0                 # ดาวเครื่องราชฯ ที่อกซ้าย
    empty_arm: int = 0             # แขนด้วน: -1 = แขนข้างซ้ายจอ (แขนขวาของตัวละคร), 1 = ขวาจอ
    collar: tuple = None           # สีปกคอตั้ง (เสื้อนายทหาร)
    cape: tuple = None             # ผ้าคลุมไหล่ยาว (สีผ้า) เช่น แฟรงก์ ลอยด์ ไรต์
    goggles: bool = False          # แว่นกันฝุ่นคาดบนหมวก (hat="peaked" แบบรอมเมล)
    shorts: bool = False           # กางเกงขาสั้น + ถุงเท้ายาว (ชุดนักฟุตบอล; สีถุงเท้า = socks)
    socks: tuple = None
    band: bool = False             # ปกลูกไม้ขาวแบนคลุมไหล่ (ศตวรรษที่ 17)
    cravat: bool = False           # ผ้าผูกคอขาวห้อยหน้าอก (ปลายศตวรรษที่ 17)
    sash: tuple = None             # สายสะพายพาดไหล่ขวา (สีผ้า) — ใช้กับ outfit="tunic"
    vstripe: tuple = None          # แถบตั้งบนเสื้อ (สีแถบ) เช่น เสื้ออาร์เจนตินาฟ้า-ขาว
    gloves: tuple = None           # นวมชกมวย (สี) — แทนมือทุกท่า; ใช้กับ outfit="bare" + shorts=True (นักมวย)


def _shade(c, fill, lw=4.5, dark=0.24, horiz=True, stroke=INK):
    """เติมสี + ไล่เงาจากด้านซ้ายบน (แสง) ไปขวาล่าง แล้วตัดเส้น — ต้องสร้าง path ไว้ก่อนเรียก"""
    x0, y0, x1, y1 = c.fill_extents()
    from gfx import soft_line
    stroke, lw = soft_line(fill, stroke, lw, INK)
    c.set_source_rgba(*fill)
    c.fill_preserve()
    if dark > 0 and x1 > x0:
        g = cairo.LinearGradient(x0, y0, x1, y0) if horiz else cairo.LinearGradient(x0, y0, x0, y1)
        g.add_color_stop_rgba(0.0, 1, 1, 1, 0.10)
        g.add_color_stop_rgba(0.45, *SHADOW, 0.0)
        g.add_color_stop_rgba(1.0, *SHADOW, dark)
        c.set_source(g)
        c.fill_preserve()
    if lw:
        c.set_source_rgba(*stroke)
        c.set_line_width(lw)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.stroke()
    else:
        c.new_path()


def _stroke(c, pts, lw=4, col=INK, a=1.0, smooth=True):
    from gfx import Draw
    c.new_path()
    if smooth and len(pts) > 2:
        Draw.smooth(_Fake(c), pts, closed=False)
    else:
        c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
    from gfx import SOFT
    if SOFT and tuple(col[:3]) == tuple(INK[:3]):   # เส้นรายละเอียดสีดำ -> จางและบางลง
        a, lw = a * 0.45, lw * 0.65
    c.set_source_rgba(col[0], col[1], col[2], a * (col[3] if len(col) > 3 else 1))
    c.set_line_width(lw)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


class _Fake:
    def __init__(self, c):
        self.c = c


def _smooth_path(c, pts, closed=True):
    from gfx import Draw
    c.new_path()
    Draw.smooth(_Fake(c), pts, closed)


# ---------------------------------------------------------------- ท่าทาง (มุมต้นแขน, มุมแขนท่อน่าง) องศา 0 = ห้อยลง, + = กางออกด้านข้าง
ARMS_FRONT = False   # True = วาดแขนทั้งสองข้างหน้าลำตัวเสมอ (ช่องโกสป่ะ: ห้ามมือไปอยู่ข้างหลัง)
POSES = {
    "down":  ((6, 2), (6, 2), "open", "open"),
    "point": ((6, 2), (78, 92), "open", "point"),
    "fist":  ((6, 2), (35, 165), "open", "fist"),
    "v":     ((150, 160), (150, 160), "v", "v"),
    "hold":  ((10, -70), (10, -70), "open", "open"),
    "stop":  ((6, 2), (30, 160), "open", "palm"),
    "phone": ((6, 2), (-18, -172), "open", "fist"),
    "cross": ((12, -95), (12, -95), "fist", "fist"),
    "sign":  ((6, 2), (14, -75), "open", "pen"),
    "think": ((6, 2), (-12, -168), "open", "fist"),
    "wave":  ((6, 2), (100, 172), "open", "palm"),
    "shrug": ((28, 100), (28, 100), "palm", "palm"),
    "slam":  ((6, 2), (30, 60), "open", "fist"),
    "tuck":  ((6, 2), (14, -112), "open", "hidden"),     # มือสอดในเสื้อกั๊ก (นโปเลียน)
    "salute": ((6, 2), (-20, -175), "open", "palm"),
    "spy":   ((6, 2), (60, 150), "open", "fist"),       # ส่องกล้องส่องทางไกล
    "lie":   ((6, 2), (6, 2), "open", "open"),
    "guard": ((12, -152), (12, -152), "fist", "fist"),    # การ์ดมวย นวมชิดคาง
    "punch": ((12, -152), (84, 92), "fist", "fist"),     # ชกตรงไปทางขวาจอ
}


def _arm(c, look, sx, ang, hand, lw, t):
    """แขนข้างหนึ่ง (sx=-1 ซ้ายจอ, +1 ขวาจอ) จากไหล่"""
    a1, a2 = math.radians(ang[0]), math.radians(ang[1])
    L1, L2 = 150, 140
    sh = (sx * 112 * look.build, -705)
    el = (sh[0] + sx * math.sin(a1) * L1, sh[1] + math.cos(a1) * L1)
    wr = (el[0] + sx * math.sin(a2) * L2, el[1] + math.cos(a2) * L2)
    d = (wr[0] - el[0], wr[1] - el[1])
    n = math.hypot(*d) or 1
    ux, uy = d[0] / n, d[1] / n
    if look.outfit == "bare":   # ไม่ใส่เสื้อ (นักมวย)
        for wd, col in ((44 + 2 * lw, INK), (44, look.skin)):
            _stroke(c, [sh, el, wr], wd, col, smooth=False)
        _stroke(c, [(sh[0] + sx * 10, sh[1] + 6), (el[0] + sx * 10, el[1]), (wr[0] + sx * 8, wr[1])], 12,
                (*SHADOW, 0.2), smooth=False)
    elif look.outfit in ("tee", "dress"):   # แขนสั้น: ต้นแขนเป็นผ้า ท่อนล่างเป็นผิว
        for wd, col in ((38 + 2 * lw, INK), (38, look.skin)):
            _stroke(c, [sh, el, wr], wd, col, smooth=False)
        mid = (lerp(sh[0], el[0], 0.62), lerp(sh[1], el[1], 0.62))
        for wd, col in ((54 + 2 * lw, INK), (54, look.suit)):
            _stroke(c, [sh, mid], wd, col, smooth=False)
        _stroke(c, [(sh[0] + sx * 10, sh[1] + 6), (mid[0] + sx * 10, mid[1])], 13, (*SHADOW, 0.22), smooth=False)
    else:
        sleeve = look.shirt if look.outfit == "vest" else look.suit
        for wd, col in ((50 + 2 * lw, INK), (50, sleeve)):
            _stroke(c, [sh, el, wr], wd, col, smooth=False)
        # ไล่เงาที่แขนเสื้อ
        _stroke(c, [(sh[0] + sx * 10, sh[1] + 6), (el[0] + sx * 10, el[1]), (wr[0] + sx * 8, wr[1])], 13, (*SHADOW, 0.22), smooth=False)
        # ข้อมือเสื้อเชิ้ต / ปลายแขนเสื้อ
        cf = (wr[0] - ux * 4, wr[1] - uy * 4)
        cuff = look.shirt if look.outfit in ("suit", "vest") else look.suit
        _stroke(c, [(cf[0] - uy * 24, cf[1] + ux * 24), (cf[0] + uy * 24, cf[1] - ux * 24)], 14 + 2 * lw, INK, smooth=False)
        _stroke(c, [(cf[0] - uy * 24, cf[1] + ux * 24), (cf[0] + uy * 24, cf[1] - ux * 24)], 14, cuff, smooth=False)
    _hand(c, look, wr[0] + ux * 22, wr[1] + uy * 22, math.atan2(uy, ux), hand, sx, lw)
    return wr


def _hand(c, look, x, y, ang, kind, sx, lw):
    c.save()
    c.translate(x, y)
    c.rotate(ang - math.pi / 2)
    if sx < 0:
        c.scale(-1, 1)
    sk = look.skin
    if look.gloves and kind != "hidden":   # นวมชกมวย
        _rr(c, -32, -18, 64, 70, 28)
        _shade(c, look.gloves, lw, 0.3)
        _rr(c, -28, -26, 56, 18, 6)
        _shade(c, WHITE, lw * 0.7, 0.1)
        _smooth_path(c, [(24, 4), (40, 14), (36, 34), (24, 30)])
        _shade(c, look.gloves, lw * 0.8, 0.35)
        c.restore()
        return
    if kind == "hidden":
        c.restore()
        return
    if kind == "fist":
        c.new_path()
        c.rectangle(-22, -14, 44, 36)
        _rr(c, -22, -14, 44, 38, 14)
        _shade(c, sk, lw)
        for k in (-8, 4):
            _stroke(c, [(k, 12), (k, 24)], 2.5, INK, 0.6)
    elif kind in ("open", "palm"):
        _smooth_path(c, [(-20, -12), (20, -12), (24, 18), (14, 40), (-6, 44), (-20, 26)])
        _shade(c, sk, lw)
        _stroke(c, [(20, 0), (32, 10), (30, 22)], lw, INK)   # นิ้วโป้ง
        for k in (-8, 2, 11):
            _stroke(c, [(k, 26), (k + 1, 40)], 2.5, INK, 0.5)
    elif kind == "point":
        _rr(c, -22, -14, 44, 36, 14)
        _shade(c, sk, lw)
        _rr(c, -6, 14, 13, 46, 6)
        _shade(c, sk, lw)
    elif kind == "v":
        for dx, rot in ((-6, -0.22), (8, 0.22)):
            c.save()
            c.translate(dx, 10)
            c.rotate(rot)
            _rr(c, -6, 0, 13, 50, 6)
            _shade(c, sk, lw)
            c.restore()
        _rr(c, -22, -14, 44, 32, 14)
        _shade(c, sk, lw)
    elif kind == "pen":
        _rr(c, -22, -14, 44, 36, 14)
        _shade(c, sk, lw)
        _stroke(c, [(10, 10), (34, 52)], 7, INK, smooth=False)
    c.restore()


def _rr(c, x, y, w, h, r):
    c.new_path()
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


# ---------------------------------------------------------------- หัว
def head(g, look, mood="neutral", talk=0.0, turn=0.0, look_at=(0, 0), seed=0, lw=4.5):
    """หัวที่จุดกำเนิด = กลางหน้า (ระดับตา ~ -8)"""
    c, t, w = g.c, g.t, look.w
    fx = turn * w * 0.28      # หน้าหันข้าง: ตา/จมูก/ปากเลื่อน

    # ผมด้านหลัง (อยู่หลังหัว)
    _hair_back(c, look, w, lw)
    # หู
    for sx in (-1, 1):
        if sx * turn > 0.5:
            continue
        ex = sx * w * (0.98 - 0.12 * sx * turn)
        c.save()
        c.translate(ex, 4)
        c.scale(1, 1.7)
        c.new_path()
        c.arc(0, 0, 13, 0, 2 * math.pi)
        c.restore()
        _shade(c, look.skin, lw)
        _stroke(c, [(ex - sx * 3, -6), (ex + sx * 4, 4), (ex - sx * 2, 14)], 2.5, INK, 0.5)
    # คอ
    _rr(c, -w * 0.5, 40, w, 70, 10)
    _shade(c, look.skin, lw, 0.35)
    # ทรงหน้า
    j, jw = look.jaw, look.jowls
    pts = [(0, -84), (w * 0.72, -76), (w * 0.98, -46), (w * 1.0, -8), (w * 0.95, 22),
           (w * (0.80 + 0.14 * j + 0.10 * jw), 48 + 6 * jw), (w * (0.46 + 0.22 * j + 0.12 * jw), 72 + 4 * jw),
           (fx * 0.5, 82 + 3 * jw)]
    full = pts + [(-x, y) for x, y in reversed(pts[1:-1])]
    _smooth_path(c, full)
    c.set_source_rgba(*look.skin)
    c.fill_preserve()
    c.save()
    c.clip()
    # หนวดเคราเขียว ๆ (ไล่จางขึ้นไป)
    if look.stubble > 0:
        sg = cairo.LinearGradient(0, 20, 0, 60)
        sg.add_color_stop_rgba(0, 0.2, 0.2, 0.25, 0.0)
        sg.add_color_stop_rgba(1, 0.2, 0.2, 0.25, 0.13 * look.stubble)
        c.set_source(sg)
        c.paint()
    # แก้มแดงอ่อน
    for sx in (-1, 1):
        rg = cairo.RadialGradient(sx * w * 0.55 + fx, 26, 0, sx * w * 0.55 + fx, 26, 22)
        rg.add_color_stop_rgba(0, 0.9, 0.45, 0.4, 0.22 * min(1.0, sum(look.skin[:3]) / 2.4))
        rg.add_color_stop_rgba(1, 0.9, 0.45, 0.4, 0.0)
        c.set_source(rg)
        c.paint()
    c.restore()
    _smooth_path(c, full)
    _shade(c, (0, 0, 0, 0), lw, 0.2)
    # ริ้วรอย
    if look.age > 0.4:
        for k in range(int(look.age * 3)):
            _stroke(c, [(-w * 0.35 + fx, -52 + k * 9), (fx, -55 + k * 9), (w * 0.35 + fx, -52 + k * 9)], 2, INK, 0.25)
    if jw > 0:
        for sx in (-1, 1):
            _stroke(c, [(sx * w * 0.36 + fx, 34), (sx * w * 0.5 + fx, 58), (sx * w * 0.62 + fx * 0.5, 74)], 3, INK, 0.45 * jw)
    # ร่องแก้มข้างจมูก
    for sx in (-1, 1):
        _stroke(c, [(sx * 16 + fx, 30), (sx * 24 + fx, 46), (sx * 26 + fx, 58)], 2.5, INK, 0.35 + 0.2 * look.age)

    # ตา
    blink = ((t * 0.5 + seed * 0.37) % 3.4) < 0.09 and mood not in ("shock", "shout")
    ey = -10
    open_ = {"shock": 1.5, "angry": 0.75, "smug": 0.6, "firm": 0.85, "sad": 0.7}.get(mood, 1.0)
    lx, ly = look_at[0] * 5 + turn * 3, look_at[1] * 3
    for sx in (-1, 1):
        ex = sx * w * 0.38 + fx * (1.15 if sx * turn > 0 else 0.85)
        ew = 17 * (1 - 0.25 * max(sx * turn, 0))
        eh = 9 * open_
        if blink:
            _stroke(c, [(ex - ew, ey), (ex, ey + 3), (ex + ew, ey)], 3.5)
        else:
            _smooth_path(c, [(ex - ew, ey), (ex - ew * 0.3, ey - eh), (ex + ew * 0.5, ey - eh * 0.9), (ex + ew, ey),
                             (ex + ew * 0.2, ey + eh * 0.75), (ex - ew * 0.5, ey + eh * 0.6)])
            c.save()
            c.set_source_rgba(1, 1, 1, 1)
            c.fill_preserve()
            c.clip()
            c.new_path()
            c.arc(ex + lx, ey + ly, 7.5, 0, 2 * math.pi)
            c.set_source_rgba(0.33, 0.25, 0.18, 1)
            c.fill()
            c.arc(ex + lx, ey + ly, 3.6, 0, 2 * math.pi)
            c.set_source_rgba(*INK)
            c.fill()
            c.arc(ex + lx - 2.5, ey + ly - 2.5, 1.8, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 1)
            c.fill()
            c.restore()
            _stroke(c, [(ex - ew - 2, ey + 1), (ex - ew * 0.3, ey - eh - 1), (ex + ew * 0.5, ey - eh * 0.9 - 1), (ex + ew + 2, ey)], 4)
            _stroke(c, [(ex - ew * 0.6, ey - eh - 7), (ex + ew * 0.6, ey - eh - 6)], 2, INK, 0.35)   # ชั้นตา
            _stroke(c, [(ex - ew * 0.5, ey + eh * 0.7 + 4), (ex + ew * 0.4, ey + eh * 0.8 + 3)], 2, INK, 0.3)   # ถุงใต้ตา
        # คิ้ว
        tilt = {"angry": -11, "shout": -12, "worry": 9, "sad": 8, "firm": -4, "smug": -3, "shock": 6}.get(mood, 0)
        by = ey - 24 - (8 if mood == "shock" else 0)
        bw = 22
        inner, outer = (ex - sx * bw * 0.1, by - tilt * 0.5), (ex + sx * bw, by + tilt * 0.5 - 2)
        mid = ((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - 5)
        _stroke(c, [(ex - sx * bw, by + 2 + tilt * (-0.6)), mid, outer], 6.5 * look.brow, look.hair_col if look.hair != "bald" else INK)

    # แว่น
    if look.glasses == "shades":   # แว่นกันแดดเลนส์ดำ
        for sx in (-1, 1):
            ex = sx * w * 0.38 + fx
            _smooth_path(c, [(ex - 26, ey - 14), (ex + 26, ey - 14), (ex + 22, ey + 10), (ex, ey + 15), (ex - 22, ey + 10)])
            c.set_source_rgba(0.1, 0.1, 0.12, 1)
            c.fill_preserve()
            c.set_source_rgba(*INK)
            c.set_line_width(4)
            c.stroke()
            _stroke(c, [(ex - 14, ey - 8), (ex - 4, ey - 10)], 3, WHITE, 0.5)
        _stroke(c, [(-w * 0.38 + fx + 26, ey - 10), (w * 0.38 + fx - 26, ey - 10)], 5, INK, smooth=False)
    elif look.glasses:
        th = 6 if look.glasses in ("thick", "round") else 3
        for sx in (-1, 1):
            ex = sx * w * 0.38 + fx
            if look.glasses in ("round", "roundthin"):   # กรอบกลม: หนา (ซาร์ตร์) / บางไร้ขอบ (จ็อบส์)
                c.new_path()
                c.arc(ex, ey - 1, 22, 0, 2 * math.pi)
            else:
                _rr(c, ex - 24, ey - 17, 48, 32, 10)
            c.set_source_rgba(0.85, 0.92, 0.97, 0.18)
            c.fill_preserve()
            c.set_source_rgba(*INK)
            c.set_line_width(th)
            c.stroke()
        _stroke(c, [(-w * 0.38 + fx + 24, ey - 6), (fx, ey - 10), (w * 0.38 + fx - 24, ey - 6)], th * 0.8, smooth=False)

    # จมูก
    nl = look.nose
    nx = fx * 1.25
    side = 1 if turn >= 0 else -1
    _stroke(c, [(nx + side * 5, ey + 14 * nl), (nx + side * 9 * nl, ey + 28 * nl), (nx + side * 7 * nl, ey + 34 * nl)], 3, INK, 0.55)
    c.new_path()
    c.save()
    c.translate(nx + side * 1.5 * nl, ey + 38 * nl)
    c.scale(1, 0.8)
    c.arc(0, 0, 9 * nl, 0.15 * math.pi, 0.85 * math.pi)
    c.restore()
    c.set_source_rgba(*INK)
    c.set_line_width(3.5)
    c.stroke()
    for sx in (-1, 1):
        _stroke(c, [(nx + sx * 9 * nl, ey + 32 * nl), (nx + sx * 14 * nl, ey + 37 * nl), (nx + sx * 8 * nl, ey + 41 * nl)], 3, INK, 0.7)

    # ปาก
    my = ey + 38 * nl + 22
    mx = fx * 1.1
    mw = 25
    op = 0.0
    if talk:
        op = max(0.0, math.sin(t * 22 + seed)) * 0.6 + 0.2 * max(0.0, math.sin(t * 13.7 + seed))
    if mood == "shout":
        op = 0.9 + 0.1 * math.sin(t * 20)
    if mood == "shock":
        op = 0.8
    if op > 0.12:
        oh = 26 * op
        _smooth_path(c, [(mx - mw * 0.9, my), (mx, my - 4), (mx + mw * 0.9, my), (mx + mw * 0.5, my + oh), (mx - mw * 0.5, my + oh)])
        c.set_source_rgba(0.35, 0.12, 0.12, 1)
        c.fill_preserve()
        c.save()
        c.clip()
        c.rectangle(mx - mw, my - 6, mw * 2, 9)
        c.set_source_rgba(1, 1, 1, 1)
        c.fill()
        c.restore()
        _smooth_path(c, [(mx - mw * 0.9, my), (mx, my - 4), (mx + mw * 0.9, my), (mx + mw * 0.5, my + oh), (mx - mw * 0.5, my + oh)])
        c.set_source_rgba(*INK)
        c.set_line_width(3.5)
        c.stroke()
    else:
        curve = {"smile": 9, "smug": 5, "angry": -6, "worry": -5, "sad": -8, "firm": -1, "shock": 0}.get(mood, 1)
        if mood == "smug":
            _stroke(c, [(mx - mw * 0.8, my + 2), (mx, my + 3), (mx + mw, my - 6)], 4)
        else:
            _stroke(c, [(mx - mw, my - curve * 0.4), (mx, my + curve * 0.6), (mx + mw, my - curve * 0.4)], 4)
        _stroke(c, [(mx - 9, my + 13), (mx + 9, my + 13)], 2.5, INK, 0.35)   # ริมฝีปากล่าง
    # หนวด / เครา
    if look.facial:
        hc = look.hair_col
        _smooth_path(c, [(mx - mw - 2, my - 5), (mx - 10, my - 15), (mx, my - 13), (mx + 10, my - 15), (mx + mw + 2, my - 5),
                         (mx + 10, my - 9), (mx - 10, my - 9)])
        c.set_source_rgba(*hc)
        c.fill()
        if look.facial == "beard":   # เคราเต็มคางต่อจอน เว้นปาก
            _smooth_path(c, [(fx - w * 0.99, -14), (fx - w * 0.92, 34), (fx - w * 0.62, 88), (fx - 22, 122), (fx + 22, 122),
                             (fx + w * 0.62, 88), (fx + w * 0.92, 34), (fx + w * 0.99, -14), (fx + w * 0.78, 18),
                             (mx + mw + 8, my + 2), (mx, my + 22), (mx - mw - 8, my + 2), (fx - w * 0.78, 18)])
            _shade(c, hc, 3.5, 0.25)
            for k in (-1, 0, 1):
                _stroke(c, [(fx + k * w * 0.35, 70), (fx + k * w * 0.3, 100)], 2.5, INK, 0.3)
        if look.facial == "goatee":
            _smooth_path(c, [(mx - 12, my + 20), (mx + 12, my + 20), (mx + 8, 84), (mx - 8, 84)])
            c.set_source_rgba(*hc)
            c.fill()
        if look.facial == "walrus":   # หนวดดกแบบวอลรัส ปลายห้อยปิดมุมปาก (ธีโอดอร์ โรสเวลต์)
            _smooth_path(c, [(mx - mw * 1.55, my + 16), (mx - mw * 1.3, my - 8), (mx - 16, my - 24), (mx, my - 20),
                             (mx + 16, my - 24), (mx + mw * 1.3, my - 8), (mx + mw * 1.55, my + 16),
                             (mx + mw * 1.05, my + 6), (mx, my + 4), (mx - mw * 1.05, my + 6)])
            _shade(c, hc, 3.5, 0.2)
            for k in (-2, -1, 1, 2):
                _stroke(c, [(mx + k * 10, my - 14), (mx + k * 13, my)], 2, INK, 0.35)

    # ผมด้านหน้า
    _hair_front(c, look, w, lw, fx)
    if look.hat:
        _hat(c, look, w, lw)


def _hat(c, look, w, lw):
    if look.hat == "bicorne":   # หมวกสองแฉกสวมขวางไหล่
        _smooth_path(c, [(-w * 1.75, -58), (-w * 1.0, -92), (-w * 0.4, -160), (w * 0.4, -160), (w * 1.0, -92), (w * 1.75, -58),
                         (w * 0.8, -78), (0, -86), (-w * 0.8, -78)])
        _shade(c, hexc("#1b1916"), lw, 0.0)
        if look.hat_trim:
            _stroke(c, [(-w * 1.7, -60), (-w * 0.8, -80), (0, -88), (w * 0.8, -80), (w * 1.7, -60)], 7, look.hat_trim)
        c.new_path()
        c.arc(w * 0.55, -110, 16, 0, 2 * math.pi)
        _shade(c, look.hat_trim or hexc("#c8553d"), 3, 0)
    elif look.hat == "tophat":   # หมวกทรงสูงยุควิกตอเรีย
        _rr(c, -w * 0.82, -230, w * 1.64, 150, 10)
        _shade(c, hexc("#1b1916"), lw, 0.15)
        _rr(c, -w * 0.82, -110, w * 1.64, 22, 4)
        _shade(c, hexc("#5a3a2a"), 3, 0)
        _smooth_path(c, [(-w * 1.3, -76), (-w * 1.1, -92), (w * 1.1, -92), (w * 1.3, -76), (w * 1.1, -70), (-w * 1.1, -70)])
        _shade(c, hexc("#1b1916"), lw, 0.0)
    elif look.hat == "bowler":   # หมวกทรงกลม
        _smooth_path(c, [(-w * 0.9, -86), (-w * 0.8, -150), (0, -176), (w * 0.8, -150), (w * 0.9, -86)])
        _shade(c, hexc("#2a2420"), lw, 0.2)
        _smooth_path(c, [(-w * 1.25, -76), (-w * 1.0, -94), (w * 1.0, -94), (w * 1.25, -76), (w * 1.0, -70), (-w * 1.0, -70)])
        _shade(c, hexc("#2a2420"), lw, 0.0)
    elif look.hat == "porkpie":   # หมวกปีกกว้างทรงแบน (แฟรงก์ ลอยด์ ไรต์)
        _rr(c, -w * 0.85, -150, w * 1.7, 70, 14)
        _shade(c, hexc("#2c2a2e"), lw, 0.15)
        _rr(c, -w * 0.85, -100, w * 1.7, 16, 3)
        _shade(c, hexc("#5a4a3a"), 3, 0)
        _smooth_path(c, [(-w * 1.9, -76), (-w * 1.5, -94), (w * 1.5, -94), (w * 1.9, -76), (w * 1.5, -66), (-w * 1.5, -66)])
        _shade(c, hexc("#2c2a2e"), lw, 0.0)
    elif look.hat == "cowboy":   # หมวกคาวบอย: ยอดบุ๋ม ปีกงอนขึ้นสองข้าง (hat_trim = สีหมวก)
        col = look.hat_trim or hexc("#5a4632")
        c.translate(0, 14)
        _smooth_path(c, [(-w * 0.88, -88), (-w * 0.95, -160), (-w * 0.5, -180), (0, -164), (w * 0.5, -180),
                         (w * 0.95, -160), (w * 0.88, -88)])
        _shade(c, col, lw, 0.25)
        _rr(c, -w * 0.9, -110, w * 1.8, 18, 4)
        _shade(c, hexc("#2b2622"), 3, 0)
        _smooth_path(c, [(-w * 2.0, -112), (-w * 1.4, -84), (w * 1.4, -84), (w * 2.0, -112), (w * 1.5, -70),
                         (-w * 1.5, -70)])
        _shade(c, col, lw, 0.1)
        c.translate(0, -14)
    elif look.hat == "helmet":   # หมวกเหล็กทหาร (สารวัตรทหาร MP)
        _smooth_path(c, [(-w * 1.25, -30), (-w * 1.15, -100), (-w * 0.6, -150), (w * 0.6, -150), (w * 1.15, -100),
                         (w * 1.25, -30), (w * 1.3, -20), (-w * 1.3, -20)])
        _shade(c, look.hat_trim or hexc("#4f5a3a"), lw, 0.25)
        _rr(c, -w * 1.08, -86, w * 2.16, 36, 6)
        _shade(c, WHITE, 3, 0.05)
        from gfx import text_sprite
        surf, _, tw, th = text_sprite("MP", 30, "kanit", INK, 0)
        c.save()
        c.translate(0, -68)
        c.set_source_surface(surf, -tw / 2, -th / 2)
        c.paint()
        c.restore()
    elif look.hat == "headband":   # ผ้าคาดหัวฮิปปี้
        _rr(c, -w * 1.06, -62, w * 2.12, 18, 8)
        _shade(c, look.hat_trim or hexc("#c8553d"), 3, 0.1)
    elif look.hat == "busby":   # หมวกขนสัตว์ทรงกระบอกของทหารม้าฮุสซาร์ + พู่ขนนก
        _smooth_path(c, [(-w * 0.98, -70), (-w * 1.02, -200), (-w * 0.7, -224), (w * 0.7, -224), (w * 1.02, -200),
                         (w * 0.98, -70)])
        _shade(c, hexc("#2b2420"), lw, 0.2)
        for k in range(5):
            _stroke(c, [(-w * 0.8 + k * w * 0.4, -90), (-w * 0.75 + k * w * 0.4, -200)], 2, WHITE, 0.15)
        _smooth_path(c, [(w * 0.3, -210), (w * 0.2, -300), (w * 0.5, -330), (w * 0.6, -230)])
        _shade(c, look.hat_trim or WHITE, 3.5, 0.15)   # พู่ขนนก
        _smooth_path(c, [(w * 0.3, -205), (w * 0.85, -120), (w * 0.95, -60), (w * 0.8, -80), (w * 0.55, -190)])
        _shade(c, hexc("#c0283a"), 3, 0.1)   # ถุงผ้าแดงห้อยข้าง
    elif look.hat == "kepi":   # หมวกเคปิทหารฝรั่งเศส (ทรงกระบอกเอียง กะบังหน้า)
        c.translate(0, 20)
        _smooth_path(c, [(-w * 0.95, -80), (-w * 0.8, -190), (w * 0.95, -180), (w * 0.95, -80)])
        _shade(c, look.hat_trim or hexc("#b8283a"), lw, 0.25)
        _rr(c, -w * 0.97, -110, w * 1.94, 30, 4)
        _shade(c, hexc("#2b2f5a"), 3.5, 0.1)
        _smooth_path(c, [(-w * 0.95, -82), (w * 0.95, -82), (w * 0.75, -58), (-w * 0.75, -58)])
        _shade(c, hexc("#1b1916"), 3.5, 0)
        c.translate(0, -20)
    elif look.hat == "garrison":   # หมวกหนีบทหาร (overseas cap) เอียงข้าง + ดาวยศ (hat_trim = สีหมวก)
        col = look.hat_trim or hexc("#5a5a3a")
        c.translate(0, 18)
        _smooth_path(c, [(-w * 1.05, -78), (-w * 0.95, -128), (-w * 0.2, -140), (w * 0.85, -132), (w * 1.08, -88),
                         (w * 0.6, -96), (-w * 0.6, -92)])
        _shade(c, col, lw, 0.25)
        _stroke(c, [(-w * 0.9, -112), (w * 0.95, -110)], 2.5, INK, 0.35)
        if look.stars:
            from gfx import Draw   # noqa: F401
            c.save()
            c.translate(-w * 0.55, -112)
            c.new_path()
            for k in range(10):
                r = 11 if k % 2 == 0 else 4.5
                a_ = -math.pi / 2 + k * math.pi / 5
                c.line_to(r * math.cos(a_), r * math.sin(a_))
            c.close_path()
            _shade(c, hexc("#d9dde3"), 2, 0)
            c.restore()
        c.translate(0, -18)
    elif look.hat == "beret":
        _smooth_path(c, [(-w * 1.15, -70), (-w * 1.0, -120), (-w * 0.2, -150), (w * 0.9, -128), (w * 1.1, -80), (0, -76)])
        _shade(c, look.hat_trim or hexc("#2b2622"), lw, 0.2)
        _stroke(c, [(0, -146), (6, -166)], 6, INK, smooth=False)
    elif look.hat == "peaked":   # หมวกนายทหารทรงหม้อตาล (ยอดโค้งสูง) + กะบังหน้า
        col = look.hat_trim or hexc("#5a5a48")
        c.translate(0, 24)   # สวมต่ำปิดหน้าผาก (คืนค่าเองตอนท้าย)
        _smooth_path(c, [(-w * 0.98, -82), (-w * 1.18, -140), (-w * 0.6, -168), (w * 0.6, -168), (w * 1.18, -140),
                         (w * 0.98, -82)])
        _shade(c, col, lw, 0.25)
        _rr(c, -w * 1.0, -106, w * 2.0, 28, 6)
        _shade(c, hexc("#2b2622"), 3.5, 0.1)
        _smooth_path(c, [(-w * 0.95, -82), (w * 0.95, -82), (w * 0.75, -60), (-w * 0.75, -60)])
        _shade(c, hexc("#1b1916"), lw, 0.0)   # กะบังหน้า
        c.new_path()
        c.arc(0, -124, 10, 0, 2 * math.pi)
        _shade(c, hexc("#d9d5cc"), 3, 0.1)
        if look.goggles:
            _stroke(c, [(-w * 1.1, -138), (w * 1.1, -138)], 7, hexc("#3a3024"), smooth=False)
            for sx in (-1, 1):
                c.new_path()
                c.arc(sx * w * 0.4, -142, w * 0.26, 0, 2 * math.pi)
                _shade(c, hexc("#9fb4c0"), 5, 0.3)
                _stroke(c, [(sx * w * 0.4 - 7, -152), (sx * w * 0.4 + 4, -145)], 4, WHITE, 0.8, smooth=False)
        c.translate(0, -24)
    elif look.hat == "brodie":   # หมวกเหล็กทหารอังกฤษ (จานแบนปีกกว้าง)
        col = look.hat_trim or hexc("#7a7350")
        _smooth_path(c, [(-w * 0.95, -96), (-w * 0.8, -150), (0, -166), (w * 0.8, -150), (w * 0.95, -96)])
        _shade(c, col, lw, 0.25)
        _smooth_path(c, [(-w * 1.6, -88), (-w * 1.2, -104), (w * 1.2, -104), (w * 1.6, -88), (w * 1.2, -78), (-w * 1.2, -78)])
        _shade(c, col, lw, 0.1)
    elif look.hat == "cavalier":   # หมวกปีกกว้างทรงสูงแบบศตวรรษที่ 17 + ขนนก
        col = look.hat_trim or hexc("#2b2622")
        c.translate(0, 26)   # สวมลึกลงมาถึงหน้าผาก (คืนค่าท้าย)
        _smooth_path(c, [(-w * 0.85, -86), (-w * 0.8, -190), (w * 0.8, -190), (w * 0.85, -86)])
        _shade(c, col, lw, 0.2)
        _rr(c, -w * 0.86, -112, w * 1.72, 22, 4)
        _shade(c, hexc("#8a6a3a"), 3, 0)
        _smooth_path(c, [(-w * 1.9, -70), (-w * 1.4, -96), (w * 1.4, -96), (w * 1.9, -70), (w * 1.4, -78), (-w * 1.4, -78)])
        _shade(c, col, lw, 0.0)
        _smooth_path(c, [(w * 0.5, -110), (w * 1.3, -200), (w * 1.6, -170), (w * 0.8, -96)])
        _shade(c, WHITE, 3.5, 0.15)   # ขนนก
        c.translate(0, -26)
    elif look.hat == "tricorn":
        c.new_path()
        for p in [(-w * 1.4, -70), (0, -150), (w * 1.4, -70), (w * 0.6, -60), (0, -84), (-w * 0.6, -60)]:
            c.line_to(*p)
        c.close_path()
        _shade(c, hexc("#1b1916"), lw, 0.0)


def _hair_back(c, look, w, lw):
    if look.hair == "afro":
        c.new_path()
        c.arc(0, -40, w * 1.45, 0, 2 * math.pi)
        _shade(c, look.hair_col, lw, 0.3)
    if look.hair == "leia":   # มวยผมขดกลมสองข้างหู (ทรง "ซาลาเปา")
        for sx in (-1, 1):
            c.new_path()
            c.arc(sx * w * 1.18, -6, w * 0.52, 0, 2 * math.pi)
            _shade(c, look.hair_col, lw, 0.3)
            for k in (0.36, 0.2):
                c.new_path()
                c.arc(sx * w * 1.18, -6, w * k, 0.3, 5.6)
                c.set_source_rgba(1, 1, 1, 0.22)
                c.set_line_width(2.5)
                c.stroke()
    if look.hair == "periwig":   # วิกผมลอนยาวฟูเลยไหล่ (ปลายศตวรรษที่ 17 เช่น เลเวนฮุก) — แยกสองข้าง เห็นคอ/ผ้าผูกคอตรงกลาง
        _smooth_path(c, [(-w * 1.15, -40), (-w * 0.85, -104), (0, -114), (w * 0.85, -104), (w * 1.15, -40), (w * 1.1, 40),
                         (-w * 1.1, 40)])
        _shade(c, look.hair_col, lw, 0.3)
        for sx in (-1, 1):
            _smooth_path(c, [(sx * w * 0.75, -60), (sx * w * 1.2, -50), (sx * w * 1.55, 60), (sx * w * 1.75, 180),
                             (sx * w * 1.45, 240), (sx * w * 0.9, 220), (sx * w * 0.66, 120), (sx * w * 0.7, 20)])
            _shade(c, look.hair_col, lw, 0.3 if sx < 0 else 0.42)
            for i in range(6):   # ลอนผม
                cx, cy = sx * w * (1.12 + 0.12 * (i % 2)), -10 + i * 38
                c.new_path()
                c.arc(cx, cy, 14, 0.5 if sx > 0 else 2.6, 0.5 + 3.6 if sx > 0 else 2.6 + 3.6)
                c.set_source_rgba(*INK[:3], 0.35)
                c.set_line_width(2.5)
                c.stroke()
    if look.hair == "long":   # ผมยาวตรงประบ่า (ยุค 60s)
        _smooth_path(c, [(-w * 1.12, -40), (-w * 0.8, -100), (0, -108), (w * 0.8, -100), (w * 1.12, -40),
                         (w * 1.22, 120), (w * 1.0, 170), (w * 0.6, 150), (-w * 0.6, 150), (-w * 1.0, 170), (-w * 1.22, 120)])
        _shade(c, look.hair_col, lw, 0.3)
    if look.hair == "bun":
        c.new_path()
        c.arc(0, -108, w * 0.45, 0, 2 * math.pi)
        _shade(c, look.hair_col, lw, 0.3)
    if look.hair in ("nixon", "full", "part", "bun", "edison", "jfk"):
        _smooth_path(c, [(-w * 1.06, 10), (-w * 1.1, -50), (-w * 0.7, -92), (0, -100), (w * 0.7, -92), (w * 1.1, -50), (w * 1.06, 10),
                         (w * 0.9, -10), (-w * 0.9, -10)])
        _shade(c, look.hair_col, lw, 0.3)


def _hair_front(c, look, w, lw, fx):
    h, col = look.hair, look.hair_col
    if h == "nixon":
        # หน้าผากเถิกสองข้าง จุกกลาง (widow's peak) หวีเสยไปด้านหลังเป็นลอน
        _smooth_path(c, [(-w * 1.04, 4), (-w * 1.04, -52), (-w * 0.7, -90), (0, -104), (w * 0.72, -90), (w * 1.06, -50), (w * 1.04, 4),
                         (w * 0.92, -18), (w * 0.86, -50), (w * 0.55, -60), (w * 0.22, -68), (fx * 0.3, -60), (-w * 0.22, -68),
                         (-w * 0.55, -60), (-w * 0.86, -50), (-w * 0.92, -18)])
        _shade(c, col, lw, 0.3)
        for k in (-0.5, -0.1, 0.3):
            _stroke(c, [(w * k, -70), (w * (k + 0.12), -88), (w * (k + 0.35), -96)], 2.5, WHITE, 0.25)
    elif h == "crew":
        _smooth_path(c, [(-w * 1.02, -18), (-w * 1.0, -66), (-w * 0.6, -94), (0, -98), (w * 0.6, -94), (w * 1.0, -66), (w * 1.02, -18),
                         (w * 0.9, -44), (w * 0.5, -66), (0, -70), (-w * 0.5, -66), (-w * 0.9, -44)])
        _shade(c, col, lw, 0.25)
        for i in range(12):
            x = -w * 0.8 + i * w * 0.145
            _stroke(c, [(x, -76 + abs(x) * 0.12), (x + 2, -88 + abs(x) * 0.08)], 2, INK, 0.25)
    elif h == "slick":
        # เถิกสูง เสยเรียบไปด้านหลัง
        _smooth_path(c, [(-w * 1.04, 0), (-w * 1.02, -58), (-w * 0.6, -94), (0, -100), (w * 0.6, -94), (w * 1.02, -58), (w * 1.04, 0),
                         (w * 0.94, -30), (w * 0.8, -66), (w * 0.4, -80), (0, -84), (-w * 0.4, -80), (-w * 0.8, -66), (-w * 0.94, -30)])
        _shade(c, col, lw, 0.25)
        for k in (-0.4, 0, 0.4):
            _stroke(c, [(w * k, -84), (w * k * 1.2, -96)], 2.2, WHITE, 0.3)
    elif h == "part":
        # แสกข้าง หวีปัด
        _smooth_path(c, [(-w * 1.05, 6), (-w * 1.06, -56), (-w * 0.6, -98), (w * 0.2, -104), (w * 0.8, -88), (w * 1.06, -54), (w * 1.04, 6),
                         (w * 0.94, -30), (w * 0.7, -52), (w * 0.1, -58), (-w * 0.5, -54), (-w * 0.9, -34)])
        _shade(c, col, lw, 0.3)
        _stroke(c, [(-w * 0.35, -98), (-w * 0.3, -70)], 2.5, WHITE, 0.4)
        _stroke(c, [(-w * 0.2, -66), (w * 0.4, -80), (w * 0.85, -70)], 2.5, WHITE, 0.25)
    elif h == "edison":
        # ผมหนาดกแสกข้าง ปอยผมตกลงหน้าผากด้านขวา (เอดิสันยุคหนุ่ม)
        _smooth_path(c, [(-w * 1.1, 14), (-w * 1.12, -58), (-w * 0.66, -108), (w * 0.1, -116), (w * 0.8, -100), (w * 1.12, -58), (w * 1.1, 14),
                         (w * 0.96, -14), (w * 0.86, -40), (w * 0.62, -30), (w * 0.4, -46), (w * 0.05, -60), (-w * 0.5, -62), (-w * 0.92, -40), (-w * 0.98, -10)])
        _shade(c, col, lw, 0.3)
        _stroke(c, [(-w * 0.4, -104), (-w * 0.35, -70)], 2.5, WHITE, 0.35)
        for k in (-0.1, 0.3, 0.65):
            _stroke(c, [(w * (k - 0.2), -100), (w * k, -78), (w * (k + 0.15), -50)], 2.2, WHITE, 0.22)
    elif h == "jfk":   # ผมหนาแสกข้าง ปัดเป็นลอนสูงด้านหน้า (เคนเนดี)
        _smooth_path(c, [(-w * 1.06, 4), (-w * 1.08, -60), (-w * 0.7, -112), (w * 0.1, -126), (w * 0.85, -104), (w * 1.08, -60),
                         (w * 1.06, 4), (w * 0.94, -26), (w * 0.82, -62), (w * 0.3, -72), (-w * 0.3, -66), (-w * 0.9, -40)])
        _shade(c, col, lw, 0.3)
        _stroke(c, [(-w * 0.45, -104), (-w * 0.4, -70)], 2.5, WHITE, 0.4)
        for k in (0.0, 0.35, 0.7):
            _stroke(c, [(w * (k - 0.3), -112), (w * k, -96), (w * (k + 0.2), -74)], 2.2, WHITE, 0.25)
    elif h == "full":
        _smooth_path(c, [(-w * 1.08, 20), (-w * 1.08, -56), (-w * 0.6, -100), (0, -106), (w * 0.6, -100), (w * 1.08, -56), (w * 1.08, 20),
                         (w * 0.94, 0), (w * 0.9, -46), (w * 0.4, -60), (0, -56), (-w * 0.4, -62), (-w * 0.9, -46), (-w * 0.94, 0)])
        _shade(c, col, lw, 0.3)
        for k in (-0.6, -0.2, 0.2, 0.6):
            _stroke(c, [(w * k, -60), (w * k * 1.1, -84), (w * k * 0.9, -98)], 2.2, WHITE, 0.22)
    elif h in ("buzz", "afro"):
        _smooth_path(c, [(-w * 1.02, -16), (-w * 1.0, -64), (-w * 0.6, -94), (0, -98), (w * 0.6, -94), (w * 1.0, -64), (w * 1.02, -16),
                         (w * 0.9, -46), (w * 0.5, -64), (0, -68), (-w * 0.5, -64), (-w * 0.9, -46)])
        _shade(c, col, 0 if h == "afro" else lw, 0.25)
    elif h == "leia":   # แสกกลาง หวีเรียบ
        _smooth_path(c, [(-w * 1.04, 0), (-w * 1.03, -58), (-w * 0.6, -98), (0, -104), (w * 0.6, -98), (w * 1.03, -58), (w * 1.04, 0),
                         (w * 0.92, -20), (w * 0.6, -60), (0, -78), (-w * 0.6, -60), (-w * 0.92, -20)])
        _shade(c, col, lw, 0.3)
        _stroke(c, [(0, -104), (0, -80)], 3, WHITE, 0.35)
    elif h == "periwig":
        _smooth_path(c, [(-w * 1.12, 16), (-w * 1.08, -60), (-w * 0.6, -104), (0, -110), (w * 0.6, -104), (w * 1.08, -60), (w * 1.12, 16),
                         (w * 0.94, -18), (w * 0.62, -66), (0, -58), (-w * 0.62, -66), (-w * 0.94, -18)])
        _shade(c, col, lw, 0.3)
        for k in (-0.55, -0.15, 0.25, 0.65):
            c.new_path()
            c.arc(w * k, -88, 12, 3.4, 6.0)
            c.set_source_rgba(*INK[:3], 0.3)
            c.set_line_width(2.5)
            c.stroke()
    elif h in ("bun", "long"):
        _smooth_path(c, [(-w * 1.05, 10), (-w * 1.04, -58), (-w * 0.6, -98), (0, -102), (w * 0.6, -98), (w * 1.04, -58), (w * 1.05, 10),
                         (w * 0.92, -20), (w * 0.6, -58), (0, -64), (-w * 0.6, -58), (-w * 0.92, -20)])
        _shade(c, col, lw, 0.3)
    elif h == "braids":
        # ผมถักเปียแนบหัว (คอร์นโรว์) + เปียยาวสองข้างห้อยถึงอก (สนูป ด็อกก์ยุค 90)
        _smooth_path(c, [(-w * 1.03, -6), (-w * 1.0, -62), (-w * 0.6, -96), (0, -102), (w * 0.6, -96), (w * 1.0, -62), (w * 1.03, -6),
                         (w * 0.9, -40), (w * 0.5, -62), (0, -66), (-w * 0.5, -62), (-w * 0.9, -40)])
        _shade(c, col, lw, 0.3)
        for k in (-0.6, -0.3, 0, 0.3, 0.6):
            _stroke(c, [(w * k, -64), (w * k * 1.05, -84), (w * k * 0.9, -100)], 2.5, WHITE, 0.3)
        for sx in (-1, 1):
            for i in range(9):
                bx, by = sx * (w * 1.02 + 6 * math.sin(i * 0.5)), -10 + i * 24
                c.save()
                c.translate(bx, by)
                c.rotate(sx * 0.35)
                c.scale(0.75, 1)
                c.new_path()
                c.arc(0, 0, 14, 0, 2 * math.pi)
                c.restore()
                _shade(c, col, 3, 0.3)
            _rr(c, sx * (w * 1.02 + 6 * math.sin(4.0)) - 9, 200, 18, 12, 4)
            _shade(c, hexc("#c8553d"), 3, 0)
    elif h == "nelson":
        # ผมสีเทาขาว หวีปัดหน้าเป็นปอย ข้างหูฟู
        _smooth_path(c, [(-w * 1.1, 20), (-w * 1.08, -50), (-w * 0.6, -98), (0, -104), (w * 0.6, -98), (w * 1.08, -50), (w * 1.1, 20),
                         (w * 0.92, 0), (w * 0.85, -44), (w * 0.3, -50), (-w * 0.1, -70), (-w * 0.5, -56), (-w * 0.9, -40), (-w * 0.94, 0)])
        _shade(c, col, lw, 0.25)
        for k in (-0.5, -0.1, 0.3):
            _stroke(c, [(w * k, -56), (w * (k + 0.2), -80), (w * (k + 0.5), -92)], 2.2, INK, 0.25)
    elif h == "napoleon":
        # ผมดำสั้น ปอยหน้าม้าตกลงหน้าผาก
        _smooth_path(c, [(-w * 1.03, -10), (-w * 1.0, -62), (-w * 0.6, -96), (0, -100), (w * 0.6, -96), (w * 1.0, -62), (w * 1.03, -10),
                         (w * 0.9, -40), (w * 0.3, -46), (w * 0.05, -34), (-w * 0.2, -48), (-w * 0.6, -56), (-w * 0.9, -40)])
        _shade(c, col, lw, 0.3)
    elif h == "short":
        _smooth_path(c, [(-w * 1.03, -10), (-w * 1.0, -62), (-w * 0.6, -96), (0, -100), (w * 0.6, -96), (w * 1.0, -62), (w * 1.03, -10),
                         (w * 0.9, -40), (w * 0.4, -64), (-w * 0.4, -64), (-w * 0.9, -40)])
        _shade(c, col, lw, 0.3)


# ---------------------------------------------------------------- ตัวเต็ม
def person(g, x, y, look, sc=1.0, mood="neutral", pose="down", pose2=None, k=0.0, talk=False,
           turn=0.0, look_at=(0, 0), seed=0, legs=True, lean=0.0, shadow=True):
    """คนเต็มตัว: pose -> pose2 ตามสัดส่วน k (ใช้ทำท่าขยับนุ่ม ๆ)"""
    c = g.c
    lw = 4.5
    p1 = POSES[pose]
    p2 = POSES[pose2] if pose2 else p1
    kk = k if pose2 else 0.0
    hands = p2[2:] if kk > 0.5 else p1[2:]
    ang = [tuple(lerp(a, b, kk) for a, b in zip(p1[i], p2[i])) for i in (0, 1)]
    breath = 1 + 0.006 * math.sin(g.t * 2.4 + seed)
    with g.at(x, y, sc * look.height):
        if shadow:
            c.save()
            c.scale(1, 0.14)
            rg = cairo.RadialGradient(0, 0, 0, 0, 0, 170)
            rg.add_color_stop_rgba(0, 0, 0, 0, 0.18)
            rg.add_color_stop_rgba(1, 0, 0, 0, 0.0)
            c.set_source(rg)
            c.arc(0, 0, 170, 0, 2 * math.pi)
            c.fill()
            c.restore()
        c.save()
        c.rotate(math.radians(lean))
        if legs:
            for sx in (-1, 1):
                if look.outfit == "gown":   # ชุดยาวคลุมเท้า
                    pass
                elif look.outfit == "dress":
                    _rr(c, sx * 48 - 20, -260, 40, 230, 16)
                    _shade(c, look.skin, lw, 0.3)
                elif look.shorts:   # ขาเปล่า + ถุงเท้ายาว + กางเกงขาสั้น
                    _rr(c, sx * 48 - 22, -330, 44, 300, 18)
                    _shade(c, look.skin, lw, 0.3)
                    _rr(c, sx * 48 - 24, -190, 48, 160, 10)
                    _shade(c, look.socks or WHITE, lw, 0.2)
                    _smooth_path(c, [(sx * 6, -440), (sx * 100, -440), (sx * 96, -300), (sx * 12, -300)])
                    _shade(c, look.pants or look.suit, lw, 0.3)
                else:
                    _smooth_path(c, [(sx * 6, -440), (sx * 96, -440), (sx * 84, -200), (sx * 74, -40), (sx * 22, -40), (sx * 16, -220)])
                    _shade(c, look.pants or look.suit, lw, 0.3)
                c.save()
                c.translate(sx * 52, -22)
                c.scale(1.35, 0.6)
                c.new_path()
                c.arc(sx * 8, 0, 40, math.pi, 2 * math.pi)
                c.line_to(sx * 8 + 40, 10)
                c.line_to(sx * 8 - 40, 10)
                c.close_path()
                c.restore()
                _shade(c, look.shoes or hexc("#211d1a"), lw, 0.0)
                _stroke(c, [(sx * 32, -42), (sx * 70, -42)], 3, WHITE if not look.shoes else INK, 0.25)
        c.save()
        c.translate(0, -430)
        c.scale(1, breath)
        c.translate(0, 430)
        bw = look.build
        # แขนด้านหลัง (ข้างซ้ายจอ) วาดก่อนลำตัวถ้ายกขึ้นน้อย
        back_first = ang[0][0] < 60 and ang[0][1] > -120 and not ARMS_FRONT   # การ์ดมวย: นวมหลังอยู่หน้าลำตัว
        if back_first and look.empty_arm != -1:
            _arm(c, look, -1, ang[0], hands[0], lw, g.t)
        if look.outfit == "suit":
            _suit(c, look, bw, lw)
        elif look.outfit == "naval":
            _naval(c, look, bw, lw)
        elif look.outfit == "vest":
            _vest(c, look, bw, lw)
        elif look.outfit == "tunic":
            _tunic(c, look, bw, lw)
        else:
            _casual(c, look, bw, lw)
        if not back_first and look.empty_arm != -1:
            _arm(c, look, -1, ang[0], hands[0], lw, g.t)
        for sx in (-1, 1):
            if look.empty_arm == sx:   # แขนเสื้อว่างพับกลัดไว้ที่อก
                for wd, col in ((44 + 2 * lw, INK), (44, look.suit)):
                    _stroke(c, [(sx * 108, -700), (sx * 112, -600), (sx * 40, -575)], wd, col)
                c.new_path()
                c.arc(sx * 30, -575, 9, 0, 2 * math.pi)
                _shade(c, hexc("#e3a92b"), 3, 0)
        if look.band:   # ปกขาวแบนคลุมไหล่ + ขอบลูกไม้
            _smooth_path(c, [(-50, -760), (50, -760), (104, -722), (90, -660), (0, -650), (-90, -660), (-104, -722)])
            _shade(c, WHITE, 4, 0.12)
            for k in range(-4, 5):
                c.new_path()
                c.arc(k * 22, -656 - 6 * (abs(k) > 3), 9, 0, math.pi)
                c.set_source_rgba(*INK[:3], 0.5)
                c.set_line_width(2.5)
                c.stroke()
        if look.cravat:   # ผ้าผูกคอขาวห้อยลงหน้าอก
            _smooth_path(c, [(-34, -770), (34, -770), (26, -730), (40, -650), (0, -636), (-40, -650), (-26, -730)])
            _shade(c, WHITE, 4, 0.12)
            _stroke(c, [(-20, -720), (20, -720)], 3, INK, 0.4)
            for k in (-1, 1):
                _stroke(c, [(k * 12, -712), (k * 18, -660)], 2.5, INK, 0.3)
        if look.cape:   # ผ้าคลุมไหล่ ทับลำตัว ปลายบานถึงเข่า
            for sx in (-1, 1):
                _smooth_path(c, [(sx * 40, -756), (sx * 134 * bw, -720), (sx * 168 * bw, -420), (sx * 176 * bw, -250),
                                 (sx * 120 * bw, -240), (sx * 104 * bw, -560), (sx * 56, -700)])
                _shade(c, look.cape, lw, 0.2 if sx < 0 else 0.42)
            _stroke(c, [(-40, -756), (40, -756)], 7, hexc("#c9a24a"), smooth=False)
        if look.epaulettes:
            for sx in (-1, 1):
                _rr(c, sx * 112 - 38, -742, 76, 30, 12)
                _shade(c, hexc("#e3a92b"), 4, 0.2)
                for k in range(6):
                    _stroke(c, [(sx * 112 - 32 + k * 13, -714), (sx * 112 - 32 + k * 13, -690)], 5, hexc("#c99320"), smooth=False)
        with g.at(0, -842 + 100 * (look.headsc - 1), look.headsc):
            head(g, look, mood, talk, turn, look_at, seed, lw)
        if look.empty_arm != 1:
            _arm(c, look, 1, ang[1], hands[1], lw, g.t)
        c.restore()
        c.restore()


def _naval(c, look, bw, lw):
    """เสื้อนายทหารเรือ/ทหารยุคนโปเลียน: โค้ตหางยาว ปกตั้ง เสื้อกั๊กขาว กระดุมทอง"""
    col = look.suit
    gold = hexc("#e3a92b")
    # หางเสื้อด้านหลังยาวถึงเข่า
    for sx in (-1, 1):
        c.new_path()
        for p in [(sx * 30, -440), (sx * 120 * bw, -440), (sx * 128 * bw, -240), (sx * 70, -250)]:
            c.line_to(*p)
        c.close_path()
        _shade(c, col, lw, 0.4)
    # ลำตัวโค้ต
    _smooth_path(c, [(-118 * bw, -722), (-60, -752), (60, -752), (118 * bw, -722), (128 * bw, -650), (118 * bw, -470),
                     (110 * bw, -420), (0, -410), (-110 * bw, -420), (-118 * bw, -470), (-128 * bw, -650)])
    _shade(c, col, lw, 0.32)
    # เสื้อกั๊กขาวตรงกลาง
    c.new_path()
    for p in [(-46, -752), (46, -752), (54, -470), (40, -420), (-40, -420), (-54, -470)]:
        c.line_to(*p)
    c.close_path()
    _shade(c, look.shirt, lw, 0.12)
    for by in range(-700, -440, 52):
        c.new_path()
        c.arc(0, by, 5, 0, 2 * math.pi)
        _shade(c, gold, 2, 0)
    # ขอบหน้าโค้ตสีทอง + กระดุมทองสองแถว
    for sx in (-1, 1):
        _stroke(c, [(sx * 48, -748), (sx * 58, -600), (sx * 58, -425)], 6, gold, smooth=False)
        for by in range(-700, -480, 60):
            c.new_path()
            c.arc(sx * 78, by, 7, 0, 2 * math.pi)
            _shade(c, gold, 2.5, 0)
    # ปกคอตั้ง
    ccol = look.collar or col
    for sx in (-1, 1):
        c.new_path()
        for p in [(sx * 20, -790), (sx * 70, -778), (sx * 66, -742), (sx * 22, -752)]:
            c.line_to(*p)
        c.close_path()
        _shade(c, ccol, 4, 0.2)
        _stroke(c, [(sx * 22, -786), (sx * 68, -775)], 4, gold, smooth=False)
    # ผ้าผูกคอขาว
    _rr(c, -26, -790, 52, 40, 12)
    _shade(c, WHITE, 3.5, 0.1)
    # ดาวเครื่องราชฯ ที่อกซ้าย (ขวาจอ)
    for i in range(look.stars):
        sx, sy = 92 - (i % 2) * 30, -660 + (i // 2) * 44
        pts = []
        for k in range(16):
            r = 17 if k % 2 == 0 else 7
            a = math.pi * k / 8
            pts.append((sx + r * math.cos(a), sy + r * math.sin(a)))
        c.new_path()
        for p in pts:
            c.line_to(*p)
        c.close_path()
        _shade(c, hexc("#d9d5cc"), 2.5, 0.2)


def _tunic(c, look, bw, lw):
    """เสื้อราชปะแตน/เครื่องแบบปกตั้งแบบสยาม: กระดุมทองแถวเดียว ปกตั้งขอบทอง สายสะพาย ดาวเครื่องราชฯ"""
    gold = hexc("#e3a92b")
    _smooth_path(c, [(-118 * bw, -722), (-60, -756), (60, -756), (118 * bw, -722), (128 * bw, -650), (118 * bw, -470),
                     (112 * bw, -400), (0, -392), (-112 * bw, -400), (-118 * bw, -470), (-128 * bw, -650)])
    _shade(c, look.suit, lw, 0.22)
    _stroke(c, [(0, -752), (0, -396)], 3, INK, 0.5, smooth=False)
    for by in range(-720, -420, 56):
        c.new_path()
        c.arc(0, by, 7, 0, 2 * math.pi)
        _shade(c, gold, 2.5, 0)
    _stroke(c, [(-112 * bw, -470), (112 * bw, -470)], 6, gold, 0.8, smooth=False)   # เข็มขัด
    if look.sash:
        c.new_path()
        for p in [(-96, -748), (-56, -756), (112 * bw, -474), (112 * bw, -430), (76, -430)]:
            c.line_to(*p)
        c.close_path()
        _shade(c, look.sash, 3.5, 0.2)
        _stroke(c, [(-76, -752), (100 * bw, -452)], 3, gold, 0.7, smooth=False)
    c.new_path()   # ปกคอตั้ง
    for p in [(-60, -756), (-56, -800), (56, -800), (60, -756)]:
        c.line_to(*p)
    c.close_path()
    _shade(c, look.collar or look.suit, 4, 0.15)
    _stroke(c, [(-56, -790), (56, -790)], 5, gold, smooth=False)
    for i in range(look.stars):
        sx, sy = 70 - (i % 2) * 34, -680 + (i // 2) * 46
        pts = []
        for k in range(16):
            r = 18 if k % 2 == 0 else 7
            a = math.pi * k / 8
            pts.append((sx + r * math.cos(a), sy + r * math.sin(a)))
        c.new_path()
        for p in pts:
            c.line_to(*p)
        c.close_path()
        _shade(c, gold if i == 0 else hexc("#d9d5cc"), 2.5, 0.2)


def _casual(c, look, bw, lw):
    """เสื้อลำลอง: tee / hoodie / flannel / dress"""
    o, col = look.outfit, look.suit
    if o == "hoodie":   # ฮู้ดด้านหลังคอ
        _smooth_path(c, [(-90, -760), (0, -800), (90, -760), (70, -720), (-70, -720)])
        _shade(c, col, lw, 0.35)
    hem = {"dress": -250, "gown": -30, "bare": -440}.get(o, -406)
    wide = {"dress": 1.35, "gown": 1.75}.get(o, 1.0)
    _smooth_path(c, [(-118 * bw, -722), (-60, -752), (60, -752), (118 * bw, -722), (124 * bw, -650), (110 * bw, -480),
                     (112 * bw * wide, hem - 8), (0, hem), (-112 * bw * wide, hem - 8), (-110 * bw, -480), (-124 * bw, -650)])
    if o == "bare":
        col = look.skin
    _shade(c, col, lw, 0.32)
    if o == "bare":   # อก/หน้าท้อง + ขอบกางเกงมวย
        for sx in (-1, 1):
            _stroke(c, [(sx * 8, -640), (sx * 50, -620), (sx * 90, -650)], 3.5, INK, 0.35)
            for k in range(3):
                _stroke(c, [(sx * 10, -585 + k * 45), (sx * 40, -580 + k * 45)], 3, INK, 0.25)
        _stroke(c, [(0, -640), (0, -470)], 3, INK, 0.25, smooth=False)
        c.new_path()
        c.arc(0, -500, 5, 0, 2 * math.pi)
        c.set_source_rgba(*INK[:3], 0.4)
        c.fill()
        _rr(c, -112 * bw, -462, 224 * bw, 34, 8)
        _shade(c, look.shirt, 3.5, 0.15)   # ขอบกางเกงมวย (สีตาม shirt)
    if o == "gown":   # เข็มขัดเงิน + จีบผ้า
        for k in (-0.45, 0.0, 0.45):
            _stroke(c, [(k * 60, -420), (k * 150, -60)], 3, INK, 0.25)
        _rr(c, -112 * bw, -470, 224 * bw, 30, 8)
        _shade(c, hexc("#c9ced6"), 3.5, 0.2)
        for k in range(-3, 4):
            _rr(c, k * 30 - 10, -466, 20, 22, 4)
            _shade(c, hexc("#9aa1ab"), 2, 0)
    if look.vstripe:   # แถบตั้ง (เสื้อทีมชาติอาร์เจนตินา)
        c.save()
        _smooth_path(c, [(-118 * bw, -722), (-60, -752), (60, -752), (118 * bw, -722), (124 * bw, -650), (110 * bw, -480),
                         (112 * bw, hem - 8), (0, hem), (-112 * bw, hem - 8), (-110 * bw, -480), (-124 * bw, -650)])
        c.clip()
        for j in range(-2, 3):
            _rr(c, j * 64 - 18, -760, 36, 400, 0)
            c.set_source_rgba(*look.vstripe[:3], 1)
            c.fill()
        c.restore()
        _smooth_path(c, [(-118 * bw, -722), (-60, -752), (60, -752), (118 * bw, -722), (124 * bw, -650), (110 * bw, -480),
                         (112 * bw, hem - 8), (0, hem), (-112 * bw, hem - 8), (-110 * bw, -480), (-124 * bw, -650)])
        c.set_source_rgba(*INK)
        c.set_line_width(lw)
        c.stroke()
    if o == "stripe":   # เสื้อลายขวางทหารเรือ
        c.save()
        _smooth_path(c, [(-118 * bw, -722), (-60, -752), (60, -752), (118 * bw, -722), (124 * bw, -650), (110 * bw, -480),
                         (112 * bw, hem - 8), (0, hem), (-112 * bw, hem - 8), (-110 * bw, -480), (-124 * bw, -650)])
        c.clip()
        for j in range(9):
            _stroke(c, [(-140, -730 + j * 40), (140, -730 + j * 40)], 14, hexc("#2b3f63"), 0.85, smooth=False)
        c.restore()
        c.new_path()
        for p in [(-50, -752), (50, -752), (0, -690)]:
            c.line_to(*p)
        c.close_path()
        _shade(c, hexc("#c8553d"), 3.5, 0.2)
    if o == "fatigue":   # ชุดสนามทหาร: กระเป๋าอก 2 ใบ กระดุม
        for sx in (-1, 1):
            _rr(c, sx * 62 - 30, -660, 60, 56, 6)
            _shade(c, col, 3.5, 0.3)
        _stroke(c, [(0, -740), (0, -410)], 3, INK, 0.5, smooth=False)
        _rr(c, -118 * bw, -470, 236 * bw, 26, 4)   # เข็มขัด
        _shade(c, hexc("#3a3a2a"), 3, 0)
    if o == "flannel":   # ลายสก็อต
        c.save()
        _smooth_path(c, [(-118 * bw, -722), (-60, -752), (60, -752), (118 * bw, -722), (124 * bw, -650), (110 * bw, -480),
                         (112 * bw, hem - 8), (0, hem), (-112 * bw, hem - 8), (-110 * bw, -480), (-124 * bw, -650)])
        c.clip()
        for i in range(-6, 7):
            _stroke(c, [(i * 40, -760), (i * 40, -400)], 9, (0.1, 0.1, 0.15, 0.25), smooth=False)
        for j in range(10):
            _stroke(c, [(-140, -740 + j * 36), (140, -740 + j * 36)], 9, (0.1, 0.1, 0.15, 0.25), smooth=False)
        c.restore()
        for sx in (-1, 1):   # ปกเสื้อ
            c.new_path()
            for p in [(sx * 40, -756), (sx * 4, -700), (sx * 70, -712)]:
                c.line_to(*p)
            c.close_path()
            _shade(c, col, 3.5, 0.2)
        _stroke(c, [(0, -700), (0, -410)], 3, INK, 0.5, smooth=False)
        for by in (-660, -590, -520, -450):
            c.new_path()
            c.arc(8, by, 5, 0, 2 * math.pi)
            _shade(c, WHITE, 2, 0)
    elif o == "turtleneck":   # คอเต่า (สตีฟ จ็อบส์) — ปกพับม้วนรอบคอ
        _rr(c, -46, -800, 92, 62, 16)
        _shade(c, col, lw, 0.3)
        for k in (-778, -760):
            _stroke(c, [(-40, k), (40, k)], 3, (1, 1, 1), 0.18, smooth=False)
    else:   # คอกลม
        c.new_path()
        c.save()
        c.translate(0, -752)
        c.scale(1, 0.55)
        c.arc(0, 0, 42, 0, math.pi)
        c.restore()
        c.set_source_rgba(*INK)
        c.set_line_width(4)
        c.stroke()
    if o == "hoodie":
        for sx in (-1, 1):
            _stroke(c, [(sx * 20, -735), (sx * 22, -640)], 4, WHITE, smooth=False)
        _smooth_path(c, [(-70, -560), (70, -560), (90, -450), (-90, -450)])
        _shade(c, col, 3.5, 0.3)
    if look.print_txt:
        from gfx import text_sprite
        surf, _, tw, th = text_sprite(look.print_txt, 44 if len(look.print_txt) > 2 else 90, "kanit", look.shirt, 0)
        c.save()
        c.translate(0, -620)
        k = min(1.0, 160 / max(tw, 1))
        c.scale(k, k)
        c.set_source_surface(surf, -tw / 2, -th / 2)
        c.paint()
        c.restore()


def _vest(c, look, bw, lw):
    """เชิ้ตขาวพับแขน + เสื้อกั๊ก + หูกระต่าย/ผ้าผูกคอ + สายนาฬิกาพก (ยุค 1870s)"""
    _smooth_path(c, [(-118 * bw, -722), (-60, -752), (60, -752), (118 * bw, -722), (124 * bw, -650), (110 * bw, -480),
                     (112 * bw, -414), (0, -406), (-112 * bw, -414), (-110 * bw, -480), (-124 * bw, -650)])
    _shade(c, look.shirt, lw, 0.22)
    for sx in (-1, 1):   # กั๊กสองชิ้น เปิดคอวี
        _smooth_path(c, [(sx * 46, -742), (sx * 100 * bw, -715), (sx * 112 * bw, -560), (sx * 108 * bw, -430),
                         (sx * 50, -398), (sx * 2, -420), (sx * 2, -600)])
        _shade(c, look.suit, lw, 0.18 if sx < 0 else 0.38)
    for by in (-590, -540, -490, -440):
        c.new_path()
        c.arc(10, by, 5.5, 0, 2 * math.pi)
        _shade(c, hexc("#c9b083"), 2, 0)
    _stroke(c, [(10, -515), (50, -488), (88, -500)], 3.5, hexc("#e3a92b"), smooth=True)   # สายนาฬิกาพก
    for sx in (-1, 1):   # ปกเชิ้ต
        c.new_path()
        for p in [(sx * 6, -752), (sx * 44, -760), (sx * 34, -724)]:
            c.line_to(*p)
        c.close_path()
        _shade(c, look.shirt, 3.5, 0.1)
    for sx in (-1, 1):   # หูกระต่ายเล็ก
        c.new_path()
        c.move_to(0, -738)
        c.line_to(sx * 28, -752)
        c.line_to(sx * 28, -722)
        c.close_path()
        _shade(c, look.tie, 3.5, 0.2)
    c.new_path()
    c.arc(0, -737, 7, 0, 2 * math.pi)
    _shade(c, look.tie, 3.5, 0.0)


def _suit(c, look, bw, lw):
    if True:
        # ลำตัว (เสื้อสูท)
        _smooth_path(c, [(-118 * bw, -722), (-60, -752), (60, -752), (118 * bw, -722), (128 * bw, -650), (114 * bw, -470),
                         (108 * bw, -414), (0, -406), (-108 * bw, -414), (-114 * bw, -470), (-128 * bw, -650)])
        _shade(c, look.suit, lw, 0.32)
        # เสื้อเชิ้ต + เนกไท
        c.new_path()
        c.move_to(-48, -752)
        c.line_to(48, -752)
        c.line_to(0, -560)
        c.close_path()
        _shade(c, look.shirt, lw, 0.1)
        if look.bowtie:
            for sx in (-1, 1):
                c.new_path()
                c.move_to(0, -738)
                c.line_to(sx * 34, -756)
                c.line_to(sx * 34, -718)
                c.close_path()
                _shade(c, look.tie, 3.5, 0.2)
            c.new_path()
            c.arc(0, -737, 8, 0, 2 * math.pi)
            _shade(c, look.tie, 3.5, 0.0)
        else:
            c.new_path()
            for p in [(-12, -746), (12, -746), (8, -728), (16, -610), (0, -588), (-16, -610), (-8, -728)]:
                c.line_to(*p)
            c.close_path()
            _shade(c, look.tie, 3.5, 0.25)
        # ปกเสื้อ
        for sx in (-1, 1):
            c.new_path()
            for p in [(sx * 50, -754), (sx * 6, -560), (sx * 42, -620), (sx * 76, -640), (sx * 62, -690), (sx * 82, -742)]:
                c.line_to(*p)
            c.close_path()
            _shade(c, look.suit, lw, 0.15 if sx < 0 else 0.4)
        _stroke(c, [(4, -500), (4, -440), (-6, -408)], 3, INK, 0.6)   # ชายเสื้อแยก
        for by in (-540, -470):
            c.new_path()
            c.arc(10, by, 6, 0, 2 * math.pi)
            _shade(c, INK, 0, 0)
        _stroke(c, [(70, -520), (112, -520)], 3, INK, 0.5)   # กระเป๋า
        if look.pin:
            _rr(c, -98, -664, 22, 14, 2)
            _shade(c, hexc("#c8553d"), 2, 0)
            _rr(c, -98, -664, 10, 7, 1)
            _shade(c, hexc("#3f6496"), 0, 0)


def bust(g, x, y, look, sc=1.0, **kw):
    """ครึ่งตัว (ตัดที่เอว) — x,y = ระดับเอว"""
    person(g, x, y + 430 * sc * look.height, look, sc, legs=False, shadow=False, **kw)
