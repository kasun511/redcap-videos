# film.py : frame(t) for the whole film, contact sheets
import sys, time
from sc1 import *
from g3 import project
import sc1, kit; from dkit import photo_boot
F = list(F1)
import importlib.util as _iu
if _iu.find_spec("sc2"): import sc2; F += sc2.F2; sc1.SC0.update(sc2.SC2)
if _iu.find_spec("sc3"): import sc3; F += sc3.F3; sc1.SC0.update(sc3.SC3)
ST = [(sc1.SC0[k], k, f) for k, f in F]; END = DUR
def scene_at(t):
    c = ST[0]
    for s in ST:
        if t >= s[0] - 1e-6: c = s
    return c
def slen(k): v = [s[0] for s in ST] + [END]; i = [s[1] for s in ST].index(k); return v[i + 1] - v[i]
def raw(t):
    a, k, f = scene_at(t); kit.SLEN = slen(k); S = Scene(); r = f(S, t, t - a); im = draw(S, r["e"], r["a"], fov=r["f"], **{**dict(sh=16, sc=(0, 3, 0)), **r.get("kw", {})}); return im, r.get("fx", {}), k
def post(im, fx, t):
    fl = fx.get("flash", 0)
    if fx.get("sepia", 0) > 0:
        s = fx["sepia"]; g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY); se = cv2.merge([cv2.LUT(g, LUTS[k]) for k in range(3)]); im = cv2.addWeighted(se, s, im, 1 - s, 0)
    k_ = im.shape[0] / 1920
    for s_, p_, sz_, c_, a_ in fx.get("lab", []):
        x_, y_ = (p_[0] * k_, p_[1] * k_) if len(p_) == 2 else project(p_)[:2]
        if im.base is not None or not im.flags.writeable: im = im.copy()
        a_ > .01 and paste(im, sprite(s_, int(sz_ * k_), c_)[0], x_, y_, 1 + .5 * (1 - min(1, a_)), min(1, a_))
    if fl > 0: im = cv2.addWeighted(im, 1 - fl, np.full_like(im, (255, 246, 214)), fl, 0)
    return im
xs = np.arange(256); LUTS = [np.clip(18 + xs * .93, 0, 255).astype("u1"), np.clip(8 + xs * .83, 0, 255).astype("u1"), np.clip(xs * .64, 0, 255).astype("u1")]
if __name__ == "__main__":
    a = sys.argv; boot(360, 640, 2); ks = a[1].split(",") if len(a) > 1 and a[1] != "all" else [s[1] for s in ST]; n = int(a[2]) if len(a) > 2 else 4; out = a[3] if len(a) > 3 else "st/sheet.png"; rows = []
    for i, (s0_, k, f) in enumerate(ST):
        if k not in ks: continue
        e = ST[i + 1][0] if i + 1 < len(ST) else END; r = []
        for j in range(n): t = s0_ + (e - s0_) * (j + .5) / n; im, fx, _ = raw(t); im = post(im, fx, t).copy(); capt(im, t, 1 / 3); brand(im, 1 / 3); cv2.putText(im, f"{k} {t:.2f}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 0, 0), 3); cv2.putText(im, f"{k} {t:.2f}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, .6, (255, 255, 0), 1); r.append(im)
        rows.append(np.hstack(r))
    per = int(a[4]) if len(a) > 4 else 2
    while len(rows) % per: rows.append(np.zeros_like(rows[0]))
    cv2.imwrite(out, np.vstack([np.hstack(rows[i:i + per]) for i in range(0, len(rows), per)])[:, :, ::-1])
