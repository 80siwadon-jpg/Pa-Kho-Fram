"""ประกอบเสียงพากย์จากไฟล์ดิบของ Gemini แบบต่อเนื่อง (ห้ามหั่นกลางคำ: หั่นถี่ = หางคำขาด + เสียงแปะเหมือนไฟช็อต)
ตำแหน่งบรรทัดมาจากผล gemini_tts (build/pump_0200/raw/) -> หาในไฟล์ดิบด้วย cross-correlation
แล้วแก้เฉพาะช่องเงียบยาว: ตัดกลางช่องเงียบ ครอสเฟด 30ms"""
import json, os, subprocess
import numpy as np, soundfile as sf
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../build/pump_0200")
SR, TP = 48000, 1.05
CHUNK = [("ee809f72a66527ae", 9), ("ad6c8c843aa9271b", 7), ("33f8ba19497b5a72", 8), ("5f838ceaa120cb6e", 13), ("66f536754ef802d5", 7),
         ("633ab8a1dfcf758d", 12), ("7a2607e3ff7e7703", 6), ("8212702d5974e1d8", 10), ("48f38616f7f0b31a", 9)]
CUT = {58: 220.355, 59: 223.6, 60: 226.45, 64: 244.244, 65: 247.95, 66: 251.39, 67: 255.49}   # จุดเริ่มที่ฟังทวนแล้ว
IN_MAX, LINE, SCENE = .40, .34, .55          # เพดานเงียบกลางบรรทัด / ระหว่างบรรทัด / ระหว่างฉาก


def dec(p, af):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()


def find(x, s):
    n = 1 << int(np.ceil(np.log2(len(x) + len(s))))
    c = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(s, n)), n)[:len(x) - len(s)]
    q = np.concatenate([[0], np.cumsum(x.astype(np.float64) ** 2)]); e = np.sqrt(np.maximum(q[len(s):] - q[:-len(s)], 1e-6))[:len(c)]
    q = c / e / np.linalg.norm(s)
    return int(q.argmax()), float(q.max())


def main():
    old, sr = sf.read(f"{B}/raw/narration.wav", dtype="float32")
    T = json.load(open(f"{B}/raw/timeline.json")); L = T["lines"]
    for i, a in CUT.items(): L[i]["start"] = a
    out, t, i, worst = [], .3, 0, 1
    out.append(np.zeros(int(.3 * SR), np.float32))
    xf = int(.03 * SR); fi = np.linspace(0, 1, xf, dtype=np.float32)
    marks = []
    for h, n in CHUNK:
        w = dec(f"{B}/tts_cache/{h}.wav", f"highpass=f=70,atempo={TP},acompressor=threshold=-20dB:ratio=3:attack=5:release=80")
        x = dec(f"{B}/tts_cache/{h}.wav", "highpass=f=60,acompressor=threshold=-22dB:ratio=2:attack=15:release=220")
        k = SR // 100
        e = np.array([np.sqrt((x[q:q + k] ** 2).mean()) for q in range(0, len(x) - k, k)])
        qt = e < max(.0035, np.percentile(e, 5) * 2.5)
        S, j = [], 0                          # ช่องเงียบ (เริ่ม, จบ) วินาที เผื่อหางคำ .09 หัวคำ .06
        while j < len(qt):
            m = j
            while m < len(qt) and qt[m] == qt[j]: m += 1
            if qt[j] and (m - j) >= 5: S.append((j / 100, m / 100))
            j = m
        P = []
        for q in range(n):
            a = L[i + q]["start"]; s = old[int((a + .04) * sr):int((a + .75) * sr)]
            p, sc = find(w, s); worst = min(worst, sc); P.append((p / SR - .04) * TP)
        assert P == sorted(P), (h, P)
        cut = {}                              # บรรทัด -> ช่องเงียบก่อนหน้า
        for q in range(1, n):
            g = min(S, key=lambda g: abs(g[1] - P[q] - .04)); cut[g] = i + q
            if abs(g[1] - P[q]) > .15: print("ตรวจ", i + q, h, round(P[q], 2), g)
        first = next((g for g in S if g[0] < .02), (0, 0)); last = S[-1] if S[-1][1] > len(x) / SR - .05 else (len(x) / SR, len(x) / SR)
        a0 = max(0, first[1] - .06); pos = a0; seg = []
        marks.append([i, None]); base = sum(map(len, out)) / SR; cur = 0.0
        marks[-1][1] = base + first[1] - a0
        for g in S:
            if g[1] <= first[1] or g[0] >= last[0]: continue
            lim = IN_MAX
            if g in cut: lim = SCENE if L[cut[g]]["scene"] != L[cut[g] - 1]["scene"] else LINE
            d = g[1] - g[0]; keep = min(d, lim)
            if d - keep > .04:                 # หั่นเฉพาะกลางช่องเงียบ
                b = g[0] + keep * .55; c = g[1] - keep * .45
                seg.append((pos, b)); cur += b - pos; pos = c
            if g in cut: marks.append([cut[g], base + cur + g[1] - pos])
        z = min(last[0] + .12, len(x) / SR); seg.append((pos, z))
        y = None
        for a, b in seg:
            s = x[int(a * SR):int(b * SR)].copy()
            if y is None: s[:xf] *= fi; y = s
            else:                              # ครอสเฟดโดยไม่กินเวลา
                pre = x[max(0, int(a * SR) - xf):int(a * SR)]
                y[-xf:] = y[-xf:] * (1 - fi) + pre * fi; y = np.concatenate([y, s])
        y[-2 * xf:] *= np.linspace(1, 0, 2 * xf, dtype=np.float32)
        out.append(y); i += n
        if i < len(L):
            sg = SCENE if L[i]["scene"] != L[i - 1]["scene"] else LINE
            out.append(np.zeros(int((sg - .18) * SR), np.float32))
    v = np.concatenate(out); end = len(v) / SR; dur = end + 3
    v = np.concatenate([v, np.zeros(3 * SR, np.float32)]); v *= .9 / np.abs(v).max()
    assert [m[0] for m in marks] == list(range(len(L))), [m[0] for m in marks]
    for q, (_, a) in enumerate(marks):
        L[q]["start"] = round(a, 3); L[q]["end"] = round((marks[q + 1][1] if q + 1 < len(L) else end) - .05, 3)
    sc = []
    for l in L:
        if not sc or sc[-1]["name"] != l["scene"]: sc.append({"name": l["scene"], "start": round(max(0, l["start"] - .2), 3) if sc else 0.0})
    for q, s in enumerate(sc): s["end"] = sc[q + 1]["start"] if q + 1 < len(sc) else round(dur, 3)
    T.update(duration=round(dur, 3), lines=L, scenes=sc)
    sf.write(f"{B}/narration.wav", v, SR, subtype="PCM_16"); json.dump(T, open(f"{B}/timeline.json", "w"), ensure_ascii=False)
    print("ความเหมือนต่ำสุด", round(worst, 3), "ยาว", round(dur, 1), "วิ")


main()
