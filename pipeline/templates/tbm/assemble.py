# assemble.py : tighten the pauses, make vo.wav and timeline.json (script words with times)
import json, numpy as np, wave, re, difflib
from script import LINES
A = json.load(open("tb1_asr.json")); w = wave.open("/tmp/tb1_s.wav"); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768
G = [(1.76, 2.20, .34), (3.05, 3.57, .42), (5.67, 5.95, .20), (7.25, 7.84, .44), (9.15, 9.93, .56), (10.76, 11.22, .36), (12.90, 13.71, .78), (15.34, 16.02, .46), (17.40, 17.70, .22), (18.95, 19.88, .62), (21.34, 21.84, .42), (22.61, 23.09, .30), (24.44, 25.11, .56), (27.49, 28.37, .50), (29.37, 29.79, .38), (33.67, 34.56, .62), (36.36, 36.60, .20), (38.53, 38.82, .22), (40.02, 40.87, .56), (42.32, 42.89, .44), (46.79, 47.51, .62), (49.39, 49.81, .34), (50.73, 51.43, .44), (52.90, 53.38, .38), (55.83, 56.71, .58), (58.64, 59.29, .30), (60.74, 61.41, .46), (62.34, 62.77, .31), (63.07, 63.43, .32), (63.75, 64.56, .56), (67.71, 68.43, .50), (71.11, 71.90, .50), (73.26, 73.59, .24), (74.87, 75.32, .26), (76.95, 77.81, .62), (78.45, 79.16, .40), (80.87, 81.26, .34), (82.82, 83.56, .46), (84.77, 85.62, .70), (86.90, 87.26, .26), (88.36, 89.11, .34), (89.70, 90.53, .76), (91.73, 92.40, .38), (93.05, 93.86, .46)]
HEAD, TAIL = .10, 1.70
seg = []; t0 = 0.0; out = [np.zeros(int(HEAD * sr))]; pos = HEAD; f = int(.012 * sr); maps = []
def add(a, b):
    global pos
    s = x[int(a * sr):int(b * sr)].copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); out.append(s); maps.append((a, b, pos)); pos += len(s) / sr
cur = 0.0
for a, b, n in G:
    k = min(n / 2, (b - a) / 2); add(cur, a + k); g = max(0, n - 2 * k); out.append(np.zeros(int(g * sr))); pos += int(g * sr) / sr; cur = b - k
add(cur, len(x) / sr); y = np.concatenate(out + [np.zeros(int(TAIL * sr))])
def mp(t):
    for a, b, p in maps:
        if t <= b: return p + max(0, t - a)
    return maps[-1][2] + t - maps[-1][0]
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); S = [(q, i) for i, l in enumerate(LINES) for q in l.split()]; H = [n(q) for q, _ in A]; tm = [None] * len(S)
for o, i, j, a, b in difflib.SequenceMatcher(None, [n(s[0]) for s in S], H, autojunk=False).get_opcodes():
    if o == "equal":
        for k in range(j - i): tm[i + k] = A[a + k][1]
    else:
        for k in range(i, j): tm[k] = A[a][1] + (k - i) * ((A[b][1] if b < len(A) else A[-1][1] + .4) - A[a][1]) / (j - i)
W = [dict(w=S[k][0], line=S[k][1], t=round(mp(tm[k]), 3)) for k in range(len(S))]
# word starts from the recogniser can sit inside the pause before the word: move them to the sound
h = int(sr * .01); e = np.array([np.sqrt(np.mean(y[i:i + h] ** 2)) for i in range(0, len(y) - h, h)]); q = 20 * np.log10(e + 1e-6) > -40
for k, d in enumerate(W):
    i = int(d["t"] * 100)
    if i < len(q) and not q[i]:
        j = i
        while j < len(q) and not q[j] and j - i < 45: j += 1
        if j - i < 45: d["t"] = round(j * .01, 3)
D = len(y) / sr; json.dump(dict(dur=round(D, 3), words=W), open("timeline.json", "w")); ww = wave.open("vo.wav", "wb"); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes()); ww.close()
print("dur", D); L = -1
for d in W:
    if d["line"] != L: L = d["line"]; print(f"\nL{L} ", end="")
    print(f"{d['w']}@{d['t']:.2f}", end=" ")
