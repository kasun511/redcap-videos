"""Quiet score for the film, one mood per chapter -> music.wav (48 kHz stereo). It breathes: silence at the shots, the first bomb and the end of the count."""
import numpy as np, soundfile as sf, json, os
from scipy.signal import fftconvolve, butter, sosfilt
os.environ.setdefault("FMT", "V"); from eng import T0, T1, W_, TOTAL, CARDS
SR = 48000; N = int((TOTAL + 5) * SR); D = np.zeros((N, 2), np.float32); Wt = np.zeros((N, 2), np.float32); rng = np.random.default_rng(5)
NOTE = {n: i for i, n in enumerate(("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"))}
def hz(n): return 440.0 * 2 ** ((NOTE[n[:-1]] + 12 * (int(n[-1]) + 1) - 69) / 12)
CH = {"Dm": ("D", "F", "A"), "Bb": ("A#", "D", "F"), "Gm": ("G", "A#", "D"), "A": ("A", "C#", "E"), "Am": ("A", "C", "E"), "F": ("F", "A", "C"), "C": ("C", "E", "G"), "G": ("G", "B", "D"), "Em": ("E", "G", "B"), "E": ("E", "G#", "B"), "B": ("B", "D#", "F#"), "Csus": ("C", "F", "G"), "Asus": ("A", "D", "E"), "D": ("D", "F#", "A")}
def tones(c, o=3):
    r = [NOTE[n] for n in CH[c]]; out = []; last = -1; oc = o
    for x in r:
        if x <= last: oc += 1
        out.append(440.0 * 2 ** ((x + 12 * (oc + 1) - 69) / 12)); last = x
    return out
def add(buf, x, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N or i < 0: return
    x = x[:N - i]; l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4); buf[i:i + len(x), 0] += (x * g * l).astype(np.float32); buf[i:i + len(x), 1] += (x * g * r).astype(np.float32)
def pad(f, d, a=0.9, r=1.2, br=0.5):
    t = np.arange(int((d + r) * SR)) / SR; e = np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (d + r - t) / r)); vib = 1 + 0.0016 * np.sin(2 * np.pi * 4.3 * t + f)
    return sum(np.sin(2 * np.pi * f * h * np.cumsum(vib) / SR + h) * br ** (h - 1) / h for h in (1, 2, 3, 4)) * e * 0.30
def keys(f, d=2.6):
    t = np.arange(int(d * SR)) / SR; return sum(np.sin(2 * np.pi * f * h * (1 + 0.0004 * h * h) * t) * np.exp(-t * (1.3 + 0.9 * h)) * w for h, w in ((1, 1), (2, 0.45), (3, 0.22), (4, 0.10), (5, 0.05))) * np.minimum(1, t / 0.006) * 0.5
