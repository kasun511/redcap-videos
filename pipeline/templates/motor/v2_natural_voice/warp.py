# warp.py : the pictures were drawn for the first voice. old(t) = the time in the first film for time t of the new one, new(t) = back.
import json, os, numpy as np
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)) + "/"; _o = json.load(open(H + "timeline_old.json")); _n = json.load(open(H + "timeline2.json")); WDN = _n["words"]; DURN = _n["dur"]; DURO = _o["dur"]; A = [(0.0, 0.0)]
for L in range(16):
    a = [d for d in _o["words"] if d["line"] == L]; b = [d for d in WDN if d["line"] == L]
    if L == 2: a = [d for i, d in enumerate(a) if not (d["w"] == "is" and a[i - 1]["w"] == "it")]
    assert len(a) == len(b); st = True
    for x, y in zip(a, b):
        if st and y["t"] - A[-1][0] > .3: A.append((y["t"], x["t"]))
        st = x["w"][-1] in ".,?"
A.append((DURN, DURO)); A = np.array(A); _f = PchipInterpolator(A[:, 0], A[:, 1]); _g = np.linspace(0, DURN, 40001); _v = _f(_g); assert (np.diff(_v) > 0).all()
def old(t): return float(np.interp(t, _g, _v)) if 0 <= t <= DURN else (t if t < 0 else DURO + t - DURN)
def new(t): return float(np.interp(t, _v, _g)) if 0 <= t <= DURO else (t if t < 0 else DURN + t - DURO)
