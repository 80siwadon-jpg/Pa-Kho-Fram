"""ตรวจว่าศอกเคลื่อนต่อเนื่อง: สุ่มเส้นทางมือ 3000 เส้น หาจุดที่ศอกขยับเร็วกว่ามือผิดปกติ"""
import math, os, random, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../src")]
import cast as C
random.seed(1); R = []
P = lambda: (random.uniform(-150, 320), random.uniform(20, 470))
for _ in range(3000):
    a, b, p = P(), P(), None
    for i in range(401):
        u = i / 400; t = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); e = C.elbow((96, 198), t, 1)[0]
        if p: R.append((math.dist(e, p) / max(1e-6, math.dist(a, b) / 400), t))
        p = e
R.sort(key=lambda q: -q[0]); n = len(R)
print("สูงสุด", round(R[0][0], 1), "ที่", [round(v) for v in R[0][1]], "| p99.9", round(R[n // 1000][0], 1), "| p99", round(R[n // 100][0], 1), "| จุดแย่:", {(round(t[0] / 20) * 20, round(t[1] / 20) * 20) for q, t in R[:300]})
