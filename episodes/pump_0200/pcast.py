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
    # โครงหน้าเฉพาะตัว (เจ้าของช่องติ: ห้ามหน้าซ้ำกัน)
    jaw: float = 0.0     # กว้างกราม 0 = ปกติ (.4 แหลม .85 เหลี่ยม)
    chin: float = 0.0    # คางยาว/สั้น px
    eyes: float = 1.0    # ขนาดตา
    eyeh: float = 1.0    # ตาเปิดสูง (.6 = ตาตี่)
    gap: float = 0.0     # ระยะห่างตา
    slant: float = 0.0   # หางตาชี้ขึ้น (+) ตก (-) องศา
    nosek: float = 1.0
    brow: float = 0.0    # คิ้วหนา px
    mole: bool = False
    fat: float = 0.0     # แก้มยุ้ย/เหนียง


C.SLEEVE.update(uniform=.95, rain=1.95, kid=.8)
_hair_front, _hair_back, _torso, _legs, _back = H.hair_front, H.hair_back, C.torso, C.legs, C.back_head


def crew(c, w, fw):
    """สกินเฮด/ทรงสั้นเกรียน แนวผมเถิกตัว M"""
    h = w.hair
    path(c, [(-fw * 1.04, 2), (-fw * 1.14, -84, -fw * .86, -147, 0, -148), (fw * .86, -147, fw * 1.14, -84, fw * 1.04, 2),
             (fw * .98, -30, fw * .9, -62, fw * .8, -74), (fw * .6, -104, fw * .42, -96, fw * .3, -80), (fw * .1, -88, -fw * .1, -88, -fw * .3, -80),
             (-fw * .42, -96, -fw * .6, -104, -fw * .8, -74), (-fw * .9, -62, -fw * .98, -30, -fw * 1.04, 2)])
    c.close_path()
    c.set_source(lg(0, -148, 0, -50, (0, mul(h, 1.9)), (.5, h), (1, mul(h, .8, (1.1, 1, 1)))))
    c.fill()
    c.set_line_width(1.6)
    c.set_source_rgba(*mul(h, 2.1)[:3], .5)
    for i in range(-9, 10):
        for q in range(3):
            x, y = i * fw * .095 + q * 3, -138 + q * 15 + abs(i) * (1.6 + q * .5)
            c.move_to(x, y)
            c.line_to(x + i * .6, y - 7)
            c.stroke()


def curly(c, w, fw):
    """ผมหยิกฟูเป็นลอน"""
    import math
    h = w.hair
    P = [(math.cos(a) * fw * 1.02, -58 + math.sin(a) * 98, 33) for a in [math.pi * (1.0 + i / 9) for i in range(10)]]
    P += [(x * fw, y, 30) for x, y in ((-.72, -100), (-.36, -122), (0, -130), (.36, -122), (.72, -100), (-.5, -84), (-.17, -92), (.17, -90), (.5, -84), (-.86, -66), (.86, -66))]
    for i, (x, y, r) in enumerate(P):
        ell(c, x, y, r, r, rg(x - 9, y - 11, 2, r * 1.15, (0, mul(h, 2.0)), (.5, mul(h, 1.1)), (1, mul(h, .62))))
        c.set_line_width(2)
        c.set_source_rgba(*mul(h, 2.3)[:3], .45)
        c.arc(x, y, r * .55, 3.4 + i, 5.6 + i)
        c.stroke()


def balding(c, w, fw):
    """หัวล้านกลาง เหลือผมขาวข้างหู"""
    h = w.hair
    ell(c, -fw * .25, -98, 30, 11, (1, 1, 1, .16))
    for sx in (-1, 1):
        path(c, [(sx * fw * .8, -92), (sx * fw * 1.2, -96, sx * fw * 1.3, -30, sx * fw * 1.16, 22), (sx * fw * 1.1, 34), (sx * fw * 1.0, 18), (sx * fw * .97, -30, sx * fw * .93, -66, sx * fw * .8, -92)])
        c.close_path()
        c.set_source(lg(0, -96, 0, 34, (0, mul(h, 1.1)), (.5, h), (1, mul(h, .72))))
        c.fill()
        c.set_line_width(1.8)
        c.set_source_rgba(*mul(h, .68)[:3], .7)
        for q in range(4):
            path(c, [(sx * fw * (.86 + q * .05), -86 + q * 6), (sx * fw * (1.02 + q * .05), -70, sx * fw * (1.06 + q * .05), -30, sx * fw * (1.0 + q * .045), 16)])
            c.stroke()


