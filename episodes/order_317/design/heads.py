"""ออกแบบตัวละครใหม่ (3 ลุค) — หน้า/ผม/ตาวาดละเอียด + rim light แบบหนัง"""
import math
from dataclasses import dataclass, field

import cairo
import numpy as np
from PIL import Image, ImageFilter


def hx(s, a=1.0):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def mul(c, k, tint=(1, 1, 1)):
    return tuple(min(1, c[i] * k * tint[i]) for i in range(3)) + (c[3],)


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(4))


@dataclass
class Style:
    name: str
    eye: float = 1.0      # ขนาดตา
    face_w: float = 92    # ครึ่งความกว้างหน้า
    chin: float = 122
    jaw: float = 0.62     # ความกว้างกราม
    line: float = 2.4     # เส้นขอบ (0 = ไม่มีเส้น)
    nose: float = 1.0
    soft: float = 0.0     # 0 = เงาคม (cel) 1 = เงาฟุ้ง


@dataclass
class Who:
    skin: tuple
    hair: tuple
    iris: tuple
    cut: str
    wear: str
    cloth: tuple
    age: float = 0.0
    fem: bool = False
    mood: str = "calm"
    ghost: bool = False
    wide: float = 1.0
    turn: float = 0.0     # หันหน้า -1..1
    blink: float = 0.0
    talk: float = 0.0
    gx: float = 0.0       # มองซ้าย/ขวา -1..1
    gy: float = 0.0
    stache: bool = False
    lip: tuple = field(default_factory=lambda: hx("#a8564a"))


def path(c, pts):
    """pts: [(x,y)] แล้วต่อด้วย (x1,y1,x2,y2,x,y)"""
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.curve_to(*p) if len(p) == 6 else c.line_to(*p)


def lg(x0, y0, x1, y1, *st):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in st:
        g.add_color_stop_rgba(o, *col)
    return g


def rg(x, y, r0, r1, *st):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, col in st:
        g.add_color_stop_rgba(o, *col)
    return g


def face_path(c, st, w):
    fw, ch, j = st.face_w * w.wide, st.chin, st.jaw + (0 if w.fem else 0.07)
    jx, jy, ix, iy = fw * j, ch - 28, fw * .9, 58
    ox, oy = jx + (jx - ix) * .55, min(jy + (jy - iy) * .55, ch - 3)
    path(c, [(0, -128), (fw * .7, -128, fw * 1.02, -80, fw, -14), (fw * .99, 26, ix, iy, jx, jy), (ox, oy, 15, ch, 0, ch),
             (-15, ch, -ox, oy, -jx, jy), (-ix, iy, -fw * .99, 26, -fw, -14), (-fw * 1.02, -80, -fw * .7, -128, 0, -128)])
    c.close_path()


def stroke(c, st, col, k=1.0):
    if st.line:
        c.set_source_rgba(*col)
        c.set_line_width(st.line * k)
        c.stroke()
    else:
        c.new_path()


def lock(c, x0, y0, x1, y1, wd, bend, col, hi, line):
    """ปอยผมปลายแหลม โคนกว้าง + เงา/ไฮไลต์ตามแนวเส้นผม"""
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n, dx / n
    mx, my = x0 + dx * .55 + nx * bend, y0 + dy * .55 + ny * bend
    ax, ay = x0 + dx * .22, y0 + dy * .22
    path(c, [(x0, y0), (ax + nx * wd * .55, ay + ny * wd * .55, mx + nx * wd * .5, my + ny * wd * .5, x1, y1),
             (mx - nx * wd * .4, my - ny * wd * .4, ax - nx * wd * .55, ay - ny * wd * .55, x0, y0)])
    c.close_path()
    c.set_source(lg(x0, y0, x1, y1, (0, col), (.38, hi), (.55, col), (1, mul(col, .72))))
    c.fill_preserve()
    if line:
        c.set_source_rgba(*mul(col, .45))
        c.set_line_width(line)
        c.stroke()
    else:
        c.new_path()


