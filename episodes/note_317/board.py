"""ภาพตัวอย่าง 6 ฉาก: ตัวละครแบบ C + โทนตามอารมณ์ + HUD เกม (คืนที่ / ของที่พบ)"""
import os, sys, math
from dataclasses import replace
import numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(HERE, "..", "order_317", "design")); sys.path.insert(0, os.path.join(ROOT, "src"))
from PIL import Image, ImageDraw, ImageFont
import heads as H, places as P
from heads import hx, lg, rg, mul
W, HH = 1920, 1080
C = H.STY["C"]; K = H.CAST
OAT = K["oat"]; DAENG = K["daeng"]; NUAN = K["nuan"]; FON = replace(K["pun"], cloth=hx("#f3c6cf"))
KANIT = ROOT + "/assets/fonts/Kanit-%s.ttf"
fnt = lambda s, b="SemiBold": ImageFont.truetype(KANIT % b if os.path.exists(KANIT % b) else KANIT % "Bold", s)


def corridor(L, door, glow, fire=0):
    """ทางเดินชั้นห้า มุมลึก ประตู 507 ขวา"""
    s, c = P.surf(); w = hx(L["wall"]); vx, vy = 820, 470
    P.rect(c, 0, 0, W, HH, mul(w, .5))
    x0, x1, y0, y1 = 690, 950, 370, 610
    P.poly(c, [(0, 0), (W, 0), (x1, y0), (x0, y0)], lg(0, 0, 0, y0, (0, mul(w, .9)), (1, mul(w, .35))))
    P.poly(c, [(0, HH), (W, HH), (x1, y1), (x0, y1)], lg(0, y1, 0, HH, (0, mul(w, .5)), (1, mul(w, 1.3))))
    P.poly(c, [(0, 0), (x0, y0), (x0, y1), (0, HH)], lg(0, 0, x0, 0, (0, mul(w, 1.9)), (1, mul(w, .6))))
    P.poly(c, [(W, 0), (x1, y0), (x1, y1), (W, HH)], lg(x1, 0, W, 0, (0, mul(w, .6)), (1, mul(w, 1.7))))
    P.rect(c, x0, y0, x1 - x0, y1 - y0, mul(w, .45))
    P.rect(c, 770, 430, 100, 180, hx(glow, .5))
    f = lambda d: (x0 - d * x0, y0 - d * y0, y1 + d * (HH - y1))         # ผนังซ้ายที่ระยะ d (0 ไกล 1 ใกล้)
    g = lambda d: (x1 + d * (W - x1), y0 - d * y0, y1 + d * (HH - y1))
    def dr(fn, a, b, col, tp=.24):
        xa, ta, ba = fn(a); xb, tb, bb = fn(b)
        P.poly(c, [(xa, ta + (ba - ta) * tp), (xb, tb + (bb - tb) * tp), (xb, bb), (xa, ba)], col)
    for a, b in ((.04, .1), (.17, .28), (.42, .66)):
        dr(f, a - .012, b + .015, mul(w, 1.9), .215); dr(f, a, b, mul(w, .28))
    for a, b in ((.03, .08), (.13, .22)):
        dr(g, a - .01, b + .012, mul(w, 1.9), .215); dr(g, a, b, mul(w, .28))
    dr(g, .33, .74, hx("#8a5a3c"), .2); dr(g, .37, .69, lg(1300, 0, 1650, 0, (0, hx(door)), (1, mul(hx(door), .7))))
    r = np.random.default_rng(3)
    for _ in range(60):
        x, y, q = r.uniform(0, W), r.uniform(0, 420), r.uniform(60, 220); P.rect(c, 0, 0, W, HH, rg(x, y, 0, q, (0, (.02, .01, .03, .22)), (1, (.02, .01, .03, 0))))
    p = P.arr(s)[..., :3]
    lights = [(1480, 560, 620, glow, .55), (820, 520, 320, glow, .4)]
    if fire: lights += [(300, 900, 700, "#ff5a1e", .6), (1000, 950, 700, "#ff8a2a", .5)]
    return P.finish(p, L, lights, 4, None)


def put(p, who, x, y, sc, flip=False, warm=(1, .75, .45), cool=(.35, .7, 1), grade=(1, 1, 1), k=1, fade=0):
    a = H.render(C, who, sc, W, HH, x, y, rim=(warm, (-6, -3)), rim2=(cool, (6, -2)))
    if flip: a = np.roll(a[:, ::-1], 0, 1)
    if fade:   # ช่วงล่างสลายเป็นหมอก
        a = a * np.clip((y + 400 * sc - np.arange(HH)) / (260 * sc), 0, 1)[:, None, None] ** .8
    a = np.clip(a, 0, 1).copy(); a[..., :3] *= np.array(grade, np.float32); a *= k
    return P.over(p, a)


