"""นักแสดงตอน pinto_2000 (สไตล์ C): ต้น ลุงชม แม่พร(ปัจจุบัน/สาว) ยายบัว(มีชีวิต/เงา) — หน้าไม่ซ้ำกัน"""
import math
import os
import sys
from dataclasses import dataclass, replace

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pump_0200"))
import pcast as N  # noqa: E402
import cast as C  # noqa: E402
import heads as H  # noqa: E402
from cast import ell, limb, rr  # noqa: E402
from heads import hx, lg, mul, path, rg  # noqa: E402

fig, ots, Sit = N.fig, N.ots, N.Sit


@dataclass
class Act(N.Man):
    clip: bool = False      # กิ๊บดอกแก้ว
    phones: bool = False    # หูฟังคล้องคอ
    gcap: bool = False      # หมวก รปภ.
    grey: float = 0.0       # ปอยผมหงอก


C.SLEEVE.update(guard=1.0, check=1.55, blouse=1.25)


def flower(c, x, y, r, wilt=0.0, rot=0.0):
    """ดอกแก้ว 5 กลีบขาว เกสรเหลือง (wilt = เหี่ยว)"""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    a = tuple(1 + (q - 1) * wilt for q in (.72, .6, .42))
    for i in range(5):
        c.save()
        c.rotate(i * 1.2566)
        c.scale(1 - .35 * wilt, 1 - .22 * wilt)
        path(c, [(0, 0), (-r * .52, -r * .4, -r * .4, -r * 1.02, 0, -r * 1.06), (r * .4, -r * 1.02, r * .52, -r * .4, 0, 0)])
        c.set_source(rg(0, -r * .2, 0, r * 1.1, (0, (.93 * a[0], .97 * a[1], .82 * a[2], 1)), (.5, (*a, 1)), (1, (.9 * a[0], .93 * a[1], .95 * a[2], 1))))
        c.fill()
        c.restore()
    for i in range(6):
        b = i * 1.047 + .3
        ell(c, r * .24 * math.cos(b), r * .24 * math.sin(b), r * .085, r * .085, hx("#e8b93e" if wilt < .5 else "#8a6a34"))
    ell(c, 0, 0, r * .13, r * .13, hx("#c9d27a"))
    c.restore()


def messy(c, w, fw):
    """ผมยุ่งชี้ฟู"""
    h, hi = w.hair, mul(w.hair, 1.9)
    path(c, [(-fw * 1.06, 14), (-fw * 1.3, -70, -fw * 1.02, -160, 0, -166), (fw * 1.02, -160, fw * 1.3, -70, fw * 1.06, 14),
             (fw * .98, -30, fw * .8, -66, fw * .5, -78), (-fw * .4, -84, -fw * .9, -60, -fw * 1.06, 14)])
    c.close_path()
    c.set_source(lg(0, -166, 0, 0, (0, mul(h, 1.1)), (.35, hi), (.6, h), (1, mul(h, .8))))
    c.fill()
    for x0, y0, x1, y1, wd, b in ((-40, -140, -fw * 1.36, -122, 46, 22), (-30, -146, -fw * .8, -206, 48, 22), (0, -150, -fw * .2, -222, 50, 16), (20, -146, fw * .42, -214, 50, -14),
                                  (36, -140, fw * 1.02, -188, 48, -20), (46, -130, fw * 1.38, -104, 44, -20),
                                  (-30, -140, -fw * 1.14, -8, 50, -22), (-22, -146, -fw * .7, -34, 50, -14), (-6, -148, -fw * .3, -30, 46, -10), (10, -148, fw * .06, -48, 44, 8),
                                  (30, -148, fw * .52, -30, 46, 14), (44, -144, fw * .9, -24, 48, 20), (46, -140, fw * 1.18, 2, 42, 24)):
        H.lock(c, x0, y0, x1, y1, wd, b, h, hi, 0)


N.CUTS["messy"] = messy
_front, _torso, _back = H.hair_front, N._torso_all, C.back_head


