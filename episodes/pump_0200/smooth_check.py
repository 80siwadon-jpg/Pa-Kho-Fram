"""วัดศอก/มือทุกเฟรมของฉากจริง (30fps ไม่วาดภาพ): หาเฟรมที่ศอกหรือมุมมือกระโดด"""
import math, os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), p) for p in (".", "../../src")]
from multiprocessing import Pool
import cairo
import scenes as Z
C = Z.N.C
rec = []


class Null:                      # ผืนผ้าใบหลอก: ไม่วาดอะไร จึงวัดได้เร็ว
    def __getattr__(self, n):
        return lambda *a, **k: self


for m in (Z, Z.B, Z.K):
    for n in ("bg", "rain", "beam", "dust", "plate"):
        if hasattr(m, n):
            setattr(m, n, lambda *a, **k: None)
C.H.head = lambda *a, **k: None
C._paint = lambda g, draw, *a, **k: draw(g.c)
C.arm = lambda c, s, e, t, *a: rec.append((e, t))
C.hand = lambda c, x, y, a, *k: rec.append(a)
from gfx import Draw
CNT = dict(hook=2, ta=7, night1=7, night2=8, night3=8, beer=5, slip=7, night4=8, radio=4, dark=6, truth=10, bye=3, home=5, cliff=1)
def shot(q):
    n, i = q; g = Draw(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 1.0, 60); g.c = Null(); g.text = lambda *a, **k: 0; L = [j * 5.0 for j in range(CNT[n] + 1)]
    p, W = None, []
    for f in range(8, 138):
        rec.clear(); t = i * 5 + f / 30; Z.SCENES[n](g, t, L[:-1], L[-1]); now = list(rec)
        if p and len(p) == len(now):
            for k, (a, b) in enumerate(zip(p, now)):
                if isinstance(a, tuple): W.append((math.dist(a[0], b[0]) / 2, "ศอก", k // 2, round(f / 30, 2), round(math.dist(a[1], b[1]) / 2, 1)))
                else:
                    d = abs((a - b + math.pi) % (2 * math.pi) - math.pi); W.append((math.degrees(d) / 2, "มุมมือ", k // 2, round(f / 30, 2), 0))
        p = now
    return n, i, sorted(W, reverse=True)[:3]
if __name__ == "__main__":
    with Pool(3) as P:
        for n, i, w in P.imap(shot, [(n, i) for n in CNT for i in range(CNT[n])]):
            print(n, i, [(round(a, 1), b, c, d, e) for a, b, c, d, e in w])
