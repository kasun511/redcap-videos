# the whole machine as glass: the money comes up from the safe
from at import *
A, B = 1.4, 3.02; EXP = .15; PTS = dict(c=(0, 0, 100)); H = 146.
def path(u):
    """the way of a note: out of its box, up the belts, over the top, out of the mouth. u 0..1 -> point, pitch"""
    P = [(0, 27, 0), (0, 21, 1), (0, 20, 14), (0, 20, 44), (0, 20, 66), (0, 16, 74), (0, 4, 75.5), (0, -12, 75)]; from scipy.interpolate import PchipInterpolator as I
    global _f
    try: _f
    except NameError: _f = I(np.linspace(0, 1, len(P)), np.array(P), axis=0)
    p = _f(min(max(u, 0), 1)); q = _f(min(max(u + .01, .02), 1)) - _f(min(max(u - .01, 0), .98)); return p, math.atan2(q[2], -q[1])
def machine():
    e = []
    e.append(bx("shell", (-28, 28, 0, 62, 0, H), T.x, 1.6)); bx("visor", (-26, 26, -4, 0, 127, 141), T.x, .8); bx("shelf", (-26, 26, -11, 0, 90.5, 93), T.x, .6)
    bx("safe", (-22, 22, 8, 56, 6, 68), T.xw, 1.2); bx("safe2", (-20.4, 20.4, 9.6, 54.4, 7.6, 66.4), T.xw, .8); rod("lock", (-8, 57, 40), (-8, 61, 40), 5, T.steel, None, 40, .3); [rod("spoke", (-8 + 5.5 * math.cos(q), 60, 40 + 5.5 * math.sin(q)), (-8, 60, 40), .5, T.steel) for q in (0, 2.1, 4.2)]
    [rod("bolt", (19 * s, 53, z), (23.5 * s, 53, z), 1.0, T.steel) for s in (-1, 1) for z in (18, 37, 56)]
    for i in range(4):
        z = 10 + 13.4 * i; bx("cas", (-10, 10, 25, 52, z, z + 10.6), T.x, .5); bx("casb", [(-10.4, 10.4, 49, 53, z - .3, z + 10.9), (-10.3, 10.3, 24, 26, z - .2, z + .8)], (T.or_, T.dark, T.dark, T.or_)[i], .3); bx("hand", (-4, 4, 53, 54.4, z + 4, z + 6), T.steel, .3)
        bm = bmesh.new(); R = random.Random(i); [box(bm, -8 + R.uniform(-.12, .12), 8 + R.uniform(-.12, .12), 29 + .28 * k, 29.2 + .28 * k, z + 1, z + 8.4) for k in range(62 - 9 * i)]; fin(bm, "stack", T.note, 0)
        for x in (-6, 0, 6): rod("pick", (x - 1.1, 22.6, z + 6.2), (x + 1.1, 22.6, z + 6.2), 2.0, T.rub, None, 36, .2); rod("ph", (x - 1.2, 22.6, z + 6.2), (x + 1.2, 22.6, z + 6.2), 1.0, T.or_, None, 24, .1)
        rod("pax", (-11, 22.6, z + 6.2), (11, 22.6, z + 6.2), .4, T.steel)
    for s in (-1, 1): wire("belt", [(5.5 * s, 18.6, 10), (5.5 * s, 18.6, 64), (5.5 * s, 14, 72.4), (5.5 * s, 2, 73.6)], .5, T.rub, None, False, False); [rod("br", (3.8 * s, 18, z), (7.2 * s, 18, z), 1.5, T.steel, None, 28, .1) for z in (12, 26, 40, 54, 66)]
    bx("mouth", [(-10.5, 10.5, -2.4, 2, 78.0, 80.2), (-10.5, 10.5, -2.4, 2, 71.4, 73.4), (-10.5, -9.2, -2.4, 2, 73.4, 78), (9.2, 10.5, -2.4, 2, 73.4, 78)], T.steel, .3); bx("mg", [(-9.4, 9.4, -2.7, -2.4, 77.6, 77.95), (-9.4, 9.4, -2.7, -2.4, 73.45, 73.8)], T.warm, .05)
    s = bx("screen", (-15, 15, -.5, .5, -11, 11), T.black, .4, None, (-4, 2, 116)); s.rotation_euler = (-.16, 0, 0); q = bx("scr", (-14, 14, -.62, -.5, -10, 10), T.scr, .05, s); [bx("ui", d, m_, .02, s) for d, m_ in (((-11, 5, -.7, -.62, 6, 7.2), T.ui), ((-11, -1, -.7, -.62, 3.6, 4.2), T.ui2), ((-11, 11, -.7, -.62, -1.6, 1.2), T.ui2), ((-11, -1, -.7, -.62, -6.6, -3.8), T.ui2), ((1, 11, -.7, -.62, -6.6, -3.8), T.ui))]
    for r in range(4):
        for c_ in range(4): bx("k", (-9 + 3.1 * c_ - 6, -6.6 + 3.1 * c_ - 6, -9.8 + 2.4 * r, -7.8 + 2.4 * r, 93, 93.9), T.steel if c_ < 3 else (T.red, T.or_, T.grn, T.steel)[r], .15)
    bx("pc", (-22, -4, 30, 58, 76, 78), T.pcb, .1); R = random.Random(3); [bx("cmp", (x, x + R.uniform(1, 4), y, y + R.uniform(1, 4), 78, 78 + R.uniform(.5, 3)), R.choice((T.black, T.gold, T.steel, T.copper)), .1) for x, y in [(R.uniform(-21, -8), R.uniform(31, 53)) for _ in range(26)]]
    [wire("cab", [(-10 + i, 40, 78), (-6 + i * 2, 30, 88 + i), (4 + i, 20, 98), (10 + i * .6, 14, 100)], .28, (T.or_, T.copper, T.red)[i % 3]) for i in range(5)]
    bx("rdr", (SX - 4, SX + 4, 1, 15, SZ - 2.2, SZ + 3.4), T.xw, .4); bx("rdb", (SX - 3.4, SX + 3.4, 2, 14, SZ - 1.6, SZ - .8), T.dark, .1); [rod("rr", (SX - 3.2, y, SZ + .6), (SX + 3.2, y, SZ + .6), .6, T.rub) for y in (3.5, 7, 11)]
    bx("sl", (SX - 4, SX + 4, -1.2, .1, SZ - 1.6, SZ + 1.6), T.dark, .3); bx("slg", (SX - 3.3, SX + 3.3, -1.35, -1.2, SZ - .8, SZ + .8), T.grn, .1); bx("rcp", (-20, -8, -.6, .2, 99, 100.6), T.dark, .2)
