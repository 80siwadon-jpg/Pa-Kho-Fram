"""นักแสดงตอน pump_0200 (สไตล์ C) — ใช้หุ่น/IK ของ note_317/cast.py แล้วเติม หมวก ฮู้ด แว่น เครา ชุดพนักงาน เสื้อกันฝน"""
import os
import sys
from dataclasses import dataclass, replace

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "note_317"))
import cast as C  # noqa: E402
import heads as H  # noqa: E402
from cast import ell, fig, limb, ots, rr, top  # noqa: E402,F401
from heads import hx, lg, mul, path, rg  # noqa: E402


@dataclass
class Man(H.Who):
    cap: str = ""        # front / back
    capcol: tuple = (.2, .3, .5, 1)
    hood: str = ""       # up / down
    glasses: bool = False
    beard: float = 0.0
    bows: bool = False
    strap: tuple = ()


C.SLEEVE.update(uniform=.95, rain=1.95, kid=.8)
_hair_front, _hair_back, _torso, _legs, _back = H.hair_front, H.hair_back, C.torso, C.legs, C.back_head


def cap_front(c, w):
    fw, k = 106 * w.wide, w.capcol
    path(c, [(-fw * 1.1, -56), (-fw * 1.16, -186, fw * 1.16, -186, fw * 1.1, -56), (fw * .5, -92, -fw * .5, -92, -fw * 1.1, -56)])
    c.close_path()
    c.set_source(lg(-fw, -170, fw, -60, (0, mul(k, 1.35)), (.5, k), (1, mul(k, .6))))
    c.fill()
    if w.cap == "front":
        path(c, [(-fw * .98, -66), (-fw * .6, -106, fw * .6, -106, fw * .98, -66), (fw * .7, -44, -fw * .7, -44, -fw * .98, -66)])
        c.close_path()
        c.set_source(lg(0, -100, 0, -48, (0, mul(k, 1.15)), (1, mul(k, .5))))
        c.fill()
        ell(c, w.turn * 14, -122, 25, 20, hx("#fff3d6"))
        path(c, [(w.turn * 14, -138), (w.turn * 14 + 15, -120, w.turn * 14 + 9, -108, w.turn * 14, -108), (w.turn * 14 - 9, -108, w.turn * 14 - 15, -120, w.turn * 14, -138)])
        c.set_source_rgba(*hx("#e8743b"))
        c.fill()


def hair_front(c, st, w):
    fw = st.face_w * w.wide
    if getattr(w, "beard", 0):
        for sx in (-1, 1):
            path(c, [(0, 100), (sx * 14, 98, sx * 26, 92, sx * 34, 78), (sx * 50, 92, sx * 30, 116, 0, 117)])
            c.set_source_rgba(*w.hair[:3], w.beard)
            c.fill()
    _hair_front(c, st, w)
    if getattr(w, "cap", ""):
        cap_front(c, w)
    if getattr(w, "bows", False):
        for sx in (-1, 1):
            for q in (-1, 1):
                path(c, [(sx * 92, -104), (sx * 92 + q * 14, -132, sx * 92 + q * 42, -128, sx * 92 + q * 38, -104), (sx * 92 + q * 42, -82, sx * 92 + q * 14, -80, sx * 92, -104)])
                c.set_source_rgba(*hx("#ff7f9f" if q < 0 else "#f0607f"))
                c.fill()
            ell(c, sx * 92, -104, 9, 10, hx("#ffd0dc"))
    if getattr(w, "glasses", False):
        c.set_line_width(5)
        c.set_source_rgba(*hx("#23202a"))
        for sx in (-1, 1):
            rr(c, sx * 46 + w.turn * 12 - 34, -8, 68, 50, 18)
            c.stroke()
        c.move_to(-12 + w.turn * 12, 14)
        c.line_to(12 + w.turn * 12, 14)
        c.stroke()
    if getattr(w, "hood", "") == "up":       # ขอบฮู้ดล้อมหน้า
        k = w.cloth
        c.new_path()
        path(c, [(0, -206), (fw * 1.55, -200, fw * 1.5, 40, fw * 1.02, 150), (fw * .9, 176, fw * .7, 150, fw * .78, 128),
                 (fw * 1.16, 60, fw * 1.2, -118, 0, -128), (-fw * 1.2, -118, -fw * 1.16, 60, -fw * .78, 128),
                 (-fw * .7, 150, -fw * .9, 176, -fw * 1.02, 150), (-fw * 1.5, 40, -fw * 1.55, -200, 0, -206)])
        c.close_path()
        c.set_source(lg(-fw, -200, fw, 150, (0, mul(k, 1.3)), (.5, k), (1, mul(k, .55))))
        c.fill()


