# kit.py : time, camera, effects, engine drawing, words on the picture
import json, math, random, numpy as np, cairo, cv2, os
from world import *; from engine import *; from redcap import *; from redcap import resamp
import g3
HERE = os.path.dirname(os.path.abspath(__file__)); TL = json.load(open(HERE + "/timeline_old.json")); WD = TL["words"]; DUR = TL["dur"]; FPS = 30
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
def cam(t, K):
    """K = [(time, eye, at, fov)], smooth path"""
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
    setup(w_, h_, ss); Wd.G = Garage(); Wd.E = Engine(); Wd.R = RedCap(0); Wd.sph = [up(ico(1), 60), up(ico(2), 60), up(ico(4), 60)]; Wd.star = up(extrude([((1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5 + math.pi / 2), (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5 + math.pi / 2)) for i in range(10)], .22, .05).mt("spark"), 30)
    Wd.bolt = up(box(.05, .32, .05, .01, 1).mt("spark")); Wd.dy = {}; Wd.tyre = up(tyre(1.0, .56, "chrome", "tyre")); Wd.jerry = up((box(.9, 1.2, .42, .08, 1).t(0, .6, 0) + box(.5, .08, .12, .02, 1).t(0, 1.36, 0) + box(.08, .2, .12).t(-.2, 1.28, 0) + box(.08, .2, .12).t(.2, 1.28, 0) + cyl(.09, .30, .02, 14).rz(-.8).t(.38, 1.15, 0)).mt("red") + (box(.6, .10, .44, .01, 1).rz(.7) + box(.6, .10, .44, .01, 1).rz(-.7)).mt("yellow").t(0, .55, .0))
    q = random.Random(5); tw = None
    for i in range(16): a = [unit((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))) for _ in range(2)]; n = unit(np.cross(a[0], a[1])); b = np.cross(n, a[0]); tw = sweep([(a[0] * math.cos(z) + b * math.sin(z)) * (.92 + .10 * math.sin(z * 3 + i)) for z in np.linspace(0, TAU * .82, 22)], .028, 5).mt("woodd") + tw
    Wd.tumble = up(tw, 50)
    c = lathe([(0, 0), (.20, 0), (.24, .05), (.26, .46), (.23, .46), (.21, .07), (0, .07)], 26).mt("white") + torus(.13, .035, 18, 7).rx(math.pi / 2).t(.32, .25, 0).mt("white") + cyl(.225, .02, n=22).t(0, .38, 0).mt("boot"); Wd.cup = up(c, 40)
    oc = cyl(.26, .46, .03, 24).mt("yellow") + lathe([(.26, .46), (.06, .72), (0, .74)], 24).mt("yellow") + sweep([(0, .70, 0), (.18, .86, 0), (.55, .92, 0), (.80, .84, 0)], [.05, .045, .035, .02], 9).mt("steel") + sweep(round_path([(-.24, .40, 0), (-.50, .40, 0), (-.50, .08, 0), (-.24, .08, 0)], .12, 5), .04, 8).mt("yellow") + tube(.262, .268, .16, 24).t(0, .14, 0).mt("red"); Wd.oilcan = up(oc, 40)
    wr = lathe([(0, 0), (.07, .0), (.09, .1), (.08, .85), (.05, .9), (0, .9)], 12).mt("red") + box(.10, .7, .05, .02, 1).t(0, 1.2, 0).mt("steel") + extrude([(.24 * math.cos(z), .24 * math.sin(z)) for z in np.linspace(2.2, 7.2, 16)] + [(.02, .02)], .11, .015).t(0, 1.72, 0).mt("steel"); Wd.wrench = up(wr, 40)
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
def cylfire(S, M, yc, age, seed=0, top=ROOF, z=0.0):
    """fire between the piston crown and the roof"""
    if age <= 0 or age >= 1: return
    q = random.Random(seed); g = max(.06, top - yc); n = 5 + int(cl(g / 1.1) * 11); sh = 1 - inc((age - .45) / .55) if age > .45 else 1.0; gr = outc(age * 5)
    for i in range(n):
        a = q.uniform(0, TAU); rr = q.uniform(.17, .27) * (.5 + .5 * gr) * sh; rd = q.uniform(.0, .34); y = yc + rr * .6 + (g - rr * 1.2) * ((i + .5) / n) if g > .3 else (yc + top) / 2; s = min(1, g / .42)
        if rr > .015: S.add(Wd.sph[1], M @ T(rd * math.sin(a), y, rd * math.cos(a) + z) @ RY(a) @ g3S(rr, rr * (s if g < .42 else 1), rr), obj=3100, mat="fire", heat=cl(age * .95 + q.uniform(-.1, .1)), flags=1)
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
        if y1 is None or p[1] > y1: S.add(Wd.E.drop, T(*p) @ g3S(size), mat=mat_, flags=1)
