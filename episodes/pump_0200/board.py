"""สตอรี่บอร์ด 8 ภาพ คละมุมกล้องตามบท -> output/pump_0200_design/scene_N.jpg + storyboard.jpg"""
import os, sys, math, importlib.util
B = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [B, os.path.join(B, "../../src")]
import cairo, numpy as np
from dataclasses import replace as rp
from multiprocessing import Pool
from PIL import Image
from gfx import Draw
import pcast as N, psets as S
_p = list(sys.path); sp = importlib.util.spec_from_file_location("kit317", os.path.join(B, "../note_317/scenes.py")); K = importlib.util.module_from_spec(sp); sp.loader.exec_module(K); sys.path[:] = _p
from cast import ell, rr, limb, hand
from heads import hx, lg, rg, mul, path
TEAL = dict(tint=(.78, .9, .95), warm=(1, .75, .5), cool=(.45, .95, 1)); WARM = dict(tint=(1, .94, .87), warm=(1, .78, .42), cool=(1, .6, .35))
GREEN = dict(tint=(.62, .86, .78), warm=(.4, 1, .65), cool=(1, .75, .45)); SUN = dict(tint=(1, .97, .92), warm=(1, .88, .6), cool=(1, .8, .5))
def bg(g, n, z=1.1, fx=960, fy=540, blur=False, dim=0, rot=0):
    c = g.c; c.save(); c.translate(960, 540); c.rotate(math.radians(rot)); c.scale(z, z); c.translate(-fx, -fy); c.set_source_surface(S.get(n, blur)); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.restore()
    if dim: c.set_source_rgba(.01, .02, .05, dim); c.paint()
def coin(c, x, y, r, wet=True):
    ell(c, x + r * .12, y + r * .16, r, r, (0, 0, 0, .4)); ell(c, x, y, r, r, rg(x - r * .4, y - r * .4, r * .1, r * 1.5, (0, hx("#ffffff")), (.5, hx("#c9ced8")), (1, hx("#737c8e"))))
    c.set_line_width(r * .07); c.set_source_rgba(*hx("#8a93a5")); c.arc(x, y, r * .82, 0, 7); c.stroke()
    if wet:
        for i in range(7):
            a = i * 2.4; q = r * (.3 + .09 * i); ell(c, x + q * math.cos(a), y + q * math.sin(a), r * (.07 + .02 * (i % 3)), r * (.08 + .02 * (i % 3)), (.85, .97, 1, .85))
def bear(c, x, y, k):
    c.save(); c.translate(x, y); c.scale(k, k); b = hx("#b5773f"); c.set_line_width(5); c.set_source_rgba(*hx("#d6d9e2"))
    for i in range(4): c.arc(6 * (i % 2) - 3, -96 - i * 17, 9, 0, 7); c.stroke()
    c.arc(0, -178, 22, 0, 7); c.stroke()
    for sx in (-1, 1):
        ell(c, sx * 38, -70, 20, 20, mul(b, .9)); ell(c, sx * 38, -70, 10, 10, hx("#f0c493")); limb(c, (sx * 34, 24), (sx * 58, 46), 28, 24, b); limb(c, (sx * 20, 66), (sx * 26, 92), 32, 30, b)
    ell(c, 0, 36, 44, 48, rg(-14, 16, 5, 70, (0, mul(b, 1.25)), (1, mul(b, .75)))); ell(c, 0, 42, 24, 28, hx("#f0c493"))
    for sx in (-1, 1):                                   # โบว์แดงที่คอ
        path(c, [(0, 6), (sx * 14, -14, sx * 40, -12, sx * 38, 6), (sx * 40, 26, sx * 14, 26, 0, 6)]); c.set_source_rgba(*hx("#e8394a" if sx < 0 else "#c22536")); c.fill()
    ell(c, 0, 8, 9, 10, hx("#ff6a78"))
    ell(c, 0, -34, 54, 48, rg(-18, -54, 5, 80, (0, mul(b, 1.3)), (1, mul(b, .78)))); ell(c, 0, -18, 23, 17, hx("#f6d5ab")); ell(c, 0, -26, 8, 6, hx("#2a1a18"))
    for sx in (-1, 1): ell(c, sx * 20, -42, 6, 7, hx("#2a1a18"))
    c.set_line_width(4); c.set_source_rgba(*hx("#fff0d8")); c.move_to(30, 4)
    for i in range(6): c.line_to(30 + 6 * (i % 2), 4 + i * 11)
    c.stroke(); c.restore()
def s1(g):
    bg(g, "pump", 1.7, 960, 500, True, .25); N.fig(g, rp(N.TA, cap="", mood="worry", gy=.2), 960, 500, 4.4, 1, body=False, l="hide", r="hide", rk=.8, **TEAL)
    K.beam(g, 960, 1080, 1000, (.45, 1, .85), .45); K.rain(g, 1, .5, 60)
def s2(g):
    bg(g, "room", 1.18, 1000, 520); N.fig(g, rp(N.TA, turn=.2, gx=.3, mood="smile"), 700, 420, 1.25, 1, r=(50, 285), l=(-116, 440), hr="grip", tilt=3, held=lambda c: __import__("armtest").mug(c, 44, 292), **WARM)
def s3(g):
    bg(g, "pump", 1.02); N.fig(g, N.TA, 760, 640, .3, 1, shadow=.4, l=(-120, 440), r=(130, 440), **TEAL); K.rain(g, 1, .7)