def eye(c, sx, st, w):
    """ตาละเอียด: ตาขาวมีเงาเปลือกตา ม่านตาไล่สี ขนตาเรียว ชั้นตา"""
    s = st.eye * (.9 if w.age > .5 else 1.0)
    if w.mood in ("shock", "shout"):
        s *= 1.12
    far = 1 - .16 * max(0, sx * w.turn)          # ตาข้างที่หันหนีแคบลง
    ex, ey = sx * st.face_w * .46 + w.turn * 20, 8
    ew, eh = 25 * s, (17 if w.mood != "sad" else 14) * s
    eh0, eh = eh, eh * max(.02, 1 - w.blink)
    c.save()
    c.translate(ex, ey + 5 * w.blink)
    c.scale(sx * far, 1)   # +x = หางตา
    tilt = -3 if w.fem else -1
    path(c, [(-ew, 5), (-ew * .5, -eh * 1.15, ew * .45, -eh * 1.2, ew, tilt), (ew * .6, eh * .85, -ew * .5, eh * .95, -ew, 5)])
    c.close_path()
    c.set_source(lg(0, -eh, 0, eh, (0, hx("#c3bfc6")), (.4, hx("#f7f4f2")), (1, hx("#fffdfb"))))
    c.fill_preserve()
    c.save()
    c.clip()
    ir = eh0 * 1.02
    c.save()
    c.translate(sx * (1.5 + w.gx * 9), -1 + w.gy * 7)
    c.scale(.86, 1)
    c.set_source(lg(0, -ir, 0, ir, (0, mul(w.iris, .28)), (.45, mul(w.iris, .75)), (1, mul(w.iris, 1.55))))
    c.arc(0, 0, ir, 0, 7)
    c.fill()
    c.set_source_rgba(*mul(w.iris, .2))
    c.set_line_width(2)
    c.arc(0, 0, ir - 1, 0, 7)
    c.stroke()
    c.set_source_rgba(.04, .03, .04, 1)
    c.arc(0, 0, ir * .42, 0, 7)
    c.fill()
    c.restore()
    c.set_source(lg(0, -eh * 1.2, 0, 0, (0, (.1, .06, .08, .6)), (1, (.1, .06, .08, 0))))
    c.paint()
    c.restore()
    c.new_path()
    for px, py, r, a in () if w.blink > .55 else ((sx * (w.gx * 8 - eh0 * .32), w.gy * 6 - eh0 * .36, .3, 1), (sx * (w.gx * 8 + eh0 * .34), w.gy * 6 + eh0 * .38, .15, .8)):
        c.set_source_rgba(1, 1, 1, a * (.55 if w.ghost else 1))
        c.arc(px, py, eh0 * r, 0, 7)
        c.fill()
    lash = mix(w.hair, (.06, .04, .05, 1), .75)
    k = 7.5 if w.fem else 5
    k *= s * (.75 if w.age > .5 else 1)
    path(c, [(-ew - 1, 6), (-ew * .5, -eh * 1.15, ew * .45, -eh * 1.2, ew + (6 if w.fem else 2), tilt - (4 if w.fem else 0)),
             (ew * .5, -eh * 1.2 - k, -ew * .5, -eh * 1.15 - k * .8, -ew - 1, 6)])
    c.set_source_rgba(*lash)
    c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*mul(w.skin, .55, (1, .85, .85)))
    c.set_line_width(1.5)
    path(c, [(-ew * .7, -eh * .95 - k), (-ew * .2, -eh * 1.6 - k, ew * .5, -eh * 1.5 - k, ew, -eh * .7 - k)])
    c.stroke()
    c.set_line_width(1.3)
    path(c, [(-ew * .3, eh * .92), (0, eh, ew * .4, eh * .9, ew * .8, eh * .3)])
    c.stroke()
    if w.age > .5:   # ตีนกา + ถุงใต้ตา
        c.set_source_rgba(*mul(w.skin, .68))
        for a in (-6, 2, 9):
            path(c, [(ew + 9, a * .6), (ew + 14, a * .8, ew + 17, a, ew + 21, a * 1.5)])
            c.stroke()
        path(c, [(-ew * .6, eh * 1.6), (0, eh * 2.1, ew * .4, eh * 2, ew * .8, eh * 1.4)])
        c.stroke()
    # คิ้วเรียว
    by = -eh0 * 2.15 - 5 - 5 * w.blink
    tk = (4.5 if w.fem else 8) * (.8 if w.age > .5 else 1)
    q = {"sad": -9, "worry": -7, "calm": 1, "smile": 0, "bossy": 7, "angry": 11, "shock": -5, "shout": 6}[w.mood]
    path(c, [(-ew * .95, by + q + 2), (-ew * .2, by - 7 + q * .5, ew * .6, by - 9, ew * 1.2, by + 4),
             (ew * .6, by - 9 + tk * .7, -ew * .2, by - 7 + tk + q * .5, -ew * .95, by + tk + q + 1)])
    c.set_source_rgba(*mix(w.hair, w.skin, .12))
    c.fill()
    c.restore()


