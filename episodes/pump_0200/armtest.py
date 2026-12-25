"""คลิปทดสอบท่าแขน (ไม่มีเสียง) -> output/pump_0200_design/arm_motion.mp4 · --sheet = ภาพนิ่งรวม"""
import os, sys, math, subprocess
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), p) for p in (".", "../../src")]
import cairo, numpy as np
from dataclasses import replace as rp
from multiprocessing import Pool
from PIL import Image
from gfx import Draw
import pcast as N, psets as S
from cast import move, gait, ell, rr
from heads import hx, lg
D = 2.8
def mug(c, x, y):
    c.set_line_width(9); c.set_source_rgba(*hx("#e8e2d6")); c.arc(x + 36, y, 17, -1.6, 1.6); c.stroke()
    rr(c, x - 32, y - 38, 66, 76, 11, lg(x - 32, 0, x + 34, 0, (0, hx("#ffffff")), (1, hx("#b9b0a4")))); ell(c, x + 1, y - 36, 31, 7, hx("#5a3a28"))
def frame(f):
    t = f / 60; i, u = min(5, int(t / D)), t % D
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); g = Draw(c, t, f)
    def bg(n, b=True):
        z = 1.12 + .02 * u; c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); c.set_source_surface(S.get(n, b)); c.paint(); c.restore()
    m = dict(warm=(1, .75, .45), cool=(.45, .85, 1)); lab = ["ยกแก้วกาแฟ", "โบกมือทัก", "หยิบเหรียญจากถาดขึ้นมาดู", "ชี้ไปที่ซอย", "เดินแกว่งแขน", "ส่งของให้กัน"][i]
    if i == 0:
        bg("room"); r = move(u, (.3, 120, 420), (1.1, 30, 124), (1.8, 30, 124), (2.6, 120, 420)); k = max(0, 1 - abs(u - 1.45) / .6)
        N.fig(g, rp(N.TA, turn=-.1, blink=.8 * k), 960, 400, 1.25, t, r=r, l=(-112, 452), hr="grip", tilt=-4 * k, held=lambda c: mug(c, r[0] - 6, r[1] + 8), **m)
    if i == 1:
        bg("pump"); r = move(u, (.2, 134, 470), (.8, 196, 60), (1.1, 236, 74), (1.4, 186, 62), (1.7, 236, 74), (2.0, 190, 66), (2.6, 134, 470))
        N.fig(g, rp(N.BEER, talk=.5 * (math.sin(t * 9) > 0)), 960, 400, 1.25, t, r=r, hr="open", tilt=2 * math.sin(u * 3), **m)
    if i == 2:
        bg("pump"); c.save(); c.translate(1290, 1230); c.scale(1.75, 1.75); S.kiosk(c); c.restore()
        r = move(u, (.2, 130, 460), (.9, 262, 286), (1.25, 262, 286), (2.0, 66, 176)); q = u > 1.1
        N.fig(g, rp(N.TA, turn=.5, gx=.5, gy=.6 if u < 1.9 else .1, mood="worry"), 850, 400, 1.25, t, r=r, hr="grip", tilt=3, held=(lambda c: ell(c, r[0] - 4, r[1] - 16, 17, 17, hx("#f4dfa0"))) if q else None, **m)
    if i == 3:
        bg("pump"); r = move(u, (.3, 134, 470), (1.0, 272, 176), (2.1, 272, 176), (2.7, 134, 470)); k = min(1, max(0, (u - .3) / .5))
        N.fig(g, rp(N.WIN, turn=.4 * k, gx=.8 * k, talk=.5 * (math.sin(t * 10) > 0)), 860, 400, 1.25, t, r=r, hr="point" if .5 < u < 2.5 else "rest", **m)
    if i == 4:
        bg("pump", False); k = u / D; sc = .5 + .16 * k
        N.fig(g, N.TA, 960 - 120 * (1 - k), 880 - 850 * sc + 90 * k - 5 * abs(math.sin(t * 6)), sc, t, shadow=.4, **gait(t * 6), **m)
    if i == 5:
        bg("room"); a = move(u, (.2, 130, 460), (1.0, 214, 330), (1.7, 214, 330), (2.5, 130, 460)); b = move(u, (.4, -130, 460), (1.2, -216, 336), (1.6, -216, 336), (2.4, -40, 330))
        own = u < 1.45; X = (640, 1190)
        can = lambda c, p: (rr(c, p[0] - 19, p[1] - 46, 40, 76, 8, lg(p[0] - 19, 0, p[0] + 21, 0, (0, hx("#ff6a5a")), (1, hx("#a01f2c")))), rr(c, p[0] - 17, p[1] - 50, 36, 8, 4, hx("#e4e6ea")))
        N.fig(g, rp(N.BEER, turn=.4, gx=.6), X[0], 400, 1.2, t, r=a, hr="grip", held=(lambda c: can(c, a)) if own else None, **m)
        N.fig(g, rp(N.TA0, turn=-.4, gx=-.6, mood="smile"), X[1], 400, 1.2, t, l=b, hl="grip", seed=3, held=(lambda c: can(c, b)) if not own else None, **m)
    c.rectangle(0, 900, 1920, 180); c.set_source(lg(0, 900, 0, 1080, (0, (0, 0, .03, 0)), (1, (0, 0, .03, .8)))); c.fill()
    g.text(lab, 960, 1005, 54, "kanitsb", (1, 1, 1, 1), stroke=7, stroke_color=(0, 0, .03, .8)); s.flush()
    return np.ndarray((1080, 1920, 4), np.uint8, s.get_data())[..., [2, 1, 0]].tobytes()
if __name__ == "__main__":
    if "--sheet" in sys.argv:
        F = [int((i * D + q) * 60) for i in range(6) for q in (.65, 1.0, 1.5, 2.2)]
        with Pool(4) as p: R = p.map(frame, F)
        A = Image.new("RGB", (1920, 1620))
        for j, b in enumerate(R): A.paste(Image.frombytes("RGB", (1920, 1080), b).resize((480, 270), Image.LANCZOS), (j % 4 * 480, j // 4 * 270))
        A.save("build/pump_0200/arm.png")
    else:
        p = subprocess.Popen("ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 60 -i - -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -movflags +faststart output/pump_0200_design/arm_motion.mp4".split(), stdin=subprocess.PIPE)
        with Pool(4) as q:
            for b in q.imap(frame, range(int(6 * D * 60)), 4): p.stdin.write(b)
        p.stdin.close(); p.wait()
