# assemble.py : tighten the pauses, make vo.wav and timeline.json (script words with times)
import json, numpy as np, wave, re, difflib
from script import LINES
A = json.load(open("mo1_asr.json")); w = wave.open("/tmp/mo1_c.wav"); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768
G = [(2.15, 2.57, .30), (3.93, 4.68, .46), (6.79, 7.60, .50), (9.12, 9.77, .46), (10.08, 10.65, .70), (14.01, 14.74, .58), (16.99, 17.37, .30), (17.99, 18.54, .44), (20.65, 21.38, .56), (26.53, 27.01, .40), (27.81, 28.50, .56), (28.74, 29.22, .56), (32.59, 33.30, .55), (38.45, 38.86, .36), (39.70, 40.25, .44), (42.39, 43.22, 1.0), (44.81, 45.40, .42), (46.73, 47.09, .30), (49.38, 49.94, .44), (50.73, 51.49, .52), (51.99, 52.46, .36), (54.35, 55.32, .56), (55.95, 56.61, .60), (62.28, 63.23, .90), (66.69, 67.52, .60), (72.50, 72.87, .32), (73.12, 73.31, .10), (74.30, 74.93, .60), (79.16, 79.97, .66), (84.98, 85.78, .85), (87.24, 87.73, .42), (89.39, 90.17, 1.0)]
HEAD, TAIL = .10, 1.75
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
