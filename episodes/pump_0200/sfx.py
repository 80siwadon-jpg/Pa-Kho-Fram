"""(เลิกใช้: เจ้าของช่องสั่งให้มีแต่เสียงพากย์) เสียงประกอบสังเคราะห์ (numpy ล้วน) วางตามเวลาบรรทัด -> build/pump_0200/sfx.wav"""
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


def printer():
    t = T(1.5)
    return (lp(R.normal(0, 1, len(t)), 3) * (np.sin(2 * np.pi * 17 * t) > .1) + .3 * np.sin(2 * np.pi * 900 * t) * (np.sin(2 * np.pi * 17 * t) > .7)) * np.minimum(1, (1.5 - t) * 8)


def beep():
    t = T(1.3)
    return np.sin(2 * np.pi * 880 * t) * (t % .32 < .2) * .7


def key():
    t = T(.07)
    return np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 60) + lp(R.normal(0, 1, len(t)), 8) * np.exp(-t * 90)


def door():
    t = T(.4)
    return lp(R.normal(0, 1, len(t)), 40) * np.exp(-t * 16) * 5 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14)


def fizz():
    t = T(1.0)
    n = R.normal(0, 1, len(t))
    y = (n - lp(n, 4)) * np.exp(-t * 4.5) * .6
    y[:int(.02 * SR)] += R.normal(0, 1.6, int(.02 * SR))
    return y


def static():
    t = T(2.2)
    n = R.normal(0, 1, len(t))
    return (lp(n, 3) - lp(n, 30)) * (.5 + .5 * np.abs(np.sin(5 * t) * np.sin(13 * t))) * np.minimum(1, t * 6) * np.minimum(1, (2.2 - t) * 1.5)


def page():
    t = T(.5)
    n = R.normal(0, 1, len(t))
    return (lp(n, 3) - lp(n, 14)) * (np.exp(-((t - .12) / .05) ** 2) + .8 * np.exp(-((t - .32) / .07) ** 2))


def jingle():
    t = T(.7)
    y = np.zeros(len(t))
    for o, f in ((0, 5200), (.09, 6100), (.16, 5600), (.27, 6900), (.4, 5900)):
        q = np.maximum(0, t - o)
        y += (t >= o) * np.sin(2 * np.pi * f * q) * np.exp(-q * 22)
    return y


def breaker():
    t = T(.9)
    y = lp(R.normal(0, 1, len(t)), 6) * np.exp(-t * 60) * 3
    return y + np.sin(2 * np.pi * (120 * t - 50 * t * t)) * np.exp(-t * 5) * .5


def thunder():
    t = T(3.2)
    n = np.cumsum(R.normal(0, 1, len(t)))
    n -= lp(n, 2400)
    return n * np.exp(-((t - .5) / .9) ** 2)


def bell():
    t = T(3.0)
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((262, 1, 1.4), (524, .5, 2), (786, .3, 3), (1250, .15, 5)))


def warm():
    """คอร์ดอุ่นนุ่ม ๆ ช่วงซึ้ง"""
    t = T(5.0)
    y = sum(np.sin(2 * np.pi * f * t + i) * (t > o) * np.minimum(1, np.maximum(0, t - o) * 3) for i, (f, o) in enumerate(((220, 0), (277.2, .4), (329.6, .8), (440, 1.3))))
    return y * np.minimum(1, (5 - t) * .5) * np.exp(-t * .25)


def birds():
    t = T(1.6)
    y = np.zeros(len(t))
    for o in (.05, .28, .5, 1.0, 1.2):
        q = np.clip((t - o) / .13, 0, 1)
        y += np.sin(2 * np.pi * (3100 * t + 260 * np.sin(38 * t))) * np.sin(np.pi * q)
    return y


