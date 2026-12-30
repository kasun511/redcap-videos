# lab.py: measurement lines that stick to the 3D picture
import json, math, numpy as np, cairo, cv2
from cap import *
SH = [("za", 0, 2.97), ("zb", 2.97, 6.77), ("zc", 6.77, 10.3), ("zd", 10.3, 17.02), ("zc", 17.02, 19.77), ("ze", 19.77, 24.22), ("zf", 24.22, 28.72), ("zg", 28.72, 32.72), ("zh", 32.72, 36.58), ("zi", 36.58, 40.92), ("zj", 40.92, 49.42), ("zk", 49.42, 55.12), ("zl", 55.12, 61.42), ("zm", 61.42, 70.82), ("zn", 70.82, 76.82), ("zo", 76.82, 84.02), ("zp", 84.02, 92.0), ("zq", 92.0, 97.32), ("zr", 97.32, 104.22), ("zs", 104.22, 109.10)]; TR = {k: {int(f): v for f, v in json.load(open(HERE + f"/{k}_trk.json")).items()} for k in {q[0] for q in SH}}
YW = (1.0, .84, .16); WH = (1, 1, 1); es = lambda x: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, x)))
# bars: scene, point a, point b, t0, t1, big text, small text, side (+1 right)
BAR = [("zf", "a", "b", 27.3, 28.68, "+7-8 °C", "2-WEEK US TEST", 1)]
PIN = [("zd", "b", 14.55, 16.95, "UP TO 90%", "OF THE DUST"), ("zg", "a", 31.1, 32.68, "5 x 100 W", "BODY HEAT"), ("zj", "a", 42.95, 45.4, "99 MEN", "ONE SHELTER"), ("zj", "a", 47.0, 49.3, "34 OF 99", "HEAT RASH"), ("zl", "l", 58.65, 61.35, "4 LITRES", "TO DRINK"), ("zl", "r", 59.4, 61.35, "4 LITRES", "ALL THE REST"), ("zn", "a", 73.95, 76.75, "78 dB", "THE LOUDEST SNORING"), ("zr", "a", 102.3, 104.1, "41 YEARS", "AND STILL MARRIED")]
CHIP = [(3.05, 6.7, "TRUE STORY", "1959"), (10.35, 16.95, "HOUR 1", "CLOTHES OFF"), (17.1, 24.15, "DAY 1", "DOOR STAYS SHUT"), (24.28, 32.65, "DAY 2", "THE HEAT"), (32.78, 36.5, "DAY 2", "WET WALLS"), (36.64, 40.85, "DAY 2", "FRESH AIR"), (41.0, 49.35, "US NAVY TEST", "1962"), (49.48, 55.05, "DAY 4", "THE BUCKET"), (55.18, 61.35, "DAY 5", "WATER"), (61.48, 70.75, "DAY 7", "COLD BEANS"), (70.88, 76.75, "AT NIGHT", "SNORING"), (76.88, 83.95, "DAY 10", "NOTHING TO DO"), (84.08, 91.95, "DAY 14", "1,000x WEAKER"), (92.06, 94.68, "DAY 14", "SHORT TRIPS ONLY"), (94.76, 97.25, "FROM THE GARDEN", "EAT NOTHING"), (97.38, 104.15, "BACK TO 1959", "THEY MADE IT")]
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