def clothes(c, st, w):
    sh = 185 * (1.0 if not w.fem else .86) * (1.12 if w.wide > 1.02 else 1)
    if w.wear == "vest":
        base = hx("#262a33")
    else:
        base = w.cloth
    path(c, [(-36, 128), (-60, 158, -sh * .72, 160, -sh * .9, 196), (-sh * 1.05, 230, -sh * 1.08, 300, -sh * 1.1, 420),
             (sh * 1.1, 420), (sh * 1.08, 300, sh * 1.05, 230, sh * .9, 196), (sh * .72, 160, 60, 158, 36, 128)])
    c.close_path()
    body = c.copy_path()
    c.set_source(lg(-sh, 150, sh, 420, (0, mul(base, 1.15)), (.55, base), (1, mul(base, .55, (.9, .92, 1.1)))))
    c.fill_preserve()
    stroke(c, st, mul(base, .35), 1.1)
    c.save()
    c.append_path(body)
    c.clip()
    if w.wear == "vest":
        for sx in (-1, 1):
            path(c, [(sx * 48, 146), (sx * 70, 220, sx * 62, 320, sx * 58, 430), (sx * sh * .88, 430),
                     (sx * sh * .86, 300, sx * sh * .84, 230, sx * sh * .74, 160)])
            c.close_path()
            v = w.cloth
            c.set_source(lg(sx * 48, 150, sx * sh, 420, (0, mul(v, 1.2)), (.6, v), (1, mul(v, .6))))
            c.fill_preserve()
            c.set_source_rgba(*mul(v, .4))
            c.set_line_width(2)
            c.stroke()
            path(c, [(sx * 48, 146), (sx * 28, 166, sx * 40, 214, sx * 66, 232), (sx * 92, 200, sx * 96, 170, sx * 84, 154)])
            c.close_path()   # ปก
            c.set_source_rgba(*mul(v, .8))
            c.fill_preserve()
            c.set_source_rgba(*mul(v, .4))
            c.stroke()
            c.set_source(lg(0, 296, 0, 322, (0, hx("#f6f3da")), (1, hx("#b9b8a0"))))
            c.rectangle(62 if sx > 0 else -62 - sh, 296, sh, 26)
            c.fill()
    elif w.wear == "apron":
        c.set_source(lg(-90, 220, 90, 420, (0, hx("#fbf4e6")), (1, hx("#cdbfae"))))
        path(c, [(-84, 232), (-40, 246, 40, 246, 84, 232), (104, 430), (-104, 430)])
        c.close_path()
        c.fill()
        c.set_source_rgba(*hx("#f3e9d8"))
        c.set_line_width(15)
        for sx in (-1, 1):
            c.move_to(sx * 78, 238)
            c.line_to(sx * 54, 150)
            c.stroke()
    elif w.wear == "dress":
        c.set_source_rgba(1, 1, 1, .22)
        c.set_line_width(3)
        for k in range(-4, 5):
            path(c, [(k * 14, 190), (k * 20, 260, k * 24, 340, k * 34, 430)])
            c.stroke()
    elif w.wear == "school":
        for sx in (-1, 1):
            path(c, [(0, 200), (sx * 20, 150), (sx * 52, 140), (sx * 74, 196)])
            c.close_path()
            c.set_source_rgba(*hx("#ffffff"))
            c.fill_preserve()
            c.set_source_rgba(.6, .62, .7, 1)
            c.set_line_width(1.6)
            c.stroke()
    # รอยพับผ้า
    c.set_source_rgba(0, 0, .05, .16)
    for sx in (-1, 1):
        path(c, [(sx * sh * .74, 210), (sx * sh * .7, 280, sx * sh * .82, 330, sx * sh * .74, 430),
                 (sx * sh * .9, 340, sx * sh * .8, 280, sx * sh * .74, 210)])
        c.fill()
    c.restore()
    # คอ
    nk = 27 if w.fem else 35
    path(c, [(-nk, 70), (-nk, 110, -nk - 2, 130, -nk - 16, 150), (-20, 184, 20, 184, nk + 16, 150), (nk + 2, 130, nk, 110, nk, 70)])
    c.close_path()
    c.set_source(lg(0, 100, 0, 172, (0, mul(w.skin, .58, (1, .86, .84))), (.55, mul(w.skin, .74, (1, .9, .88))), (1, w.skin)))
    c.fill_preserve()
    stroke(c, st, mul(w.skin, .45, (1, .8, .75)))