def s4(g):
    bg(g, "floor", 1.2, dim=.1); c = g.c; c.save(); c.translate(1230, 480); rr(c, -230, -150, 460, 320, 26, (0, 0, 0, .4)); rr(c, -240, -170, 460, 320, 26, lg(-240, -170, 220, 150, (0, hx("#ff9a5c")), (1, hx("#9a3d2c")))); rr(c, -205, -90, 390, 200, 22, hx("#181b23")); rr(c, -190, -76, 360, 172, 18, lg(0, -76, 0, 96, (0, hx("#07080c")), (1, hx("#454b5b")))); c.restore()
    N.top(g, N.TA, 700, 480, 1.9, -90, 1, prop=lambda c: None, warm=(1, .75, .5), cool=(.45, .95, 1), tint=(.8, .92, .95)); coin(c, 1220, 490, 58); K.beam(g, 1220, 490, 300, (.6, 1, .95), .3); K.rain(g, 1, .4, 60)
def s5(g):
    bg(g, "pump", 1.55, 1010, 560); N.fig(g, N.SHADE, 1250, 500, .58, 1, shadow=.5, tint=(.17, .22, .28), rk=1.8, warm=(1, .75, .5), cool=(.5, .95, 1)); N.ots(g, N.TA, 440, 650, 1.75, 1, l="hide", r="hide", tint=(.4, .5, .58), warm=(1, .75, .5), cool=(.45, .95, 1)); K.rain(g, 1, 1.1, 200)
def s6(g):
    bg(g, "pump", 1.5, 1010, 520, True, .15); N.fig(g, rp(N.TA, mood="sad", gy=.9, gx=.15, turn=.15), 820, 330, 1.45, 1, r=(118, 232), l=(-120, 440), hr="grip", tilt=6, held=lambda c: bear(c, 118, 372, .72), **TEAL); K.beam(g, 1000, 830, 420, (1, .85, .5), .4)
def s7(g):
    bg(g, "pump_off", 1.35, 1000, 520, True); N.fig(g, rp(N.UNCLE, turn=-.35, gx=-.6, mood="smile"), 1280, 410, 1.28, 1, l=(-150, 330), r=(130, 455), hl="open", seed=2, **GREEN); coin(g.c, 1096, 862, 19)
    N.fig(g, rp(N.TA, turn=.4, gx=.6, mood="sad"), 610, 420, 1.28, 1, r=(60, 300), l=(-124, 455), hr="grip", tilt=3, held=lambda c: bear(c, 60, 392, .42), **GREEN); K.beam(g, 1080, 800, 420, (1, .85, .5), .45)
def s8(g):
    bg(g, "gate", 1.12, 1000, 560)
    N.fig(g, rp(N.TA0, turn=.35, blink=1, mood="smile"), 900, 395, .72, 1, feet=((-60, 850), (56, 850)), lean=7, tilt=10, l=(-124, 452), r="hide", shadow=.25, **SUN)
    N.arm_over(g, N.TA0, (948, 545), (1050, 610), (1092, 692), .72, "rest", .7, 1, **SUN)
    N.fig(g, rp(N.GIRL, turn=-.4, blink=1, mood="smile"), 1010, 600, .5, 1, l=(-190, 190), r=(-40, 330), hl="rest", tilt=-9, lean=-5, shadow=.25, seed=1, **SUN); N.C._paint(g, lambda c: hand(c, 1070, 700, .75, "rest", N.TA.skin, 1, .72), (1, .88, .6), (1, .8, .5), (1, .97, .92), 1, 1, None); K.dust(g, 1)
L = ["1 ใกล้มาก: แสงตู้สะท้อนในตา", "2 ครึ่งตัว: แนะนำต้า", "3 ไกลมาก: ปั๊มกลางหมอก", "4 มุมสูง: เหรียญเปียกในถาด", "5 ข้ามไหล่: เงาเสื้อกันฝนหน้าตู้", "6 ใกล้: พวงกุญแจหมีของลูก", "7 สองคนในภาพ: ลุงเฉลยความจริง", "8 เต็มตัว: พ่อลูกกอดกัน"]
def one(i):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); g = Draw(c, 1.0, 60); [s1, s2, s3, s4, s5, s6, s7, s8][i](g); g.hud = g.card = None; K.POST(g, 1); s.flush()
    im = Image.fromarray(np.ndarray((1080, 1920, 4), np.uint8, s.get_data())[..., [2, 1, 0]].copy()); im.save(f"output/pump_0200_design/scene_{i + 1}.jpg", quality=92)
    g.text(L[i], 960, 1010, 50, "kanitsb", (1, 1, 1, 1), stroke=7, stroke_color=(0, 0, .03, .85)); s.flush()
    return Image.fromarray(np.ndarray((1080, 1920, 4), np.uint8, s.get_data())[..., [2, 1, 0]].copy())
if __name__ == "__main__":
    with Pool(4) as p: R = p.map(one, range(8), 1)
    A = Image.new("RGB", (1920, 2160))
    for i, r in enumerate(R): A.paste(r.resize((960, 540), Image.LANCZOS), (i % 2 * 960, i // 2 * 540))
    A.save("output/pump_0200_design/storyboard.jpg", quality=92)