CUTS = {"crew": crew, "curly": curly, "bald": balding}
_head, _eye = H.head, H.eye


def head(c, st, w):
    if isinstance(w, Man):
        st = replace(st, jaw=w.jaw or st.jaw, chin=st.chin + w.chin, nose=st.nose * w.nosek, eye=st.eye * w.eyes)
        if w.fat:                                   # เหนียง + แก้ม
            fw = st.face_w * w.wide
            path(c, [(-fw * .8, 62), (-fw * .74, st.chin + 22, fw * .74, st.chin + 22, fw * .8, 62)])
            c.set_source_rgba(*mul(w.skin, .82, (1, .95, .93)))
            c.fill()
    _head(c, st, w)


def eye(c, sx, st, w):
    import math
    if not isinstance(w, Man):
        return _eye(c, sx, st, w)
    ex, ey = sx * st.face_w * .46 + w.turn * 20, 8
    c.save()
    c.translate(ex + sx * w.gap, ey)
    c.rotate(math.radians(-sx * w.slant))
    c.scale(1, w.eyeh)
    c.translate(-ex, -ey)
    _eye(c, sx, st, w)
    c.restore()
    if w.brow:
        q = {"sad": -9, "worry": -7, "smile": 0, "shock": -5}.get(w.mood, 2)
        y = ey - (17 * st.eye * 2.15 + 8) * (.5 + .5 * w.eyeh)
        c.save()
        c.translate(ex + sx * w.gap, y)
        c.scale(sx, 1)
        path(c, [(-25, q + 5), (-6, -7 + q * .4, 14, -9, 31, 4), (16, w.brow - 7, -4, w.brow - 4 + q * .4, -25, w.brow + q + 3)])
        c.set_source_rgba(*mul(w.hair, 1.0 if w.age < .8 else 1.12))
        c.fill()
        c.restore()
    if w.mole and sx > 0:
        ell(c, 30 + w.turn * 18, 74, 3.4, 3.4, hx("#4a2a24"))


H.head, H.eye = head, eye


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
    if w.cut in CUTS:
        CUTS[w.cut](c, w, fw)
    else:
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
    if w.cut not in CUTS:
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
    _back(c, replace(w, cut="short") if w.cut in CUTS else w)
    if w.cut == "curly":
        curly(c, w, fw)
        for i in range(7):
            for q in range(3):
                x, y = (i - 3) * fw * .3, -40 + q * 42
                ell(c, x, y, 30, 30, rg(x - 9, y - 11, 2, 34, (0, mul(w.hair, 1.8)), (.5, w.hair), (1, mul(w.hair, .62))))
    if getattr(w, "cap", ""):
        k = w.capcol
        path(c, [(-fw * 1.12, -34), (-fw * 1.2, -190, fw * 1.2, -190, fw * 1.12, -34), (fw * .5, -12, -fw * .5, -12, -fw * 1.12, -34)])
        c.close_path()
        c.set_source(lg(-fw, -170, fw, -40, (0, mul(k, 1.4)), (.5, k), (1, mul(k, .6))))
        c.fill()


class Sit(tuple):
    """ท่านั่งเฉียง 3/4: d = ทิศที่หันเข่า (1 ขวา, -1 ซ้าย) · floor=True นั่งพื้นชันเข่า (ก้นอยู่ y=512 ของตัว)
    เก้าอี้: เบาะ y=512 พื้น y=SIT_Y -> ใช้เป็น feet=Sit.at(d)"""
    @classmethod
    def at(cls, d=1, floor=False):
        o = cls(((0, 512 if floor else SIT_Y),) * 2)
        o.d, o.floor = d, floor
        return o


SIT_Y = 706
_seat = []


