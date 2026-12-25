"""สถานที่ใหม่ 3 โทน: วาดเป็นชั้น + bloom + เงาสะท้อนพื้นเปียก + หมอก (แคชเป็นฉากหลังได้ในคลิปจริง)"""
import math, os, sys
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from heads import hx, lg, rg, mul, mix
F = os.path.join(os.path.dirname(__file__), "..", "..", "..", "assets", "fonts")
W, H = 1920, 1080
LOOK = {
 1: dict(name="คืนฝนนีออน", sky=("#0b0f2a", "#2b1d55", "#7a2f6e"), wall="#26264a", warm="#ffb45e", neon=("#ff4f8b", "#38d6ff", "#ffd24a"), fog="#5a3f8c", rain=1, wet=.62, win=.4),
 2: dict(name="หมอกจันทร์", sky=("#071a26", "#12404f", "#4f8f92"), wall="#173540", warm="#ffd59a", neon=("#8fe6d8", "#bfe9ff", "#ffe0a8"), fog="#8fc3c4", rain=0, wet=.3, win=.18, moon=1),
 3: dict(name="ทองอุ่นภาพยนตร์", sky=("#1a1430", "#5a2f4a", "#e08a55"), wall="#3d2836", warm="#ffb04a", neon=("#ff7a45", "#ffc861", "#ff9f6b"), fog="#e6985f", rain=0, wet=.42, win=.55, lantern=1),
}


def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return s, cairo.Context(s)


def arr(s):
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data())[..., [2, 1, 0, 3]].astype(np.float32) / 255


