# the drier bottle: a filter and small beads that hold back dirt and water
from ac import *
from tl import S, E_
A, B = E_("b8"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    rod("bot", (0, 0, -13), (0, 0, 13), 5.2, T.x, None, 64, 1.2); [rod("cap", (0, 0, z), (0, 0, z + 1.6), 5.5, T.alu, None, 64, .3) for z in (-14.2, 12.8)]; q = empty("q"); R = random.Random(2)
    for z in (4.4, -4.8): ring(0, 4.9, .18, T.steel, None, (0, 0, z), 56, [(x * .82, y * .82, .2) for x in range(-5, 6) for y in range(-5, 6) if math.hypot(x, y) * .82 < 4.4])
    des = plast("des", (.72, .60, .42), .7); me = bead(.62, (0, 0, 0), des, 3); n = 0
    for k in range(13):
        for i in range(-4, 5):
            for j in range(-4, 5):
                x, y = (i + .5 * (j % 2) + .25 * (k % 2)) * 1.2, j * 1.05 + .3 * (k % 2)
                if math.hypot(x, y) < 4.3 and (k in (12,) or math.hypot(x, y) > 3.0): obj("d", me, (x + R.uniform(-.06, .06), y + R.uniform(-.06, .06), -4.1 + .68 * k + R.uniform(-.05, .05))); n += 1
    inp = [(-22, 0, 17), (-10, 0, 18), (-3, 0, 17.5), (-2.4, 0, 14), (-2.2, 0, 10)]; tube(inp, .9, T.x, True); flow(inp, 26, T.liq, 1.5, .30, .3, 2)
    for i in range(22): x, y = R.uniform(-3.4, 3.4), R.uniform(-3.4, 1.5); flow([(x * .7 - .6, y * .6, 10.5), (x, y, 7), (x, y, 4), (x + .3, y, 0), (x - .2, y, -4), (x, y, -9)], 6, T.liq, 2.6, .24, .5, 10 + i, None, None, True, 3)
    w = lit("wat", (.15, .35, 1.), 3.); dt = plast("dirt", (.05, .03, .02), .8)
    for i in range(26):   # drops of water stop at the beads, dirt stops on the grid
        d = i % 2; x, y = R.uniform(-3.6, 3.6), R.uniform(-4., -1.6); z1 = 4.75 if d else R.uniform(1.0, 4.); t0 = S(64.4) + R.uniform(0, 2.2); o = obj("wd", bead(.24 if not d else .2, (0, 0, 0), dt if d else w, 3)); k = -math.sqrt(max(0, 4.15 ** 2 - x * x)); yy = y if d else k
        for f in frames(A, B): u = (f / FPS - t0) / .8; key(o, f, loc=(x, yy, 10.4 + (z1 - 10.4) * ei(u)), hide=u <= 0, sc=1 if u < 1 or d else max(.35, 1 - .9 * (u - 1)))
    rod("pool", (0, 0, -12.4), (0, 0, -8.2), 4.8, T.xl, None, 56, .5); dip = [(2.6, 0, -11.6), (2.6, 0, 0), (2.6, 0, 11), (3, 0, 17.5), (10, 0, 18), (24, 0, 17)]; tube(dip, .7, T.xl); flow(dip, 44, T.liq, 2.2, .28, .2, 9)
    key3((0, 0, 0), 42, 1.05); alight((0, 18, 4), (0, 0, 0), 9, 4., (1., .5, .18)); bokeh(0, 70, 0, 40, 50, 46, (1., 3.), 16, 2.4)
    cuts([(A, [(A, (-19, -30, 20), (-1, 0, 9), 42), (S(67), (-9, -31, 8), (0, 0, 2.5), 44), (B, (6, -35, -4), (0, 0, -3), 42)])], a, b); focus([(A, (-2, -2, 10)), (S(67), (0, -4, 3)), (B, (0, -4, -4))], 2.2); linear()
