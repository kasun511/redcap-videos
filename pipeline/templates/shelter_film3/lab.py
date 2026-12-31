# lab.py: measurement lines that stick to the 3D picture
import json, math, numpy as np, cairo, cv2
from cap import *
SH = [("a0", 0, 6.35), ("b1", 6.35, 12.61), ("c1", 12.61, 20.62), ("c2", 20.62, 25.02), ("d1", 25.02, 32.62), ("d2", 32.62, 39.02), ("e1", 39.02, 45.22), ("e2", 45.22, 51.08), ("f0", 51.08, 55.1), ("f1", 55.1, 60.72), ("g1", 60.72, 66.12), ("h1", 66.12, 68.62), ("h2", 68.62, 74.82), ("i1", 74.82, 81.48), ("j1", 81.48, 86.22), ("j2", 86.22, 88.32), ("k1", 88.32, 92.62), ("k2", 92.62, 94.88), ("l1", 94.88, 98.78), ("l2", 98.78, 102.02), ("m1", 102.02, 105.38), ("m2", 105.38, 109.92), ("n1", 109.92, 113.02), ("n2", 113.02, 117.02), ("o1", 117.02, 121.5), ("p1", 121.5, 127.3), ("p2", 127.3, 131.19)]; TR = {k: {int(f): v for f, v in json.load(open(HERE + f"/{k}_trk.json")).items()} for k in {q[0] for q in SH}}
YW = (1.0, .84, .16); WH = (1, 1, 1); es = lambda x: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, x)))
# bars: scene, point a, point b, t0, t1, big text, small text, side (+1 right)
BAR = [("c1", "wl", "lo", 19.35, 20.55, "2 m", "LOWER", 1)]
PIN = [("c1", "a", 13.7, 15.9, "GROUND WATER", None), ("c2", "p", 21.05, 24.9, "2 PUMPS", None), ("c2", "s", 21.9, 24.9, "SENSOR", None), ("c2", "b", 22.95, 24.9, "BATTERY", None), ("d1", "a", 30.95, 32.5, "HOLES INSIDE", None), ("d2", "s", 35.95, 37.3, "STEEL STAYS", None), ("e2", "g", 46.95, 48.2, "FRESH AIR", None), ("e2", "d", 48.75, 51.0, "DRIES THE AIR", None), ("f1", "so", 55.5, 57.0, "SIGNAL STOPS HERE", None), ("f1", "an", 58.05, 58.75, "ANTENNA", None), ("g1", "a", 64.7, 66.0, "AIR LEAKS", None), ("h2", "s", 69.4, 71.2, "ULTRASOUND", None), ("h2", "l", 72.85, 73.95, "LEAK", None), ("j1", "s", 84.65, 85.25, "GAS SENSOR", None), ("j1", "f", 85.35, 86.15, "FAN", None), ("n1", "a", 111.4, 113.0, "FRESH AIR", None), ("p1", "b", 122.1, 123.0, "BATTERY", None), ("p1", "w", 123.45, 124.1, "PUMPS", None), ("p1", "a", 124.35, 125.0, "AIR", None), ("p1", "f", 126.1, 127.2, "DRY", None)]
CHIP = [(12.75, 16.0, "PROBLEM 1 OF 8", "WATER"), (16.2, 24.9, "FIX 1 OF 8", "WELLS + BACKUP POWER"), (25.15, 32.5, "PROBLEM 2 OF 8", "HOLES IN THE WALL"), (32.75, 38.9, "FIX 2 OF 8", "WATER-JET ROBOT"), (39.15, 45.1, "PROBLEM 3 OF 8", "WET WALLS"), (45.35, 51.0, "FIX 3 OF 8", "KEEP IT DRY"), (51.2, 56.75, "PROBLEM 4 OF 8", "NO SIGNAL"), (56.95, 60.6, "FIX 4 OF 8", "ANTENNA OUTSIDE"), (60.85, 66.0, "PROBLEM 5 OF 8", "AIR LEAKS"), (66.25, 74.7, "FIX 5 OF 8", "TIGHT SEALS"), (74.95, 80.25, "PROBLEM 6 OF 8", "BATTERY GAS"), (81.6, 88.2, "FIX 6 OF 8", "FIREPROOF ROOM"), (88.45, 94.8, "PROBLEM 7 OF 8", "NUCLEAR PULSE"), (95.0, 101.9, "FIX 7 OF 8", "STEEL SKIN"), (102.15, 109.8, "PROBLEM 8 OF 8", "BAD AIR"), (110.05, 116.9, "FIX 8 OF 8", "FILTERS + HAND PUMP"), (117.15, 127.2, "THE REAL TEST", "STORM, NO POWER")]
GN = (.25, 1., .45); RDD = (1., .30, .22); NUM = [("b1", 9.62, 12.55, RDD), ("p2", 127.72, 130.40, GN)]
def chip(im, t):
    for a, b, s, big in CHIP:
        if a <= t < b:
            k = es((t - a) / .10) * es((b - t) / .08); z = 1 + .14 * math.exp(-(t - a) * 15); A = sprite(s, 40, WH)[0]; B = sprite(big, 70, GN if s.startswith("FIX") else YW)[0]; paste(im, A, 540, 226, 1, k); paste(im, B, 540, 296, min(z, 1000 / B.shape[1]), k)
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
        if big == "DEPTH": k = es((t - 24.9) / 3.6); q = p + (q - p) * max(.02, k); g = 1; big = f"{3.8 * k:.1f} m"
        q = p + (q - p) * g; d = q - p; L = np.hypot(*d)
        if L < 3: continue
        vis = max(p[1], q[1]) < 1225 or big.endswith("m") and small == "DEEP"
        n = np.array([-d[1], d[0]]) / L * 24
        if vis: line(im, p, q, 7, (255, 214, 41), a); line(im, p - n, p + n, 7, (255, 214, 41), a); line(im, q - n, q + n, 7, (255, 214, 41), a)
        m = (p + q) / 2
        if sd == 0: words(im, big, small, m[0], m[1] - 100, a)
        else:
            sd = 1 if m[0] < 330 else sd; words(im, big, small, m[0] + sd * 34, min(max(m[1], 440), 1180), a, 1, sd)
    for sc, k, t0, t1, big, small in PIN:
        if t0 <= t < t1:
            p, z = P(sc, k, t); a = es((t - t0) / .12) * es((t1 - t) / .12)
            if z > .05: words(im, big, small, min(max(p[0], 200), 880), min(max(p[1], 450), 1130), a, 1.12 + .10 * math.exp(-(t - t0) * 14))
