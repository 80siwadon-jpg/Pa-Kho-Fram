"""เสียงประกอบสังเคราะห์ (numpy ล้วน) วางตามเวลาบรรทัด -> build/note_317/sfx.wav"""
import json
import os

import numpy as np
import soundfile as sf

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build", "note_317")
SR = 48000
R = np.random.default_rng(3)
T = lambda d: np.arange(int(d * SR)) / SR


def lp(x, k):
    return np.convolve(x, np.ones(k) / k, "same")


def ding():
    t = T(1.1)
    y = sum(a * np.sin(2 * np.pi * f * (t - o)) * np.exp(-(t - o) * 6) * (t > o) for f, o, a in ((1318, 0, .6), (1760, .13, .7), (2637, .13, .2)))
    return y


def step():
    t = T(.16)
    return lp(R.normal(0, 1, len(t)), 60) * np.exp(-t * 38) * 5 + .5 * np.sin(2 * np.pi * 78 * t) * np.exp(-t * 30)


def boom():
    t = T(2.4)
    return np.sin(2 * np.pi * (34 * t + 9 * (1 - np.exp(-t * 7)))) * np.exp(-t * 2.2)


def whoosh():
    t = T(.7)
    n = R.normal(0, 1, len(t))
    return (lp(n, 9) - lp(n, 70)) * np.sin(np.pi * t / .7) ** 3 * 1.6


def creak():
    t = T(1.5)
    f = 170 + 70 * np.sin(2.3 * t) + 18 * np.sin(31 * t)
    p = np.cumsum(f) / SR
    return lp((p % 1 < .12).astype(float) - .12, 7) * np.sin(np.pi * t / 1.5) * (.6 + .4 * np.sin(23 * t))


def zap():
    t = T(.7)
    g = (np.sin(2 * np.pi * 13 * t) > .1) * np.exp(-t * 3)
    return (np.sign(np.sin(2 * np.pi * 100 * t)) * .35 + R.normal(0, .3, len(t))) * g


def engine():
    t = T(3.6)
    f = 62 + 16 * np.sin(1.1 * t)
    y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + .5 * R.normal(0, 1, len(t))
    return lp(y, 130) * np.minimum(1, t * 2) * np.minimum(1, (3.6 - t) * 1.2)


def heart():
    t = T(.9)
    return sum(np.sin(2 * np.pi * 52 * (t - o)) * np.exp(-((t - o - .05) / .05) ** 2) for o in (0, .28))


CUES = [("hook", 0, [.1], ding, -15), ("hook", 2, [.4 + i * .22 for i in range(7)], whoosh, -27), ("hook", 2, [0], boom, -13), ("hook", 3, [0, 1, 2], heart, -13),
        ("oat", 0, [0], engine, -22), ("oat", 3, [0], boom, -17), ("oat", 6, [1.4], boom, -17),
        ("stall", 0, [.2, .7, 1.2, 1.7, 2.2], step, -22),
        ("night1", 0, [.6], ding, -13), ("night1", 3, [.2, .85, 1.5, 2.15, 2.8, 3.4], step, -19), ("night1", 4, [.1], creak, -21), ("night1", 5, [0, 1.1, 2.2], heart, -14),
        ("night1", 6, [.45], zap, -17), ("night1", 6, [.55], boom, -9), ("night1", 7, [1.3], ding, -20), ("night1", 8, [i * .19 for i in range(16)], step, -17)]
tl = json.load(open(f"{B}/timeline.json"))
st = {}
for ln in tl["lines"]:
    st.setdefault(ln["scene"], []).append(ln["start"])
out = np.zeros(int((tl["duration"] + 3) * SR))
for sc, i, offs, fn, db in CUES:
    for o in offs:
        y = fn()
        y = y / np.abs(y).max() * 10 ** (db / 20)
        a = int((st[sc][i] + o) * SR)
        out[a:a + len(y)] += y[:max(0, len(out) - a)]
sf.write(f"{B}/sfx.wav", np.clip(out, -.95, .95).astype(np.float32), SR)
print("sfx ok")
