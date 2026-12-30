# lab.py: measurement lines that stick to the 3D picture
import json, math, numpy as np, cairo, cv2
from cap import *
SH = [("ps", 0, 4.4), ("pd", 4.4, 10.1), ("pn", 10.1, 18.3), ("pb", 18.3, 34.95), ("pf", 34.95, 38.35), ("pb", 38.35, 71.1), ("pr", 71.1, 80.3), ("pt", 80.3, 89.22), ("pt2", 89.22, 93.4), ("pt", 93.4, 98.6), ("pt2", 98.6, 101.08), ("pt", 101.08, 103.4), ("pt2", 103.4, 105.5), ("pt3", 105.5, 107.08), ("pt2", 107.08, 113.18), ("pt3", 113.18, 114.65), ("pt2", 114.65, 123.72), ("ph", 123.72, 133.2), ("ph2", 133.2, 134.6), ("pe", 134.6, 139.85)]; TR = {k: {int(f): v for f, v in json.load(open(HERE + f"/{k}_trk.json")).items()} for k in {q[0] for q in SH} - {"ph2"}}; TR["pt"] = TR["pt2"]
YW = (1.0, .84, .16); WH = (1, 1, 1); es = lambda x: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, x)))
# bars: scene, point a, point b, t0, t1, big text, small text, side (+1 right)
BAR = [("pd", "s0", "s1", 5.35, 6.35, "91 cm", "SOIL", -1), ("pd", "c0", "c1", 6.2, 7.15, "30 cm", "CONCRETE", -1), ("pb", "d0", "d1", 24.75, 29.3, "DEPTH", "DEEP", -1), ("pb", "g0", "g1", 30.75, 34.0, "30 cm", "GRAVEL", -1), ("pb", "g1", "f1", 45.6, 47.7, "20 cm", "FLOOR", -1), ("pb", "w0", "w1", 49.4, 50.55, "2.1 m", "WALLS", -1), ("pb", "q0", "q1", 55.55, 57.0, "30 cm", "ROOF", 1), ("pb", "t0", "t1", 68.9, 71.05, "91 cm", "SOIL", -1),
       ("pr", "a0", "a1", 72.9, 80.2, "1/10", "FIRST HALF OF SOIL", 1), ("pr", "a1", "a2", 75.35, 80.2, "1/100", "SECOND HALF", 1), ("pr", "a2", "a3", 77.3, 80.2, "1/1,000", "30 cm CONCRETE", 1), ("pt", "x0", "x1", 118.95, 120.6, "58 cm", "WAY OUT", 0)]
PIN = [("pt", "st", 83.25, 84.9, "90°", "TURN"), ("pt", "wc", 97.5, 99.7, "570 L", "FOR 5 PEOPLE"), ("pt", "fc", 102.6, 105.4, "14 DAYS", "NO COOKING"), ("pt", "ac", 107.9, 110.4, "25 m³", "PER PERSON, EACH HOUR"), ("pt", "bd", 112.3, 113.4, "5 BEDS", None)]
CHIP = [(23.46, 29.5, "STEP 1 OF 12", "DIG"), (29.62, 38.35, "STEP 2 OF 12", "GRAVEL + DRAIN"), (38.5, 42.3, "STEP 3 OF 12", "PLASTIC SHEET"), (42.4, 44.15, "STEP 4 OF 12", "STEEL BARS"), (44.2, 47.75, "STEP 5 OF 12", "CONCRETE FLOOR"), (47.85, 49.7, "STEP 6 OF 12", "OUTSIDE WALLS"), (49.72, 51.35, "STEP 7 OF 12", "ROOM WALLS"), (51.38, 53.7, "STEP 8 OF 12", "STAIRS"), (53.8, 57.05, "STEP 9 OF 12", "ROOF"), (57.1, 61.95, "STEP 10 OF 12", "BLACK TAR"), (62.0, 66.2, "STEP 11 OF 12", "AIR + WAY OUT"), (66.26, 71.1, "STEP 12 OF 12", "SOIL"),
        (90.1, 95.2, "ROOM 1", "WASH"), (95.9, 100.1, "ROOM 2", "WATER"), (100.35, 105.8, "ROOM 3", "FOOD"), (106.05, 110.6, "ROOM 4", "AIR"), (110.85, 113.45, "ROOM 5", "BEDS"), (113.6, 117.15, "ROOM 6", "RADIO"),
        (126.6, 129.85, "AFTER 7 HOURS", "10x WEAKER"), (130.05, 131.95, "AFTER 2 DAYS", "100x WEAKER"), (132.1, 134.55, "AFTER 2 WEEKS", "1,000x WEAKER")]
def chip(im, t):
    for a, b, s, big in CHIP:
        if a <= t < b:
            k = es((t - a) / .10) * es((b - t) / .08); z = 1 + .14 * math.exp(-(t - a) * 15); A = sprite(s, 40, WH)[0]; B = sprite(big, 70, YW)[0]; paste(im, A, 540, 226, 1, k); paste(im, B, 540, 296, min(z, 1000 / B.shape[1]), k)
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
def dress(im, t): draw(im, t); chip(im, t); capt(im, t); brand(im); return im
if __name__ == "__main__":
    import sys, glob
    R = []
    for q in sys.argv[2:]:
        t = float(q); f = round(t * 60); m = next(k for k, a, b in SH if a <= t < b); im = cv2.cvtColor(cv2.resize(cv2.imread(f"o/{m}_{f:05d}.png"), (1080, 1920), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB).copy(); R.append(cv2.resize(dress(im, f / 60), (360, 640), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], cv2.cvtColor(np.vstack([np.hstack(R[i:i + 6]) for i in range(0, len(R) // 6 * 6, 6)]), cv2.COLOR_RGB2BGR))