def hair_back(c, st, w):
    h, fw = w.hair, st.face_w * w.wide
    if w.cut in ("long", "bob"):
        ln = 330 if w.cut == "long" else 150
        path(c, [(0, -158), (fw * 1.3, -156, fw * 1.32, -30, fw * 1.2, 60), (fw * 1.12, 160, fw * 1.3, ln * .8, fw * 1.02, ln),
                 (fw * .3, ln - 30, -fw * .3, ln - 30, -fw * 1.02, ln), (-fw * 1.3, ln * .8, -fw * 1.12, 160, -fw * 1.2, 60),
                 (-fw * 1.32, -30, -fw * 1.3, -156, 0, -158)])
        c.set_source(lg(-fw, 0, fw, 0, (0, mul(h, .9)), (.5, mul(h, .45)), (1, mul(h, .75))))
        c.fill()
    if w.cut == "bun":
        c.set_source(rg(-14, -190, 4, 62, (0, mul(h, 1.7)), (.6, h), (1, mul(h, .6))))
        c.save()
        c.translate(0, -172)
        c.scale(1.15, 1)
        c.arc(0, 0, 46, 0, 7)
        c.restore()
        c.fill()
        c.set_line_width(2)
        c.set_source_rgba(*mul(h, .5))
        for k in (-22, 0, 22):
            path(c, [(k - 16, -140), (k - 22, -180, k + 8, -206, k + 26, -206)])
            c.stroke()


