import re, json, difflib, subprocess, sys, importlib.util
sys.path.insert(0, "/home/claude/kb/ww3"); import asr2
sp = importlib.util.spec_from_file_location("ms", "/home/claude/kb/motor/script.py"); ms = importlib.util.module_from_spec(sp); sp.loader.exec_module(ms); LINES = ms.LINES
f = sys.argv[1]; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ac", "1", "-ar", "16000", "/tmp/mx16.wav"], check=True); A = asr2.run("/tmp/mx16.wav"); n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower()); S = [n(w) for l in LINES for w in l.split()]; H = [n(w) for w, _ in A]
sm = difflib.SequenceMatcher(None, S, H, autojunk=False); print("similar", round(sm.ratio(), 3), len(S), len(H))
for o, i, j, a, b in sm.get_opcodes():
    if o != "equal": print(o, S[i:j], "->", H[a:b], [round(A[q][1], 2) for q in range(a, min(b, len(A)))][:4])
TL = json.load(open("/home/claude/kb/motor/timeline.json"))["words"]; m = {}
for o, i, j, a, b in sm.get_opcodes():
    if o == "equal":
        for k in range(j - i): m[i + k] = A[a + k][1]
d = [abs(TL[i]["t"] - t) for i, t in m.items()]; print("largest caption offset", round(max(d), 2), "mean", round(sum(d) / len(d), 3))
g = [tuple(H[i:i + 4]) for i in range(len(H) - 3)]; print("repeated 4-grams", [x for x in set(g) if g.count(x) > 1])
