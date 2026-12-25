"""ประกอบเสียงพากย์จากเทปดิบของ Gemini แบบต่อเนื่อง (ไม่หั่นกลางคำ)
เทปมีท่อนที่โมเดลพูดนอกบทนำหน้า -> ใช้เฉพาะช่วงที่อ่านบทจริง · P = วินาทีเริ่มของแต่ละบรรทัดในเทป (ถอดเสียงตรวจแล้ว)
ปรับเฉพาะช่องเงียบ: ตัดกลางช่องเงียบ ครอสเฟด 30ms · ช่องสั้นไปเติมความเงียบให้ได้จังหวะหายใจ"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "../../build/pinto_2000")
sys.path.insert(0, HERE)
from script import SCENES  # noqa: E402

SR = 48000
TAKE = [
    ("ad2ed06fefafcdb9", [0, 4.06, 7.64, 11.46, 13.91, 17.29, 19.53, 21.00, 23.38, 27.44], 30.78),
    ("3593bdd57a41cf71", [30.17, 32.71, 34.09, 36.93, 38.91, 41.62, 44.36, 47.90, 50.20, 53.92, 55.59, 58.87, 61.53, 63.58, 67.33, 70.06, 73.51, 76.83], 80.19),
    ("bbcacb20cd6a47ef", [30.08, 32.52, 35.09, 40.28, 41.97, 44.83, 46.50, 49.20, 52.15, 55.68, 59.45, 61.54, 64.54, 66.96, 70.09, 72.96, 76.56, 79.43], 79.80),
    ("c7500aeda86d4df1", [30.18, 32.49, 34.87, 37.61, 40.91, 45.22, 48.24, 51.64, 54.61, 56.34, 57.51, 61.15, 62.92, 66.78, 70.01, 72.97, 74.05, 75.89], 78.68),
    ("2fff600b396e0675", [29.99, 31.97, 34.65, 37.76, 40.17, 43.29, 45.66, 48.83, 52.79, 54.40, 56.66, 59.83, 62.59, 66.85, 70.72, 73.94, 78.31], 80.81),
    ("40c6b3401ee0ff70", [91.83, 93.83, 97.27, 99.75, 102.48, 105.53, 108.74, 112.46, 114.24, 117.23, 121.47, 123.80, 125.75, 129.73, 131.74, 134.33, 136.13], 138.72)]
IN_MAX, LINE, SCENE = .5, (.42, .62), 1.0       # เงียบกลางบรรทัดไม่เกิน / ระหว่างบรรทัด (ต่ำสุด, สูงสุด) / ระหว่างฉาก
HOLD = {5: .4, 8: .3, 11: .8, 22: .5, 24: .3, 30: .3, 45: 1.0, 51: .4, 54: .8, 55: .7, 60: .3, 61: .8, 62: .4, 67: .5, 69: .7, 72: .7, 77: .5, 81: .5, 83: .6, 84: .9, 85: .4, 87: .5, 88: .3, 89: .5,
        90: .9, 91: .5, 94: .6, 95: .7, 96: .7}     # บรรทัด -> เงียบเพิ่มให้คนดูซึมกับภาพ
XF = int(.03 * SR)
FI = np.linspace(0, 1, XF, dtype=np.float32)


def dec(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", "highpass=f=60,acompressor=threshold=-22dB:ratio=2:attack=15:release=220", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()


def declick(v):
    """ปิดเสียงแกร๊กสั้น ๆ (เบามาก โดดเดี่ยวในช่วงเงียบ) ให้เงียบสนิท ไม่แตะคำพูด"""
    h = SR // 100
    e = np.array([np.sqrt((v[k:k + h] ** 2).mean()) for k in range(0, len(v), h)])
    on = np.flatnonzero(e > .004)
    isl = [[on[0], on[0] + 1]]
    for k in on[1:]:
        if k - isl[-1][1] < 7:
            isl[-1][1] = k + 1
        else:
            isl.append([k, k + 1])
    for q in range(1, len(isl)):
        a, b = isl[q]
        u = a - isl[q - 1][1]
        w = (isl[q + 1][0] if q + 1 < len(isl) else len(e)) - b
        if b - a < 22 and u >= 10 and w >= 14 and e[a:b].max() < .035:
            v[(a - 6) * h:(b + 6) * h] = 0
            print("ปิดเสียงแกร๊ก %.2f วิ" % (a / 100))


def main():
    T = [(n, s) for n, ls in SCENES for s in ls]
    out, marks, i, pos = [np.zeros(int(.3 * SR), np.float32)], [], 0, .3
    for h, P, end in TAKE:
        x = dec(f"{B}/tts_cache/{h}.wav")
        k = SR // 100
        e = np.array([np.sqrt((x[q:q + k] ** 2).mean()) for q in range(0, len(x) - k, k)])
        q0, q1 = int(P[0] * 100), int(end * 100)
        qt = e < max(.0042, np.percentile(e[q0:q1], 5) * 2.5)
        S, j = [], q0
        while j < q1:
            m = j
            while m < q1 and qt[m] == qt[j]:
                m += 1
            if qt[j] and m - j >= 7:
                S.append((j / 100, m / 100))
            j = m
        cut = {}
        for q in range(1, len(P)):
            g = min(S, key=lambda g: abs(g[1] - P[q]))
            assert abs(g[1] - P[q]) < .16 and g not in cut, (i + q, P[q], g)
            cut[g] = i + q
        a = max(0, P[0] - .05)
        seg = []                                   # (เริ่ม, จบ, เงียบเติม)
        marks.append(pos + P[0] - a)
        cur = pos
        for g in S:
            if g[0] <= P[0]:
                continue
            d = g[1] - g[0]
            if g in cut:
                n = cut[g]
                want = SCENE if T[n][0] != T[n - 1][0] else min(max(d, LINE[0]), LINE[1])
                want += HOLD.get(n - 1, 0)
            else:
                want = min(d, IN_MAX)
            keep = min(d, want)
            b, c = g[0] + keep * .55, g[1] - keep * .45
            pad = want - keep
            if d - keep > .04 or pad > .02:
                seg.append((a, b, pad))
                cur += b - a + pad
                a = c
            if g in cut:
                marks.append(cur + g[1] - a)
        seg.append((a, min(end + .1, len(x) / SR), 0))
        cur += seg[-1][1] - a
        i += len(P)
        last = SCENE if i < len(T) and T[i][0] != T[i - 1][0] else .5
        last += HOLD.get(i - 1, 0)
        y = []
        for a, b, pad in seg:
            s = x[int(round(a * SR)):int(round(b * SR))].copy()
            s[:XF] *= FI
            s[-XF:] *= FI[::-1]
            y += [s, np.zeros(int(pad * SR), np.float32)]
        y.append(np.zeros(int((last - .15) * SR), np.float32))
        y = np.concatenate(y)
        out.append(y)
        pos += len(y) / SR
    v = np.concatenate(out + [np.zeros(3 * SR, np.float32)])
    v *= .9 / np.abs(v).max()
    declick(v)
    for a, b in ((156.34, 156.55), (222.05, 222.36)):    # เสียงหายใจ/ลิ้นค้าง
        v[int(a * SR):int(b * SR)] = 0
    assert len(marks) == len(T) == 98
    dur, L = len(v) / SR, []
    for n, (s, x) in enumerate(T):
        L.append(dict(scene=s, text=x, start=round(marks[n], 3), end=round((marks[n + 1] if n + 1 < 98 else dur - 2.6) - .05, 3)))
    sc = []
    for z in L:
        if not sc or sc[-1]["name"] != z["scene"]:
            sc.append({"name": z["scene"], "start": round(max(0, z["start"] - .2), 3) if sc else 0.0})
    for q, s in enumerate(sc):
        s["end"] = sc[q + 1]["start"] if q + 1 < len(sc) else round(dur, 3)
    sf.write(f"{B}/_n.wav", v, SR, subtype="PCM_16")
    os.replace(f"{B}/_n.wav", f"{B}/narration.wav")
    json.dump(dict(duration=round(dur, 3), lines=L, scenes=sc), open(f"{B}/timeline.json", "w"), ensure_ascii=False)
    print("ยาว", round(dur, 1), "วิ")


main()
