# kit.py : time, camera, effects, engine drawing, words on the picture
import json, math, random, numpy as np, cairo, cv2, os
from world import *; from texs import *; from redcap import *; from redcap import resamp; from scipy.spatial import ConvexHull
import g3
HERE = os.path.dirname(os.path.abspath(__file__)); TL = json.load(open(HERE + "/timeline.json")); WD = TL["words"]; DUR = TL["dur"]; FPS = 60
nw = lambda s: "".join(ch for ch in s.lower() if ch.isalnum())
def w(line, key, n=1):
    k = 0
    for d in WD:
        if d["line"] == line and nw(d["w"]).startswith(nw(key)):
            k += 1
            if k == n: return d["t"]
    raise KeyError((line, key, n))
cl = lambda x, a=0.0, b=1.0: a if x < a else b if x > b else x
def sm(t, a, b): x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x)
def lin(t, a, b): return cl((t - a) / (b - a))
def back(x, s=1.9): x = cl(x) - 1; return 1 + (s + 1) * x ** 3 + s * x * x
def pop(t, a, d=.28): return back((t - a) / d) if t > a else 0.0
def outc(x): x = cl(x); return 1 - (1 - x) ** 3
def inc(x): x = cl(x); return x ** 3
def bump(t, a, d): u = (t - a) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.0
def bounce(x):  # falls from 1 to 0 with two bounces
    x = cl(x)
    if x < .5: return 1 - (x / .5) ** 2
    if x < .8: u = (x - .5) / .3; return .16 * 4 * u * (1 - u)
    u = (x - .8) / .2; return .04 * 4 * u * (1 - u)
lerp = lambda a, b, t: a + (b - a) * t
V3 = lambda *a: np.array(a, float)
SLEN = 0.0                                              # length of the scene that is drawn now (film.py sets it)
def cam(t, K):
    """K = [(time, eye, at, fov)], smooth path; the last key moves out to the end of the scene, so the camera never stands still"""
    if SLEN - K[-1][0] > .02: K = list(K[:-1]) + [(SLEN,) + tuple(K[-1][1:])]
    if t <= K[0][0]: k = K[0]; return k[1], k[2], k[3]
    if t >= K[-1][0]: k = K[-1]; return k[1], k[2], k[3]
    F = [np.r_[k[1], k[2], k[3]].astype(float) for k in K]; i = max(j for j in range(len(K) - 1) if K[j][0] <= t); u = (t - K[i][0]) / (K[i + 1][0] - K[i][0])
    if len(K) == 2: u = .45 * u + .55 * u * u * (3 - 2 * u); v = F[0] + (F[1] - F[0]) * u
    else:
        d = K[i + 1][0] - K[i][0]; m0 = np.zeros(7) if i == 0 else (F[i + 1] - F[i - 1]) / (K[i + 1][0] - K[i - 1][0]) * d; m1 = np.zeros(7) if i + 2 >= len(K) else (F[i + 2] - F[i]) / (K[i + 2][0] - K[i][0]) * d; a, b = u * u, u * u * u; v = (2 * b - 3 * a + 1) * F[i] + (b - 2 * a + u) * m0 + (3 * a - 2 * b) * F[i + 1] + (b - a) * m1
    return tuple(v[:3]), tuple(v[3:6]), float(v[6])
def orbit(at, r, az, h): return (at[0] + r * math.sin(az), at[1] + h, at[2] + r * math.cos(az))   # az 0 = from +Z, 90 deg = from +X
def shake(eye, at, t, t0, amp=.12, d=.5):
    if t < t0: return eye, at
    k = amp * math.exp(-(t - t0) / d * 3.2); o = V3(math.sin(t * 71) * k, math.sin(t * 83 + 1) * k, math.sin(t * 59 + 2) * k * .5); return tuple(np.asarray(eye) + o * .6), tuple(np.asarray(at) + o)
# ------------------------------------------------------------------ the world, once
class World_: pass
Wd = World_()
def boot(w_=1080, h_=1920, ss=2):
    setup(w_, h_, ss); Wd.sph = [up(ico(1), 60), up(ico(2), 60), up(ico(4), 60)]; Wd.star = up(extrude([((1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5 + math.pi / 2), (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5 + math.pi / 2)) for i in range(10)], .22, .05).mt("spark"), 30)
    Wd.bolt = up(box(.05, .32, .05, .01, 1).mt("spark")); Wd.dy = {}; Wd.drop = up(lathe([(.0, -.10), (.06, -.085), (.095, -.03), (.09, .03), (.05, .10), (.0, .20)], 12), 60)
    import dset; dset.boot_set(Wd); Wd.R = RedCap(0)