def blur(a, r):
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).resize((W // 2, H // 2)).filter(ImageFilter.GaussianBlur(r / 2))
    return np.asarray(im.resize((W, H), Image.BICUBIC)).astype(np.float32) / 255


def over(p, a):
    return p * (1 - a[..., 3:]) + a[..., :3]


def rect(c, x, y, w, h, col):
    c.rectangle(x, y, w, h)
    c.set_source_rgba(*col) if isinstance(col, tuple) else c.set_source(col)
    c.fill()


def poly(c, pts, col):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
    c.set_source_rgba(*col) if isinstance(col, tuple) else c.set_source(col)
    c.fill()


def text(p, s, x, y, size, col, a=1.0):
    im = Image.new("L", (W, H)); ImageDraw.Draw(im).text((x, y), s, font=ImageFont.truetype(F + "/Kanit-Bold.ttf", size), fill=255, anchor="mm")
    m = np.asarray(im).astype(np.float32)[..., None] / 255 * a
    p[:] = p * (1 - m) + np.array(hx(col)[:3], np.float32) * m


def sky(c, L, y1=720, mx=1560, my=210):
    s = [hx(q) for q in L["sky"]]
    rect(c, 0, 0, W, H, lg(0, 0, 0, y1, (0, s[0]), (.55, s[1]), (1, s[2])))
    r = np.random.default_rng(3)
    for _ in range(140):
        c.set_source_rgba(1, 1, 1, r.uniform(.1, .7)); c.arc(r.uniform(0, W), r.uniform(0, 420), r.uniform(.6, 1.8), 0, 7); c.fill()
    if L.get("moon"):
        rect(c, 0, 0, W, H, rg(mx, my, 60, 620, (0, hx("#dff6ef", .55)), (.3, hx("#a5dbd6", .18)), (1, hx("#a5dbd6", 0))))
        c.set_source(rg(mx - 30, my - 30, 10, 120, (0, hx("#ffffff")), (1, hx("#dcefe6")))); c.arc(mx, my, 92, 0, 7); c.fill()
        for x, y, q in ((-35, -25, 17), (30, 30, 24), (20, -40, 10)):
            c.set_source_rgba(.6, .74, .74, .35); c.arc(mx + x, my + y, q, 0, 7); c.fill()


def cables(c):
    c.set_source_rgba(.02, .02, .05, .9)
    for i, (a, b, d) in enumerate(((60, 130, 90), (84, 146, 120), (110, 170, 100), (40, 210, 150), (150, 190, 70))):
        c.set_line_width(2 + i % 2 * 1.5); c.move_to(-20, a); c.curve_to(600, a + d, 1300, b + d, W + 20, b); c.stroke()


def finish(p, L, lights, seed=1, horizon=None):
    """สะท้อนพื้นเปียก -> หมอก -> bloom -> ฝน -> เกรด"""
    if horizon:
        hgt = H - horizon
        src = p[max(0, horizon - hgt):horizon][::-1]
        ref = np.zeros_like(p); ref[horizon:horizon + len(src)] = src
        yy = np.arange(H)[:, None]; sh = (5 * np.sin(yy / 7.) + 3 * np.sin(yy / 2.7)).astype(int)
        ref = ref[yy, np.clip(np.arange(W)[None] + sh, 0, W - 1)]
        ref = np.asarray(Image.fromarray((np.clip(ref, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5))) / 255.
        fall = np.clip(1 - (np.arange(H) - horizon) / hgt * .7, 0, 1)[:, None, None] * (np.arange(H) >= horizon)[:, None, None]
        rng = np.random.default_rng(9)
        n = np.asarray(Image.fromarray((rng.random((27, 60)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.
        p = p + ref * fall * L["wet"] * (.45 + .9 * n[..., None])
    rng = np.random.default_rng(seed)
    n = np.asarray(Image.fromarray((rng.random((7, 9)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.
    band = np.exp(-((np.arange(H) - 700) / 190.) ** 2)[:, None]
    m = (n * band * (.5 if L.get("moon") else .26))[..., None]
    p = p * (1 - m) + np.array(hx(L["fog"])[:3]) * m
    s, c = surf()
    for x, y, r, col, a in lights:
        rect(c, 0, 0, W, H, rg(x, y, 0, r, (0, hx(col, a)), (.35, hx(col, a * .3)), (1, hx(col, 0))))
    p = 1 - (1 - np.clip(p, 0, 1)) * (1 - np.clip(arr(s)[..., :3], 0, 1))
    br = np.clip(p - .62, 0, 1)
    p = p + blur(br, 26) * 1.1 + blur(br, 90) * .9
    if L["rain"]:
        s, c = surf()
        for _ in range(520):
            x, y, l = rng.uniform(-50, W), rng.uniform(-50, H), rng.uniform(18, 62)
            c.set_source_rgba(.8, .88, 1, rng.uniform(.05, .28)); c.set_line_width(rng.uniform(.8, 2)); c.move_to(x, y); c.line_to(x + l * .16, y + l); c.stroke()
        for _ in range(120):
            y = rng.uniform((horizon or 900) + 10, H); c.set_source_rgba(.85, .92, 1, .22); c.set_line_width(1.2)
            c.save(); c.translate(rng.uniform(0, W), y); c.scale(1, .3); c.arc(0, 0, rng.uniform(5, 18), 0, 7); c.restore(); c.stroke()
        p = over(p, arr(s))
    yy, xx = np.mgrid[0:H, 0:W]
    v = np.clip(1.08 - .5 * (np.hypot((xx - W / 2) / W, (yy - H / 2) / H * .9) * 1.45) ** 2.2, .3, 1)[..., None]
    p = np.clip(p, 0, None); p = p / (1 + np.clip(p - .75, 0, None) * .6)
    return np.clip(p * v + rng.normal(0, .008, (H, W, 1)), 0, 1)


def shophouse(c, L, x, w, top, rng, base=700):
    wall = mul(hx(L["wall"]), rng.uniform(.8, 1.25))
    rect(c, x, top, w, base - top, lg(0, top, 0, base, (0, mul(wall, .75)), (1, mul(wall, 1.35))))
    rect(c, x - 6, top - 10, w + 12, 14, mul(wall, 1.5)); rect(c, x + w - 8, top, 8, base - top, mul(wall, .5))
    nx, fh = max(2, int(w // 84)), 112
    for f in range(int((base - 150 - top) // fh)):
        y = top + 26 + f * fh
        for k in range(nx):
            wx, ww = x + 16 + k * (w - 24) / nx, (w - 24) / nx - 16
            lit = rng.random() < L["win"]
            col = hx(L["warm"]) if lit else mul(wall, .38)
            rect(c, wx - 4, y - 4, ww + 8, 78, mul(wall, 1.7)); rect(c, wx, y, ww, 70, lg(0, y, 0, y + 70, (0, mul(col, .95)), (1, mul(col, .6))))
            if lit and rng.random() < .6: rect(c, wx, y, ww * .35, 70, mul(col, .5))
            rect(c, wx + ww / 2 - 2, y, 4, 70, mul(wall, 1.4)); rect(c, wx - 8, y + 74, ww + 16, 6, mul(wall, 2))
            if rng.random() < .3:   # แอร์
                rect(c, wx + 4, y + 82, 40, 24, mul(hx("#aab4c4"), .55)); c.set_source_rgba(.1, .1, .15, .7); c.arc(wx + 18, y + 94, 8, 0, 7); c.fill()
            elif rng.random() < .35:  # กระถางต้นไม้
                for q in range(6): c.set_source_rgba(.12, .32 + .05 * (q % 3), .24, 1); c.arc(wx + 6 + q * ww / 6, y + 72 - q % 2 * 7, 9, 0, 7); c.fill()


def stall(L):
    s, c = surf(); rng = np.random.default_rng(12)
    sky(c, L)
    for i in range(16):   # เมืองไกล
        h = rng.uniform(120, 330); x = i * 128 - 30; rect(c, x, 640 - h, 118, h + 60, mix(hx(L["wall"]), hx(L["sky"][1]), .55))
        for q in range(12):
            if rng.random() < .4: rect(c, x + 12 + q % 4 * 24, 660 - h + q // 4 * 34, 9, 13, hx(L["warm"], .55))
    x = -40
    for w, t in ((300, 90), (240, 190), (270, 40)): shophouse(c, L, x, w, t, rng); x += w + 4
    x = 1240
    for w, t in ((230, 160), (270, 70), (260, 20)): shophouse(c, L, x, w, t, rng); x += w + 4
    cables(c)
    gy = 760
    rect(c, 0, 696, W, 70, lg(0, 696, 0, 766, (0, mul(hx(L["wall"]), 1.1)), (1, mul(hx(L["wall"]), .8))))
    rect(c, 0, gy, W, H - gy, lg(0, gy, 0, H, (0, mul(hx(L["wall"]), .85)), (1, mul(hx(L["wall"]), .35))))
    p = arr(s)[..., :3]
    p = blur(p, 5)
    # ป้ายนีออน
    s, c = surf()
    for bx, by, bw, bh, col in ((300, 250, 84, 250, 0), (1350, 210, 90, 280, 1), (1700, 330, 170, 74, 2)):
        rect(c, bx, by, bw, bh, mul(hx(L["neon"][col]), .28)); c.set_source_rgba(*hx(L["neon"][col])); c.set_line_width(7); c.rectangle(bx + 6, by + 6, bw - 12, bh - 12); c.stroke()
    # รถเข็น
    cx0, cx1 = 610, 1290
    rect(c, 0, 0, W, H, rg(950, 470, 20, 520, (0, hx(L["warm"], .5)), (1, hx(L["warm"], 0))))
    for q in (cx0 + 16, cx1 - 30): rect(c, q, 340, 14, 400, hx("#5a3a2c"))
    rect(c, cx0 + 30, 380, cx1 - cx0 - 60, 160, lg(0, 380, 0, 540, (0, mix(hx("#5b3626"), hx(L["warm"]), .45)), (1, hx("#5b3626"))))
    for k in range(9):    # ชั้นวางขวด/ชาม
        q = cx0 + 60 + k * 66
        rect(c, q, 420 + k % 3 * 6, 22, 46 - k % 3 * 6, (hx("#d85c3a"), hx("#e9c46a"), hx("#6fae8a"))[k % 3]); rect(c, q + 6, 408 + k % 3 * 6, 10, 14, hx("#f5ead2"))
    rect(c, cx0 + 40, 466, cx1 - cx0 - 80, 8, hx("#b27a4c"))
    rect(c, cx0 - 10, 560, cx1 - cx0 + 20, 26, lg(0, 560, 0, 586, (0, hx("#ffe2b0")), (1, hx("#a86a3c"))))
    rect(c, cx0, 586, cx1 - cx0, 150, lg(cx0, 0, cx1, 0, (0, hx("#8a3b2c")), (.5, hx("#c2563a")), (1, hx("#6d2c28"))))
    for k in range(5):
        c.set_source_rgba(1, .85, .6, .35); c.set_line_width(3); c.rectangle(cx0 + 18 + k * 132, 602, 116, 116); c.stroke()
    for q in (cx0 + 90, cx1 - 90):
        c.set_source_rgba(*hx("#1c1a22")); c.arc(q, 740, 40, 0, 7); c.fill(); c.set_source_rgba(*hx("#b9aa98")); c.set_line_width(4); c.arc(q, 740, 28, 0, 7); c.stroke()
        for z in range(6): c.move_to(q, 740); c.line_to(q + 28 * math.cos(z * 1.05), 740 + 28 * math.sin(z * 1.05)); c.stroke()
    for q, r in ((790, 74), (1010, 88)):   # หม้อ
        rect(c, q - r, 490, 2 * r, 74, lg(q - r, 0, q + r, 0, (0, hx("#77808c")), (.3, hx("#f7f1e6")), (.6, hx("#a6a9b0")), (1, hx("#4a4f5c"))))
        c.save(); c.translate(q, 490); c.scale(1, .2); c.set_source_rgba(*hx("#fff3d8")); c.arc(0, 0, r, 0, 7); c.fill(); c.restore()
    for k in range(4):    # ชามซ้อน
        rect(c, 1140 - k * 2, 546 - k * 11, 76 + k * 4, 9, hx("#fbf7ee") if k % 2 else hx("#7fb7c9"))
    n = 12; aw = (cx1 - cx0 + 120) / n    # กันสาดลายทาง ชายโค้ง
    for k in range(n):
        x0 = cx0 - 60 + k * aw; xt = cx0 - 10 + k * (cx1 - cx0 + 20) / n; tw = (cx1 - cx0 + 20) / n
        col = hx("#d9483b") if k % 2 == 0 else hx("#fbeed6")
        poly(c, [(xt, 262), (xt + tw, 262), (x0 + aw, 350), (x0, 350)], lg(0, 262, 0, 350, (0, mul(col, .62)), (1, col)))
        c.set_source_rgba(*mul(col, .9)); c.arc(x0 + aw / 2, 350, aw / 2, 0, math.pi); c.fill()
    rect(c, 760, 196, 380, 62, hx("#3a1d1c")); c.set_source_rgba(*hx(L["warm"])); c.set_line_width(4); c.rectangle(766, 202, 368, 50); c.stroke()
    bulbs = [(cx0 + 40 + k * 120, 392 + 10 * (k % 2)) for k in range(6)]
    for q, y in bulbs:
        c.set_source_rgba(.1, .06, .06, 1); c.set_line_width(2); c.move_to(q, 350); c.line_to(q, y); c.stroke()
        c.set_source_rgba(*hx("#fff6d8")); c.arc(q, y + 8, 11, 0, 7); c.fill()
    lan = []
    if L.get("lantern"):
        for k in range(9):
            q = 60 + k * 225; y = 150 + 46 * math.sin(k * .9 + .4)
            if 700 < q < 1200: continue
            c.save(); c.translate(q, y); c.scale(1, 1.15); c.set_source(rg(-6, 0, 2, 34, (0, hx("#ffeeb0")), (1, hx("#ff7a3a")))); c.arc(0, 0, 30, 0, 7); c.fill(); c.restore(); lan.append((q, y, 170, L["warm"], .45))
    for tx in (300, 1500):   # โต๊ะ+เก้าอี้
        c.save(); c.translate(tx, 800); c.scale(1, .2); c.set_source(lg(-130, 0, 130, 0, (0, hx("#3a7fb0")), (.5, hx("#7ec3e0")), (1, hx("#2a5f8c")))); c.arc(0, 0, 130, 0, 7); c.fill(); c.restore()
        rect(c, tx - 7, 810, 14, 120, hx("#2a4a66"))
        for sx in (-1, 1):
            q = tx + sx * 170; poly(c, [(q - 34, 868), (q + 34, 868), (q + 44, 956), (q - 44, 956)], lg(0, 868, 0, 956, (0, hx("#ef6351")), (1, hx("#8c2c33"))))
            c.save(); c.translate(q, 868); c.scale(1, .28); c.set_source_rgba(*hx("#ff8a74")); c.arc(0, 0, 38, 0, 7); c.fill(); c.restore()
        rect(c, tx - 26, 768, 52, 26, hx("#fdf6e8")); rect(c, tx + 46, 756, 14, 40, hx("#d85c3a"))
    p = over(p, arr(s))
    text(p, "ข้าวต้มโต้รุ่ง", 950, 224, 40, "#fff0c8")
    text(p, "ซอย 9", 1785, 366, 40, L["neon"][2])
    for i, ch in enumerate(("หอ", "พัก")): text(p, ch, 342, 325 + i * 90, 44, L["neon"][0])
    for i, ch in enumerate(("เปิด", "24", "ชม.")): text(p, ch, 1395, 280 + i * 74, 38, L["neon"][1])
    lights = [(950, 430, 760, L["warm"], .5), (342, 375, 330, L["neon"][0], .45), (1395, 350, 340, L["neon"][1], .42), (1785, 367, 240, L["neon"][2], .3)] + [(q, y + 8, 120, L["warm"], .55) for q, y in bulbs] + lan
    p = finish(p, L, lights, 2, 762)
    s, c = surf()    # ไอน้ำหม้อ
    for k in range(26):
        q = (800, 1010)[k % 2] + rng.uniform(-50, 50); y = 470 - rng.uniform(0, 190); r = rng.uniform(26, 70)
        rect(c, 0, 0, W, H, rg(q, y, 0, r, (0, (1, .95, .85, .12)), (1, (1, .95, .85, 0))))
    return over(p, arr(s))


def flat(L, rider=True):
    s, c = surf(); rng = np.random.default_rng(4)
    sky(c, L, 820, 470, 170)
    for k in range(9):   # เมฆ
        x, y = rng.uniform(0, W), rng.uniform(120, 460); c.save(); c.translate(x, y); c.scale(1, .16)
        c.set_source(rg(0, 0, 0, 420, (0, hx(L["fog"], .34)), (1, hx(L["fog"], 0)))); c.arc(0, 0, 420, 0, 7); c.fill(); c.restore()
    p = blur(arr(s)[..., :3], 4)
    s, c = surf()
    wall = hx(L["wall"])
    x0, x1, top, base = 520, 1500, 120, 790
    poly(c, [(x1, top), (1690, top + 70), (1690, base), (x1, base)], lg(x1, 0, 1690, 0, (0, mul(wall, .6)), (1, mul(wall, .4))))
    rect(c, x0, top, x1 - x0, base - top, lg(x0, top, x1, base, (0, mul(wall, 1.9)), (.6, mul(wall, 1.35)), (1, mul(wall, 1.0))))
    rect(c, x0 - 14, top - 16, x1 - x0 + 28, 22, mul(wall, 2.1))
    for q in (640, 1180): rect(c, q, top - 74, 86, 60, mul(wall, 1.3)); rect(c, q + 38, top - 120, 4, 50, mul(wall, 1.1))
    fh, nb = 130, 7; bw = (x1 - x0) / nb; key = None
    for f in range(5):
        y = top + 24 + f * fh
        for k in range(nb):
            x = x0 + k * bw + 12; ww = bw - 24; lit = f == 0 and k == 5
            rect(c, x, y, ww, 92, mul(wall, .32)); 
            if lit:
                rect(c, x, y, ww, 92, lg(0, y, 0, y + 92, (0, hx("#fff2c4")), (1, hx(L["warm"])))); key = (x + ww / 2, y + 46)
                c.set_source_rgba(.08, .05, .1, .95); q = x + ww * .5    # เงาคนยืน
                c.arc(q, y + 30, 13, 0, 7); c.fill(); poly(c, [(q - 15, y + 26), (q + 15, y + 26), (q + 26, y + 92), (q - 26, y + 92)], (.08, .05, .1, .95))
            else:
                rect(c, x + 6, y + 8, ww * .4, 76, mul(wall, .16)); rect(c, x + ww * .55, y + 14, ww * .35, 40, mul(wall, .55))
                if rng.random() < .75:   # เขม่าไหม้เป็นริ้วไล่จาง
                    for z in range(5):
                        q = x + rng.uniform(8, ww - 8); r = rng.uniform(20, 44); c.save(); c.translate(q, y + 4); c.scale(1, 1.5)
                        c.set_source(rg(0, 0, 0, r, (0, (.03, .02, .04, .5)), (1, (.03, .02, .04, 0)))); c.arc(0, 0, r, 0, 7); c.fill(); c.restore()
            rect(c, x - 10, y + 92, ww + 20, 9, mul(wall, 2.3)); c.set_source_rgba(*mul(wall, .8)); c.set_line_width(2.5)
            for z in range(9): c.move_to(x + z * ww / 8, y + 62); c.line_to(x + z * ww / 8, y + 92); c.stroke()
            rect(c, x - 6, y + 58, ww + 12, 5, mul(wall, 1.7))
        rect(c, x0, y + 101, x1 - x0, 6, mul(wall, .7))
    for vx, l in ((560, 300), (700, 190), (1460, 380), (1330, 160)):     # เถาวัลย์
        for z in range(int(l / 7)):
            c.set_source_rgba(.07, .22 + rng.uniform(0, .14), .17, .95); c.arc(vx + rng.uniform(-24, 24) * (1 - z * 7 / l * .5), top + z * 7, rng.uniform(5, 12), 0, 7); c.fill()
    for side in (0, 1):     # ต้นไม้ใหญ่กรอบภาพ
        bx = (40 if L.get('moon') else 150) if side == 0 else 1800
        poly(c, [(bx - 24, 830), (bx + 24, 830), (bx + 12, 300), (bx - 12, 300)], mul(wall, .3))
        for z in range(150):
            a, r = rng.uniform(0, 6.3), rng.uniform(0, 1) ** .5; q, y = bx + math.cos(a) * r * 300, 270 + math.sin(a) * r * 210
            g = .5 + .5 * (1 - (y - 60) / 420); c.set_source_rgba(*mix(mul(wall, .32), hx(L["sky"][2]), .22 * g * rng.random())); c.arc(q, y, rng.uniform(18, 46), 0, 7); c.fill()
    rect(c, 0, base, W, H - base, lg(0, base, 0, H, (0, mul(wall, .95)), (1, mul(wall, .32))))
    for k in range(24):     # รั้วสังกะสี + หญ้า
        x = k * 84 - 20; g = rng.uniform(.8, 1.25); rect(c, x, 700 + rng.uniform(-6, 6), 82, 118, lg(x, 0, x + 82, 0, *[(z / 8, mul(wall, (1.6 if z % 2 else .95) * g)) for z in range(9)]))
        if rng.random() < .5: rect(c, x + 10, 740, 40, 60, hx("#a4553a", .28))
    for k in range(260):
        x = rng.uniform(0, W); c.set_source_rgba(.06, rng.uniform(.14, .3), .15, 1); c.set_line_width(3); c.move_to(x, 826); c.line_to(x + rng.uniform(-12, 12), 826 - rng.uniform(12, 46)); c.stroke()
    rect(c, 660, 716, 210, 72, hx("#e8b93e")); 
    # โคมถนน
    rect(c, 1130, 330, 10, 490, hx("#15141f")); c.set_source_rgba(*hx("#15141f")); c.set_line_width(9); c.move_to(1135, 334); c.curve_to(1135, 290, 1080, 288, 1052, 300); c.stroke()
    c.save(); c.translate(1040, 306); c.scale(1.7, .6); c.set_source_rgba(*hx("#fff3cc")); c.arc(0, 0, 14, 0, 7); c.fill(); c.restore()
    c.move_to(1026, 312); c.line_to(1054, 312); c.line_to(1230, 850); c.line_to(830, 850); c.close_path()
    c.set_source(lg(0, 312, 0, 850, (0, hx(L["warm"], .36)), (1, hx(L["warm"], .02)))); c.fill()
    # โอ๊ต (หลัง) + มอเตอร์ไซค์
    if rider:
        c.save(); c.translate(1010, 900); dk = hx("#12131c")
        c.save(); c.scale(1, .16); c.set_source_rgba(0, 0, 0, .5); c.arc(60, 0, 190, 0, 7); c.fill(); c.restore()
        for sx in (-1, 1): poly(c, [(sx * 4, -104), (sx * 30, -104), (sx * 27, 0), (sx * 7, 0)], hx("#55608a"))
        poly(c, [(-36, -214), (36, -214), (42, -96), (-42, -96)], lg(-40, 0, 40, 0, (0, hx("#4fce8b")), (.4, hx("#2f9a62")), (1, hx("#155038"))))
        rect(c, -40, -150, 80, 10, hx("#f3efcf"))
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(20)
        for sx in (-1, 1): c.set_source_rgba(*(hx("#3fb87a") if sx < 0 else hx("#1b6446"))); c.move_to(sx * 38, -202); c.line_to(sx * 52, -120); c.stroke(); c.set_source_rgba(*hx("#c98f68")); c.arc(sx * 53, -108, 10, 0, 7); c.fill()
        rect(c, -9, -232, 18, 22, hx("#b27a55")); c.set_source(rg(-10, -258, 2, 34, (0, hx("#54485c")), (1, hx("#1e1922")))); c.arc(0, -252, 29, 0, 7); c.fill()
        c.translate(190, 0)
        for q in (-78, 84): c.set_source_rgba(*dk); c.arc(q, -36, 36, 0, 7); c.fill(); c.set_source_rgba(*hx("#8f95a8")); c.set_line_width(4); c.arc(q, -36, 21, 0, 7); c.stroke()
        c.move_to(-100, -70); c.curve_to(-60, -112, 0, -100, 30, -74); c.curve_to(50, -70, 58, -130, 78, -146); c.line_to(98, -132); c.curve_to(94, -86, 92, -64, 64, -40); c.line_to(-40, -36); c.close_path()
        c.set_source(lg(-90, -120, 60, -30, (0, hx("#f4f1ea")), (.6, hx("#a9b2c6")), (1, hx("#4d566e")))); c.fill()
        rect(c, -112, -186, 78, 78, lg(-112, 0, -34, 0, (0, hx("#46c27f")), (1, hx("#1c6d49")))); rect(c, -112, -154, 78, 9, hx("#f3efcf"))
        rect(c, -34, -112, 60, 16, hx("#241d24")); c.set_source_rgba(*hx("#fff3cc")); c.arc(96, -122, 10, 0, 7); c.fill(); c.set_source_rgba(*dk); c.set_line_width(7); c.move_to(78, -146); c.line_to(64, -166); c.stroke()
        c.restore()
    p = over(p, arr(s))
    text(p, "อันตราย ห้ามเข้า", 765, 750, 25, "#2a1a10")
    lights = [(key[0], key[1], 330, L["warm"], .8), (1040, 306, 430, L["warm"], .55), (1040, 860, 420, L["warm"], .22), (1300, 780, 230, "#fff0c0", .4)]
    if L.get("moon"): lights.append((470, 170, 760, "#bfeee6", .22))
    return finish(p, L, lights, 5, 838)


if __name__ == "__main__":
    out = sys.argv[1]
    for k, L in LOOK.items():
        for nm, fn in (("stall", stall), ("flat", flat)):
            im = Image.fromarray((np.clip(fn(L), 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
            f = ImageFont.truetype(F + "/Kanit-Bold.ttf", 40); t = f"โทน {k}  {L['name']}"
            d.rounded_rectangle((24, 20, 80 + d.textlength(t, font=f), 96), 18, fill=(10, 12, 18, 200)); d.text((50, 58), t, font=f, fill="white", anchor="lm")
            im.save(f"{out}/place_{k}_{nm}.png")
