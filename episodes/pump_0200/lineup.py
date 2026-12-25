"""แผ่นตัวละคร -> output/pump_0200_design/characters.jpg"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), p) for p in (".", "../../src")]
import cairo, numpy as np
from PIL import Image
from gfx import Draw
import pcast as N
import psets as S
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); g = Draw(c, 1.0, 60)
c.set_source_surface(S.get("pump", True)); c.paint(); c.set_source_rgba(.01, .02, .05, .35); c.paint()
k = dict(warm=(1, .75, .45), cool=(.45, .85, 1), shadow=.4)
A = [("ต้า", "ตัวเอก 29 ปี", N.TA, .62, 0), ("ลูกสาวต้า", "8 ขวบ", N.GIRL, .43, 1), ("ลุงคนเก่า", "ยามกะดึก", N.UNCLE, .62, 2), ("เงาเสื้อกันฝน", "ลุงตอนยังไม่เฉลย", N.SHADE, .62, 3), ("เบียร์", "เพื่อนต้า", N.BEER, .62, 4), ("พี่วิน", "หน้าปากซอย", N.WIN, .62, 5)]
for n, r, w, sc, i in A:
    x = 175 + i * 314; y = 880 - 850 * sc
    if w is N.SHADE:
        N.fig(g, w, x, y, sc, 1.0, tint=(.16, .2, .26), rk=1.5, **{**k, "shadow": .5})
    else:
        N.fig(g, w, x, y, sc, 1.0 + i, seed=i, **k)
    g.text(n, x, 948, 44, "kanit", (1, 1, 1, 1), stroke=6, stroke_color=(0, 0, .03, .8)); g.text(r, x, 996, 27, "kanitm", (1, .9, .7, 1), stroke=5, stroke_color=(0, 0, .03, .8))
s.flush(); a = np.ndarray((1080, 1920, 4), np.uint8, s.get_data())[..., [2, 1, 0]].copy()
os.makedirs("output/pump_0200_design", exist_ok=True); Image.fromarray(a).save("output/pump_0200_design/characters.jpg", quality=93)