def disc(im, x, y, r, col, a):
    ov = im.copy(); c = (int(round(x * 8)), int(round(y * 8))); cv2.circle(ov, c, int((r + 6) * 8), (12, 10, 10), -1, cv2.LINE_AA, 3); cv2.circle(ov, c, int(r * 8), tuple(int(v * 255) for v in col), -1, cv2.LINE_AA, 3); cv2.addWeighted(ov, a, im, 1 - a, 0, im)
def nums(im, t):
    for sc, t0, t1, col in NUM:
        if not t0 <= t < t1: continue
        for i in range(8):
            ti = t0 + (.16 if sc == "b1" else .13) * i; u = t - ti
            if u < 0: continue
            p, z = P(sc, f"n{i + 1}", t); a = es(u / .08) * es((t1 - t) / .10); r = 40 * (1 + .45 * math.exp(-u * 14) * math.cos(u * 22)); disc(im, p[0], p[1], r, col, a); paste(im, sprite(str(i + 1), 58, WH)[0], p[0], p[1] - 2, r / 40, a)
def ppm(im, t):
    """the number on the CO2 meter. indoor air to bad air; more than 1,000 is over the Canadian long-term limit"""
    if not 105.38 <= t < 109.92: return
    v = 600 + 2400 * es((t - 105.5) / 3.9) ** 1.1; v = int(v // 20 * 20); p, z = P("m2", "n", t); c, _ = P("m2", "c", t); d, _ = P("m2", "d", t); w = abs(d[0] - c[0]); col = GN if v < 1000 else YW if v < 2000 else RDD; A = sprite(f"{v:,}", 120, col, .10)[0]; k = w * .92 / A.shape[1]; paste(im, A, p[0], p[1] - w * .03, k); B = sprite("CO2 ppm", 60, WH, .10)[0]; paste(im, B, p[0], p[1] + w * .20, w * .50 / B.shape[1])
def dress(im, t): ppm(im, t); nums(im, t); return dress_(im, t)
def dress_(im, t): draw(im, t); chip(im, t); capt(im, t); brand(im); return im
if __name__ == "__main__":
    # nearest finished test picture of the scene; labels are drawn for the time of THAT picture
    import sys, glob
    R = []
    for q in sys.argv[2:]:
        t = float(q); m = next(k for k, a, b in SH if a <= t < b); F = sorted(glob.glob(f"o/{m}_*.png"), key=lambda p: abs(int(p[-9:-4]) / 60 - t))
        if not F: print("none", m); continue
        f = int(F[0][-9:-4]); im = cv2.cvtColor(cv2.resize(cv2.imread(F[0]), (1080, 1920), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB).copy(); r = cv2.resize(dress(im, f / 60), (330, 587), interpolation=cv2.INTER_AREA).copy(); cv2.putText(r, f"{m} {f/60:.2f}", (4, 580), 0, .5, (255, 255, 0), 1); R.append(r)
    while len(R) % 6: R.append(np.zeros_like(R[0]))
    cv2.imwrite(sys.argv[1], cv2.cvtColor(np.vstack([np.hstack(R[i:i + 6]) for i in range(0, len(R), 6)]), cv2.COLOR_RGB2BGR))
