"""แก้จังหวะเสียงหลัง gemini_tts: ย้ายจุดตัดบรรทัดที่เลื่อน (ฟังทวนแล้ว) + หดช่องเงียบยาวให้กระชับ
อ่านจาก build/pump_0200/raw/{narration.wav,timeline.json} (สำเนาผล gemini_tts) -> เขียน build/pump_0200/"""
import json, os
import numpy as np, soundfile as sf
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../build/pump_0200")
CUT = {58: (220.355, 223.5), 59: (223.6, 226.38), 60: (226.45, 230.535), 64: (244.244, 247.86), 65: (247.95, 251.33), 66: (251.39, 255.41), 67: (255.49, 259.784)}
MUTE = [(237.8, 237.9), (267.28, 267.45)]            # เสียงแทรกสั้น ๆ ที่ไม่ใช่คำพูด
LONG, KEEP = .36, .28                               # เงียบเกิน LONG -> เหลือ KEEP
x, sr = sf.read(f"{B}/raw/narration.wav"); T = json.load(open(f"{B}/raw/timeline.json"))
for i, (a, b) in CUT.items(): T["lines"][i].update(start=a, end=b)
for a, b in MUTE: x[int(a * sr):int(b * sr)] = 0
h = sr // 100; e = np.array([np.sqrt((x[k:k + h] ** 2).mean()) for k in range(0, len(x), h)]) < .008
drop, i = [], 0
while i < len(e):
    j = i
    while j < len(e) and e[j] == e[i]: j += 1
    if e[i] and i and j < len(e) and (j - i) / 100 > LONG: m = (i + j) / 200; r = ((j - i) / 100 - KEEP) / 2; drop.append((m - r, m + r))
    i = j
F = lambda t: t - sum(max(0, min(t, b) - a) for a, b in drop)
out, p, f = [], 0, int(.004 * sr)
for a, b in drop + [(len(x) / sr, None)]:
    s = x[p:int(a * sr)].copy(); s[:f] *= np.linspace(0, 1, len(s[:f])); s[-f:] *= np.linspace(1, 0, len(s[-f:])); out.append(s); p = int(b * sr) if b else p
for l in T["lines"]: l["start"], l["end"] = round(F(l["start"]), 3), round(F(l["end"]), 3)
T["duration"] = round(F(T["duration"]), 3)
for q in T["scenes"]: q["start"], q["end"] = round(F(q["start"]), 3), round(F(q["end"]), 3)
sf.write(f"{B}/narration.wav", np.concatenate(out), sr, subtype="PCM_16"); json.dump(T, open(f"{B}/timeline.json", "w"), ensure_ascii=False)
print("ตัดเงียบ", len(drop), "ช่วง", round(sum(b - a for a, b in drop), 1), "วิ ->", T["duration"])
