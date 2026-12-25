"""Cut the takes into lines, tighten pauses, place them on the film timeline -> vo.wav (48k mono) + timeline.json (every script word with its time)."""
import json, re, subprocess, difflib, sys, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/ww3"); import asr2, os
B = "/home/claude/kb/ww3/"; SR = 48000; SPEED = 1.06
FX = f"rubberband=tempo={SPEED}:pitch=1.0,highpass=f=70,equalizer=f=250:t=q:w=1.5:g=-2,equalizer=f=3500:t=q:w=1.2:g=2.2,equalizer=f=7000:t=q:w=2:g=-1.5,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150:makeup=2,alimiter=limit=0.97,aresample=48000"
exec(open(B + "script.py").read().split("if __name__")[0]); TK = json.load(open(B + "take_lines.json"))
n_ = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
NUM = {"3":"three","5":"five","10":"ten","12":"twelve","19":"nineteen","9":"nine"}
SEG = {}   # line text -> (audio, [(word, t)])
MAXP = 0.40
for tk in [f"t{i}" for i in range(1, 12)] + ["tf"]:
    out = f"/tmp/{tk}_c.wav"; js = f"/tmp/{tk}_c.json"
    if not os.path.exists(js) or "--fresh" in sys.argv:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", B + tk + ".wav", "-af", FX, "-ac", "1", out], check=True); json.dump(asr2.run(out), open(js, "w"))
    x = sf.read(out)[0]; A = json.load(open(js)); lines = TK[tk]
    S = [(li, w) for li, l in enumerate(lines) for w in l.split()]; sn = [n_(w) for _, w in S]; an = [NUM.get(n_(w), n_(w)) for w, _ in A]; at = [t for _, t in A]; T = [None] * len(S)
    dur = len(x) / SR
    for op, i, j, a, b in difflib.SequenceMatcher(None, sn, an, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(j - i): T[i + k] = at[a + k]
        elif j > i:
            t0 = at[a] if a < len(at) and b > a else (at[a - 1] + 0.25 if a else 0.0); t1 = at[b] if b < len(at) else dur - 0.3
            if b == a: t0 = (at[a - 1] + 0.2) if a else 0.0
            L_ = [len(sn[k]) + 1.5 for k in range(i, j)]; acc = 0
            for k in range(i, j): T[k] = t0 + (t1 - t0) * 0.92 * acc / sum(L_); acc += L_[k - i]
    f = int(0.01 * SR); nf = len(x) // f; e = np.sqrt((x[:nf * f].reshape(nf, f) ** 2).mean(1)); e = np.convolve(e, np.ones(3) / 3, "same"); thr = np.percentile(e, 97) * 0.035
    first = [min(k for k, (li, _) in enumerate(S) if li == q) for q in range(len(lines))]; cut = [0.0]
    for q in range(1, len(lines)):
        a_, b_ = T[first[q] - 1] + 0.12, T[first[q]] + 0.02; lo, hi = int(a_ * SR / f), max(int(a_ * SR / f) + 2, int(b_ * SR / f)); seg = e[lo:hi]; m = seg.min()
        run = np.where(seg <= max(thr, m * 1.5))[0]; cut.append((lo + int(np.median(run))) * f / SR)
    cut.append(dur)
    for q, l in enumerate(lines):
        a, b = cut[q], cut[q + 1]; ia, ib = int(a * SR / f), min(nf, int(b * SR / f)); on = np.where(e[ia:ib] > thr)[0]; s0 = max(ia, ia + on[0] - 4); s1 = min(ib, ia + on[-1] + 9)
        ws = [(S[k][1], T[k] - s0 * f / SR) for k in range(len(S)) if S[k][0] == q]; y = x[s0 * f:s1 * f].copy(); q_ = e[s0:s1] <= thr; pieces = []; pos = 0; k = 0; shift = []
        while k < len(q_):
            if q_[k]:
                r = k
                while r < len(q_) and q_[r]: r += 1
                L = (r - k) * f / SR
                if L > MAXP and r < len(q_):
                    keep = int(MAXP * SR); mid0 = k * f + keep // 2; mid1 = r * f - keep // 2; pieces.append(y[pos:mid0]); shift.append((mid1 / SR, (mid1 - mid0) / SR)); pos = mid1
                k = r
            else: k += 1
        pieces.append(y[pos:]); xf = int(0.004 * SR); z = pieces[0].copy()
        for p in pieces[1:]:
            z[-xf:] = z[-xf:] * np.linspace(1, 0, xf) + p[:xf] * np.linspace(0, 1, xf); z = np.concatenate([z, p[xf:]])
        ws = [(w, max(0.0, t - sum(d for m, d in shift if t >= m - 0.05))) for w, t in ws]
        fi = int(0.008 * SR); z[:fi] *= np.linspace(0, 1, fi); z[-fi * 3:] *= np.linspace(1, 0, fi * 3); SEG[l] = (z, ws)
ALT = {"In Switzerland, people know exactly where to go. There is a place in a bunker for every one of its nine million people.": TK["tf"][0], "In 1815, one volcano made the world about half a degree colder. The next year had no summer, and people went hungry.": TK["tf"][1], "And other people learn to eat in a new way. Seaweed still grows in the warm seas. One study says it could cover almost half of the food the world needs, in about a year.": TK["tf"][2]}
# ---- extra silence BEFORE a line, by its first words (default 0.34 s); chapters add a card
CARD = 2.0; GAP = {"He fires.": 0.75, "And that is how it starts.": 0.95, "One falls.": 0.6, "Remember them.": 0.55, "Your brother is nineteen.": 0.8, "This step does not have to happen.": 0.6, "But the other side does not hear": 1.5, "In America, one person decides.": 0.5,
       "You are lucky.": 0.7, "Get down, and cover your head.": 1.6, "Now you have about ten minutes.": 1.3, "This is the worst case": 0.5, "They stayed out of the war.": 0.7, "Far from the bombs.": 0.4, "So he waited.": 0.7, "So go back to tomorrow morning.": 0.7, "This time, he waits.": 1.1, "It was a bird.": 2.6, "A very lucky bird.": 0.9, "Nobody wins.": 0.6, "It is not a prediction.": 0.3, "In a few hours, more than ninety": 0.8, "And this is": 0.4}
out = []; t = 0.10; prev = None; tr = np.zeros(int(900 * SR)); cards = []
for i, (cid, title, l) in enumerate(LINES):
    g = next((v for k, v in GAP.items() if l.startswith(k)), 0.34)
    if prev is not None and cid != prev: cards.append({"id": cid, "title": title, "t": round(t + 0.30, 3), "d": CARD}); t += 0.30 + CARD
    elif prev is not None: t += g
    z, ws = SEG[ALT.get(l, l)]; words = [w for w in l.split()]
    if len(words) != len(ws): raise SystemExit(("word count", l, len(words), len(ws)))
    a = int(t * SR); tr[a:a + len(z)] += z; out.append({"i": i, "ch": cid, "text": l, "t0": round(t, 3), "t1": round(t + len(z) / SR, 3), "words": [(w, round(t + tt, 3)) for w, (_, tt) in zip(words, ws)]}); t += len(z) / SR; prev = cid
END = 5.2; tot = t + END; tr = tr[:int(tot * SR)]; sf.write(B + "vo.wav", tr, SR)
json.dump({"total": round(tot, 3), "lines": out, "cards": cards}, open(B + "timeline.json", "w"), indent=0)
for e_ in out: print(f'{e_["i"]:3d} {e_["ch"]:6s} {e_["t0"]:7.2f} {e_["t1"]-e_["t0"]:5.2f}  {e_["text"]}')
print("total", round(tot, 1), "s =", int(tot // 60), "min", round(tot % 60), "s"); print([(c["title"], c["t"]) for c in cards])
bad = [(e_["i"], a, b) for e_ in out for a, b in zip(e_["words"], e_["words"][1:]) if b[1] < a[1] - 0.001]; print("words out of order:", bad)
