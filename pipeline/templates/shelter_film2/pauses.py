# a short breath of silence before chosen lines, so that the pictures get their time. python3 pauses.py
import json, numpy as np, soundfile as sf
ADD = {1: .35, 2: .75, 3: .7, 4: .7, 5: .35, 6: .35, 7: .6, 8: .8, 9: .8, 10: .8, 11: .5, 12: .8, 13: .9, 14: .4, 15: .8, 16: .8}
y, sr = sf.read("vo2.wav"); T = json.load(open("timeline2.json")); W = T["words"]; out = []; last = 0; sh = 0; off = {}
for ln in range(17):
    k = next(i for i, d in enumerate(W) if d["line"] == ln); t = W[k]["t"]
    if ln in ADD:
        a = int((t - .55) * sr); b = int((t - .03) * sr); h = int(.02 * sr); e = [np.sqrt(np.mean(y[i:i + h] ** 2)) for i in range(a, b, h)]; m = a + int(np.argmin(e)) * h + h // 2; out += [y[last:m], np.zeros(int(ADD[ln] * sr))]; last = m; sh += ADD[ln]
    off[ln] = sh
out.append(y[last:]); z = np.concatenate(out); [d.update(t=round(d["t"] + off[d["line"]], 3)) for d in W]; D = len(z) / sr; json.dump(dict(dur=round(D, 3), words=W), open("timeline.json", "w")); sf.write("vo.wav", z, sr, subtype="PCM_16"); print("dur", D)
L = -1
for d in W:
    if d["line"] != L: L = d["line"]; print(f"\nL{L}", end=" ")
    print(d["w"], round(d["t"], 2), end="  ")
