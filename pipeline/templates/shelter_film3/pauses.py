# a short breath of silence before chosen lines, so that the pictures get their time. python3 pauses.py
import json, numpy as np, soundfile as sf
ADD = {1: .45, 2: .8, 3: .9, 4: .6, 5: 1.0, 6: .9, 7: .5, 8: .7, 9: 1.0, 10: .7, 11: 1.0, 12: .8, 13: .9, 14: .6, 15: 1.0, 16: 1.1, 17: .7}
y, sr = sf.read("vo2.wav"); T = json.load(open("timeline2.json")); W = T["words"]; out = []; last = 0; sh = 0; off = {}
for ln in range(18):
    k = next(i for i, d in enumerate(W) if d["line"] == ln); t = W[k]["t"]
    if ln in ADD:
        a = int((t - .55) * sr); b = int((t - .03) * sr); h = int(.02 * sr); e = [np.sqrt(np.mean(y[i:i + h] ** 2)) for i in range(a, b, h)]; m = a + int(np.argmin(e)) * h + h // 2; out += [y[last:m], np.zeros(int(ADD[ln] * sr))]; last = m; sh += ADD[ln]
    off[ln] = sh
out.append(y[last:]); z = np.concatenate(out); [d.update(t=round(d["t"] + off[d["line"]], 3)) for d in W]; D = len(z) / sr; json.dump(dict(dur=round(D, 3), words=W), open("timeline.json", "w")); sf.write("vo.wav", z, sr, subtype="PCM_16"); print("dur", D)
L = -1
for d in W:
    if d["line"] != L: L = d["line"]; print(f"\nL{L}", end=" ")
    print(d["w"], round(d["t"], 2), end="  ")
