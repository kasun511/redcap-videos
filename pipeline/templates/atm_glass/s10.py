# the thief uses the code again: the gate stays shut
from fx import *
A, B = 21.88, 24.86; EXP = .15; PTS = dict(c=(0, 0, 0)); HIT = 23.45
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world((.010, .007, .008)); on_ = lit("con", (1., .52, .12), 2.2); bk = plast("tb", (.02, .017, .015), .3, .5); row = empty("row"); TI = tiles(on_, bk, 8, 1.32, .16, None); R = random.Random(8); X0 = [e.location.x for e in TI]; tot = 8 * 1.32 + 7 * .16
    [glyph(HEX[i], 1.2, on_, .04, (0, .02, .03), (0, 0, 0), e, FM, "CENTER", .008) for i, e in enumerate(TI)]; keyv(E_(on_), [(A, 2.4), (HIT, 2.4), (HIT + .06, .4), (HIT + .14, 2.), (HIT + .2, .08), (B, .05)])
    gm = lit("gate", (1., .46, .10), 2.4); rd_ = lit("gred", (1., .02, .01), 0.); bx("wall", [(-14, -7.6, 5.0, 6.4, -9, 14), (7.6, 14, 5.0, 6.4, -9, 14), (-7.6, 7.6, 5.0, 6.4, 1.8, 14), (-7.6, 7.6, 5.0, 6.4, -9, -1.8)], T.dark, .15)
    for m, y in ((gm, 4.86), (rd_, 4.80)): o = sheet("ring", [rr(15.4, 3.9, .9, 8), rr(14.7, 3.2, .6, 8)], .2, m, .05, (0, y, 0)); o.rotation_euler = (math.pi / 2, 0, 0)
    keyv(E_(gm), [(A, 2.2), (HIT - .3, 2.2), (HIT, 0), (B, 0)]); keyv(E_(rd_), [(A, 0), (HIT - .01, 0)] + [(HIT + .02 + .1364 * k, (4.6, .8)[k % 2]) for k in range(8)] + [(B, 2.)])
    dr_ = bx("door", [(-7.5, 7.5, 5.1, 5.5, -1.7, 1.7)], T.steel, .1); [bx("rib", (x - .2, x + .2, 4.95, 5.1, -1.5, 1.5), T.dark, .04, dr_) for x in (-6, -3, 0, 3, 6)]
    for f in frames(A, B): t = f / FPS; key(dr_, f, loc=(0, 0, 3.6 * (1 - ei((t - (HIT - .42)) / .30)) if t < HIT - .12 else 0))
    for i, e in enumerate(TI):
        w = (R.uniform(-5, 5), R.uniform(-4, 4), R.uniform(-3, 3)); vx, vy, vz = (X0[i] * .5 + R.uniform(-1, 1), -R.uniform(5, 12), R.uniform(1.5, 6))
        for f in frames(A, B):
            t = f / FPS; y = -13 + 17.6 * ei((t - 21.8) / (HIT - 21.8)) if t < HIT else 4.6; q = max(0, t - HIT); z = vz * q - 26 * q * q; k = 1
            if z < -8.2: tt = (vz + math.sqrt(vz * vz + 4 * 26 * 8.2)) / 52; q = tt + (q - tt) * .10 * math.exp(-(q - tt) * 2); z = -8.2
            key(e, f, loc=(X0[i] + vx * q, y + vy * q, z), rot=(math.pi / 2 + w[0] * q, w[1] * q, w[2] * q))
    bx("floor", (-60, 60, -60, 60, -9.6, -9), metal("fl", (.05, .04, .035), .25, 0, .3), 0); pl = alight((0, -2, 6), (0, 4, 0), 6, .1, (1., .05, .02)); w = 2600; lkey(pl, [(A, 0), (HIT - .01, 0)] + [(HIT + .02 + .1364 * k, (w, w * .25)[k % 2]) for k in range(8)] + [(B, w * .5)])
    key3((0, 0, 0), 30, 1.5); alight((-9, -6, 12), (0, 5, 3), 8, 7., (1., .62, .28), 4); alight((9, -8, -4), (0, 5, -3), 8, 4., (.4, .75, .9), 4); alight((0, -16, 8), (0, 2, 0), 8, 4., (1., .8, .6), 3); bokeh(0, 5, 40, 1, 1, 2, (.1, .2), 3, .1)
    cuts([(A, [(21.88, (-7.5, -22, 6.5), (0, -8, .2), 30), (23.0, (-4.0, -21, 4.6), (0, 0, .2), 28), (23.6, (-2.4, -19, 3.4), (0, 3, -.6), 28), (24.86, (2.2, -19, 1.2), (0, 0, -3.0), 27)])], a, b); focus([(A, (0, -11, 0)), (23.3, (0, 4, 0)), (24.0, (0, 1, -4)), (B, (0, -1, -7))], 2.); linear()