# ------------------------------------------------------------------ engine on its table
YT, K1 = 1.45, .72; M1 = T(0, YT + 1.25 * K1, 0) @ g3S(K1); wy = lambda y: YT + 1.25 * K1 + y * K1
def table(S, J=None, y=YT, wide=1.0, hoof=True, legs=(0, 0, 0, 0)):
    J = np.eye(4) if J is None else J; E = Wd.E; S.add(E.ttop, J @ T(0, y, 0) @ g3S(wide, 1, 1)); i = 0
    for x in (-1, 1):
        for z in (-1, 1): L = J @ T(x * 1.18 * wide, y - .2, z * .74) @ RX(legs[i]) @ RZ(x * .17) @ RX(-z * .17); S.add(E.tleg, L @ g3S(1, .64, 1)); S.add(E.hoof, L @ T(0, -1.24, 0)); i += 1
def eng(S, th=0.0, J=None, steel=True, pot=False, piston="piston", pin=None, crank=True, rod=True, fly=True, head=True, valves=True, camsh=True, chain=True, plug=True, frame=True, pipes=True, fire=None, seed=0, smoke=0.0, heat=0.0, cyc=None, dcam=0.0, dhead=0.0, dv=0.0, flyx=0.0, pipeI=True, pipeE=True, lifts=None, t=0.0, wrist=True, sleeve=True):
    """one cylinder. th = crank angle, cyc = angle inside the four strokes (0 = bang)"""
    E = Wd.E; M = (np.eye(4) if J is None else J) @ M1; th2 = th if cyc is None else cyc; py = pin_y(th % TAU) if pin is None else pin; A = S.add
    if frame: A(E.posts, M); A(E.col, M); A(E.clamp, M)
    if sleeve:
        if pot: A(E.potU, M)
        elif steel: A(E.sleeve, M)
    if crank: A(E.crank1, M @ RX(th))
    if piston == "piston": A(E.piston, M @ T(0, py, 0), obj=50, heat=heat); A(E.rings, M @ T(0, py, 0), obj=51, heat=heat); wrist and A(E.wrist, M @ T(0, py, 0))
    elif piston == "lid": A(E.lid, M @ T(0, py + CR, 0) @ RX(math.pi) @ g3S(.83, 1, .83))
    if rod: q = (0, RC * math.cos(th), RC * math.sin(th)); A(E.rod, M @ frame_to(q, (0, py, 0), (0, 0, 1)), obj=52)
    if fly: F = M @ T(-1.35 - flyx, 0, 0) @ RX(th); A(E.fly, F); A(E.flymark, F); A(E.nut, F @ T(-.25, 0, 0))
    li, le = (E.ventil(th2) if valves and lifts is None else (lifts or (0, 0)))
    if head: Mh = M @ T(0, dhead, 0); A(E.head, Mh); plug and A(E.plug, Mh @ T(0, 2.56, 0)); pipes and pipeI and A(E.pipeI, Mh); pipes and pipeE and A(E.pipeE, Mh)
    if head and valves: E.valve(S, M @ T(0, dhead, 0), -.235, li, "I", dy=dv); E.valve(S, M @ T(0, dhead, 0), .235, le, "E", dy=dv)
    cy = ROOF + 1.32
    if camsh:
        Mc = M @ T(0, dcam, 0); a = th2 / 2; A(E.shaft1, Mc @ T(0, cy, 0) @ RX(a)); E.lobes(S, Mc, 0, cy, a); [A(E.cambr, Mc @ T(x, cy, 0)) for x in (-.62, .62)]
        if chain: A(E.spk1, M @ T(1.14, 0, 0) @ RX(th)); A(E.spk2, Mc @ T(1.14, cy, 0) @ RX(a)); E.chain(S, M, 1.14, cy + dcam, th)
    if fire is not None: cylfire(S, M, py + CR, fire, seed)
    if smoke > .02:
        q = random.Random(7); g = ROOF - py - CR; n = 4 + int(12 * cl(g / 1.1))
        for i in range(n): a = q.uniform(0, TAU); rd = q.uniform(0, .34); rr = q.uniform(.15, .25) * smoke; A(Wd.sph[1], M @ T(rd * math.sin(a + t * .5), py + CR + .12 + (g - .26) * (i + .5) / n + .03 * math.sin(t * 3 + i), rd * math.cos(a + t * .5)) @ g3S(rr, min(rr, g * .45), rr), obj=3150, mat="smoke", flags=1)
    return M, py
