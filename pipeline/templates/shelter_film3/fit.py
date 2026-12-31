# fit.py: puts the Elio take on the times the pictures were built for. phrase by phrase, only silence is added, no word is changed
import json, numpy as np, soundfile as sf
y, sr = sf.read("vo2.wav"); B = json.load(open("timeline2.json"))["words"]; A = json.load(open("enzo/timeline.json")); D = A["dur"]; A = A["words"]; h = int(.01 * sr); e = np.array([np.sqrt(np.mean(y[i:i + h] ** 2)) for i in range(0, len(y) - h, h)]); th = np.percentile(e, 95) * .035
S = [0] + [i for i in range(1, len(B)) if B[i]["line"] != B[i - 1]["line"] or B[i - 1]["w"][-1] in ".?!"]; C = []
for i in S[1:]:                                            # cut point: the longest quiet stretch just before the phrase
    a = int((B[i - 1]["t"] + .05) * 100); b = int((B[i]["t"] + .12) * 100); q = e[a:b] < th; best = (0, a + int(np.argmin(e[a:b]))); k = 0
    for j, v in enumerate(list(q) + [False]):
        if v: k += 1
        else:
            if k > best[0]: best = (k, a + j - k // 2)
            k = 0
    C.append(best[1] * h)
C = [0] + C + [len(y)]; out = np.zeros(int(D * sr)); pos = 0; f = int(.01 * sr); W = [dict(w) for w in B]; rep = []
for n, i in enumerate(S):
    s = y[C[n]:C[n + 1]].copy(); on = np.nonzero(e[C[n] // h:C[n + 1] // h] > th)[0]; a, b = on[0] * h, min(len(s), (on[-1] + 1) * h); a0 = max(0, a - int(.09 * sr)); b0 = min(len(s), b + int(.12 * sr)); s = s[a0:b0]; s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    want = A[i]["t"] - .09; first = A[i]["line"] != A[i - 1]["line"] if i else True; gap = .30 if not first else .34; st = max(int((want - (0 if first else .15)) * sr), pos + int((gap - .21) * sr)); st = max(0, st); out[st:st + len(s)] += s[:len(out) - st]; pos = st + len(s); sh = st / sr - (C[n] + a0) / sr; m = S[n + 1] if n + 1 < len(S) else len(B)
    for k in range(i, m): W[k]["t"] = round(B[k]["t"] + sh, 3)
    W[i]["t"] = round(st / sr + (a - a0) / sr, 3); rep.append((B[i]["line"], B[i]["w"], round(W[i]["t"] - A[i]["t"], 2)))
json.dump(dict(dur=D, words=W), open("timeline.json", "w")); sf.write("vo.wav", out, sr, subtype="PCM_16"); print("late or early against the pictures:", [r for r in rep if abs(r[2]) > .3]); print("last sound", pos / sr, "dur", D)
for w in W:                                                # what he really says
    if w["line"] == 3 and w["w"] == "are": w["w"] = "were"
k = [i for i, w in enumerate(W) if w["line"] == 8 and w["w"].startswith("hear")][0]; W[k]["w"] = "hear."; W[k + 1]["w"] = "Then"; json.dump(dict(dur=D, words=W), open("timeline.json", "w"))
