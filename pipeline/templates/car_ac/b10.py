# the expansion valve: one tiny opening. before it: thick liquid. after it: a cold spray
from ac import *
from tl import S, E_
A, B = E_("b10"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    OP = S(77); bx("blk", (-9, 9, -5, 5, -14, 15), T.x, .8); rod("dome", (0, 0, 15), (0, 0, 17), 5.2, T.alu, None, 56, .7); ring(4.2, 5.5, .8, T.steel, None, (0, 0, 15), 64); hi = [(-34, 0, -9), (-16, 0, -9), (-7, 0, -9), (-2.5, 0, -8.6), (0, 0, -7.4), (0, 0, -4.6)]; tube([(-34, 0, -9), (-8, 0, -9)], 2.2, T.xl, False); rod("ch", (0, 0, -11.5), (0, 0, -4.2), 2.5, T.xl, None, 48, .2); rod("chh", (-9, 0, -9), (-1, 0, -9), 2.1, T.xl, None, 48, .1)
    ring(.95, 4.4, 1.3, T.brass, None, (0, 0, -3.4), 64, (), .12); st = empty("stem"); rod("rod", (0, 0, -3.9), (0, 0, 14.6), .48, T.steel, st, 32, .04); obj("ball", bead(1.25, (0, 0, -5.05), T.steel, 5)).parent = st; spg = empty("spg"); spg.location = (0, 0, -11.4); wire("spr", [(1.3 * math.cos(w), 1.3 * math.sin(w), 5.0 * w / (2 * math.pi * 6)) for w in np.linspace(0, 2 * math.pi * 6, 120)], .17, T.copper, spg); rod("seat", (0, 0, -11.9), (0, 0, -11.3), 1.7, T.brass, None, 40, .08)
    op = lambda t: .62 * ease((t - OP) / .22) + .05 * math.sin(t * 9) * (t > OP + .3)
    for f in frames(A, B): d = op(f / FPS); key(st, f, loc=(0, 0, -d)); key(spg, f, sc=(1, 1, 1 - d / 5.0))
    flow(hi, 90, T.liq, 1.9, .42, 1.4, 4, None, None, True, 14, 3); rod("o1", (0, 0, -2.6), (0, 0, 2.6), 2.0, T.xc, None, 40, .2); rod("o2", (0, 0, 0), (34, 0, 0), 2.6, T.xc, None, 48, .2); R = random.Random(5)
    for i in range(30):
        a_ = R.uniform(0, 2 * math.pi); q = R.uniform(.3, 1.9); x1 = R.uniform(4, 9); flow([(.7 * math.cos(a_), .7 * math.sin(a_), -4.2), (.68 * math.cos(a_), .68 * math.sin(a_), -2.8), (1.2 * math.cos(a_), 1.2 * math.sin(a_), -1), (1.5, q * math.sin(a_), .8 * math.cos(a_)), (x1, 1.9 * q / 2 * math.sin(a_), 1.9 * q / 2 * math.cos(a_)), (34, 2.0 * q / 2 * math.sin(a_), 2.0 * q / 2 * math.cos(a_))], 15, T.cold, 1.15, R.uniform(.07, .14), .25, 100 + i, OP, None, True, 4)
    rt = [(34, 0, 9), (10, 0, 9), (-10, 0, 9), (-34, 0, 9)]; rod("rt", (-34, 0, 9), (34, 0, 9), 2.4, T.xc, None, 48, .2); flow(rt, 60, lit("gasb", (.45, .62, .95), 1.4), 2.2, .17, 1.9, 6, S(79))
    fro = lit("frost", (.70, .88, 1.), .55); fro.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.9, .95, 1., 1); me = [bead(r, (0, 0, 0), fro, 1) for r in (.10, .15, .22)]
    for i in range(420):
        a_ = R.uniform(0, 2 * math.pi); x = 9.2 + 20 * R.random() ** 1.5; o = obj("fr", R.choice(me), (x, 2.65 * math.cos(a_), 2.65 * math.sin(a_))); t0 = S(79) + (x - 9) / 20 * 1.6 + R.uniform(0, .6); key(o, a, sc=.001); key(o, int(t0 * FPS), sc=.001); key(o, int((t0 + .8) * FPS), sc=R.uniform(.6, 1.3))
    key3((0, 0, 0), 48, 1.1); alight((14, -14, 6), (6, 0, 0), 6, 5., (.45, .78, 1.), 3); alight((-16, -14, -4), (-3, 0, -7), 6, 5., (1., .8, .55), 3); bokeh(0, 70, 2, 44, 50, 46, (1., 3.), 18, 2.3)
    c1, c2 = S(76.5), S(81); cuts([(A, [(A, (-24, -40, 8), (-3, 0, 0), 40), (c1, (-14, -38, 3), (-1, 0, -2), 42)]), (c1, [(c1 + .01, (-5.5, -14, -1.2), (0, 0, -4.0), 50), (S(79), (-2.5, -14.5, .6), (.6, 0, -2.6), 50), (c2, (3, -16, 2.4), (2.6, 0, -1.2), 48)]), (c2, [(c2 + .01, (26, -25, 9), (9, 0, 0), 40), (B, (31, -17, 6), (17, 0, 0), 42)])], a, b); focus([(A, (0, -3, 0)), (c1 - .02, (0, -2, -3)), (c1, (0, -1, -4.2)), (c2 - .02, (1, -1, -2)), (c2, (11, -2.5, 0)), (B, (17, -2.6, 0))], 2.4); linear()