def hair_back(c, st, w):
    fw = st.face_w * w.wide
    if getattr(w, "hood", ""):
        k = mul(w.cloth, .5)
        if w.hood == "up":
            path(c, [(0, -196), (fw * 1.5, -190, fw * 1.4, 60, fw, 160), (-fw, 160), (-fw * 1.4, 60, -fw * 1.5, -190, 0, -196)])
        else:
            path(c, [(-fw * 1.05, 176), (-fw * 1.35, 70, -fw * .8, 60, 0, 62), (fw * .8, 60, fw * 1.35, 70, fw * 1.05, 176)])
        c.close_path()
        c.set_source_rgba(*k)
        c.fill()
    if w.cut != "bald":
        _hair_back(c, st, w)


def back_head(c, w):
    fw = 106 * w.wide
    if getattr(w, "hood", "") == "up":
        k = w.cloth
        path(c, [(0, -206), (fw * 1.5, -200, fw * 1.45, 60, fw * 1.0, 170), (-fw * 1.0, 170), (-fw * 1.45, 60, -fw * 1.5, -200, 0, -206)])
        c.close_path()
        c.set_source(lg(-fw, -190, fw, 150, (0, mul(k, 1.3)), (.4, k), (1, mul(k, .55))))
        c.fill()
        return
    _back(c, w)
    if getattr(w, "cap", ""):
        k = w.capcol
        path(c, [(-fw * 1.12, -34), (-fw * 1.2, -190, fw * 1.2, -190, fw * 1.12, -34), (fw * .5, -12, -fw * .5, -12, -fw * 1.12, -34)])
        c.close_path()
        c.set_source(lg(-fw, -170, fw, -40, (0, mul(k, 1.4)), (.5, k), (1, mul(k, .6))))
        c.fill()


def torso(c, w, sh):
    _torso(c, replace(w, wear="tee") if w.wear in ("uniform", "rain", "kid") else w, sh)
    if w.wear == "uniform":         # โปโลพนักงานปั๊ม: ปกครีม แถบส้ม กระเป๋า ป้ายชื่อ
        for sx in (-1, 1):
            path(c, [(0, 196), (sx * 16, 150), (sx * 44, 134), (sx * 70, 178)])
            c.close_path()
            c.set_source(lg(0, 134, 0, 196, (0, hx("#fff4dc")), (1, hx("#d9c7a4"))))
            c.fill()
        c.save()
        c.rectangle(-sh * .955, 300, sh * 1.91, 30)
        c.set_source(lg(-sh, 0, sh, 0, (0, hx("#ff9a55")), (.5, hx("#ef7a35")), (1, hx("#a8481f"))))
        c.fill()
        c.restore()
        rr(c, 26, 222, 56, 58, 6, mul(w.cloth, .8))
        rr(c, 30, 216, 48, 20, 5, hx("#fff8e8"))
        for i in range(3):
            rr(c, 36 + i * 13, 223, 9, 6, 2, hx("#4a4048"))
        for k in range(2):
            ell(c, 0, 216 + k * 40, 5, 5, hx("#fff4dc"))
    elif w.wear == "rain":
        c.set_line_width(4)
        c.set_source_rgba(*mul(w.cloth, .5))
        c.move_to(6, 176)
        c.line_to(6, 486)
        c.stroke()
        for k in range(4):
            ell(c, -12, 214 + k * 72, 7, 7, mul(w.cloth, .42))
        c.set_line_width(9)
        for i, x in enumerate((-76, -48, 44, 82)):       # แสงเลื่อมพลาสติกเปียก
            c.set_source_rgba(1, 1, .95, .22 if i % 2 else .35)
            path(c, [(x, 200), (x - 10, 280, x + 10, 360, x - 4, 470)])
            c.stroke()
    elif w.wear == "kid":
        for sx in (-1, 1):
            path(c, [(0, 186), (sx * 30, 200, sx * 64, 192, sx * 58, 150), (sx * 40, 142, sx * 20, 150, 0, 172)])
            c.set_source_rgba(*hx("#ffffff"))
            c.fill()
    if getattr(w, "strap", ()):
        c.set_line_width(20)
        c.set_source_rgba(*w.strap)
        for sx in (-1, 1):
            c.move_to(sx * 62, 156)
            c.curve_to(sx * 70, 220, sx * 74, 280, sx * 90, 330)
            c.stroke()


