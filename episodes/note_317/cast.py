"""นักแสดงแบบ C (ภาพวาดนุ่มไร้เส้น) ขยับได้: แขนสองข้างอยู่หน้าลำตัวเสมอ มือไปจับตำแหน่งที่สั่ง (IK)
จุดกำเนิดของตัว = กลางหน้า · ส่วนสูงทั้งตัว ~ -170..860 (คูณ sc)"""
import math
import os
import sys
from dataclasses import replace

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "order_317", "design"))
import heads as H  # noqa: E402
from heads import hx, lg, mix, mul, path, rg  # noqa: E402

ST = H.STY["C"]
K = H.CAST
OAT = K["oat"]
FATHER = replace(OAT, skin=hx("#cf9368"), hair=hx("#221d22"), stache=True, age=.3, mood="smile", wide=1.02)
KID = replace(OAT, skin=hx("#e0a981"), wear="tee", cloth=hx("#f0b04a"))
DAENG = K["daeng"]
NUAN = K["nuan"]
FON = replace(K["pun"], cloth=hx("#f0b9c4"), mood="calm")
NB1 = replace(DAENG, hair=hx("#33292c"), wear="tee", cloth=hx("#7f8fb0"), mood="worry", wide=1.0)
NB2 = replace(OAT, skin=hx("#c98f68"), hair=hx("#4a4346"), wear="tee", cloth=hx("#a98a5c"), age=.7, mood="worry")
SLEEVE = {"vest": .85, "tee": .85, "apron": 1.15, "dress": 1.95, "school": 1.95}   # 1 = ศอก, 2 = ข้อมือ


def ell(c, x, y, rx, ry, src):
    c.save()
    c.translate(x, y)
    c.scale(rx, ry)
    c.arc(0, 0, 1, 0, 7)
    c.restore()
    c.set_source_rgba(*src) if isinstance(src, tuple) else c.set_source(src)
    c.fill()


def rr(c, x, y, w, h, r, src=None):
    c.new_path()
    r = min(r, w / 2, h / 2)
    for cx, cy, a in ((x + w - r, y + r, -.5), (x + w - r, y + h - r, 0), (x + r, y + h - r, .5), (x + r, y + r, 1)):
        c.arc(cx, cy, r, a * math.pi, (a + .5) * math.pi)
    c.close_path()
    if src is not None:
        c.set_source_rgba(*src) if isinstance(src, tuple) else c.set_source(src)
        c.fill()