XK = .56
def eng4(S, th=0.0, M=None, cutaway=True, fire=True, water=0.0, oil=0.0, heat=0.0, fly=True, covers=0.0, camsh=True, rad=0.0, t=0.0, only=None, dx=None, starter=None, chain=True, dcov=None, sag=0.0, fireage=None, ring=False, valves=True, hot=None, fan=None, plugs=True, bub=True):
    """four cylinders in a row; covers 0..1 closes it up; dx = offsets while the parts arrive"""
    E = Wd.E; A = S.add; cy = ROOF + 1.32; n4 = range(4) if only is None else only
    A(E.crank4, M @ RX(th)); closed = covers >= 1
    if not closed:
        A(E.sleeve4, M); A(E.block4, M); A(E.jback, M)
        if water > 0:
            for i, (a, b) in enumerate(E.jackx):
                h = (ROOF - .12 - 1.10) * water; A(up_box("w%d" % i, b - a - .01, 1.0, .80, "water"), M @ T((a + b) / 2, 1.10 + h / 2, -.44) @ g3S(1, h, 1), obj=2500, flags=1)
                if bub:
                    for k in range(5): u = (t * .55 + k * .21 + i * .13) % 1; yb = 1.14 + (h - .08) * u; A(Wd.sph[1], M @ T((a + b) / 2 + (b - a) * .28 * math.sin(k * 2.1 + t * 2), yb, -.03) @ g3S(.035 + .015 * (k % 3)), mat="glow" if False else "tooth", flags=1, obj=2501)
    A(E.case4, M); A(E.pan4, M)
    if oil > 0 and not closed: A(E.oilp, M @ T(0, -1.52, 0) @ g3S(1, oil, 1) @ T(0, 1.52, 0), obj=2510)
    for i in n4:
        x = XS4[i] + (dx[i] if dx else 0); a = th + THROW[i]; py = pin_y(a % TAU); P = M @ T(x, 0, 0); cyc = (th - FIRE_AT[i]) % (4 * math.pi); he = heat if hot is None else hot[i]
        if not closed:
            Pp = P @ T(0, py, 0) @ g3S(1 + .10 * sag, 1 - .22 * sag, 1 + .10 * sag); A(E.piston, Pp, obj=50 + i, heat=he); A(E.rings, Pp, obj=60 + i, heat=he); A(E.wrist, P @ T(0, py, 0)); A(E.rod, P @ frame_to((0, RC * math.cos(a), RC * math.sin(a)), (0, py, 0), (0, 0, 1)), obj=70 + i)
            A(E.headc, P); plugs and A(E.plug, P @ T(0, 2.56, 0)); li, le = E.ventil(cyc)
            if valves: E.valve(S, P, -.235, li, "I"); E.valve(S, P, .235, le, "E")
            if camsh: E.lobes(S, P, 0, cy, cyc / 2)
            if fire: ag = cyc / (math.pi * 1.05); cylfire(S, P, py + CR, ag if fireage is None else fireage, i * 7)
    if camsh and not closed: A(E.shaft4, M @ T(0, cy, 0) @ RX(th / 2)); [A(E.cambr, M @ T(x, cy, 0)) for x in (-2.6, -1.3, 0, 1.3, 2.6)]
    if chain: A(E.spk1, M @ T(2.95, 0, 0) @ RX(th)); A(E.spk2, M @ T(2.95, cy, 0) @ RX(th / 2)); E.chain(S, M, 2.95, cy, th)
    if fly: F = M @ T(-3.20, 0, 0) @ RX(th); A(E.fly, F); A(E.flymark, F); (ring or starter is not None or covers > 0) and A(E.ringgear, F)
    if starter is not None: Q = M @ T(-1.72 + 3.0 * 0, -.95, 1.02) @ T(*starter[0]); A(E.starter, Q); A(E.pinion, Q @ T(-1.30, 0, 0) @ RX(-starter[1] + .1))
    if rad > 0: d = (1 - rad) * 5; A(E.rad, M @ T(4.75, 1.3 + d, 0)); A(E.fan, M @ T(3.75, 1.35 + d * 1.2, 0) @ RX(fan if fan is not None else th * .8)); A(E.hoseT, M @ T(0, d, 0)); A(E.hoseB, M @ T(0, d, 0))
    if covers > 0:
        o = dcov or {}; g = lambda k: T(*o.get(k, (0, 0, 0))); A(E.front4, M @ g("front")); A(E.headf, M @ g("head")); A(E.panf, M @ g("pan")); A(E.vcover, M @ g("cover")); A(E.exman, M @ g("ex")); A(E.inman, M @ g("in")); A(E.filter, M @ g("filter") @ T(0, 4.86, -1.2)); A(E.leads, M @ g("leads")); A(E.dip, M @ g("dip"))
        if closed: A(E.headback4(), M)
