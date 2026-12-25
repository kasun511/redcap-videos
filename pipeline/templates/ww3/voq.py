"""Listen to a finished voice/mix file and compare every word with the timeline."""
import sys, json, re, difflib
sys.path.insert(0, "/home/claude/kb/ww3"); import asr2
A = asr2.run(sys.argv[1]); TL = json.load(open("/home/claude/kb/ww3/timeline.json")); n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
S = [(n(w), t, e["i"]) for e in TL["lines"] for w, t in e["words"]]; H = [n(w) for w, _ in A]; d = []
for o, i, j, a, b in difflib.SequenceMatcher(None, [s[0] for s in S], H, autojunk=False).get_opcodes():
    if o == "equal": d += [abs(S[i + k][1] - A[a + k][1]) for k in range(j - i)]
    else: print(o, "line", S[min(i, len(S) - 1)][2], [s[0] for s in S[i:j]], "->", H[a:b])
print("words", len(S), "heard", len(H), "median time error", round(sorted(d)[len(d) // 2], 3), "max", round(max(d), 2))