def dyn(k, g, crease=45):
    if k not in Wd.dy: Wd.dy[k] = Dyn(crease)
    return Wd.dy[k].set(g)
# ------------------------------------------------------------------ effects
def rdir(q): v = V3(q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1)); return v / np.linalg.norm(v)
def fireball(S, c, r, age, seed=0, n=11, sq=(1, 1, 1), up_=.0, obj=None):
    if age <= 0 or age >= 1: return
    q = random.Random(seed); g = outc(age * 2.6); sh = 1 - inc((age - .35) / .65) if age > .35 else 1.0; obj = obj or 3000 + seed % 50
    for i in range(n):
        d = rdir(q); k = 0 if i == 0 else q.uniform(.45, .8); rr = r * (.62 if i == 0 else q.uniform(.28, .5)) * (.35 + .65 * g) * sh; p = V3(*c) + d * V3(*sq) * r * k * g + V3(0, up_ * age, 0)
        if rr > .01: S.add(Wd.sph[2 if i < 3 else 1], T(*p) @ RY(q.uniform(0, 6)) @ RX(q.uniform(0, 6)) @ g3S(rr), obj=obj, mat="fire", heat=cl(age * 1.05 + (0 if i == 0 else q.uniform(-.06, .10))), flags=1)
def puffs(S, c, t, n=9, r=.35, R=1.0, up_=.8, life=1.3, mat_="smoke", seed=0, dirv=None, spread=1.0, obj=None):
    """a burst of smoke, t = seconds since it began"""
    if t <= 0 or t >= life * 1.25: return
    q = random.Random(seed); obj = obj or 3200 + seed % 90
    for i in range(n):
        d = rdir(q); d[1] = abs(d[1]) * .6
        if dirv is not None: d = unit(V3(*dirv) + d * .45 * spread)
        lf = life * q.uniform(.75, 1.2); u = t / lf
        if u >= 1: continue
        p = V3(*c) + d * R * outc(u * 1.3) * q.uniform(.5, 1.0) + V3(0, up_ * u, 0); rr = r * q.uniform(.6, 1.1) * (outc(u * 4) * (1 - inc((u - .3) / .7) if u > .3 else 1))
        if rr > .012: S.add(Wd.sph[1], T(*p) @ RY(i) @ g3S(rr), obj=obj, mat=mat_, flags=1)
def stars(S, c, t, n=7, R=1.0, size=.13, life=.6, seed=0, grav=0.0):
    if t <= 0 or t >= life: return
    q = random.Random(seed); u = t / life
    for i in range(n): d = rdir(q); p = V3(*c) + d * R * outc(u * 1.2) - V3(0, grav * t * t, 0); k = size * q.uniform(.6, 1.2) * (1 - inc(u)); S.add(Wd.star, T(*p) @ RY(q.uniform(-.6, .6)) @ RZ(t * 5 + i) @ g3S(max(k, .003)), flags=1)
def sparks(S, c, t, n=12, v=3.0, life=.5, seed=0, dirv=(0, 1, 0), spread=.8):
    if t <= 0 or t >= life: return
    q = random.Random(seed)
    for i in range(n):
        d = unit(V3(*dirv) + rdir(q) * spread) * v * q.uniform(.4, 1.1); p = V3(*c) + d * t + V3(0, -4.5 * t * t, 0); vel = d + V3(0, -9 * t, 0); k = (1 - t / life) * q.uniform(.5, 1.1); S.add(Wd.bolt, frame_to(p, p + unit(vel)) @ g3S(k, k * 1.1, k), flags=1)
def arrow(S, key, P, r=.07, mat_="arrowy", prog=1.0, head=2.3, obj=None, tail=0.0):
    """round arrow along points P"""
    if prog <= .03: return
    if tail >= prog - .08: return
    P = resamp(P, 40); k = max(4, int(40 * cl(prog))); Q = P[min(int(40 * tail), k - 4):k]; d = unit(Q[-1] - Q[-3]); hl = r * head * 1.5; g = sweep(Q, r, 10, capr=True).mt(mat_) + lathe([(0, 0), (r * head, 0), (0, hl)], 16).mt(mat_).x(frame_to(Q[-1] - d * .02, Q[-1] + d)); S.add(dyn(key, g, 50), flags=1, obj=obj)
def drops(S, c, t, n, period, vy, mat_="petrol", size=1.0, seed=0, spread=.1, g=0.0, y1=None):
    q = random.Random(seed)
    for i in range(n):
        u = ((t / period + i / n) % 1) * period; p = V3(*c) + V3(q.uniform(-spread, spread), -vy * u - g * u * u, q.uniform(-spread, spread))
        if y1 is None or p[1] > y1: S.add(Wd.drop, T(*p) @ g3S(size), mat=mat_, flags=1)
