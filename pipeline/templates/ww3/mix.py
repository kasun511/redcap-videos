"""Voice + effects + quiet music -> one stereo file at -14 LUFS."""
import json, subprocess, os, numpy as np, soundfile as sf, pyloudnorm as pl
B = "/home/claude/kb/ww3/"; SR = 48000; TL = json.load(open(B + "timeline.json")); TOTAL = TL["total"]
def fxtrack(Q):
    N = int((TOTAL + 4) * SR); x = np.zeros(N)
    for at, s, gn in Q:
        i = max(0, int(at * SR)); s = s[:max(0, N - i)]; x[i:i + len(s)] += s * gn
    return x
LOUD = {56: 12.0, 57: 12.0, 66: 12.0}   # the two bombs and the shock wave may come a little closer to the voice
def level(x, vo):
    """line by line: keep the effects 12-18 dB below the voice"""
    db = lambda a: 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9); G = np.ones(len(x)); rep = []
    for e in TL["lines"]:
        a, b = int(e["t0"] * SR), int(e["t1"] * SR); f = db(x[a:b])
        if f < -75: continue
        lo = LOUD.get(e["i"], 14.0); gap = db(vo[a:b]) - f; k = 10 ** ((gap - lo) / 20) if gap < lo else min(2.0, 10 ** ((gap - 17.0) / 20)) if gap > 17 else 1.0; G[a:b] = k; rep.append((e["i"], round(gap, 1)))
    n = int(0.10 * SR); return x * np.convolve(G, np.ones(n) / n, "same"), rep
def mix(Q, t0, t1, out, music=True):
    vo = sf.read(B + "vo.wav")[0]; x = fxtrack(Q); vo = np.pad(vo, (0, len(x) - len(vo))); M = pl.Meter(SR); vo = vo * 10 ** ((-16.0 - M.integrated_loudness(vo)) / 20); x, rep = level(x, vo)
    # silence between lines (cards, stings) may be louder, but not above the voice
    pk = np.abs(x).max(); x = np.tanh(x / 0.7) * 0.7; y = np.stack([vo + x, vo + x], 1); mp = B + "music.wav"
    if music and os.path.exists(mp):
        m = sf.read(mp)[0]; m = np.pad(m, ((0, max(0, len(x) - len(m))), (0, 0)))[:len(x)]; e = np.sqrt(np.convolve(vo ** 2, np.ones(4800) / 4800, "same")); duck = 1 - 0.45 * np.clip(e / 0.05, 0, 1); duck = np.convolve(duck, np.ones(9600) / 9600, "same"); y = y + m * duck[:, None]
    y = y[int(t0 * SR):int(t1 * SR)]; f = int(0.02 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]; tmp = "/tmp/mx.wav"; sf.write(tmp, y, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.85:level=disabled", "-ar", "48000", out], check=True); print("mix", out, "lines with effects", len(rep)); return rep