def hair_front(c, st, w):
    h, fw = w.hair, st.face_w * w.wide
    hi = mix(mul(h, 1.5), (.62, .6, .72, 1), .3 if not w.ghost else .15)
    ln = st.line * .6
    if w.cut == "short":
        for x0, y0, x1, y1, wd, b in ((50, -120, -fw * .98, -136, 54, 26), (60, -110, -fw * .62, -170, 60, 26),
                                      (50, -100, -fw * .1, -184, 60, 18), (-10, -110, fw * .5, -178, 64, -18),
                                      (-20, -110, fw * .92, -150, 60, -22)):
            lock(c, x0, y0, x1, y1, wd, b, h, hi, ln)
    # หมวกผมบนศีรษะ
    top = -112 if w.cut != "bun" else -88
    c.new_path()
    path(c, [(-fw * 1.07, 8), (-fw * 1.28, -78, -fw * .92, -164, 0, -164), (fw * .92, -164, fw * 1.28, -78, fw * 1.07, 8),
             (fw * .98, -46, fw * .62, top + 24, 0, top + 6), (-fw * .62, top + 24, -fw * .98, -46, -fw * 1.07, 8)])
    c.close_path()
    c.set_source(lg(0, -164, 0, -20, (0, mul(h, .9)), (.34, hi), (.52, h), (1, mul(h, .75))))
    c.fill()
    if w.cut == "short":       # หนุ่ม: ผมหน้าม้าปัดข้าง ปลายซอย
        L = [(-14, -146, -fw * 1.12, -22, 54, -26), (6, -150, -fw * .84, -40, 52, -20), (16, -152, -fw * .5, -46, 50, -16),
             (24, -152, -fw * .12, -52, 48, -12), (34, -150, fw * .28, -58, 46, 10), (40, -148, fw * .66, -52, 48, 16),
             (44, -146, fw * .98, -34, 50, 22), (42, -144, fw * 1.14, -8, 44, 26)]
    elif w.cut in ("long", "bob"):
        end = 300 if w.cut == "long" else 132
        for sx in (-1, 1):     # ม่านผมสองข้าง โค้งอ้อมแก้ม ไม่บังตา
            path(c, [(sx * -4, -160), (sx * fw * 1.1, -168, sx * fw * 1.34, -60, sx * fw * 1.2, 50),
                     (sx * fw * 1.12, end * .6, sx * fw * 1.3, end * .8, sx * fw * .98, end + 14),
                     (sx * fw * .92, end * .7, sx * fw * .86, 60, sx * fw * .9, 10),
                     (sx * fw * .86, -60, sx * fw * .5, -98, sx * -4, -128)])
            c.close_path()
            c.set_source(lg(0, -165, 0, end, (0, mul(h, .85)), (.17, hi), (.3, h), (1, mul(h, .8))))
            c.fill_preserve()
            stroke(c, st, mul(h, .45), .6)
            c.set_line_width(1.8)
            c.set_source_rgba(*mul(h, .5)[:3], .7)
            for q in (.25, .5, .75):
                path(c, [(sx * 6, -152 + q * 18), (sx * fw * (.9 + .16 * q), -150 + q * 20, sx * fw * (.98 + .24 * q), -40,
                                                   sx * fw * (.94 + .2 * q), end * .8)])
                c.stroke()
        L = [(0, -150, fw * .74, 16, 26, 20)] if w.cut == "long" else []
        if w.cut == "bob":
            L = [(-6 + i * 3, -150, -fw * .74 + i * fw * .29, -22 - 7 * (i % 2), 44, -12 + i * 5) for i in range(6)]
    else:                      # bun: รวบตึง + ปอยหลุดข้างแก้ม
        L = [(-fw * .8, -96, -fw * 1.1, 52, 16, -10), (fw * .8, -96, fw * 1.1, 46, 16, 10)]
        c.set_source_rgba(*mul(h, .55))
        c.set_line_width(2)
        for k in range(-4, 5):
            path(c, [(k * 7, -160), (k * 16, -146, k * 20, -120, k * 22, -96 + abs(k) * 7)])
            c.stroke()
    for x0, y0, x1, y1, wd, b in L:
        lock(c, x0, y0, x1, y1, wd, b, h, hi, ln)


def bust(c, st, w):
    """วาดครึ่งตัว จุดกำเนิด = กลางหน้า สูง ~ -200..420"""
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    hair_back(c, st, w)
    clothes(c, st, w)
    head(c, st, w)