def legs(c, w, feet, sh):
    if w.wear == "uniform":
        _legs(c, replace(w, wear="school", cloth=w.cloth), feet, sh)
        return
    if w.wear == "kid":
        _legs(c, replace(w, wear="tee"), feet, sh)
        path(c, [(-sh * .95, 470), (-sh, 540, -sh * 1.3, 590, -sh * 1.36, 640), (-40, 664, 40, 664, sh * 1.36, 640), (sh * 1.3, 590, sh, 540, sh * .95, 470)])
    elif w.wear == "rain":
        _legs(c, replace(w, wear="tee"), feet, sh)
        path(c, [(-sh * .96, 470), (-sh, 560, -sh * 1.16, 660, -sh * 1.2, 740), (-40, 760, 40, 760, sh * 1.2, 740), (sh * 1.16, 660, sh, 560, sh * .96, 470)])
    else:
        _legs(c, w, feet, sh)
        return
    c.close_path()
    c.set_source(lg(-sh, 470, sh, 740, (0, mul(w.cloth, 1.12)), (.5, w.cloth), (1, mul(w.cloth, .55))))
    c.fill()


H.hair_front, H.hair_back, C.torso, C.legs, C.back_head = hair_front, hair_back, torso, legs, back_head
_b = dict(iris=hx("#6b4228"), cut="short")
TA = Man(skin=hx("#d59a72"), hair=hx("#241f29"), wear="uniform", cloth=hx("#2c5f8a"), beard=.2, cap="front", capcol=hx("#2c5f8a"), **_b)
TA0 = replace(TA, cap="")
UNCLE = Man(skin=hx("#cdd3d6"), hair=hx("#c9cdd4"), wear="rain", cloth=hx("#d9b64a"), age=.95, stache=True, ghost=True, mood="smile", hood="down",
            iris=hx("#6f8791"), cut="short", wide=1.02)
SHADE = replace(UNCLE, hood="up", mood="calm")
LIVE = replace(UNCLE, ghost=False, skin=hx("#cf9468"), iris=hx("#5a3c28"))       # ตอนยังมีชีวิต (ภาพย้อน)
GIRL = Man(skin=hx("#efbf9b"), hair=hx("#33262b"), iris=hx("#7a4a2c"), cut="bob", wear="kid", cloth=hx("#f4a3b5"), fem=True, mood="smile", bows=True,
           lip=hx("#d0675f"), strap=hx("#8a5cc0"))
BEER = Man(skin=hx("#c98c62"), hair=hx("#2e2426"), wear="vest", cloth=hx("#e0a93a"), wide=1.07, mood="smile", glasses=True, beard=.75, **_b)
WIN = Man(skin=hx("#b97c55"), hair=hx("#2a2326"), wear="vest", cloth=hx("#ee7430"), stache=True, age=.6, mood="calm", **_b)


_top = C.top


def top(g, w, x, y, sc, rot, t, **k):       # noqa: F811
    """มุมสูง + หมวก"""
    import math
    _top(g, w, x, y, sc, rot, t, **k)
    if getattr(w, "cap", ""):
        ti = k.get("tint", (1, 1, 1))
        b = tuple(w.capcol[i] * ti[i] for i in range(3)) + (1,)
        c = g.c
        c.save()
        c.translate(x, y)
        c.scale(sc, sc)
        c.rotate(math.radians(rot))
        path(c, [(-54, 24), (-50, 92, 50, 92, 54, 24)])
        c.close_path()
        c.set_source(lg(0, 30, 0, 84, (0, mul(b, .6)), (1, mul(b, 1.15))))
        c.fill()
        ell(c, 0, -2, 63, 62, rg(-18, -22, 6, 84, (0, mul(b, 1.6)), (.6, b), (1, mul(b, .6))))
        c.set_source_rgba(*mul(b, .6))
        c.set_line_width(2.5)
        for q in range(3):
            c.save()
            c.rotate(q * math.pi / 3)
            c.move_to(0, -60)
            c.line_to(0, 60)
            c.stroke()
            c.restore()
        ell(c, 0, -2, 7, 7, mul(b, 1.5))
        c.restore()


def arm_over(g, w, s, e, h, sc, kind="rest", ang=0.0, side=1, tint=(1, 1, 1), warm=(1, .75, .45), cool=(.35, .7, 1)):
    """แขนข้างเดียววาดทับคนอื่น (โอบไหล่/กอด) พิกัดจอ: ไหล่ ศอก ข้อมือ"""
    def draw(c):
        L = lambda p: (p[0] / sc, p[1] / sc)
        c.scale(sc, sc)
        pts = C.arm_line(L(s), L(e), L(h))
        C.arm_shape(c, pts, 0, 1, lambda u: 58 - 12 * u - 14 * u * u, w.skin)
        k = C.SLEEVE[w.wear]
        C.arm_shape(c, pts, 0, .5 * min(k, 1.95), lambda u: 70 - 12 * u, w.cloth)
        C.hand(c, h[0] / sc, h[1] / sc, ang, kind, w.skin, side)
    C._paint(g, draw, warm, cool, tint, 1, 1, None)