def gcap(c, w, back=False):
    fw, k = 106 * w.wide, hx("#33456a")
    path(c, [(-fw * 1.1, -66), (-fw * 1.36, -120, -fw * 1.3, -176, -fw * .8, -186), (-fw * .3, -206, fw * .3, -206, fw * .8, -186), (fw * 1.3, -176, fw * 1.36, -120, fw * 1.1, -66)])
    c.close_path()
    c.set_source(lg(-fw, -200, fw, -60, (0, mul(k, 1.5)), (.5, k), (1, mul(k, .55))))
    c.fill()
    path(c, [(-fw * 1.1, -96), (-fw * .5, -118, fw * .5, -118, fw * 1.1, -96), (fw * 1.08, -60), (fw * .5, -84, -fw * .5, -84, -fw * 1.08, -60)])
    c.close_path()
    c.set_source_rgba(*mul(k, .42))
    c.fill()
    if not back:
        path(c, [(-fw * .96, -70), (-fw * .5, -96, fw * .5, -96, fw * .96, -70), (fw * .66, -40, -fw * .66, -40, -fw * .96, -70)])
        c.close_path()
        c.set_source(lg(0, -92, 0, -44, (0, hx("#4a5468")), (.5, hx("#1c2230")), (1, hx("#0e121c"))))
        c.fill()
        x = w.turn * 14
        path(c, [(x, -170), (x + 24, -160, x + 26, -140, x, -120), (x - 26, -140, x - 24, -160, x, -170)])
        c.set_source(lg(0, -170, 0, -120, (0, hx("#ffe39a")), (1, hx("#b98a34"))))
        c.fill()


def hair_front(c, st, w):
    _front(c, st, w)
    fw = st.face_w * w.wide
    if getattr(w, "grey", 0):
        c.set_source_rgba(.86, .84, .84, w.grey)
        c.set_line_width(4)
        for sx in (-1, 1):
            for q in range(2):
                path(c, [(sx * (12 + q * 10), -146 + q * 5), (sx * fw * (.8 + .1 * q), -140, sx * fw * 1.08, -60, sx * fw * (1.04 + .05 * q), 30)])
                c.stroke()
    if getattr(w, "clip", False):
        for q in ((-.3, .34), (.32, .28), (0, 0)):
            flower(c, fw * (.86 + q[0] * .3), -92 + q[1] * 74, 27 if q[0] == 0 else 17, 0, q[0] * 3)
    if getattr(w, "gcap", False):
        gcap(c, w)


def back_head(c, w):
    _back(c, w)
    if getattr(w, "gcap", False):
        gcap(c, w, True)
    if getattr(w, "clip", False):
        flower(c, 88 * w.wide, -80, 24)