def limb(c, a, b, w0, w1, col):
    """ท่อนแขน/ขาเรียว เงานุ่มด้านขวาล่าง"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n, dx / n
    if nx < 0:
        nx, ny = -nx, -ny
    c.new_path()
    th = math.atan2(dy, dx)
    c.arc(a[0], a[1], w0 / 2, th + math.pi / 2, th + 1.5 * math.pi)
    c.arc(b[0], b[1], w1 / 2, th - math.pi / 2, th + math.pi / 2)
    c.close_path()
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    h = max(w0, w1) / 2
    c.set_source(lg(m[0] - nx * h, m[1] - ny * h, m[0] + nx * h, m[1] + ny * h,
                    (0, mul(col, 1.1)), (.5, col), (1, mul(col, .68, (1, .95, .98)))))
    c.fill()


def ik(s, t, l1, l2, bend):
    dx, dy = t[0] - s[0], t[1] - s[1]
    d = math.hypot(dx, dy) or 1e-3
    k = min(d, l1 + l2 - 1)
    t = (s[0] + dx / d * k, s[1] + dy / d * k)
    d = max(k, abs(l1 - l2) + 1)
    a = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))))
    th = math.atan2(dy, dx) + bend * a
    return (s[0] + l1 * math.cos(th), s[1] + l1 * math.sin(th)), t


def hand(c, x, y, ang, kind, skin, side=1, k=1.0):
    """ang = ทิศนิ้ว (เรเดียน 0 = ลง) side = ข้างจอ (+1 ขวา)"""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(k * -side, k)     # นิ้วโป้งอยู่ด้านใน
    seam = mul(skin, .7, (1, .88, .86))
    f = lambda x0, y0, x1, y1, w: limb(c, (x0, y0), (x1, y1), w, w * .86, skin)
    if kind == "rest":
        for i, l in enumerate((17, 21, 20, 15)):
            f(13 - i * 8.4, 18, 15 - i * 8.6, 22 + l, 10.5)
        f(16, 4, 25, 23, 11)
        rr(c, -19, -12, 38, 38, 15, lg(-19, 0, 19, 20, (0, mul(skin, .88)), (1, mul(skin, 1.05))))
    elif kind in ("grip", "point", "thumb"):
        if kind == "point":
            f(9, 14, 12, 52, 12)
        rr(c, -21, -13, 42, 43, 16, lg(0, -13, 0, 32, (0, mul(skin, 1.06)), (1, mul(skin, .84))))
        c.set_source_rgba(*seam)
        c.set_line_width(2)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(3):
            c.move_to(-10 + i * 10, 13)
            c.line_to(-10 + i * 10, 27)
            c.stroke()
        f(17, 2, 3, 13, 12)
    elif kind == "open":      # แบมือรับของ (ฝ่ามือหงาย)
        ell(c, 0, 8, 25, 15, lg(0, -8, 0, 24, (0, mul(skin, 1.08)), (1, mul(skin, .82))))
        for i in range(4):
            f(-14 + i * 9, 14, -18 + i * 12, 34, 10)
        f(20, 2, 35, 8, 11)
    c.restore()


def torso(c, w, sh):
    skin_n = w.skin
    base = hx("#2a2f3b") if w.wear == "vest" else w.cloth
    c.new_path()
    path(c, [(-34, 128), (-52, 150, -sh * .62, 152, -sh * .84, 176), (-sh * 1.03, 200, -sh * .95, 330, -sh * .96, 486),
             (sh * .96, 486), (sh * .95, 330, sh * 1.03, 200, sh * .84, 176), (sh * .62, 152, 52, 150, 34, 128)])
    c.close_path()
    body = c.copy_path()
    c.set_source(lg(-sh, 150, sh, 480, (0, mul(base, 1.16)), (.5, base), (1, mul(base, .56, (.92, .92, 1.08)))))
    c.fill()
    c.save()
    c.append_path(body)
    c.clip()
    if w.wear == "vest":
        v = w.cloth
        for sx in (-1, 1):
            path(c, [(sx * 40, 140), (sx * 56, 230, sx * 48, 360, sx * 50, 490), (sx * sh * 1.1, 490), (sx * sh * 1.1, 140)])
            c.close_path()
            c.set_source(lg(-sh, 150, sh, 480, (0, mul(v, 1.22)), (.5, v), (1, mul(v, .58))))
            c.fill()
            path(c, [(sx * 36, 138), (sx * 26, 164, sx * 34, 206, sx * 56, 226), (sx * 78, 198, sx * 82, 166, sx * 70, 146)])
            c.close_path()
            c.set_source_rgba(*mul(v, .78))
            c.fill()
            c.rectangle(sx * 50 if sx > 0 else -sh * 1.1, 318, sh * 1.1 - 50, 24)
            c.set_source(lg(0, 318, 0, 342, (0, hx("#f8f5de")), (1, hx("#c2c0a6"))))
            c.fill()
            c.set_source_rgba(*mul(v, .5))
            c.set_line_width(2.5)
            c.move_to(sx * 51, 232)
            c.curve_to(sx * 47, 300, sx * 48, 380, sx * 50, 488)
            c.stroke()
            rr(c, sx * 78 - 24, 386, 48, 50, 7, mul(v, .84))
    elif w.wear == "apron":
        path(c, [(-62, 236), (-30, 248, 30, 248, 62, 236), (sh * .9, 330, sh * .88, 400, sh * .9, 490), (-sh * .9, 490),
                 (-sh * .88, 400, -sh * .9, 330, -62, 236)])
        c.close_path()
        c.set_source(lg(-70, 230, 90, 480, (0, hx("#fcf5e8")), (1, hx("#cdbfae"))))
        c.fill()
        c.set_source_rgba(*hx("#f3e9d8"))
        c.set_line_width(12)
        for sx in (-1, 1):
            c.move_to(sx * 57, 240)
            c.line_to(sx * 42, 142)
            c.stroke()
        rr(c, -40, 350, 80, 58, 8, hx("#e9ddc9"))
    elif w.wear in ("school", "dress"):
        for sx in (-1, 1):
            path(c, [(0, 190), (sx * 18, 148), (sx * 46, 136), (sx * 66, 184)])
            c.close_path()
            c.set_source_rgba(*(hx("#ffffff") if w.wear == "school" else mul(w.cloth, .92)))
            c.fill()
        if w.wear == "school":
            c.set_source_rgba(*mul(w.cloth, .72))
            c.set_line_width(2.5)
            c.move_to(0, 190)
            c.line_to(0, 486)
            c.stroke()
            for k in range(4):
                ell(c, 9, 226 + k * 62, 5, 5, hx("#fff7f2"))
    c.set_source_rgba(0, 0, .06, .13)
    for sx in (-1, 1):
        path(c, [(sx * sh, 210), (sx * sh * .72, 300, sx * sh * .86, 380, sx * sh * .7, 490), (sx * sh, 490)])
        c.fill()
    c.restore()
    c.new_path()
    nk = 25 if w.fem else 31
    path(c, [(-nk, 70), (-nk, 108, -nk - 2, 124, -nk - 12, 142), (-18, 172, 18, 172, nk + 12, 142), (nk + 2, 124, nk, 108, nk, 70)])
    c.close_path()
    c.set_source(lg(0, 98, 0, 160, (0, mul(skin_n, .56, (1, .86, .84))), (.6, mul(skin_n, .76, (1, .9, .88))), (1, skin_n)))
    c.fill()


def legs(c, w, feet, sh):
    if w.wear == "dress":
        path(c, [(-sh * .96, 470), (-sh, 600, -sh * 1.35, 720, -sh * 1.4, 830), (-40, 850, 40, 850, sh * 1.4, 830), (sh * 1.35, 720, sh, 600, sh * .96, 470)])
        c.close_path()
        c.set_source(lg(0, 480, 0, 850, (0, w.cloth), (1, mul(w.cloth, .7, (.95, 1, 1.1)))))
        c.fill()
        return
    pant = {"vest": hx("#46506e"), "apron": hx("#4a3f55"), "school": hx("#40507c")}.get(w.wear, hx("#5a4c42"))
    for sx, (fx, fy) in zip((-1, 1), feet):
        hip = (sx * sh * .42, 480)
        kn, ft = ik(hip, (fx, fy - 26), 172, 172, -.25 * sx if abs(fx - sx * 46) < 30 else -1)
        limb(c, hip, kn, 96, 78, pant)
        limb(c, kn, ft, 78, 60, pant)
        path(c, [(ft[0] - 34, ft[1] + 4), (ft[0] - 36, ft[1] - 14, ft[0] + 36, ft[1] - 14, ft[0] + 34, ft[1] + 4),
                 (ft[0] + 46, ft[1] + 30, ft[0] - 46, ft[1] + 30, ft[0] - 34, ft[1] + 4)])
        c.set_source(lg(0, ft[1] - 14, 0, ft[1] + 28, (0, hx("#f2ece4")), (1, hx("#9c94a0"))))
        c.fill()


def back_head(c, w):
    fw = ST.face_w * w.wide
    h = w.hair
    for sx in (-1, 1):
        ell(c, sx * fw * 1.0, 12, 18, 30, mul(w.skin, .8))
    H.face_path(c, ST, w)
    c.set_source_rgba(*mul(w.skin, .72))
    c.fill()
    low = {"short": 72, "bun": 60, "long": 300, "bob": 138}[w.cut]
    wd = fw * (1.08 if low < 100 else 1.24)
    if w.cut == "bun":
        ell(c, 0, -166, 52, 46, rg(-14, -186, 4, 62, (0, mul(h, 1.7)), (.6, h), (1, mul(h, .6))))
    path(c, [(0, -166), (wd * .98, -166, wd * 1.12, -70, wd, 10), (wd * .96, low * .8, wd * .8, low, wd * .5, low + 8),
             (wd * .2, low + 16, -wd * .2, low + 16, -wd * .5, low + 8), (-wd * .8, low, -wd * .96, low * .8, -wd, 10), (-wd * 1.12, -70, -wd * .98, -166, 0, -166)])
    c.close_path()
    c.set_source(lg(-wd, -160, wd, low, (0, mul(h, 1.7)), (.35, h), (1, mul(h, .6))))
    c.fill()
    c.set_source_rgba(*mul(h, 1.55)[:3], .5)
    c.set_line_width(2.5)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(-5, 6):
        path(c, [(k * 5, -128), (k * 15, -110, k * 17, -30, k * 13, low - 22)])
        c.stroke()
    if w.cut == "short":
        for k in range(-4, 5):
            H.lock(c, k * 17, -118, k * 25 + 9, -176 + abs(k) * 7, 46, 6, h, mul(h, 1.5), 0)


def _paint(g, draw, warm, cool, tint, rk, alpha, fade, box=None):
    """วาดลงกลุ่ม -> ย้อมสีบรรยากาศ -> ขอบแสงสองข้าง -> วางลงภาพ"""
    c = g.c
    c.save()
    if box:   # จำกัดพื้นที่ = เร็วขึ้นหลายเท่า
        c.rectangle(*box)
        c.clip()
    m = c.get_matrix()
    c.identity_matrix()
    c.push_group()
    c.set_matrix(m)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    draw(c)
    c.identity_matrix()
    pat = c.pop_group()
    c.push_group()
    c.set_source(pat)
    c.paint()
    if tint != (1, 1, 1):
        c.set_operator(cairo.OPERATOR_MULTIPLY)
        c.set_source_rgba(*tint, 1)
        c.mask(pat)
    k = math.hypot(m[0], m[1])
    for col, sx in ((warm, -1), (cool, 1)):
        if not col:
            continue
        for d, a in ((4, .42), (8, .34)):
            c.push_group()
            c.set_source_rgba(*col, 1)
            c.mask(pat)
            c.set_operator(cairo.OPERATOR_DEST_OUT)
            c.save()
            c.translate(-sx * d * k, d * .5 * k)
            c.mask(pat)
            c.restore()
            r = c.pop_group()
            c.set_operator(cairo.OPERATOR_ATOP)
            c.set_source(r)
            c.paint_with_alpha(a * rk)
    out = c.pop_group()
    c.set_source(out)
    if fade:
        y0, y1 = (m[5] + q * k for q in fade)
        c.mask(lg(0, y0, 0, y1, (0, (0, 0, 0, alpha)), (1, (0, 0, 0, 0))))
    else:
        c.paint_with_alpha(alpha)
    c.restore()


def life(w, t, seed=0, talk=False):
    """กะพริบตา + ขยับปากตามจังหวะพูด"""
    p = (t + seed * 1.37) % 3.7
    b = max(0.0, 1 - abs(p - .12) / .1)
    return replace(w, blink=max(w.blink, min(1, b)), talk=max(w.talk, .75 * max(0, math.sin(t * 11 + math.sin(t * 5))) if talk else 0))


# ---------------------------------------------------------------- แขนแบบธรรมชาติ
def elbow(s, t, sx, l1=140, l2=140):
    """ศอกแบบคนจริง: ต้นแขนยาวเท่าเดิมเสมอและห้อยข้างลำตัว ศอกยกเท่าที่จำเป็นให้มือถึง
    ปลายแขนสั้นลงได้ตามมุมมอง (ยื่นเข้าหากล้อง) · มุมศอกเปลี่ยนต่อเนื่อง ไม่กระโดด"""
    dx, dy = t[0] - s[0], t[1] - s[1]
    d = math.hypot(dx, dy) or 1e-3
    if d > l1 + l2 - 2:
        k = (l1 + l2 - 2) / d
        t, d = (s[0] + dx * k, s[1] + dy * k), l1 + l2 - 2
    phi = math.atan2((t[0] - s[0]) * sx, t[1] - s[1])         # 0 = ห้อยลง, + = กางออกข้าง
    al = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))))
    short = max(0.0, 1 - d / 210)                            # มือชิดตัวมาก = กางศอกเพิ่มนิด ไม่ให้ปลายแขนกุด
    rest = .16 + .34 * short
    lm = 92                                                  # ปลายแขนสั้นสุดที่ยังดูเป็นแขน
    be = math.acos(max(-1, min(1, (l1 * l1 + d * d - lm * lm) / (2 * l1 * d))))
    q = max(0.0, be - abs(phi - rest))
    if q > 0:
        rest += q * math.tanh((rest - phi) / .12)
    lo, hi = phi - al, phi + al
    th = max(lo, min(hi, rest))
    e = (s[0] + sx * l1 * math.sin(th), s[1] + l1 * math.cos(th))
    k = min(1.0, max(0.0, (-.12 - th) / .4))
    over = min(1.0, max(0.0, 1 - (t[0] - s[0]) * sx / 80)) * min(1.0, max(0.0, (s[1] - t[1]) / 60))
    k = max(k, over)                                         # มือข้ามเหนือไหล่: ค่อย ๆ เปลี่ยน ไม่กระโดด
    if k > 0:                                                # มือขึ้นหน้า/คาง: ศอกชี้ลงข้างตัว ต้นแขนหดตามมุมมอง ไม่หุบเข้ากลางอก
        k = k * k * (3 - 2 * k)
        u = (sx * .5, .866)
        v = (s[0] - t[0], s[1] - t[1])
        b = u[0] * v[0] + u[1] * v[1]
        ln = max(84.0, min(l1, -b + math.sqrt(max(0.0, b * b - (d * d - 150 * 150)))))
        e = (e[0] + (s[0] + u[0] * ln - e[0]) * k, e[1] + (s[1] + u[1] * ln - e[1]) * k)
    return e, t


def bone(c, a, b, na, nb, wd, col, ca=True, cb=True, n=10):
    """ท่อนแขนเรียวมีกล้ามเนื้อ เงานุ่มด้วย mesh · na/nb = เส้นตั้งฉากที่ปลาย (ผสมให้เงาต่อเนื่องข้ามข้อศอก)"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    m = math.hypot(dx, dy) or 1e-3
    ux, uy = dx / m, dy / m
    n0 = (-uy, ux)
    ra, rb = wd(0) / 2, wd(1) / 2
    us = [i / n for i in range(n + 1)]
    pt = [(a[0] + dx * u, a[1] + dy * u) for u in us]
    rs = [wd(u) / 2 for u in us]
    mixn = lambda q, k: (n0[0] + (q[0] - n0[0]) * k, n0[1] + (q[1] - n0[1]) * k)
    sn = [mixn(na, 1 - u * 2.6) if na and u < .38 else mixn(nb, 1 - (1 - u) * 2.6) if nb and u > .62 else n0 for u in us]
    pt = [(a[0] - ux * ra * 1.1, a[1] - uy * ra * 1.1)] + pt + [(b[0] + ux * rb * 1.1, b[1] + uy * rb * 1.1)]
    rs, sn = [rs[0]] + rs + [rs[-1]], [sn[0]] + sn + [sn[-1]]
    sh = lambda q, g: mul(col, .92 - .25 * g * (q[0] * .72 + q[1] * .5), (1, .97, 1))
    ms = cairo.MeshPattern()
    for i in range(len(pt) - 1):
        for g in (-1, 1):
            o = [(pt[j][0] + g * n0[0] * rs[j] * 1.3, pt[j][1] + g * n0[1] * rs[j] * 1.3) for j in (i, i + 1)]
            ms.begin_patch()
            ms.move_to(*pt[i])
            ms.line_to(*o[0])
            ms.line_to(*o[1])
            ms.line_to(*pt[i + 1])
            for z, cc in enumerate((col, sh(sn[i], g), sh(sn[i + 1], g), col)):
                ms.set_corner_color_rgb(z, *cc[:3])
            ms.end_patch()
    th = math.atan2(n0[1], n0[0])
    c.new_path()
    if ca:
        c.arc(a[0], a[1], ra, th, th + math.pi)
    for p, r in zip(pt[1:-1], rs[1:-1]):
        c.line_to(p[0] - n0[0] * r, p[1] - n0[1] * r)
    if cb:
        c.arc(b[0], b[1], rb, th + math.pi, th + 2 * math.pi)
    for p, r in list(zip(pt[1:-1], rs[1:-1]))[::-1]:
        c.line_to(p[0] + n0[0] * r, p[1] + n0[1] * r)
    c.close_path()
    c.set_source(ms)
    c.fill()