def up_box(k, a, b, c, m):
    if not hasattr(Wd, "_b"): Wd._b = {}
    if k not in Wd._b: Wd._b[k] = up(box(a, b, c).mt(m))
    return Wd._b[k]
# ------------------------------------------------------------------ words and dressing on the finished picture
FACE = cairo.ToyFontFace("Montserrat Black", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
def textpath(c, s, size, face=FACE): c.set_font_face(face); c.set_font_size(size); e = c.text_extents(s); return e
def sprite(s, size, col, ow=.20, ls=0.0, col2=None):
    k = (s, size, col, ow, col2)
    if k in sprite.c: return sprite.c[k]
    q = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)); e = textpath(q, s, size); pad = int(size * ow + 14); wd, ht = int(e.x_advance + 2 * pad), int(size * 1.25 + 2 * pad); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, wd, ht); c = cairo.Context(sf); textpath(c, s, size); c.set_line_join(cairo.LINE_JOIN_ROUND)
    y = pad + size * .92; c.move_to(pad, y + size * .045); c.text_path(s); c.set_line_width(size * ow * 1.0); c.set_source_rgba(.06, .04, .07, .95); c.stroke_preserve(); c.fill(); c.move_to(pad, y); c.text_path(s); c.set_line_width(size * ow); c.set_source_rgba(.06, .04, .07, 1); c.stroke(); c.move_to(pad, y); c.text_path(s); c.set_source_rgb(*col); c.fill()
    a = np.ndarray((ht, wd, 4), "u1", sf.get_data()).copy(); sprite.c[k] = (a, pad, y); return sprite.c[k]
sprite.c = {}
def paste(im, a, cx, cy, sc=1.0, alpha=1.0, rot=0.0):
    """premultiplied BGRA sprite onto an RGB picture"""
    h, w_ = a.shape[:2]; H_, W_ = im.shape[:2]
    if abs(sc - 1) > .004 or rot:
        M = cv2.getRotationMatrix2D((w_ / 2, h / 2), rot, sc); nw_, nh = int(w_ * sc * 1.08 + abs(rot) * h * .03) + 4, int(h * sc * 1.08 + abs(rot) * w_ * .02) + 4; M[0, 2] += nw_ / 2 - w_ / 2; M[1, 2] += nh / 2 - h / 2; a = cv2.warpAffine(a, M, (nw_, nh), flags=cv2.INTER_LINEAR); h, w_ = nh, nw_
    x0, y0 = int(round(cx - w_ / 2)), int(round(cy - h / 2)); xa, ya, xb, yb = max(0, x0), max(0, y0), min(W_, x0 + w_), min(H_, y0 + h)
    if xa >= xb or ya >= yb: return
    q = a[ya - y0:yb - y0, xa - x0:xb - x0]; al = q[:, :, 3:4].astype("f4") * (alpha / 255); im[ya:yb, xa:xb] = (im[ya:yb, xa:xb] * (1 - al) + q[:, :, 2::-1].astype("f4") * alpha + .5).clip(0, 255).astype("u1")