def torso_all(c, w, sh):
    _torso(c, w, sh)
    if w.wear == "guard":           # เสื้อยามหลวม: ปกตั้ง อินทรธนู กระเป๋าสองข้าง ป้าย
        k = w.cloth
        c.set_source_rgba(*mul(k, .5))
        c.set_line_width(3)
        c.move_to(0, 170)
        c.line_to(2, 486)
        c.stroke()
        for sx in (-1, 1):
            path(c, [(0, 194), (sx * 14, 150), (sx * 46, 132), (sx * 74, 184)])
            c.close_path()
            c.set_source_rgba(*mul(k, 1.22))
            c.fill()
            rr(c, sx * 62 - 29, 236, 58, 64, 7, mul(k, .84))
            rr(c, sx * 62 - 31, 232, 62, 20, 6, mul(k, 1.12))
            path(c, [(sx * sh * .5, 156), (sx * sh * .9, 172), (sx * sh * .88, 196), (sx * sh * .5, 178)])
            c.close_path()
            c.set_source_rgba(*hx("#2b3a5c"))
            c.fill()
            path(c, [(sx * sh * .96, 330), (sx * sh * 1.12, 400, sx * sh * 1.08, 470, sx * sh * .9, 488), (sx * sh * .8, 420), (sx * sh * .96, 330)])
            c.set_source_rgba(*mul(k, .8))
            c.fill()
        for i in range(4):
            ell(c, 1, 214 + i * 62, 5, 5, hx("#e8dcb8"))
        rr(c, 32, 212, 60, 15, 4, hx("#f4ecd4"))
        rr(c, -sh * .96, 466, sh * 1.92, 22, 4, hx("#2a221e"))
        rr(c, -18, 464, 36, 26, 5, hx("#c9a65a"))
    elif w.wear == "check":         # ผ้ากันเปื้อนลายตาราง
        path(c, [(-66, 226), (-30, 238, 30, 238, 66, 226), (sh * .9, 330, sh * .9, 400, sh * .92, 490), (-sh * .92, 490), (-sh * .9, 400, -sh * .9, 330, -66, 226)])
        c.close_path()
        p = c.copy_path()
        c.set_source_rgba(*hx("#f6efe0"))
        c.fill()
        c.save()
        c.append_path(p)
        c.clip()
        checks(c, -120, 220, 240, 280)
        c.set_source(lg(-sh, 0, sh, 0, (0, (1, 1, 1, .1)), (1, (.1, .02, .1, .32))))
        c.paint()
        c.restore()
        c.set_source_rgba(*hx("#c8584a"))
        c.set_line_width(11)
        for sx in (-1, 1):
            c.move_to(sx * 60, 230)
            c.line_to(sx * 42, 144)
            c.stroke()
    elif w.wear == "blouse":
        for sx in (-1, 1):
            path(c, [(0, 200), (sx * 14, 156, sx * 40, 136, sx * 54, 140), (sx * 84, 160, sx * 62, 206, 0, 200)])
            c.set_source_rgba(*mul(w.cloth, 1.18))
            c.fill()
        r = [(-60, 260), (44, 244), (-20, 320), (70, 340), (-76, 390), (10, 410), (62, 446), (-38, 462)]
        for i, (x, y) in enumerate(r):
            for q in range(4):
                ell(c, x + 7 * math.cos(q * 1.57 + i), y + 7 * math.sin(q * 1.57 + i), 5, 5, (1, 1, .96, .5))
    if getattr(w, "phones", False):     # หูฟังคล้องคอ
        for col, wd in ((hx("#14161c"), 19), (hx("#4c5262"), 7)):
            path(c, [(-64, 178), (-86, 118, -30, 122, 0, 126), (30, 122, 86, 118, 64, 178)])
            c.set_source_rgba(*col)
            c.set_line_width(wd)
            c.stroke()
        for sx in (-1, 1):
            c.save()
            c.translate(sx * 60, 200)
            c.rotate(sx * .32)
            rr(c, -25, -32, 50, 66, 22, lg(-25, 0, 25, 0, (0, hx("#565d70")), (1, hx("#1a1d26"))))
            rr(c, -15, -20, 30, 42, 14, hx("#e8743b"))
            c.restore()


def checks(c, x, y, w, h, s=26, col="#c8584a"):
    k = hx(col)
    for i in range(int(w / s) + 1):
        if i % 2 == 0:
            c.rectangle(x + i * s, y, s, h)
            c.set_source_rgba(*k[:3], .5)
            c.fill()
    for j in range(int(h / s) + 1):
        if j % 2 == 0:
            c.rectangle(x, y + j * s, w, s)
            c.set_source_rgba(*k[:3], .5)
            c.fill()


H.hair_front, N._torso_all, C.back_head = hair_front, torso_all, back_head
_b = dict(iris=hx("#6b4228"))
TON = Act(skin=hx("#ecbd98"), hair=hx("#2b2430"), cut="messy", wear="tee", cloth=hx("#8d94a2"), phones=True, jaw=.5, chin=-2, eyes=1.04, slant=-3, brow=2, wide=.97, **_b)
CHOM = Act(skin=hx("#b97e55"), hair=hx("#b9b4b2"), cut="bald", wear="guard", cloth=hx("#7f93b8"), gcap=True, stache=True, age=.8, fat=1, wide=1.14, jaw=.84, chin=-8,
           eyes=.8, eyeh=.8, slant=-5, nosek=1.55, brow=9, gap=4, mood="smile", iris=hx("#3f2a1c"))