def arm(c, s, e, t, skin, cloth, sl):
    """แขนทั้งข้าง: ต้นแขน -> ปลายแขนทับ มีข้อศอกมนและรอยพับด้านใน · sl = ความยาวแขนเสื้อ (1 ศอก 2 ข้อมือ)"""
    nm = lambda a, b: ((-(b[1] - a[1])) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1), (b[0] - a[0]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1))
    n1, n2 = nm(s, e), nm(e, t)
    cosb = n1[0] * n2[0] + n1[1] * n2[1]          # 1 = ตรง, -1 = พับสุด
    j = ((n1[0] + n2[0]) / 2, (n1[1] + n2[1]) / 2) if cosb > -.2 else None
    fl = math.hypot(t[0] - e[0], t[1] - e[1]) / 140        # ปลายแขนยื่นหากล้อง = สั้นและหนาขึ้นนิด
    fat = 1 + .12 * max(0, 1 - fl)
    up = lambda u: 57 - 9 * u + 4 * math.sin(math.pi * u)
    fo = lambda u: (48 - 15 * u + 6 * math.sin(math.pi * min(1, u * 1.5)) * (1 - u)) * fat
    long = sl > 1
    if long:
        up2, fo2 = (lambda u: up(u) + 12 - 3 * u), (lambda u: fo(u) + 9 + 3 * u)
        bone(c, s, e, None, j, up2, cloth)
    else:
        bone(c, s, e, None, j, up, skin)
    k = min(1, sl - 1) if long else 0
    inner = max(0.0, 1 - (cosb + 1) / 1.7)                  # เงาพับด้านในศอก
    if inner > .02:
        q = (e[0] + (s[0] - e[0]) * .2 + (t[0] - e[0]) * .12, e[1] + (s[1] - e[1]) * .2 + (t[1] - e[1]) * .12)
        c.save()
        ell(c, q[0], q[1], 30, 30, rg(q[0], q[1], 2, 30, (0, (.06, .02, .08, .34 * inner)), (1, (.06, .02, .08, 0))))
        c.restore()
    if long:
        q = (e[0] + (t[0] - e[0]) * k, e[1] + (t[1] - e[1]) * k)
        if k < 1:
            bone(c, e, t, j, None, fo, skin)
        bone(c, e, q, j, None, fo2, cloth, True, False)
    else:
        # แขนเสื้อก่อน แล้วปลายแขนทับหน้า: งอมากแค่ไหนก็เห็นเป็นแขนข้างเดียวต่อเนื่อง ศอก->มือ
        q = (s[0] + (e[0] - s[0]) * sl * .78, s[1] + (e[1] - s[1]) * sl * .78)
        bone(c, s, q, None, None, lambda u: up(u * .78) + 13 + 2 * u, cloth, True, False)
        bone(c, e, t, j, None, fo, skin)


