import sys, json, re, difflib, importlib.util, numpy as np, soundfile as sf
sp = importlib.util.spec_from_file_location("ms", "/home/claude/kb/tbm/script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms); LINES = ms.LINES
tag = sys.argv[1]; A = json.load(open(f"{tag}_asr.json"))
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); S = [n(w) for l in LINES for w in l.split()]; H = [n(w) for w, _ in A]
sm = difflib.SequenceMatcher(None, S, H, autojunk=False); print("words", len(S), len(H), round(sm.ratio(), 3))
for o, i, j, a, b in sm.get_opcodes():
    if o != "equal": print(o, S[i:j], "->", H[a:b], [A[q][1] for q in range(a, min(b, len(A)))][:4])
print(" ".join(f"{w}@{t:.2f}" for w, t in A))
x, sr = sf.read(f"/tmp/{tag}_c.wav"); h = int(sr * .01); e = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)]); q = 20 * np.log10(e + 1e-6) > -42; print("length", len(x) / sr)
i = 0; G = []
while i < len(q):
    if not q[i]:
        j = i
        while j < len(q) and not q[j]: j += 1
        if j - i >= 16: G.append((round(i * .01, 2), round(j * .01, 2)))
        i = j
    else: i += 1
T = [t for _, t in A]
for a, b in G:
    k = max([i for i, t in enumerate(T) if t < b - .02], default=-1); print(f"({a:.2f}, {b:.2f}) {b-a:.2f}  ...{' '.join(w for w,_ in A[max(0,k-2):k+1])} | {' '.join(w for w,_ in A[k+1:k+3])}")
