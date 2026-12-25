"""เสียงประกอบสังเคราะห์ (numpy ล้วน) วางตามเวลาบรรทัด -> build/pump_0200/sfx.wav"""
import json
import os

import numpy as np
import soundfile as sf

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build", "pump_0200")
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


def coin():
    """เหรียญหล่นในถาดโลหะ เด้ง 3 ครั้ง"""
    t = T(1.0)
    y = np.zeros(len(t))
    for o, v in ((0, 1), (.17, .5), (.29, .28), (.37, .15)):
        q = np.maximum(0, t - o)
        y += v * (t >= o) * sum(a * np.sin(2 * np.pi * f * q) * np.exp(-q * d) for f, a, d in ((4180, .6, 16), (6730, .4, 22), (2390, .35, 30), (9100, .2, 34)))
    return y


def hum():
    """ตู้สั่น"""
    t = T(2.2)
    y = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((50, 1), (100, .6), (150, .3), (237, .12)))
    return y * (.6 + .4 * np.sin(2 * np.pi * 9 * t)) * np.minimum(1, t * 3) * np.minimum(1, (2.2 - t) * 2)


def swish():
    t = T(.62)
    n = R.normal(0, 1, len(t))
    return (lp(n, 5) - lp(n, 26)) * np.sin(np.pi * t / .62) ** 2


def sip():
    t = T(.35)
    n = R.normal(0, 1, len(t))
    return (lp(n, 4) - lp(n, 16)) * np.sin(np.pi * t / .35) ** 2 * (1 + .5 * np.sin(2 * np.pi * 34 * t))


def drip():
    t = T(.22)
    return np.sin(2 * np.pi * (900 * t + 2600 * t * t)) * np.exp(-t * 26)


SW = [.1 + i * .98 for i in range(5)]
CUES = [("hook", 0, [0], boom, -14), ("hook", 0, ["C"], coin, -12), ("hook", 1, [.3], boom, -15), ("hook", 1, [.2, 1.3, 2.4], drip, -22),
        ("ta", 0, [1.45], sip, -25), ("ta", 1, [.35 + i * .714 for i in range(6)], step, -24), ("ta", 2, [.1], boom, -19), ("ta", 4, [.7], ding, -18),
        ("ta", 5, [1.5 + i * .63 for i in range(4)], step, -22), ("ta", 6, [.2 + i * .68 for i in range(6)], step, -21),
        ("night1", 0, [1.0], hum, -15), ("night1", 0, [.3], ding, -21), ("night1", 1, [.1], coin, -14), ("night1", 2, [1.7], ding, -18), ("night1", 2, [.3, 1.4, 2.5], drip, -22),
        ("night1", 3, [.5], engine, -20), ("night1", 3, SW[:4], swish, -25), ("night1", 4, [2.3], boom, -22)]
tl = json.load(open(f"{B}/timeline.json"))
st = {}
for ln in tl["lines"]:
    st.setdefault(ln["scene"], []).append(ln["start"])
out = np.zeros(int((tl["duration"] + 3) * SR))
for sc, i, offs, fn, db in CUES:
    for o in offs:
        if o == "C":                       # เหรียญกระทบถาด (ตรงกับภาพใน s_hook)
            o = -.2 + (st[sc][i + 1] - st[sc][i]) * .42 + .52
        y = fn()
        y = y / np.abs(y).max() * 10 ** (db / 20)
        a = int((st[sc][i] + o) * SR)
        out[a:a + len(y)] += y[:max(0, len(out) - a)]
sf.write(f"{B}/sfx.wav", np.clip(out, -.95, .95).astype(np.float32), SR)
print("sfx ok")
