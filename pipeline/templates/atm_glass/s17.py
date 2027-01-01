# the good notes pile up, the little door opens, there is your money. forget it, and the machine takes it back
from fx import *
A, B = 49.40, 56.02; EXP = .15; PTS = dict(c=(0, 0, 0)); C1, C2 = 50.66, 52.90; OPEN = 51.17; N_ = 9
def build(a, b):
    reset(); mt(); T.note = billm(); F0[0], F1[0] = a, b; world((.010, .008, .008)); sh = mouth(); X = 300.
    # 1. the tray inside: one note after the other lands on the pack
    bx("tray", (X - 8.8, X + 8.8, -5, 5, -.5, -.05), T.steel, .08); [bx("ts", (X + s * 8.6 - .12, X + s * 8.6 + .12, -5, 5, -.05, 2.2), T.x, .05) for s in (-1, 1)]; bx("stop", (X - 8.8, X + 8.8, -4.0, -3.6, -.05, 1.8), T.or_, .08); Rr = [];
    for s in (-1, 1):
        q = empty("rl"); q.location = (X, 7.4, 3.4 + s * .95); rod("ax", (-9.2, 0, 0), (9.2, 0, 0), .24, T.steel, q, 24, .03); [rod("w", (x - .9, 0, 0), (x + .9, 0, 0), .94, T.rub, q, 48, .06) for x in (-5, 0, 5)]; Rr.append((q, s))
    for f in frames(A, 50.8): [key(q, f, rot=(-s * 44 * (f / FPS - A), 0, 0)) for q, s in Rr]
    R = random.Random(6)
    for i in range(N_):
        t1 = 49.42 + .1364 * (i + 1); dx, da = R.uniform(-.12, .12), R.uniform(-.015, .015); z1 = .03 + .05 * i
        def fn(t, u, v, t1=t1, dx=dx, da=da, z1=z1):
            q = max(0, min(1, (t - t1 + .30) / .30)); w = (u - .5) * NW; y = (v - .5) * NH; yy = 12.5 * (1 - eo(q)) + y - .10; lead = max(0, min(1, (7.4 - yy) / 7.)); h = 3.4 - (3.4 - z1) * (ei(q) if yy < 7.4 else 0) * ease(lead * (1 + 3 * q)); h = z1 if q >= 1 else max(z1, h); h += .35 * math.sin(v * 3.1) * (1 - q) * q * 3; return (X + w + dx - da * y, yy + da * w, h)
        flex(T.note, fn, a, int(50.75 * FPS), 3, 14)
    # 2. the little door
    pk = pile(T.note, 14, (0, 12, -.90), None, 9, .035, None, .10); y0 = lambda t: 12 + (-13.8) * ease((t - 51.42) / .42) + 14.6 * ease((t - 53.98) / .62)
    for f in frames(A, B): t = f / FPS; key(pk, f, loc=(0, y0(t), -.90)); key(sh, f, loc=(0, 0, 3.45 * (ease((t - OPEN) / .24) * (1 - ei((t - 54.72) / .16)))))
    lp = T.lp; w = [(A, .3), (OPEN - .02, .3), (OPEN + .06, 7.), (OPEN + .4, 2.6), (52.9, 2.4)] + [q for k in range(4) for q in ((52.98 + .2727 * k, 5.), (53.10 + .2727 * k, .3))] + [(54.1, 2.), (54.74, 2.), (54.9, .1), (B, .1)]; keyv(E_(lp), w)
    key3((X, 0, 1), 26, .9); alight((X - 8, -12, 9), (X, 0, 0), 6, 5., (1., .8, .55), 2); bokeh(X, 50, 6, 24, 30, 40, (.6, 2.), 31, 2.6)
    key3((0, -3, 0), 34, 1.15); alight((14, -24, 14), (0, 0, 2), 10, 4., (1., .55, .22), 4); alight((-6, -20, 14), (0, -2, 0), 8, 5., (1., .8, .55), 3); bx("shf", (-26, 26, -12, 0, -7.2, -6.2), T.steel, .3); bk = alight((0, 16, .8), (0, 0, .2), 4, 2.4, (1., .62, .3))
    cuts([(A, [(49.40, (X - 14, -15, 12), (X, 1.4, 1.6), 42), (50.66, (X - 7, -18, 10), (X, .4, .8), 44)]), (C1, [(50.67, (-13, -31, 10), (0, 0, .2), 31), (51.5, (-8, -29, 8.6), (0, -1, .2), 32), (52.90, (-2.5, -24.5, 10), (0, -2.4, 0), 33)]), (C2, [(52.91, (17, -27, 12), (0, -1.8, 0), 32), (54.0, (13, -25, 9), (0, -1.8, 0), 33), (55.0, (9, -23, 5.6), (0, 0, .2), 33), (56.02, (7, -21.5, 4.6), (0, 0, .3), 33)])], a, b); focus([(A, (X, -1, 1)), (C1 - .02, (X, -2, .5)), (C1, (0, 0, .4)), (51.5, (0, -1, 0)), (52.0, (0, -4.9, -.6)), (54.0, (0, -4.9, -.6)), (54.8, (0, 0, 0)), (B, (0, 0, 0))], 2.4); linear()