def head(c, st, w):
    fw = st.face_w * w.wide
    skl = mul(w.skin, .42, (1, .78, .74))
    for sx in (-1, 1):   # หู
        if sx * w.turn > .45:
            continue
        path(c, [(sx * fw * .96, -12), (sx * fw * 1.22, -30, sx * fw * 1.2, 34, sx * fw * .95, 40)])
        c.set_source_rgba(*mul(w.skin, .9))
        c.fill_preserve()
        stroke(c, st, skl)
    face_path(c, st, w)
    c.set_source(lg(-fw, -60, fw, 90, (0, mul(w.skin, 1.09)), (.55, w.skin), (1, mul(w.skin, .86, (1, .95, .95)))))
    c.fill_preserve()
    stroke(c, st, skl)
    c.save()
    face_path(c, st, w)
    c.clip()
    shc = mul(w.skin, .66, (1, .84, .86))
    # เงาผมบนหน้าผาก + เงาข้างแก้ม
    c.set_source(lg(0, -100, 0, -14, (0, shc[:3] + (.9,)), (1, shc[:3] + (0,))))
    c.paint()
    if st.soft < .5:
        path(c, [(fw * 1.1, -60), (fw * .62, -30, fw * .86, 40, fw * .3, st.chin + 10), (fw * 1.2, st.chin + 10)])
        c.close_path()
        c.set_source_rgba(*shc[:3], .5)
        c.fill()
    else:
        c.set_source(lg(fw * .2, 0, fw * 1.05, 20, (0, shc[:3] + (0,)), (1, shc[:3] + (.75,))))
        c.paint()
    if not w.ghost:
        for sx in (-1, 1):
            c.set_source(rg(sx * fw * .56, 48, 2, 36, (0, (.92, .36, .32, .26)), (1, (.92, .36, .32, 0))))
            c.paint()
    else:
        for sx in (-1, 1):
            c.set_source(rg(sx * fw * .46, 18, 6, 44, (0, (.22, .2, .34, .5)), (1, (.22, .2, .34, 0))))
            c.paint()
    c.restore()
    c.new_path()
    for sx in (-1, 1):
        eye(c, sx, st, w)
    # จมูก
    n = st.nose
    ny = 54
    c.save()
    c.translate(w.turn * 27, 0)
    c.set_source_rgba(*shc[:3], .75)
    path(c, [(2, 20), (8 * n, 38, 13 * n, 48, 11 * n, ny), (6 * n, ny + 5, 0, ny + 4, -5 * n, ny + 1), (2, ny - 4, 5, 40, 2, 20)])
    c.fill()
    c.set_source_rgba(1, 1, 1, .38)
    c.arc(-2, ny - 7, 3.2 * n, 0, 7)
    c.fill()
    c.restore()
    # ปาก
    c.save()
    c.translate(w.turn * 21, 0)
    my, mw = 82, (17 if w.fem else 21)
    up = {"smile": 7, "calm": 2, "bossy": 5, "sad": -4, "worry": -3, "angry": -4, "shock": -2, "shout": 2}[w.mood]
    op = max(w.talk, {"shock": .55, "shout": .8}.get(w.mood, 0))
    if op > .06:
        ow, oh = mw * (.62 + .3 * op), 4 + 17 * op
        path(c, [(-ow, my), (-ow, my - oh * .55, ow, my - oh * .55, ow, my), (ow * .9, my + oh * 1.25, -ow * .9, my + oh * 1.25, -ow, my)])
        c.close_path()
        c.set_source_rgba(.28, .07, .09, 1)
        c.fill_preserve()
        c.save()
        c.clip()
        c.set_source_rgba(.82, .38, .38, 1)
        c.save()
        c.translate(0, my + oh * .95)
        c.scale(1, .5)
        c.arc(0, 0, ow * .8, 0, 7)
        c.restore()
        c.fill()
        c.set_source_rgba(.97, .95, .93, 1)
        c.rectangle(-ow * .7, my - oh * .6, ow * 1.4, oh * .32)
        c.fill()
        c.restore()
        c.new_path()
        c.set_source_rgba(*mul(w.lip, .8))
        c.set_line_width(2.4)
        path(c, [(-ow, my), (-ow, my - oh * .55, ow, my - oh * .55, ow, my), (ow * .9, my + oh * 1.25, -ow * .9, my + oh * 1.25, -ow, my)])
        c.stroke()
    else:
        path(c, [(-mw, my - up * .5), (-mw * .4, my + up - 3, -4, my - 3, 0, my - 1), (4, my - 3, mw * .4, my + up - 3, mw, my - up * .5),
                 (mw * .5, my + 9 + up * .7, -mw * .5, my + 9 + up * .7, -mw, my - up * .5)])
        c.set_source_rgba(*w.lip[:3], .85 if w.fem else .5)
        c.fill()
        c.set_source_rgba(*mul(w.lip, .42))
        c.set_line_width(2.2)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        path(c, [(-mw - 2, my - up * .6), (-mw * .4, my + up, mw * .4, my + up, mw + 2, my - up * .6)])
        c.stroke()
        c.set_source_rgba(1, 1, 1, .3)
        c.arc(-3, my + 6 + up * .4, 2.4, 0, 7)
        c.fill()
    if w.stache:
        c.set_source_rgba(*w.hair)
        for sx in (-1, 1):
            path(c, [(0, 64), (sx * 14, 58, sx * 30, 66, sx * 36, 80), (sx * 24, 76, sx * 10, 78, 0, 72)])
            c.fill()
    if w.age > .5:
        c.set_source_rgba(*mul(w.skin, .68))
        c.set_line_width(1.8)
        for sx in (-1, 1):
            path(c, [(sx * 20, 56), (sx * 34, 66, sx * 36, 76, sx * 34, 88)])
            c.stroke()
    c.restore()
    c.save()
    c.translate(w.turn * 7, 0)
    hair_front(c, st, w)
    c.restore()


