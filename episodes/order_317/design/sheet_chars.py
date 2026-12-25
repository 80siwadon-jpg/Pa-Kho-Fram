import os, sys
import cairo, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "src"))
os.environ.setdefault("EPISODE", "order_317")
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import heads as Hd
F = os.path.join(os.path.dirname(__file__), "..", "..", "..", "assets", "fonts")
W, H = 1920, 1080
BGS = [((52, 34, 26), (228, 140, 64)), ((58, 26, 22), (236, 110, 60)), ((14, 22, 40), (70, 120, 180)), ((30, 44, 52), (240, 190, 130))]
NAMES = [("โอ๊ต", "ไรเดอร์กะดึก 24 ปี"), ("ป้าแดง", "ร้านข้าวต้มโต้รุ่ง"), ("แม่ห้อง 507", "คนที่สั่งข้าวต้ม"), ("ปุ้น", "เด็กสาว 16 ปี")]
out = sys.argv[1]
for key, st in Hd.STY.items():
    img = np.zeros((H, W, 3), np.float32)
    pw = W // 4
    for i, (who, bgc, nm) in enumerate(zip(Hd.CAST.values(), BGS, NAMES)):
        yy, xx = np.mgrid[0:H, 0:pw].astype(np.float32)
        d = np.clip(1 - np.hypot(xx - pw * .3, yy - 330) / 760, 0, 1)[..., None] ** 1.6
        p = np.array(bgc[0], np.float32) / 255 * .8 + np.array(bgc[1], np.float32) / 255 * d * .75
        rng = np.random.default_rng(i)   # โบเก้
        b = Image.new("L", (pw, H)); dr = ImageDraw.Draw(b)
        for _ in range(16):
            x, y, r = rng.integers(0, pw), rng.integers(0, 700), rng.integers(12, 46)
            dr.ellipse((x - r, y - r, x + r, y + r), fill=int(rng.integers(30, 100)))
        p += np.asarray(b.filter(ImageFilter.GaussianBlur(4)))[..., None] / 255. * np.array(bgc[1]) / 255 * .8
        a = Hd.render(st, who, 1.62, pw, H, pw / 2, 420)
        img[:, i * pw:(i + 1) * pw] = p * (1 - a[..., 3:]) + a[..., :3]
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((0, 930, W, H), fill=(10, 12, 18, 215))
    fb, fm = (lambda s: ImageFont.truetype(F + "/Kanit-Bold.ttf", s)), (lambda s: ImageFont.truetype(F + "/Kanit-Medium.ttf", s))
    for i, (n, r) in enumerate(NAMES):
        d.text((i * pw + pw / 2, 972), n, font=fb(44), fill="white", anchor="mm")
        d.text((i * pw + pw / 2, 1030), r, font=fm(28), fill=(200, 205, 215), anchor="mm")
    d.rounded_rectangle((24, 20, 560, 96), 18, fill=(10, 12, 18, 215))
    d.text((48, 58), f"แบบ {key}  {st.name}", font=fb(40), fill="white", anchor="lm")
    im.save(f"{out}/char_{key}.png")