def pluck(f, d=0.7): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9)) * np.exp(-t * 6.5) * np.minimum(1, t / 0.004) * 0.45
def bass(f, d=0.5): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 5.2) * np.minimum(1, t / 0.008) * 0.7
def tom(f=74, d=0.55): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (f + 40 * np.exp(-t * 26)) * t) * np.exp(-t * 8) * 0.8
def shak(d=0.09): t = np.arange(int(d * SR)) / SR; return rng.standard_normal(len(t)) * np.exp(-t * 60) * 0.10
def sect(t0, t1, bpm, prog, bars=1.0, pat="pulse", g=1.0, oct_=3, fade=1.2):
    """prog = chords, one per `bars` bars of 4 beats"""
    b = 60 / bpm; step_ = 4 * b * bars; t = t0; k = 0
    while t < t1 - 0.3:
        c = prog[k % len(prog)]; T = tones(c, oct_); d = min(step_, t1 - t); amp = g * min(1, (t - t0 + 1.0) / fade)
        for j, f in enumerate(T): add(Wt, pad(f, d * 0.98), t, 0.30 * amp, (j - 1) * 0.5)
        n = int(round(d / b))
        for q in range(n):
            tt = t + q * b
            if pat == "pulse": add(D, bass(T[0] / 2), tt, 0.40 * amp); add(D, pluck(T[(q * 2) % 3] * 2), tt + b / 2, 0.16 * amp, 0.35 * (-1) ** q); add(Wt, pluck(T[(q * 2 + 1) % 3] * 2), tt, 0.10 * amp, -0.3)
            elif pat == "march": add(D, tom(70 if q % 4 == 0 else 88), tt, (0.42 if q % 4 == 0 else 0.20) * amp); add(D, bass(T[0] / 2), tt, 0.26 * amp) if q % 2 == 0 else None; [add(D, shak(), tt + b * z, 0.55 * amp, 0.2) for z in (0.5, 0.75)]
            elif pat == "dark": add(D, bass(T[0] / 2, 0.35), tt, 0.42 * amp); add(D, bass(T[0] / 2, 0.25), tt + b * 0.5, 0.22 * amp); add(Wt, pluck(T[q % 3] * 4, 0.4), tt + b * 0.75, 0.06 * amp, 0.5 * (-1) ** q)
            elif pat == "box": add(Wt, keys(T[(q * 2) % 3] * 4, 1.6), tt, 0.10 * amp, 0.3 * (-1) ** q); add(D, pluck(T[0]), tt, 0.20 * amp) if q % 2 == 0 else None; add(D, pluck(T[1 + q // 2 % 2] * 1.0), tt + b / 2, 0.10 * amp)
            elif pat == "keys": add(Wt, keys(T[0] if q == 0 else T[(q + 1) % 3] * 2), tt, (0.30 if q == 0 else 0.15) * amp, 0.25 * (-1) ** q) if q % 2 == 0 or q == n - 1 else None
            elif pat == "hope": add(Wt, keys(T[q % 3] * 2, 2.0), tt, 0.19 * amp, 0.3 * (-1) ** q); add(Wt, keys(T[(q + 1) % 3] * 4, 1.4), tt + b / 2, 0.07 * amp, -0.3); add(D, bass(T[0] / 2, 0.7), tt, 0.24 * amp) if q % 2 == 0 else None
        t += step_; k += 1
A = lambda c: next(x["t"] for x in CARDS if x["id"] == c)
sect(0.0, 9.9, 76, ["Dm", "Bb"], 1, "pulse", 0.9, fade=0.4); sect(10.1, 21.2, 76, ["Gm", "A", "Dm", "A"], 1, "pulse", 1.0)
sect(23.4, 36.2, 72, ["Dm", "Gm", "Bb", "A"], 1, "keys", 0.9); sect(36.5, 51.6, 80, ["Dm", "Dm", "Bb", "A"], 1, "pulse", 1.0); sect(55.6, 58.0, 60, ["Dm"], 1, "keys", 0.8)
sect(60.2, 85.0, 92, ["Em", "C", "Am", "B"], 1, "dark", 0.75); sect(87.2, 101.0, 84, ["Dm", "Bb", "Gm", "A"], 1, "march", 0.9); sect(103.6, 150.8, 88, ["Dm", "Gm", "Bb", "A", "Dm", "F", "Gm", "A"], 1, "march", 0.95); sect(151.0, 179.4, 92, ["Am", "F", "Dm", "E"], 1, "march", 1.0); sect(179.8, 199.2, 76, ["Gm", "Dm", "Bb", "A"], 1, "pulse", 0.85); sect(199.4, 211.0, 72, ["F", "C", "Bb", "C"], 1, "hope", 0.7)
sect(215.9, 226.5, 84, ["Em", "Em", "C", "B"], 1, "dark", 0.7); sect(226.8, 265.2, 100, ["Em", "G", "Am", "B", "Em", "C", "Am", "B"], 1, "dark", 0.85); sect(265.5, 284.0, 76, ["Am", "F", "Dm", "E"], 1, "pulse", 0.8)
sect(286.3, 316.0, 84, ["C", "Am", "F", "G"], 1, "box", 0.85); sect(316.1, 331.6, 96, ["C", "F", "Dm", "G"], 1, "box", 0.9); sect(333.6, 344.6, 60, ["Am", "F", "Dm", "E"], 1, "keys", 0.8); [add(Wt, keys(hz(n), 3.5), 345.0 + i * 0.8, 0.22) for i, n in enumerate(("A3", "E4"))]
sect(348.7, 367.2, 60, ["Am", "Dm", "F", "E"], 1, "pulse", 0.75); sect(379.6, 406.4, 66, ["Am", "Am", "Dm", "E"], 1, "pulse", 0.75); sect(406.7, 424.8, 60, ["Am", "F", "Dm", "E"], 1, "keys", 0.7); [add(Wt, pad(f, 3.6, 1.2, 1.5), 425.3, 0.22, p) for f, p in ((hz("A2"), -0.3), (hz("E3"), 0.3))]
sect(445.6, 464.6, 66, ["Am", "Dm", "F", "E"], 1, "keys", 0.7); sect(464.8, 471.4, 96, ["C", "G", "F", "G"], 1, "box", 0.7)
sect(473.8, 497.6, 54, ["Am", "F", "C", "E"], 1, "keys", 0.9); sect(497.8, 524.6, 54, ["Dm", "Am", "F", "E"], 1, "keys", 0.9); sect(525.0, 537.4, 48, ["Am", "F", "Dm", "Am"], 1, "keys", 0.75)
sect(541.5, 569.9, 72, ["C", "G", "Am", "F"], 1, "hope", 0.8); sect(570.3, 595.4, 76, ["C", "F", "Am", "G"], 1, "hope", 0.9); sect(595.8, 604.2, 76, ["F", "G", "C", "C"], 1, "hope", 1.15)
sect(606.6, 616.4, 60, ["Am", "F", "G"], 1, "keys", 0.75); sect(616.8, 635.6, 66, ["Am", "Asus", "Dm", "E"], 1, "pulse", 0.7); sect(635.9, 640.4, 60, ["F", "C"], 0.5, "keys", 0.7); sect(640.6, 647.2, 60, ["Dm", "Asus"], 1, "keys", 0.55)
[add(Wt, pad(f, 2.2, 0.8, 1.2), 651.3, 0.30, p) for f, p in ((hz("F3"), -0.4), (hz("A3"), 0.0), (hz("C4"), 0.4))]; sect(653.1, 655.0, 96, ["G"], 0.5, "hope", 0.9); sect(655.0, TOTAL - 0.9, 96, ["C", "F", "G", "C"], 0.5, "hope", 1.2); [add(Wt, keys(hz(n), 3.0), TOTAL - 1.5, 0.22) for n in ("C3", "G3", "C4", "E4", "C5")]
n = int(2.4 * SR); ir = rng.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 2.6)[:, None]; ir = sosfilt(butter(2, [180, 4200], "band", fs=SR, output="sos"), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0)); wet = np.stack([fftconvolve(Wt[:, c] + 0.35 * D[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
M = D + Wt * 0.75 + wet * 0.55; M = sosfilt(butter(2, 6500, fs=SR, output="sos"), sosfilt(butter(2, 38, "high", fs=SR, output="sos"), M, axis=0), axis=0)
import pyloudnorm as pl; L = pl.Meter(SR).integrated_loudness(M); M *= 10 ** ((-33.0 - L) / 20); M = np.tanh(M / 0.25) * 0.25; sf.write("/home/claude/kb/ww3/music.wav", M.astype(np.float32), SR, subtype="PCM_24"); print("music", round(len(M) / SR, 1), "s, was", round(L, 1), "LUFS, peak", round(float(np.abs(M).max()), 3))