W4 = [.3 + i * .5 for i in range(4)]
CUES = [("hook", 0, [0], boom, -14), ("hook", 0, ["C"], coin, -12), ("hook", 1, [.3], boom, -15), ("hook", 1, [.2, 1.3, 2.4], drip, -22),
        ("ta", 0, [1.45], sip, -25), ("ta", 1, [.35 + i * .714 for i in range(6)], step, -24), ("ta", 2, [.1], boom, -19), ("ta", 4, [.7], ding, -18),
        ("ta", 5, [1.5 + i * .63 for i in range(4)], step, -22), ("ta", 6, [.2 + i * .68 for i in range(6)], step, -21),
        ("night1", 0, [.1], engine, -20), ("night1", 1, [.1, .45, .8], key, -24), ("night1", 2, [.3], ding, -21), ("night1", 2, [1.0], hum, -15), ("night1", 3, [.1], coin, -14),
        ("night1", 4, [1.5], ding, -18), ("night1", 4, [.3, 1.4, 2.5], drip, -22), ("night1", 5, [.5], engine, -20), ("night1", 5, [.1 + i * .98 for i in range(4)], swish, -25), ("night1", 6, [2.3], boom, -22),
        ("night2", 0, [0], engine, -20), ("night2", 1, [1.3], coin, -15), ("night2", 1, [.4], engine, -23), ("night2", 3, [0], engine, -19), ("night2", 3, [2.2], boom, -18),
        ("night2", 4, [.3], heart, -16), ("night2", 5, [1.4], ding, -18), ("night2", 7, W4, step, -23),
        ("night3", 0, [1.2], zap, -24), ("night3", 0, [2.0], thunder, -17), ("night3", 1, [.2], printer, -25), ("night3", 2, [.35], thunder, -15), ("night3", 3, [.5], creak, -27),
        ("night3", 4, [0], static, -27), ("night3", 4, [1.2], boom, -14), ("night3", 5, [0, .2, .4, .6], step, -20), ("night3", 6, [.6], boom, -16), ("night3", 7, [1.6], creak, -24), ("night3", 7, [2.6], heart, -16),
        ("beer", 0, [0], engine, -20), ("beer", 1, [.3], fizz, -18), ("beer", 4, [.7], printer, -18), ("beer", 4, [2.4], boom, -17),
        ("slip", 0, [.1], page, -20), ("slip", 0, [2.4], ding, -18), ("slip", 1, [.6], heart, -17), ("slip", 2, [1.0], zap, -26), ("slip", 3, [.9], key, -15), ("slip", 3, ["R"], beep, -20), ("slip", 3, ["R"], boom, -14),
        ("slip", 4, [.1 + i * .22 for i in range(9)], key, -20), ("slip", 5, [.3], jingle, -20), ("slip", 5, [2.4], door, -15), ("slip", 5, [2.7], engine, -19), ("slip", 6, [.2], hum, -15), ("slip", 6, [2.2], hum, -18),
        ("night4", 1, [.2], creak, -22), ("night4", 1, [1.0], boom, -17), ("night4", 2, [.6], jingle, -18), ("night4", 2, [2.2], ding, -18), ("night4", 3, [.2, 1.3], heart, -13), ("night4", 4, [.3], thunder, -19),
        ("night4", 5, [.2, .9], jingle, -23), ("night4", 5, [0], warm, -25), ("night4", 6, [.6, 1.9, 3.0], drip, -20), ("night4", 7, W4, step, -23),
        ("radio", 0, [.7], static, -20), ("radio", 1, [0], warm, -23), ("radio", 2, [0], static, -31), ("radio", 2, [1.6], ding, -21), ("radio", 3, [0], static, -26), ("radio", 3, [1.4], heart, -16),
        ("dark", 0, [.55], breaker, -9), ("dark", 0, [.8], boom, -13), ("dark", 1, [.3 + i * .85 for i in range(4)], step, -14), ("dark", 2, [.1, .9, 1.7, 2.5], heart, -12), ("dark", 3, [.2, .9], step, -17),
        ("dark", 4, [.4], whoosh, -23), ("dark", 5, [.1, 1.1], heart, -16),
        ("truth", 0, [.2, .9], page, -18), ("truth", 0, [2.4], ding, -18), ("truth", 1, [2.2], ding, -20), ("truth", 1, [.4], thunder, -23), ("truth", 2, [0], warm, -25), ("truth", 3, [2.4], ding, -20), ("truth", 4, [1.6], jingle, -20), ("truth", 4, [2.2], ding, -20),
        ("truth", 5, [2.2], ding, -20), ("truth", 6, [0], warm, -23), ("truth", 7, [0], warm, -23), ("truth", 8, [0], warm, -22), ("truth", 8, [2.2], ding, -20), ("truth", 9, [.6, 1.9], coin, -19), ("truth", 9, [0], warm, -22), ("truth", 9, [4.0], drip, -20),
        ("bye", 0, [.6], whoosh, -22), ("bye", 0, [0], warm, -20), ("bye", 1, [.7], key, -15), ("bye", 1, ["R"], breaker, -13), ("bye", 1, ["R"], birds, -26), ("bye", 2, [0], warm, -20), ("bye", 2, [.4], birds, -27), ("bye", 2, [.2], jingle, -24),
        ("home", 0, ["R"], engine, -23), ("home", 1, [0], warm, -20), ("home", 1, [0, .24, .48, .72], step, -22), ("home", 2, [.3], birds, -27), ("home", 3, [0], warm, -21), ("home", 4, [.4], bell, -21), ("home", 4, [0], warm, -23),
        ("cliff", 0, ["R"], boom, -13), ("cliff", 0, ["R"], coin, -15), ("cliff", 0, [.3, 1.5], drip, -19)]
tl = json.load(open(f"{B}/timeline.json"))
st = {}
for ln in tl["lines"]:
    st.setdefault(ln["scene"], []).append(ln["start"])
keys = list(st)
END = {k: st[keys[n + 1]][0] if n + 1 < len(keys) else tl['duration'] for n, k in enumerate(keys)}
out = np.zeros(int((tl["duration"] + 3) * SR))
for sc, i, offs, fn, db in CUES:
    for o in offs:
        if o == "C":                       # เหรียญกระทบถาด (ตรงกับภาพใน s_hook)
            o = -.2 + (st[sc][i + 1] - st[sc][i]) * .42 + .52
        elif o == "R":                     # จุดตัดมุมกล้องที่ 2 ของบรรทัด (two())
            nx = st[sc][i + 1] if i + 1 < len(st[sc]) else END[sc]
            o = -.2 + (nx - st[sc][i]) * {"slip": .45, "bye": .42, "home": .48, "cliff": .5}[sc]
        y = fn()
        y = y / np.abs(y).max() * 10 ** (db / 20)
        a = int((st[sc][i] + o) * SR)
        out[a:a + len(y)] += y[:max(0, len(out) - a)]
sf.write(f"{B}/sfx.wav", np.clip(out, -.95, .95).astype(np.float32), SR)
print("sfx ok")