def sit_legs(c, w, f, sh):
    d = f.d
    pant = {"vest": hx("#46506e"), "uniform": hx("#40507c")}.get(w.wear, hx("#5a4c42"))
    for near in (0, 1):             # ขาไกลก่อน ขาใกล้ทับ
        q = pant if near else mul(pant, .74)
        hx_ = d * (-44 if near else 40)
        if f.floor:
            hip, kn, ft = (hx_, 474), (hx_ + d * 132, 366 if near else 352), (hx_ + d * (178 if near else 196), 486)
        else:
            hip, kn, ft = (hx_, 474), (hx_ + d * 138, 494 if near else 482), (hx_ + d * (134 if near else 160), 676 if near else 662)
        limb(c, hip, kn, 98 if near else 90, 82 if near else 76, q)
        limb(c, kn, ft, 80 if near else 74, 58, q)
        x, y = ft[0], ft[1] + 6    # รองเท้าหันตามเข่า ส้นอยู่ใต้หน้าแข้ง
        path(c, [(x - d * 34, y - 12), (x - d * 42, y + 26), (x + d * 78, y + 26), (x + d * 80, y + 2, x + d * 44, y - 6, x + d * 30, y - 16)])
        c.close_path()
        c.set_source(lg(0, y - 16, 0, y + 26, (0, hx("#f2ece4" if near else "#c9c2be")), (1, hx("#9c94a0"))))
        c.fill()


def torso(c, w, sh):
    _torso_all(c, w, sh)
    if _seat:                       # ต้นขาอยู่หน้าชายเสื้อ
        sit_legs(c, w, _seat.pop(), sh)


def _torso_all(c, w, sh):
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
    if isinstance(feet, Sit):
        _seat[:] = [feet]
        return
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
UNCLE = Man(skin=hx("#cdd3d6"), hair=hx("#d5d9de"), wear="rain", cloth=hx("#d9b64a"), age=.95, stache=True, ghost=True, mood="smile", hood="down",
            iris=hx("#6f8791"), cut="bald", wide=.97, jaw=.5, chin=9, eyes=.86, eyeh=.8, slant=-7, nosek=1.5, brow=13)
SHADE = replace(UNCLE, hood="up", mood="calm")
LIVE = replace(UNCLE, ghost=False, skin=hx("#cf9468"), iris=hx("#5a3c28"))       # ตอนยังมีชีวิต (ภาพย้อน)
GIRL = Man(skin=hx("#efbf9b"), hair=hx("#33262b"), iris=hx("#7a4a2c"), cut="bob", wear="kid", cloth=hx("#f4a3b5"), fem=True, mood="smile", bows=True,
           lip=hx("#d0675f"), strap=hx("#8a5cc0"))
BEER = Man(skin=hx("#d9a27a"), hair=hx("#3a2620"), wear="tee", cloth=hx("#d8574a"), wide=1.17, mood="smile", glasses=True, beard=.85, iris=hx("#4a3020"),
           cut="curly", jaw=.8, chin=-7, eyes=.84, eyeh=.88, nosek=1.35, brow=9, fat=1)
WIN = Man(skin=hx("#a56a45"), hair=hx("#1d191c"), wear="vest", cloth=hx("#ee7430"), stache=True, age=.6, mood="calm", iris=hx("#3a261a"),
          cut="crew", wide=.9, jaw=.44, chin=13, eyes=.82, eyeh=.72, slant=3, nosek=1.25, brow=7, gap=-3)
CUST = Man(skin=hx("#f2c7a6"), hair=hx("#5a3324"), wear="dress", cloth=hx("#8d6bb8"), fem=True, mood="calm", iris=hx("#6a4022"), lip=hx("#c8404f"),
           cut="bun", wide=.93, jaw=.42, chin=3, eyes=1.0, eyeh=.86, slant=8, nosek=.75, mole=True)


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
        C.arm(c, L(s), L(e), L(h), w.skin, w.cloth, C.SLEEVE[w.wear])
        C.hand(c, h[0] / sc, h[1] / sc, ang, kind, w.skin, side)
    C._paint(g, draw, warm, cool, tint, 1, 1, None)