def build(a, b):
    reset(); mt(); T.note = notem(); F0[0], F1[0] = a, b; world((.010, .008, .008)); machine(); me = note(T.note)
    bx("floor", (-400, 400, -300, 500, -2, 0), metal("floor", (.05, .045, .04), .22, 0, .05), 0); bokeh(0, 260, 120, 150, 90, 34, (3, 9), 5, 3.); bx("wall", (-400, 400, 300, 302, 0, 400), plast("wall", (.05, .035, .025), .8), 0)
    for i in range(30):   # a stream of notes from the four boxes
        o = obj("n", me); k = i % 4; z0 = 16.2 + 13.4 * k; s = 1.44 + .040 * i; d = .62
        for f in frames(A, B):
            u = (f / FPS - s) / d; p, an = path(u if u < 1 else 1); zz = p[2] if p[2] > 60 else z0 + p[2] * (1 if p[2] < 14 else 1); zz = z0 + (66 - z0) * min(1, p[2] / 66) if p[2] <= 66 else p[2]; q = max(0, u - 1); R = random.Random(i); vx, vy, vz = R.uniform(-26, 26), R.uniform(-62, -20), R.uniform(4, 30); key(o, f, loc=(vx * q * d, p[1] + (vy - 30) * q * d, zz + vz * q * d - 60 * (q * d) ** 2), rot=(an + q * R.uniform(-3, 3), q * R.uniform(-3, 3), q * R.uniform(-2, 2)), hide=not 0 < u)
    alight((60, 250, 60), (0, 300, 120), 60, 3.5, (1., .42, .12)); alight((-150, 240, 20), (-60, 300, 110), 50, 1.6, (.25, .6, .7)); alight((-90, -80, 190), (0, 20, 80), 50, 5.5, (1., .72, .42), 90); alight((110, 40, 120), (0, 30, 70), 40, 6., (1., .44, .15), 110); alight((0, 60, 40), (0, 24, 40), 24, 4., (1., .6, .28)); alight((-60, 130, 160), (0, 40, 90), 60, 4.5, (.40, .72, .85)); alight((0, -120, 30), (0, 0, 60), 60, 1.2, (1., .8, .6))
    cuts([(A, [(1.4, (-78, -146, 128), (0, 14, 74), 41), (2.2, (-52, -150, 112), (0, 10, 74), 41), (3.02, (-26, -140, 98), (0, 0, 76), 44)])], a, b); focus([(A, (0, 6, 76))], 1.4); linear()
