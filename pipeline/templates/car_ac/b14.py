# before the fins freeze, a sensor lets the clutch go. a moment later it grabs again
from ac import *
from tl import S, E_
A, B = E_("b14"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    OFF, ON = S(117.5), S(119.6); n = 13; R = random.Random(12); fro = lit("frost", (.70, .88, 1.), .40); fro.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.9, .95, 1., 1); me = [bead(r, (0, 0, 0), fro, 1) for r in (.14, .22, .32)]
    for i in range(n): x = -12 + 2 * i; bx("fin", (x - .07, x + .07, -3.4, 8, -12, 14), T.alu, .03)
    for i in range(1100):
        x = -12 + 2 * R.randrange(n); o = obj("fr", R.choice(me), (x + R.uniform(-.28, .28), -3.4 + R.uniform(-.25, .7), R.uniform(-11, 13))); t0 = S(114) + R.uniform(-.1, 1.3); key(o, a, sc=.001); key(o, int(t0 * FPS), sc=.001); key(o, int((t0 + .5) * FPS), sc=(R.uniform(.5, 1.3), R.uniform(.5, 1.3), R.uniform(.5, 1.6)))
    rod("pr", (3, -14, 1), (3, 2, 1), .55, T.steel, None, 32, .2); rod("ph", (3, -19, 1), (3, -13.4, 1), 1.1, T.or_, None, 32, .3); wire("pw", [(3, -19, 1), (3, -23, 1), (8, -28, 4), (18, -30, 8)], .36, T.black); tip = lit("tip", (.3, .7, 1.), .2); keyv(E(tip), [(A, .2), (S(116), .3), (S(116) + .05, 9.), (S(116.5), 2.), (S(116.5) + .05, 9.), (S(117), 3.), (B, 3.)]); ring(.56, .78, .4, tip, (lambda h: (setattr(h, "location", (3, -3.8, 1)), setattr(h, "rotation_euler", (math.pi / 2, 0, 0)), h)[2])(empty()))
    X = 200.; rt = empty("rt"); rt.location = (X, 0, 0); v = [(0, 1.5), (B, 1.5)]; wh, pl, cg = pulley(rt); g, sh, P = compressor(rt, True); turn(wh, 1, lambda t: spun(t, v), a, b)
    def an(t):
        if t < OFF: return spun(t, v)
        q = min(t, ON) - OFF; s = spun(OFF, v) + 2 * math.pi * 1.5 * .14 * (1 - math.exp(-q / .14)); return s + (spun(t, v) - spun(ON, v) if t > ON else 0)
    for f in range(a, b + 1): t = f / FPS; u = 1 - ease((t - OFF) / .06) + ease((t - ON + .05) / .05); key(pl, f, loc=(0, -.55 * (1 - min(1, u)), 0), rot=(0, an(t), 0))
    run_comp(sh, P, an, a, b); keyv(E(cg), [(A, 7), (OFF - .02, 7), (OFF + .02, 0), (S(119.2), 0), (S(119.2) + .06, 9), (B, 7)]); cl = alight((X, -6, 3), (X, 0, 0), 4, .1, (1., .5, .14)); lkey(cl, [(A, 1000), (OFF - .02, 1000), (OFF + .03, 0), (S(119.2), 0), (S(119.2) + .06, 1500), (B, 1000)]); belt_on(6.5, (X, 1, 0), a, b, v)
    key3((0, 0, 1), 36, 1.6); alight((-10, -18, 8), (0, -3, 1), 6, 7., (.6, .84, 1.), 3); alight((-16, -24, 2), (0, 0, 0), 12, 5., (1., .80, .55), 12); alight((8, -26, 14), (0, 0, 0), 9, 4., (.7, .88, 1.), 9); key3((X, 2, 0), 34, 1.1); alight((X - 16, -14, 8), (X, 0, 0), 8, 4., (1., .84, .64), 4); bokeh(0, 70, 4, 40, 50, 40, (1., 3.), 23, 2.3); bokeh(X, 60, 6, 34, 40, 46, (.8, 2.6), 13, 2.5); c1 = S(117)
    cuts([(A, [(A, (-11, -24, 9), (.6, -2, 1.4), 44), (c1, (-4, -18, 4), (2.2, -2.5, 1.2), 50)]), (c1, [(c1 + .01, (X - 21, -12, 7), (X, -.3, 0), 44), (B, (X - 18, -8, 5), (X, -.2, 0), 46)])], a, b); focus([(A, (1, -3.6, 1)), (c1 - .02, (2.6, -4, 1)), (c1, (X - 4, -.6, 1)), (B, (X - 5, -.3, 1))], 2.3); linear()
