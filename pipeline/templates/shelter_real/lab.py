# lab.py: measurement lines that stick to the 3D picture
import json, math, numpy as np, cairo, cv2
from cap import *
SH = [("sh1", 0, 3.75), ("sh2", 3.75, 13.0), ("sh3", 13.0, 30.25)]; TR = {k: {int(f): v for f, v in json.load(open(HERE + f"/{k}_trk.json")).items()} for k, *_ in SH}
YW = (1.0, .84, .16); WH = (1, 1, 1); es = lambda x: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, x)))
# bars: scene, point a, point b, t0, t1, big text, small text, side (+1 right)
BAR = [("sh1", "s0", "s1", .95, 1.95, "91 cm", "SOIL", -1), ("sh1", "c0", "c1", 1.85, 2.85, "30 cm", "CONCRETE", -1), ("sh2", "d0", "d1", 4.75, 7.35, "DEPTH", "DEEP", -1), ("sh2", "g0", "g1", 7.70, 8.40, "30 cm", "GRAVEL", 1), ("sh2", "g1", "f1", 8.42, 9.10, "20 cm", "FLOOR", 1), ("sh2", "w0", "w1", 9.14, 9.98, "2.1 m", "WALLS", 1), ("sh2", "q0", "q1", 10.02, 10.82, "30 cm", "ROOF", 1), ("sh2", "q1", "t1", 10.95, 12.75, "91 cm", "SOIL", 1), ("sh3", "x0", "x1", 26.75, 27.75, "58 cm", "WAY OUT", 0)]
PIN = [("sh3", "st", 16.10, 17.60, "90°", "TURN"), ("sh3", "wc", 19.85, 20.95, "570 L", "WATER"), ("sh3", "fc", 21.60, 22.65, "14 DAYS", "FOOD"), ("sh3", "ac", 23.25, 24.15, "25 m³", "PER PERSON, EACH HOUR"), ("sh3", "bd", 24.66, 25.14, "5 BEDS", None)]
def P(sc, k, t): d = TR[sc]; f = min(max(int(round(t * 60)), min(d)), max(d)); x, y, z = d[f][k]; return np.array([x * 1080, (1 - y) * 1920]), z
def line(im, p, q, w, col, a):
    ov = im.copy(); pi = lambda v: (int(round(v[0] * 8)), int(round(v[1] * 8))); cv2.line(ov, pi(p), pi(q), (12, 10, 10), w + 6, cv2.LINE_AA, 3); cv2.line(ov, pi(p), pi(q), col, w, cv2.LINE_AA, 3); cv2.addWeighted(ov, a, im, 1 - a, 0, im)
def words(im, big, small, cx, cy, a, s=1.0, anchor=0):
    A = sprite(big, int(76 * s), YW)[0]; W = A.shape[1]; B = sprite(small, int((40 if len(small) < 12 else 32) * s), WH)[0] if small else None; W = max(W, B.shape[1] if small else 0); cx = cx + anchor * (W / 2 - 8); cx = min(max(cx, W / 2 + 14), 1080 - W / 2 - 14); paste(im, A, cx, cy - (24 if small else 0) * s, 1, a); small and paste(im, B, cx, cy + 42 * s, 1, a)
def draw(im, t):
    for sc, ka, kb, t0, t1, big, small, sd in BAR:
        if not t0 <= t < t1: continue
        a = es((t - t0) / .14) * es((t1 - t) / .14); g = es((t - t0) / .32); p, zp = P(sc, ka, t); q, zq = P(sc, kb, t)
        if min(zp, zq) < .05: continue
        if big == "DEPTH": k = es((t - 4.8) / 2.3); q = p + (q - p) * max(.02, k); g = 1; big = f"{3.8 * k:.1f} m"
        q = p + (q - p) * g; d = q - p; L = np.hypot(*d)
        if L < 3: continue
        vis = max(p[1], q[1]) < 1225 or big.endswith("m") and small == "DEEP"
        n = np.array([-d[1], d[0]]) / L * 24
        if vis: line(im, p, q, 7, (255, 214, 41), a); line(im, p - n, p + n, 7, (255, 214, 41), a); line(im, q - n, q + n, 7, (255, 214, 41), a)
        m = (p + q) / 2
        if sd == 0: words(im, big, small, m[0], m[1] - 100, a)
        else: words(im, big, small, m[0] + sd * 34, min(max(m[1], 260), 1180), a, 1, sd)
    for sc, k, t0, t1, big, small in PIN:
        if t0 <= t < t1:
            p, z = P(sc, k, t); a = es((t - t0) / .12) * es((t1 - t) / .12)
            if z > .05: words(im, big, small, min(max(p[0], 200), 880), min(max(p[1], 330), 1130), a, 1.12 + .10 * math.exp(-(t - t0) * 14))
def dress(im, t): draw(im, t); capt(im, t); brand(im); return im
if __name__ == "__main__":
    import sys
    R = []
    for nm, f in (("sh1", 84), ("sh1", 132), ("sh2", 354), ("sh2", 522), ("sh2", 570), ("sh2", 684), ("sh3", 996), ("sh3", 1236), ("sh3", 1440), ("sh3", 1620)):
        im = cv2.cvtColor(cv2.resize(cv2.imread(f"o/{nm}_{f:05d}.png"), (1080, 1920), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB).copy(); R.append(cv2.resize(dress(im, f / 60), (400, 711), interpolation=cv2.INTER_AREA))
    cv2.imwrite("/tmp/lab.png", cv2.cvtColor(np.vstack([np.hstack(R[:5]), np.hstack(R[5:])]), cv2.COLOR_RGB2BGR))
