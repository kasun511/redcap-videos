"""vocheck.py <reel>: transcribe the raw take and print every difference from the script."""
import sys, json, re, difflib, subprocess
B = f"/home/claude/kb/{sys.argv[1]}/"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", B + "nar_raw.wav", "-ac", "1", "-ar", "16000", "/tmp/r16.wav"], check=True)
subprocess.run(["python3", "/home/claude/cruise/asr.py", "/tmp/r16.wav", B + "asr_nar_raw.json"], check=True, stdout=subprocess.DEVNULL)
L = json.load(open(B + "nar_lines.json")); A = json.load(open(B + "asr_nar_raw.json")); n = lambda w: re.sub(r"[^a-z0-9']", "", w.lower()); S = [n(w) for l in L for w in l.split()]; H = [n(x[0]) for x in A]
print(len(S), "script words,", len(H), "heard, ends", round(A[-1][1], 2))
for o, i, j, k, l in difflib.SequenceMatcher(None, S, H, autojunk=False).get_opcodes():
    if o != "equal": print(" ", o, S[max(0, i - 2):j + 2], "->", H[k:l], "at", round(A[min(k, len(A) - 1)][1], 2))