class Hand(tuple):
    """ตำแหน่งมือที่รู้เส้นทางของตัวเอง (path) -> ใช้ทำให้ศอกเคลื่อนต่อเนื่องไปพร้อมมือ"""


HW = [(i / 24 - 1, .5 + .5 * math.cos(math.pi * (i / 24 - 1))) for i in range(1, 48)]


def elbow_path(s, tg, sx, path, t, win=.3):
    """ศอกเฉลี่ยตามเส้นทางมือช่วง ±win วินาที: ศอกเริ่มขยับก่อนและหยุดทีหลังมือนิด ไม่มีจุดพลิก"""
    ox, oy = tg[0] - path(t)[0], tg[1] - path(t)[1]
    ex = ey = n = 0.0
    for q, w in HW:
        p = path(t + q * win)
        e = elbow(s, (p[0] + ox, p[1] + oy), sx)[0]
        ex, ey, n = ex + e[0] * w, ey + e[1] * w, n + w
    return (ex / n, ey / n), elbow(s, tg, sx)[1]


def move(t, *keys, lag=.09):
    """คีย์ท่ามือ [(เวลา, x, y), ...] -> (x, y, ข้อมือ) : เร่ง-ผ่อนนุ่ม เดินทางเป็นเส้นโค้ง เลยนิดแล้วคืนตัว ข้อมือตามหลัง"""
    def at(q):
        if q <= keys[0][0]:
            return keys[0][1:3]
        for a, b in zip(keys, keys[1:]):
            if q < b[0]:
                u = (q - a[0]) / (b[0] - a[0])
                k = u * u * u * (u * (6 * u - 15) + 10)
                k += .05 * math.sin(math.pi * u) * math.sin(math.pi * u * u) * u
                dx, dy = b[1] - a[1], b[2] - a[2]
                arc = .13 * math.sin(math.pi * k)
                sg = 1 if a[1] >= 0 else -1
                return a[1] + dx * k + sg * abs(dy) * arc, a[2] + dy * k + abs(dx) * arc * .6
        return keys[-1][1:3]
    p, o = at(t), at(t - lag)
    h = Hand((p[0], p[1], max(-.5, min(.5, (p[0] - o[0]) * .008 * math.tanh((p[1] - 330) / 70)))))
    h.path, h.t = at, t
    return h