def render(st, w, sc, W, H, x, y, rim=((1, .75, .45), (-7, -3)), rim2=((.35, .7, 1), (7, -2)), rk=.9):
    """คืน RGBA (premultiplied float) ตัวละคร + ขอบแสงสองด้าน"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.translate(x, y)
    c.scale(sc, sc)
    bust(c, st, w)
    s.flush()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., [2, 1, 0, 3]].astype(np.float32) / 255
    al = a[..., 3]
    for (col, (dx, dy)), g in ((rim, rk), (rim2, rk * .8)):
        dx, dy = int(dx * sc), int(dy * sc)
        m = np.clip(al - np.roll(np.roll(al, -dx, 1), -dy, 0), 0, 1)
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2 * sc))) / 255.
        m = (m * al * g)[..., None]
        a[..., :3] = a[..., :3] + (al[..., None] - a[..., :3]) * m * np.array(col, np.float32)
    if w.ghost:   # ช่วงล่างจางเป็นหมอก
        yy = np.clip((H - np.arange(H)) / (H * .42), 0, 1)[:, None, None]
        a = a * (.25 + .7 * yy)
    return a


STY = {
    "A": Style("อนิเมะภาพยนตร์", eye=1.36, face_w=92, chin=114, jaw=.46, line=2.6, nose=.55),
    "B": Style("เว็บตูนกึ่งสมจริง", eye=.86, face_w=82, chin=136, jaw=.6, line=1.2, nose=1.25, soft=.6),
    "C": Style("ภาพวาดนุ่มไร้เส้น", eye=1.12, face_w=106, chin=108, jaw=.7, line=0, nose=.7, soft=1),
}
CAST = {
    "oat": Who(hx("#dba27b"), hx("#2b2430"), hx("#7a4a2c"), "short", "vest", hx("#2f9a62"), mood="calm"),
    "daeng": Who(hx("#dda680"), hx("#54434a"), hx("#6b4630"), "bun", "apron", hx("#cf4438"), age=.8, fem=True, mood="bossy", wide=1.07),
    "nuan": Who(hx("#d3dbe6"), hx("#1b1a28"), hx("#5f86a8"), "long", "dress", hx("#dfe6f0"), fem=True, mood="sad", ghost=True, lip=hx("#8f6f86")),
    "pun": Who(hx("#ecb893"), hx("#3a2a2c"), hx("#8a5a34"), "bob", "school", hx("#eef1f6"), fem=True, mood="smile", lip=hx("#c9665e")),
}
