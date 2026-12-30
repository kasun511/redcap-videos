# voice2.py : the natural take, nothing sped up, nothing squeezed. Only dead silence inside long pauses gets shorter, every breath stays.   python3 voice2.py n1.wav n1_asr.json [k]
import sys, json, re, difflib, numpy as np, soundfile as sf
from script2 import LINES
src, asr = sys.argv[1], sys.argv[2]; K = float(sys.argv[3]) if len(sys.argv) > 3 else .60; HEAD, TAIL = .06, 1.60
x, sr = sf.read(src); A = json.load(open(asr)); h = int(.005 * sr); e = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)]); d = 20 * np.log10(e + 1e-7); pk = np.percentile(d, 95); q = d < pk - 26; cuts = []; i = 0; rep = []
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        p = (j - i) * .005
        if p >= .50 and j < len(q) - 2:
            s = d[i:j] < pk - 47; best = (0, 0, 0); a = None                                            # the longest really silent stretch in this pause
            gap = 0
            for k in range(len(s) + 1):
                if k < len(s) and (s[k] or (a is not None and gap < 3 and k + 1 < len(s) and s[k + 1:k + 3].all())):
                    if a is None: a = k
                    gap = 0 if s[k] else gap + 1
                else:
                    if a is not None and k - a > best[0]: best = (k - a, a, k)
                    a = None; gap = 0
            L, a, b = best; L *= .005; want = (p - .45) * K; cut = max(0, min(want, L - .09))
            if cut > .03: m = (i + (a + b) / 2) * .005; cuts.append((m - cut / 2, m + cut / 2)); rep.append((round(i * .005, 2), round(p, 2), round(p - cut, 2)))
        i = j
    else: i += 1
f = int(.012 * sr); out = [np.zeros(int(HEAD * sr))]; maps = []; pos = HEAD; cur = 0.0; y = np.zeros(0)
seg = []; 
for a, b in cuts + [(len(x) / sr, None)]: seg.append((cur, a)); cur = b
y = np.zeros(int(HEAD * sr)); 
for n, (a, b) in enumerate(seg):
    s = x[int(a * sr):int(b * sr)].copy()
    if n:                                                                                                # a short crossfade in the silence, no click
        s[:f] *= np.linspace(0, 1, f); t = np.zeros(len(y) + len(s) - f); t[:len(y)] = y; t[len(y) - f:len(y)] *= np.linspace(1, 0, f); t[len(y) - f:] += s; maps.append((a, b, (len(y) - f) / sr)); y = t
    else: maps.append((a, b, len(y) / sr)); y = np.concatenate([y, s])
g = int(.03 * sr); y[-g:] *= np.linspace(1, 0, g); y = np.concatenate([y, np.zeros(int(TAIL * sr))])
def mp(t):
    for a, b, p in maps:
        if t <= b: return p + max(0, t - a)
    return maps[-1][2] + t - maps[-1][0]
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); S = [(w, i) for i, l in enumerate(LINES) for w in l.split()]; H = [n(w) for w, _ in A]; tm = [None] * len(S); miss = []
for o, i, j, a, b in difflib.SequenceMatcher(None, [n(s[0]) for s in S], H, autojunk=False).get_opcodes():
    if o == "equal":
        for k in range(j - i): tm[i + k] = A[a + k][1]
    else:
        miss.append(([S[k][0] for k in range(i, j)], [A[k][0] for k in range(a, b)]))
        for k in range(i, j): tm[k] = A[a][1] + (k - i) * ((A[b][1] if b < len(A) else A[-1][1] + .4) - A[a][1]) / (j - i)
W = [dict(w=S[k][0], line=S[k][1], t=round(mp(tm[k]), 3)) for k in range(len(S))]
h = int(sr * .01); e = np.array([np.sqrt(np.mean(y[i:i + h] ** 2)) for i in range(0, len(y) - h, h)]); lv = 20 * np.log10(e + 1e-7); on = lv > pk - 24                      # a word starts where its sound starts
for d_ in W:
    i = int(d_["t"] * 100)
    if i < len(on) and not on[i]:
        j = i
        while j < len(on) and not on[j] and j - i < 45: j += 1
        if j - i < 45: d_["t"] = round(j * .01, 3)
D = len(y) / sr; json.dump(dict(dur=round(D, 3), words=W), open("timeline2.json", "w")); sf.write("vo2.wav", y, sr, subtype="PCM_16"); print("dur", round(D, 2), "| words", len(W), "| not equal:", miss); print("pauses shortened", len(rep), "saved", round(sum(a[1] - a[2] for a in rep), 2)); print(rep); L = -1
for d_ in W:
    if d_["line"] != L: L = d_["line"]; print(f"\nL{L} ", end="")
    print(f"{d_['w']}@{d_['t']:.2f}", end=" ")
print()