def up_box(k, a, b, c, m):
    if not hasattr(Wd, "_b"): Wd._b = {}
    if k not in Wd._b: Wd._b[k] = up(box(a, b, c).mt(m))
    return Wd._b[k]
def _hb(s):
    if not hasattr(s, "_hbk"): s._hbk = up(box(5.5, .82, .9).t(0, 2.93, -.47).mt("cast") + box(5.5, 1.60, .95).t(0, 1.72, -.475).mt("cast"))
    return s._hbk
Engine.headback4 = _hb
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
KEY = {"explosions", "100", "one", "petrol", "air", "spark", "bang", "piston", "crankshaft", "heavy", "wheel", "flywheel", "valves", "bumps", "in", "squeeze", "out", "goat", "four", "2,000", "degrees", "660", "water", "oil", "motor", "key", "engine", "brakes", "pedal", "silence", "smoke", "power"}
from warp import WDN, DURN, old, new
def cards():
    SUB = [(0, ["About", "a", "hundred"], ["About", "100", ""]), (11, ["two", "thousand", "degrees,"], ["2,000", "", "degrees,"]), (11, ["six", "hundred", "and", "sixty."], ["660", "", "", ""])]
    WW = [dict(d) for d in WDN]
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
                c = 1 + (.9 if len(q) == 1 and n > 1 and nw(q[0]["w"]) not in KK else 0) + (.3 if j < n and nw(p[j - 1]["w"]) in {nw(z) for z in WEAK} else 0) + (.6 if j < n and nw(p[j - 1]['w']) in ('zz',) else 0) + .02 * abs(len(T_) - 11) + (.8 if not q else 0); c += best[i][0]
                if best[j] is None or c < best[j][0]: best[j] = (c, best[i][1] + [(i, j)])
        for i, j in best[n][1]: q = p[i:j]; C.append(dict(words=[x["w"] for x in q if x["w"]], t=q[0]["t"], line=q[0]["line"], last=q[-1]["t"]))
    for i, c in enumerate(C):
        nx = C[i + 1]["t"] if i + 1 < len(C) else DURN; c["end"] = min(nx, c["last"] + 1.15)
    C[0]["t"] = 0.0; return C
CARDS = cards(); CY = 1338
def capt(im, t, k=1.0):
    tn = t; to = old(t)
    if 7.05 < to < 9.85:  # a pot, petrol and a spark: say it plainly
        a, pad, y = sprite("Cartoon only. Never do this at home.", int(40 * k), (1, 1, 1), .22); paste(im, a, im.shape[1] / 2, 1648 * k, 1.0, min(1, (to - 7.05) / .2, (9.85 - to) / .2))
    for c in CARDS:
        if c["t"] - .02 <= t < c["end"] - .02:
            ws = [x.strip(".,?") for x in c["words"]]; sp = []; W_ = 0
            for x in ws: key = nw(x) in {nw(q) for q in KEY} and not (nw(x) in ('in', 'one', 'out') and len(ws) > 1 and c['line'] != 1); sz = (92 if key else 78) * k; a, pad, y = sprite(x, int(sz), (1.0, .84, .16) if key else (1, 1, 1)); sp.append((a, pad, W_, sz)); W_ += a.shape[1] - 2 * pad + int(25 * k)
            W_ -= int(25 * k); u = t - c["t"] + .02; s = 1 + .16 * math.exp(-u * 17) * math.cos(u * 26); lim = im.shape[1] * .93; s = min(s, lim / max(W_, 1)) if W_ > lim else s
            for a, pad, x0, sz in sp: cx = im.shape[1] / 2 + (x0 - pad + a.shape[1] / 2 - W_ / 2) * s; paste(im, a, cx, CY * k, s)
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