def gait(p, amp=1.0):
    """เดินมุมหน้า/หลัง: คืน dict มือ+เท้า แขนแกว่งสลับขา ศอกงอเมื่อแขนมาข้างหน้า (p = เฟสก้าว เรเดียน)"""
    s, q = math.sin(p), math.sin(p - .35)
    f, b = max(0, q), max(0, -q)
    return dict(l=(-132 + 34 * f * amp - 8 * b, 462 - 74 * f * amp, .18 * q), r=(132 - 34 * b * amp + 8 * f, 462 - 74 * b * amp, .18 * q),
                feet=((-46, 850 - 40 * amp * max(0, -s)), (46, 850 - 40 * amp * max(0, s))))


def fig(g, w, x, y, sc=1.0, t=0.0, l=None, r=None, hl="rest", hr="rest", tilt=0.0, seed=0, talk=False, body=True, feet=None,
        back=False, head=1.0, squash=1.0, lean=0.0, warm=(1, .75, .45), cool=(.35, .7, 1), tint=(1, 1, 1), rk=1.0, alpha=1.0,
        fade=None, held=None, flip=False, shadow=0.0):
    """l/r = ตำแหน่งมือซ้าย/ขวาจอ (พิกัดตัว) · head/squash = เปอร์สเปกทีฟ (มุมสูง head 1.25 squash .75, มุมต่ำ .82/1.12)
    held(c) = วาดของในมือ (หลังตัว-ก่อนมือ)"""
    w = life(w, t, seed, talk)
    sh = 112 * (.88 if w.fem else 1) * w.wide
    br = 2.2 * math.sin(t * 1.9 + seed)
    l = l or (-sh * 1.2, 474)
    r = r or (sh * 1.2, 474)
    if shadow:
        ell(g.c, x, y + (feet[0][1] if feet else 835) * sc * squash, 210 * sc, 34 * sc, (0, 0, .03, shadow))

    def draw(c):
        c.translate(x, y)
        c.scale(-sc if flip else sc, sc)
        c.rotate(math.radians(lean))
        c.save()
        c.translate(0, 110)
        c.rotate(math.radians(tilt + .6 * math.sin(t * .9 + seed)))
        c.scale(head, head)
        c.translate(0, -110 + br * .5)
        if not back:
            H.hair_back(c, ST, w)
        c.restore()
        c.save()
        c.translate(0, 130)
        c.scale(1, squash)
        c.translate(0, -130 + br)
        if body:
            legs(c, w, feet or ((-46, 850), (46, 850)), sh)
        torso(c, replace(w, wear="tee", cloth=w.cloth) if back else w, sh)
        if back:
            if w.wear == "vest":
                c.rectangle(-sh * .97, 318, sh * 1.94, 24)
                c.set_source_rgba(*hx("#e9e6cd"))
                c.fill()
            if w.wear == "apron":
                c.set_source_rgba(*hx("#e9ddc9"))
                c.set_line_width(14)
                c.move_to(-sh * .95, 400)
                c.line_to(sh * .95, 400)
                c.stroke()
        c.restore()

        def hd():
            c.save()
            c.translate(0, 110)
            c.rotate(math.radians(tilt + .6 * math.sin(t * .9 + seed)))
            c.scale(head, head)
            c.translate(0, -110 + br * .5)
            back_head(c, w) if back else H.head(c, ST, w)
            c.restore()
        hd()
        if held:
            held(c)
        arm_col = hx("#2a2f3b") if w.wear == "vest" else w.cloth
        sl = SLEEVE[w.wear]
        for sx, tg, kd in ((-1, l, hl), (1, r, hr)):
            if tg == "hide":
                continue
            s = (sx * sh * .86, 130 + (68) * squash + br)
            tw = tg[2] if len(tg) > 2 else 0.0       # ข้อมือตามหลัง (จาก move())
            sw = .0 if kd in ("grip", "thumb") else 1.0
            hp = tg
            tg = (tg[0] + sw * 3 * math.sin(t * 1.3 + seed + sx), tg[1] + br * 1.2)
            s = (s[0], s[1] - 15 * min(1, max(0, (250 - tg[1]) / 200)))      # ยกมือสูง = ไหล่ยกตาม
            e, tp = elbow_path(s, tg, sx, hp.path, hp.t) if hasattr(hp, "path") else elbow(s, tg, sx)
            arm(c, s, e, tp, w.skin, arm_col, sl)
            a = math.atan2(tp[1] - e[1], tp[0] - e[0]) - math.pi / 2
            if a < -math.pi:
                a += 2 * math.pi
            if kd == "rest":
                a *= .55 if abs(a) < 1 else 1 - .45 * max(0, 1.6 - abs(a)) / .6
            a += tw
            hand(c, tp[0] + math.cos(a + math.pi / 2) * 14, tp[1] + math.sin(a + math.pi / 2) * 14, a, kd, w.skin, sx)
    _paint(g, draw, warm, cool, tint, rk, alpha, fade, (x - 430 * sc, y - 250 * sc, 860 * sc, 1160 * sc * max(1, squash)))


