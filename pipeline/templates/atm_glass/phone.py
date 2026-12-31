# phone.py mix.wav : how a small phone in a noisy room hears it, against the voice alone. Finds words that a sound covers.
import sys, re, difflib, subprocess, numpy as np, soundfile as sf; sys.path.append("/home/claude/kb/ww3"); from script import LINES; LINES = LINES[:3]; import asr2; from scipy.signal import butter, sosfilt
n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower()); S = [(n(w), i) for i, l in enumerate(LINES) for w in l.split()]; SAME = {("tonnes", "tons"), ("metres", "meters"), ("clam", "clan")}
def test(f, noise=None, seed=1):
    x, sr = sf.read(f); x = x.mean(1) if x.ndim > 1 else x; x = sosfilt(butter(4, [350, 6500], "band", fs=sr, output="sos"), x)
    if noise is not None: r = np.random.default_rng(seed).standard_normal(len(x)); r = sosfilt(butter(1, 1200, fs=sr, output="sos"), r); r *= np.sqrt(np.mean(x ** 2)) * 10 ** (noise / 20) / np.sqrt(np.mean(r ** 2)); x = x + r
    sf.write("/tmp/ph.wav", x / np.abs(x).max() * .8, sr); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/ph.wav", "-ar", "16000", "/tmp/ph16.wav"], check=True); A = asr2.run("/tmp/ph16.wav"); H = [n(w) for w, _ in A]; E = []
    for o, i, j, a, b in difflib.SequenceMatcher(None, [s[0] for s in S], H, autojunk=False).get_opcodes():
        if o != "equal" and not (j - i == 1 and b - a == 1 and (S[i][0], H[a]) in SAME): E.append((" ".join(s[0] for s in S[i:j]), "->", " ".join(H[a:b]), round(A[min(a, len(A) - 1)][1], 1)))
    return E
if __name__ == "__main__":
    for f in sys.argv[1:]:
        for nz in (None, -12, -8): e = test(f, nz); print(f, "noise", nz, "| wrong words:", len(e), e)
