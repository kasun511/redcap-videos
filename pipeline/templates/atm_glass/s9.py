# the chip makes a code: the signs roll, then they lock
from fx import *
A, B = 19.0, 22.0; EXP = .15; PTS = dict(c=(0, 0, 0)); LK = [20.18 + .1364 * i for i in range(8)]
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world((.010, .008, .008)); g = empty("chip"); chip(g); d, E = die(g, .10); g.scale = (6.2,) * 3; d.rotation_euler = (math.pi, 0, 0); g.location = (0, 1.5, -3.4); g.rotation_euler = (.95, 0, 0); bonds(g, T.gold, .0)
    for i, s in enumerate(E): keyv(s, [(A, .6)] + [q for k in range(11) for q in ((19.09 + .2727 * k + .05 * i, .8), (19.13 + .2727 * k + .05 * i, 4. - .5 * i))] + [(B, 1.)])
    on_ = lit("con", (1., .52, .12), 2.6); of_ = lit("cof", (.30, .62, .62), .5); bk = plast("tb", (.02, .017, .015), .3, .5); row = empty("row"); row.location = (0, -1.2, 2.6); row.rotation_euler = (1.32, 0, 0); row.scale = (.64,) * 3; TI = tiles(on_, bk, 8, 1.32, .16, row); R = random.Random(5)
    for i, e in enumerate(TI):
        x0 = e.location.x
        for f in frames(A, B): t = f / FPS; u = eo((t - 19.12 - .06 * i) / .5); q = math.exp(-max(0, t - LK[i]) * 9) if t > LK[i] else 0; key(e, f, loc=(x0 * (.25 + .75 * u), -5.6 * (1 - u) + .28 * q, .9 * q), sc=max(.02, u) * (1 + .10 * q))
        S = R.sample("0123456789ABCDEF", 9); n = 0; t = 19.5; Q = []
        while t < LK[i]: Q.append((t, S[n % 9])); t += .0909; n += 1
        for k, (t, c) in enumerate(Q): o = glyph(c, 1.15, of_, .02, (0, .02, .02), (0, 0, 0), e); key(o, a, hide=True); key(o, int(t * FPS), hide=False); key(o, int((Q[k + 1][0] if k + 1 < len(Q) else LK[i]) * FPS), hide=True)
        o = glyph(HEX[i], 1.2, on_, .04, (0, .02, .03), (0, 0, 0), e, FM, "CENTER", .008); key(o, a, hide=True); key(o, int(LK[i] * FPS), hide=False)
    keyv(E_(on_), [(A, 2.2), (21.27, 2.2), (21.32, 7.), (21.6, 2.6), (B, 2.6)])
    key3((0, 0, 0), 24, .8); alight((0, -9, 8), (0, 1, -3), 6, 6., (1., .8, .55), 2); bokeh(0, 50, 4, 18, 26, 40, (.6, 1.8), 14, 3.)
    cuts([(A, [(19.0, (-5.2, -16, 5.5), (0, .5, -2.4), 46), (20.1, (-2.4, -21, 5.6), (0, -.4, .4), 46), (21.3, (1.0, -20.4, 4.6), (0, -.8, 1.2), 48), (22.0, (2.0, -18.6, 4.2), (0, -1, 1.8), 50)])], a, b); focus([(A, (0, 0, -2.6)), (20.0, (0, -1.4, 2.6)), (B, (0, -1.4, 2.6))], 2.2); linear()
