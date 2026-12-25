"""แผ่นตรวจท่างอแขนระยะใกล้ -> build/pump_0200/bend.png"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), p) for p in (".", "../../src")]
import cairo, numpy as np
from PIL import Image
from gfx import Draw
import pcast as N
from armtest import mug
P = [("ดื่ม", N.TA, None, (30, 124), "rest", "grip"), ("ถือแก้ว", N.TA, None, (40, 290), "rest", "grip"), ("กอดอก", N.TA, (62, 300), (-62, 282), "rest", "rest"), ("เท้าเอว", N.TA, (-108, 400), (108, 400), "grip", "grip"),
     ("ถือมือถือ", N.OAT if hasattr(N, "OAT") else N.C.OAT, (-20, 290), (40, 300), "grip", "grip"), ("แบมือ", N.UNCLE, (-150, 330), None, "open", "rest"), ("ประสานมือ", N.UNCLE, (-14, 392), (18, 396), "grip", "grip"), ("ปาดเหงื่อ", N.TA, None, (-34, 4), "rest", "grip"),
     ("ยักไหล่", N.BEER, (-190, 280), (190, 280), "open", "open"), ("โบกมือ", N.BEER, None, (200, 64), "rest", "open"), ("คิด", N.WIN, (40, 330), (20, 140), "rest", "grip"), ("เด็กถือของ", N.GIRL, (-40, 300), (40, 300), "grip", "grip")]
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1620); c = cairo.Context(s); c.set_source_rgb(.36, .46, .5); c.paint(); g = Draw(c, 1.0, 60)
for i, (n, w, l, r, hl, hr) in enumerate(P):
    x, y = 240 + i % 4 * 480, 150 + i // 4 * 540
    N.fig(g, w, x, y, .82, 1.0, l=l, r=r, hl=hl, hr=hr, body=False, held=(lambda c: mug(c, r[0] - 6, r[1] + 8)) if n in ("ดื่ม", "ถือแก้ว") else None)
    g.text(n, x - 190, y - 100, 32, "kanitsb", (1, 1, 1, 1), anchor="l")
s.flush(); Image.fromarray(np.ndarray((1620, 1920, 4), np.uint8, s.get_data())[..., [2, 1, 0]].copy()).save("build/pump_0200/bend.png")
