"""Rebuilt sound-design library for the Red Cap pipeline (restored 8 Dec 2026).
Provides the DSP helpers and the handful of generators post.py pulls out of g[].
Everything below the 'place cues' marker is ignored by post.py."""
import numpy as np
SR = 48000
rng = np.random.default_rng(7)

def norm(x, peak=0.5):
    m = np.max(np.abs(x)) if len(x) else 0.0
    return x * (peak / m) if m > 1e-9 else x

def _onepole(x, fc, hp=False):
    """single-pole IIR, applied twice for a gentler 12 dB/oct slope"""
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x, dtype=float); acc = 0.0
    for _ in range(1):
        acc = 0.0
        for i in range(len(x)):
            acc = a * acc + (1 - a) * x[i]; y[i] = acc
    return x - y if hp else y

def _fft_filt(x, lo=None, hi=None):
    """zero-phase brick-ish filter via rFFT — far faster than a python loop"""
    n = len(x)
    if n == 0: return x
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    g = np.ones_like(f)
    if hi is not None: g *= 1.0 / np.sqrt(1.0 + (f / max(hi, 1.0)) ** 4)
    if lo is not None: g *= (f / max(lo, 1.0)) ** 2 / np.sqrt(1.0 + (f / max(lo, 1.0)) ** 4)
    return np.fft.irfft(X * g, n)

def lp(x, fc): return _fft_filt(np.asarray(x, dtype=float), None, fc)
def hp(x, fc): return _fft_filt(np.asarray(x, dtype=float), fc, None)
def bp(x, f0, f1): return _fft_filt(np.asarray(x, dtype=float), f0, f1)

def env(n, atk=0.01, rel=0.2):
    """attack/release envelope over n samples"""
    e = np.ones(n)
    a = min(int(atk * SR), n)
    r = min(int(rel * SR), n - a) if n > a else 0
    if a > 0: e[:a] = np.linspace(0, 1, a)
    if r > 0: e[n - r:] = np.linspace(1, 0, r) ** 1.6
    return e

def whoosh(d=0.8, gn=0.5):
    n = int(d * SR); tt = np.arange(n) / SR
    sweep = bp(rng.standard_normal(n), 300, 5200)
    shape = np.sin(np.pi * np.clip(tt / d, 0, 1)) ** 1.5
    return norm(sweep * shape, gn)

def rustle(d=0.6, gn=0.4):
    n = int(d * SR)
    x = hp(rng.standard_normal(n), 1800) * (0.4 + 0.6 * np.abs(lp(rng.standard_normal(n), 14)))
    return norm(x * env(n, 0.05, 0.25), gn)

def boom(d=1.6, gn=0.8):
    n = int(d * SR); tt = np.arange(n) / SR
    f = 95 * np.exp(-tt * 2.4) + 26
    body = np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt * 2.0)
    crack = lp(rng.standard_normal(n), 700) * np.exp(-tt * 9) * 0.5
    return norm(body + crack, gn)

def creak(d=1.2, gn=0.4):
    n = int(d * SR); tt = np.arange(n) / SR
    f = 230 + 110 * np.sin(2 * np.pi * 1.7 * tt) + 40 * np.sin(2 * np.pi * 0.4 * tt)
    grind = np.sign(np.sin(np.cumsum(2 * np.pi * f / SR))) * (0.35 + 0.65 * np.abs(lp(rng.standard_normal(n), 9)))
    return norm(lp(grind, 2600) * env(n, 0.15, 0.4), gn)

# ---------- place cues
