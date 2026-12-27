# fxchk.py : where do effects come too close to the voice while he speaks (ear-weighted, 60 ms steps)
import soundfile as sf, numpy as np, pyloudnorm as pl, json, sys
from audio4 import SC, WD, DUR, ride, filt, SR
m = pl.Meter(SR); v = sf.read("vo.wav")[0]; v = ride(filt(v, 65), m); v *= 10 ** ((-16.5 - m.integrated_loudness(v)) / 20); x = sf.read("/tmp/m2_fx.wav")[0].mean(1); mu = sf.read("/tmp/m2_mu.wav")[0].mean(1); n = min(len(v), len(x))
def kw(q):
    for f in m._filters.values(): q = f.apply_filter(q)
    return q
h = int(.06 * SR); E = lambda q: 10 * np.log10(np.array([np.mean(q[i:i + h] ** 2) for i in range(0, n - h, h)]) + 1e-9); a, b, c = E(kw(v[:n])), E(kw(x[:n])), E(kw(mu[:n])); act = a > np.percentile(a, 90) - 16; g = a - b
sc = sorted((t, k) for k, t in SC.items()); nm = lambda t: [k for q, k in sc if q <= t + 1e-6][-1]
W = lambda t: [d["w"] for d in WD if d["t"] <= t + .03][-1]
bad = [i for i in np.flatnonzero(act & (g < 3))]; print("speaking steps", int(act.sum()), "| effect within 3 dB of the voice:", len(bad), "| median distance", round(float(np.median(g[act])), 1), "| 5% closest", round(float(np.percentile(g[act], 5)), 1), "| music distance", round(float(np.median((a - c)[act])), 1))
for i in bad: print(f"  {i * .06:6.2f} {nm(i * .06)} '{W(i * .06)}' {g[i]:.1f} dB")
pause = ~act; print("in the pauses: loudest effects", sorted([(round(float(b[i]), 1), round(i * .06, 2), nm(i * .06)) for i in np.flatnonzero(pause)])[::-1][:14], "voice speaking level", round(float(np.median(a[act])), 1))