def hud(im, night, found, sub, note=None, ny=150, nx=1010):
    d = ImageDraw.Draw(im, "RGBA")
    d.text((60, 44), "โกสป่ะ", font=fnt(40, "Bold"), fill="white", stroke_width=3, stroke_fill=(0, 0, 0, 200))
    x0 = 1390
    d.rounded_rectangle((x0, 34, 1870, 124), 22, fill=(8, 10, 18, 190), outline=(255, 255, 255, 60), width=2)
    d.text((x0 + 26, 79), f"คืนที่ {night}", font=fnt(38, "Bold"), fill=(255, 210, 120), anchor="lm")
    for i in range(7):
        q = x0 + 190 + i * 40; on = i < found
        d.rounded_rectangle((q, 63, q + 30, 95), 7, fill=(255, 190, 80, 255) if on else (255, 255, 255, 30), outline=(255, 255, 255, 110), width=2)
    if note:
        f = fnt(46); w = max(d.textlength(t, font=f) for t in note) + 96
        d.rounded_rectangle((nx, ny, nx + w, ny + 100 + 66 * len(note)), 26, fill=(250, 248, 240, 245), outline=(31, 158, 90, 255), width=5)
        d.text((nx + 44, ny + 44), "หมายเหตุถึงไรเดอร์", font=fnt(28), fill=(31, 130, 78), anchor="lm")
        for i, t in enumerate(note): d.text((nx + 44, ny + 104 + 66 * i), t, font=f, fill=(24, 24, 30), anchor="lm")
    d.text((W / 2, 985), sub, font=fnt(52), fill="white", anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0, 235))
    return im


L1, L2, L3 = (P.LOOK[i] for i in (1, 2, 3))
LF = dict(L3, wall="#5a2418", fog="#ff7a30", rain=0)
LH = dict(L2, wall="#28434e")
LW = dict(L3, wall="#6a4638")
soft = lambda p, r=9: P.blur(p, r)


def frames():
    p = put(put(soft(P.stall(L3)), DAENG, 1330, 470, 1.52), OAT, 600, 490, 1.52)
    yield "1", p, (1, 0, "จุดพักของผม คือร้านข้าวต้มโต้รุ่งของป้าแดง"), {}
    p = put(soft(P.flat(L1, False), 7), replace(OAT, mood="worry"), 520, 500, 1.5, grade=(.86, .84, 1.02), warm=(1, .4, .7))
    yield "2", p, (2, 1, "ผมขำ... ตึกนี้ไม่มีไฟฟ้ามาสิบปีแล้ว"), dict(note=["ยังไม่ถึงเวลา", "อย่าเข้าลิฟต์"], ny=330)
    p = put(corridor(LH, "#bfeee6", "#9fe0dc"), NUAN, 1490, 440, 1.1, k=.95, fade=1)
    yield "3", p, (1, 0, "มือผู้หญิงยื่นออกมารับถุง... ขาว และเย็นเฉียบ"), {}
    p = put(corridor(LF, "#ff9a3c", "#ff8a2a", 1), replace(OAT, mood="worry"), 760, 470, 1.55, warm=(1, .5, .15), cool=(1, .65, .2), grade=(1, .8, .68))
    yield "4", p, (5, 4, "คืนไฟไหม้กลับมาทั้งคืน"), {}
    p = put(soft(P.stall(L2)), replace(OAT, mood="sad"), 520, 490, 1.5, grade=(.9, .96, 1.02))
    yield "5", p, (7, 6, "ทั้งโลกนี้... มีคนเดียวที่เรียกผมแบบนั้น"), dict(note=["ด้วยความคิดถึง", "กินข้าวหรือยัง ไอ้ลูกหมา"], ny=330, nx=980)
    p = corridor(LW, "#ffe6a8", "#ffcf7a")
    p = put(p, replace(NUAN, skin=hx("#efc9ae"), mood="smile", ghost=False), 1430, 440, 1.15, fade=1); p = put(p, FON, 700, 520, 1.45)
    yield "6", p, (7, 7, "\"โตขนาดนี้แล้วเหรอลูก... กินข้าวก่อนนะ\""), {}


if __name__ == "__main__":
    out = os.path.join(ROOT, "output", "note_317_design"); os.makedirs(out, exist_ok=True)
    S = Image.new("RGB", (1600, 1350))
    for i, (n, p, a, k) in enumerate(frames()):
        im = hud(Image.fromarray((np.clip(p, 0, 1) * 255).astype(np.uint8)), *a, **k); im.save(f"{out}/scene_{n}.jpg", quality=92)
        S.paste(im.resize((800, 450)), (i % 2 * 800, i // 2 * 450))
    os.makedirs(ROOT + "/build/note_317", exist_ok=True); S.save(ROOT + "/build/note_317/board.png")