def ots(g, w, x, y, sc, t, **k):
    """ข้ามไหล่: หลังหัว + ไหล่ ใหญ่ริมเฟรม"""
    k.setdefault("tint", (.62, .62, .7))
    fig(g, w, x, y, sc, t, back=True, body=False, **k)


def top(g, w, x, y, sc, rot, t, walk=0.0, prop=None, **k):
    """มุมสูงตรง ๆ (bird's-eye): เห็นกลางหัว ไหล่ แขน มือสองข้างยื่นหน้า"""
    def draw(c):
        c.translate(x, y)
        c.scale(sc, sc)
        c.rotate(math.radians(rot))      # 0 = หันลงจอ
        s = math.sin(walk)
        for sx in (-1, 1):
            f = 34 * s * sx
            limb(c, (sx * 30, 10), (sx * 30, 30 + f), 40, 38, hx("#46506e"))
            ell(c, sx * 30, 48 + f, 20, 28, hx("#e8e1d8"))
        rr(c, -104, -46, 208, 96, 46, lg(-100, -40, 100, 40, (0, mul(w.cloth, 1.2)), (1, mul(w.cloth, .6))))
        if w.wear == "vest":
            c.rectangle(-34, -44, 68, 92)
            c.set_source_rgba(*hx("#2a2f3b"))
            c.fill()
        for sx in (-1, 1):
            a = -26 * s * sx if walk else 0
            hnd = (sx * (30 if prop else 84), 118 + a if prop else 60 + a)
            e = (sx * 108, 66 + a * .5)
            limb(c, e, hnd, 38, 30, w.skin)
            limb(c, (sx * 88, 4), e, 58, 48, hx("#2a2f3b") if w.wear == "vest" else w.cloth)
            hand(c, hnd[0], hnd[1], 0 if not prop else -sx * .3, "grip", w.skin, sx, .9)
        if prop:
            prop(c)
        ell(c, 0, 26, 20, 16, mul(w.skin, .95))
        ell(c, 0, -2, 62, 66, rg(-20, -24, 6, 90, (0, mul(w.hair, 1.9)), (.55, w.hair), (1, mul(w.hair, .6))))
        c.set_source_rgba(*mul(w.hair, 1.8)[:3], .5)
        c.set_line_width(2.5)
        for q in range(12):
            an = q * .524
            c.move_to(4 * math.cos(an), -14 + 4 * math.sin(an))
            c.curve_to(26 * math.cos(an + .3), -10 + 26 * math.sin(an + .3), 44 * math.cos(an + .3), -4 + 46 * math.sin(an + .3), 56 * math.cos(an + .2), -2 + 59 * math.sin(an + .2))
            c.stroke()
    _paint(g, draw, k.get("warm", (1, .75, .45)), k.get("cool", (.35, .7, 1)), k.get("tint", (1, 1, 1)), k.get("rk", .8), 1, None, (x - 260 * sc, y - 260 * sc, 520 * sc, 520 * sc))