PORN = Act(skin=hx("#e3b08a"), hair=hx("#3b2c2c"), cut="bob", wear="blouse", cloth=hx("#d98a94"), fem=True, clip=True, grey=.5, age=.42, jaw=.6, chin=0, eyes=.92, eyeh=.86, slant=-6,
           nosek=.95, mole=True, wide=1.02, mood="smile", lip=hx("#bf5f56"), iris=hx("#5c3a22"))
PORN0 = replace(PORN, age=0.0, grey=0.0, cut="long", wear="school", cloth=hx("#f3efe8"), eyes=1.06, eyeh=.98, skin=hx("#eebd98"), wide=.95, lip=hx("#d0675f"))
YAI = Act(skin=hx("#cf9a74"), hair=hx("#d8d4d0"), cut="bun", wear="check", cloth=hx("#7d93a0"), fem=True, age=1.0, jaw=.52, chin=6, eyes=.78, eyeh=.62, slant=-11, nosek=1.2,
          brow=1, wide=1.0, mood="smile", lip=hx("#a85a50"), iris=hx("#4a3a30"))


def yai(g, x, y, k, t, view="back", tint=(.3, .34, .5), warm=(1, .55, .2), cool=(.3, .5, 1), hand=None, alpha=1.0, flip=False, kind="rest", cook=False, fade=None):
    """เงายายบัวหลังค่อม · จุดกำเนิด = พื้น สูง ~640 · view back/side(หันขวา) · hand = ตำแหน่งมือข้างใกล้"""
    cl, sk, hr_ = YAI.cloth, YAI.skin, YAI.hair
    b = 3 * math.sin(t * 1.5)

    def skirt(x0, x1, y0, u0, u1):
        path(c_[0], [(x0, y0), (x0 - 10, y0 + 120, u0, -160, u0, -34), ((u0 + u1) / 2, -14, (u0 + u1) / 2, -14, u1, -34), (u1, -160, x1 + 10, y0 + 120, x1, y0)])
        c_[0].close_path()
        c_[0].set_source(lg(u0, 0, u1, 0, (0, hx("#8a5a78")), (1, hx("#3c2440"))))
        c_[0].fill()
        for q in range(4):
            c_[0].set_source_rgba(1, .85, .6, .3)
            c_[0].set_line_width(3)
            c_[0].move_to(u0 + 4, -60 - q * 13)
            c_[0].line_to(u1 - 4, -60 - q * 13)
            c_[0].stroke()
    c_ = [None]

    def back(c):
        c.translate(x, y)
        c.scale(-k if flip else k, k)
        c_[0] = c
        for sx in (-1, 1):
            rr(c, sx * 42 - 28, -34, 56, 30, 12, mul(sk, .8))
        skirt(-98, 98, -300, -120, 120)
        m = 6 * math.sin(t * 6) if cook else 0
        for sx in (-1, 1):
            e = (sx * 158, -392 + b)
            tip = hand if hand and sx > 0 else (sx * (92 + (14 if cook else 0)) + (m if sx > 0 else 0), -330 + b)
            if hand and sx > 0:
                e = ((104 + tip[0]) / 2 + 14, (-470 + tip[1]) / 2 + 46)
            limb(c, e, tip, 44, 36, sk)
            limb(c, (sx * 104, -474 + b), e, 64, 56, mul(cl, 1 if sx < 0 else .8))
            if hand and sx > 0:
                C.hand(c, tip[0], tip[1], math.atan2(tip[1] - e[1], tip[0] - e[0]) - math.pi / 2, kind, sk, 1)
        ell(c, 0, -556 + b, 66, 68, rg(-20, -580, 6, 90, (0, mul(hr_, 1.2)), (1, mul(hr_, .6))))      # หัวจมหน้าหลังค่อม
        path(c, [(-92, -290), (-124, -380, -150, -470, -118, -510 + b), (-70, -556 + b, 70, -556 + b, 118, -510 + b), (150, -470, 124, -380, 92, -290)])
        c.close_path()
        c.set_source(rg(-20, -450, 20, 220, (0, mul(cl, 1.2)), (1, mul(cl, .55))))
        c.fill()
        ell(c, 4, -588 + b, 40, 34, rg(-8, -604, 4, 50, (0, mul(hr_, 1.3)), (1, mul(hr_, .7))))
        for sx in (-1, 1):                                       # ชายผ้ากันเปื้อน + โบว์
            c.save()
            path(c, [(sx * 96, -316), (sx * 66, -300), (sx * 84, -110), (sx * 122, -110)])
            c.close_path()
            c.set_source_rgba(*hx("#f0e6d4"))
            c.fill_preserve()
            c.clip()
            checks(c, -130, -320, 260, 220)
            c.restore()
            path(c, [(0, -306), (sx * 22, -336, sx * 54, -332, sx * 48, -306), (sx * 54, -282, sx * 22, -280, 0, -306)])
            c.set_source_rgba(*hx("#e2776a"))
            c.fill()
            limb(c, (0, -304), (sx * 22, -224), 12, 14, hx("#d0604f"))
        rr(c, -98, -316, 196, 16, 5, hx("#e2776a"))

    def side(c):
        c.translate(x, y)
        c.scale(-k if flip else k, k)
        c_[0] = c
        rr(c, -30, -32, 84, 28, 12, mul(sk, .8))
        skirt(-78, 66, -300, -96, 76)
        path(c, [(-84, -290), (-120, -380, -122, -500, -26, -540 + b), (50, -560 + b, 96, -500, 84, -440), (76, -380, 74, -330, 72, -290)])
        c.close_path()
        c.set_source(rg(-40, -470, 20, 230, (0, mul(cl, 1.25)), (1, mul(cl, .5))))
        c.fill()
        c.save()                                                 # ผ้ากันเปื้อน
        path(c, [(60, -450), (92, -400, 96, -200, 100, -110), (-14, -110), (-10, -240, 10, -330, 60, -450)])
        c.close_path()
        c.set_source_rgba(*hx("#f0e6d4"))
        c.fill_preserve()
        c.clip()
        checks(c, -30, -460, 150, 360)
        c.restore()
        ell(c, 104, -520 + b, 62, 68, rg(120, -540, 6, 96, (0, mul(sk, 1.1)), (1, mul(sk, .6))))
        path(c, [(158, -528 + b), (180, -512 + b, 184, -500 + b, 160, -498 + b)])                    # จมูก
        c.set_source_rgba(*mul(sk, .95))
        c.fill()
        path(c, [(140, -574 + b), (110, -606 + b, 30, -596 + b, 36, -520 + b), (40, -480 + b, 70, -470 + b, 84, -490 + b), (84, -540 + b, 110, -560 + b, 140, -574 + b)])
        c.set_source(lg(40, 0, 140, 0, (0, mul(hr_, .7)), (1, mul(hr_, 1.1))))
        c.fill()
        ell(c, 34, -568 + b, 34, 32, rg(26, -580, 4, 44, (0, mul(hr_, 1.3)), (1, mul(hr_, .7))))
        c.set_source_rgba(*mul(sk, .4))
        c.set_line_width(5)
        path(c, [(132, -528 + b), (138, -522 + b, 146, -522 + b, 150, -528 + b)])
        c.stroke()
        tip = hand or (70, -330)
        s = (6, -462 + b)
        e, tp = C.ik(s, tip, 120, 118, 1)
        limb(c, e, tp, 42, 34, sk)
        limb(c, s, e, 66, 54, mul(cl, 1.1))
        C.hand(c, tp[0], tp[1], math.atan2(tp[1] - e[1], tp[0] - e[0]) - math.pi / 2, kind, sk, 1)
    C._paint(g, back if view == "back" else side, warm, cool, tint, 1, alpha, fade, (x - 430 * k, y - 720 * k, 860 * k, 780 * k))
