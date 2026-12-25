"""mix_parts.py : sound for the two reel parts. Same voice, effects and music as the film; new pieces at the end of part 1 and the start of part 2."""
import os; os.environ["FMT"] = "V"
import cues, json, subprocess, numpy as np, soundfile as sf, pyloudnorm as pl; from snd import *; from mix import fxtrack, level, SR, B
from eng import CARDS
import scipy.ndimage as nd; _cv = np.convolve
def _fast(a, k, mode="full"): return nd.uniform_filter1d(np.asarray(a, float), len(k), mode="constant") * float(np.sum(k)) if mode == "same" and len(k) > 1000 and k[0] == k[-1] else _cv(a, k, mode)
np.convolve = _fast
J = json.load(open(B + "rP/lines.json")); CUT = 346.6; N = lambda t: int(round(t * SR)); M = pl.Meter(SR); vo = sf.read(B + "vo.wav")[0]; g = 10 ** ((-16.0 - M.integrated_loudness(vo)) / 20); vo = vo * g; mu = sf.read(B + "music.wav")[0]
def body(sel):
    x = fxtrack([q for q in cues.Q if sel(q[0])]); v = np.pad(vo, (0, len(x) - len(vo))); x, _ = level(x, v); x = np.tanh(x / 0.7) * 0.7; m = np.pad(mu, ((0, max(0, len(x) - len(mu))), (0, 0)))[:len(x)]; e = np.sqrt(np.maximum(0, np.convolve(v ** 2, np.ones(4800) / 4800, "same"))); d = np.convolve(1 - 0.45 * np.clip(e / 0.05, 0, 1), np.ones(9600) / 9600, "same"); return np.stack([v + x, v + x], 1) + m * d[:, None]
def piece(dur, voice, fx, mus):
    """voice: [(name, at)], fx: [(sound, at, gain)], mus: (start in the film's music, gain)"""
    n = N(dur); v = np.zeros(n + SR); x = np.zeros(n + 4 * SR)
    for k, at in voice: y = sf.read(B + f"rP/{k}.wav")[0]; y = y * 10 ** ((-15.6 - M.integrated_loudness(np.pad(y, (0, max(0, SR - len(y)))))) / 20); v[N(at):N(at) + len(y)] += y
    for s, at, gn in fx: x[N(at):N(at) + len(s)] += s * gn
    v = v[:n]; x = x[:n]; db = lambda a: 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9); on = np.convolve(np.abs(v) > 0.004, np.ones(4800), "same") > 0; gap = db(v[on]) - db(x[on]); k = min(1.0, 10 ** ((gap - 13.5) / 20)); print("piece: effects", round(gap, 1), "dB under the voice, scaled by", round(k, 2)); x = np.tanh(x * k / 0.7) * 0.7
    a = N(mus[0]); m = mu[a:a + n] * mus[1]; f = N(0.5); m = m.copy(); m[:f] *= np.linspace(0, 1, f)[:, None]; m[-f:] *= np.linspace(1, 0, f)[:, None]; return np.stack([v + x, v + x], 1) + m
def join(a, b, xf=0.03): f = N(xf); a = a.copy(); b = b.copy(); a[-f:] *= np.linspace(1, 0, f)[:, None]; b[:f] *= np.linspace(0, 1, f)[:, None]; return np.concatenate([a, b])
def out(y, name, dur):
    y = y[:N(dur)]; f = N(0.25); y[-f:] *= np.linspace(1, 0, f)[:, None]; sf.write("/tmp/mp.wav", y, SR); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/mp.wav", "-af", "alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.82:level=disabled", "-ar", "48000", "/tmp/mp1.wav"], check=True); z = sf.read("/tmp/mp1.wav")[0]; assert np.isfinite(y).all() and np.isfinite(z).all(); off = -14.0 - M.integrated_loudness(z); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/mp1.wav", "-af", f"volume={off:.2f}dB,alimiter=limit=0.82:level=disabled", "-ar", "48000", B + name], check=True); print("corrected by", round(off, 2), "dB"); print(name, round(len(y) / SR, 3), "s")
W1 = J["end1"]["words"]; wt = lambda k, w: next(t for q, t in J[k]["words"] if q.lower().startswith(w))
V1 = 0.55; e1 = piece(4.6, [("end1", V1)], [(heartb(), 0.05, 0.55), (heartb(), 0.95, 0.55), (heartb(), 1.85, 0.6), (rumble(2.2), 0.3, 0.30), (hit(), V1 + wt("end1", "bomb") - 0.02, 0.55), (sting(1.7, 49), V1 + J["end1"]["d"] + 0.28, 0.60), (stampfx(), V1 + J["end1"]["d"] + 0.62, 0.40)], (380.2, 1.2))
VH = 0.06; VR = VH + J["hook"]["d"] + 0.42; rc = lambda w: VR + wt("recap", w)
e2 = piece(7.4, [("hook", VH), ("recap", VR)], [(dist_boom(2.4), 0.0, 0.9), (clink(), VH + wt("hook", "worst"), 0.35), (pop_(), VH + wt("hook", "worst") + 0.02, 0.35), (flashfx(), VR - 0.2, 0.35), (crackle(1.0), VR, 0.35), (dist_boom(1.8), rc("the") - 0.06, 0.75), (gull(), rc("the") + 0.25, 0.20)] + [(click(), rc("and") + 0.02 + 0.075 * i, 0.30 + 0.02 * i) for i in range(16)] + [(thud(), rc("and") + 1.30, 0.45)], (349.4, 1.2))
A = body(lambda t: t < 346.1)[:N(CUT)]; out(join(A, e1), "rP/part1.wav", CUT + 4.6); B_ = body(lambda t: t > 346.3)[N(CUT - 0.20):N(659.5667)]; out(join(e2[:N(7.4 - 0.20)], B_), "rP/part2.wav", 7.4 + 659.5667 - CUT)