# ------------------------------------------------------------------ captions: one to three words at a time
KEY = {"who", "pyramids", "me", "us", "lying", "alien", "1968", "2", "million", "20", "5", "every", "stone", "clue", "mistakes", "outside", "steep", "angle", "worked", "stars", "practice", "diary", "merer", "40", "boat", "inside", "red", "paint", "khufu", "king", "slaves", "bakeries", "tombs", "copper", "sand", "sledge", "wet", "half", "ramps", "nobody", "myths", "curse", "doctor", "tut's", "70", "power", "wires", "razor", "sharp", "patent", "joke", "wow", "9", "800", "empty", "robbers", "mystery", "2017", "space", "hidden", "30", "secret", "february", "people", "ropes", "bread", "patience", "job", "hello"}
def cards():
    SUB = [(4, ["nineteen", "sixty-eight."], ["1968.", ""]), (4, ["two"], ["2"]), (4, ["twenty"], ["20"]), (4, ["five"], ["5"]), (7, ["forty"], ["40"]), (13, ["seventy."], ["70."]), (16, ["nine"], ["9"]), (17, ["eight", "hundred"], ["800", ""]), (19, ["twenty", "seventeen,"], ["2017,", ""]), (19, ["thirty"], ["30"])]
    WW = [dict(d) for d in WD]
    for ln, a, b in SUB:
        for i in range(len(WW)):
            if WW[i]["line"] == ln and [x["w"] for x in WW[i:i + len(a)]] == a:
                for k, x in enumerate(b): WW[i + k]["w"] = x
                break
    WW = [d for d in WW if d['w']]
    PH = []                                                 # phrases: the words between two marks (. , ? !) of one line
    for d in WW:
        if not PH or PH[-1][-1]["line"] != d["line"] or (PH[-1][-1]["w"] and PH[-1][-1]["w"][-1] in ".,?!"): PH.append([])
        PH[-1].append(d)
    i = 0
    while i < len(PH) - 1:                                  # a very short phrase ("Oh,") goes with the next one
        if PH[i + 1][0]["t"] - PH[i][0]["t"] < .35 and PH[i][0]["line"] == PH[i + 1][0]["line"]: PH[i:i + 2] = [PH[i] + PH[i + 1]]
        else: i += 1
    WEAK = {"a", "the", "and", "of", "to", "with", "in", "for", "is", "its", "it's", "from", "that", "against", "an", "as", "but"}; KK = {nw(q) for q in KEY}; C = []
    for p in PH:
        n = len(p); txt = lambda i, j: " ".join(x["w"].strip(".,?") for x in p[i:j] if x["w"]); best = [(0.0, [])] + [None] * n
        for j in range(1, n + 1):
            for i in range(max(0, j - 4), j):
                q = [x for x in p[i:j] if x["w"]]; T_ = txt(i, j)
                if best[i] is None or (len(T_) > 15 and len(q) > 1) or (len(q) > 3 and len(T_) > 14): continue
                c = 1 + (.9 if len(q) == 1 and n > 1 and nw(q[0]["w"]) not in KK else 0) + (.3 if j < n and nw(p[j - 1]["w"]) in {nw(z) for z in WEAK} else 0) + (.6 if j < n and nw(p[j - 1]['w']) in ('75', '12', '30', '1000') else 0) + .02 * abs(len(T_) - 11) + (.8 if not q else 0); c += best[i][0]
                if best[j] is None or c < best[j][0]: best[j] = (c, best[i][1] + [(i, j)])
        for i, j in best[n][1]: q = p[i:j]; C.append(dict(words=[x["w"] for x in q if x["w"]], t=q[0]["t"], line=q[0]["line"], last=q[-1]["t"]))
    for i, c in enumerate(C):
        nx = C[i + 1]["t"] if i + 1 < len(C) else DUR; c["end"] = min(nx, c["last"] + 1.15)
    C[0]["t"] = 0.0; return C
CARDS = cards(); CY = 1338; CYS = [(0, w(1, "me") - .10, 900)]
def capt(im, t, k=1.0):
    for c in CARDS:
        if c["t"] - .02 <= t < c["end"] - .02:
            ws = [x.strip(".,?") for x in c["words"]]; sp = []; W_ = 0
            for x in ws: key = nw(x) in {nw(q) for q in KEY}; sz = (92 if key else 78) * k; a, pad, y = sprite(x, int(sz), (1.0, .84, .16) if key else (1, 1, 1)); sp.append((a, pad, W_, sz)); W_ += a.shape[1] - 2 * pad + int(25 * k)
            W_ -= int(25 * k); u = t - c["t"] + .02; s = 1 + .16 * math.exp(-u * 17) * math.cos(u * 26); lim = im.shape[1] * .93; s = min(s, lim / max(W_, 1)) if W_ > lim else s
            cy = next((y for a_, b_, y in CYS if a_ <= t < b_), CY)
            for a, pad, x0, sz in sp: cx = im.shape[1] / 2 + (x0 - pad + a.shape[1] / 2 - W_ / 2) * s; paste(im, a, cx, cy * k, s)
            return
_br = {}
def brand(im, k=1.0, badge=True, wm=True):
    if not _br:
        b = cv2.imread("/home/claude/cruise/brand/badge_explains2.png", -1); w_ = cv2.imread("/home/claude/cruise/brand/wm.png", -1)
        for n, a in (("b", b), ("w", w_)): a = a.astype("f4"); a[:, :, :3] *= a[:, :, 3:4] / 255; _br[n] = a.astype("u1")
    H_, W_ = im.shape[:2]
    if badge: a = _br["b"]; paste(im, cv2.resize(a, None, fx=k * BS, fy=k * BS, interpolation=cv2.INTER_AREA) if k * BS != 1 else a, W_ / 2, 112 * k)
    if wm: a = _br["w"]; paste(im, cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k != 1 else a, W_ / 2, 1762 * k, 1.0, .85)
BS = 420 / 880
