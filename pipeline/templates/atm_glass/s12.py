# somebody breaks the keypad open: it wipes its secrets
from pin import *
A, B = 28.50, 32.46; EXP = .15; PTS = dict(c=(0, 0, 0)); RIP = 29.45; WIPE = 30.95
def build(a, b):
    reset(); mt(); mt2(); F0[0], F1[0] = a, b; world((.010, .007, .007)); lid, K = pad(); g, E = low(); hinge = empty("hinge"); hinge.location = (7, 0, 0); lid.parent = hinge; lid.location = (-7, 0, 0)
    for f in frames(A, B): t = f / FPS; u = .16 * ease((t - 29.05) / .3) + .06 * math.sin(max(0, t - 29.3) * 40) * math.exp(-max(0, t - 29.3) * 9) * (t > 29.3) + 1.75 * eo((t - RIP) / .75); key(hinge, f, rot=(0, u, 0), loc=(7 + 3.5 * eo((t - RIP) / .9), 0, 1.6 * eo((t - RIP) / .9)))
    bar = empty("bar"); P = [(-3.2, 0, .1), (-1.6, 0, .02), (0, 0, .3), (3, 0, 2.2), (14, 0, 9.8)]; wire("crow", [(-q[0], q[1], q[2]) for q in P], .55, T.steel, bar); bx("tip", (2.6, 4.6, -.75, .75, -.10, .22), T.steel, .08, bar)
    for f in frames(A, B): t = f / FPS; i = ease((t - 28.62) / .42); q = .16 * ease((t - 29.05) / .3) + .55 * eo((t - RIP) / .4); o_ = ease((t - 30.0) / .5); key(bar, f, loc=(-9.6 - 9 * (1 - i) - 16 * o_, -1, -.5 + 4 * (1 - i) + 6 * o_), rot=(0, q, 0))
    # the secrets: small glowing signs over the locking computer
    sm = [lit(f"sec{k}", (1., .52, .12), 2.4) for k in range(6)]; R = random.Random(3); rd_ = lit("al", (1., .02, .01), 0.)
    for i in range(9):
        for j in range(9):
            x, y = (i - 4) * .95, (j - 4) * .95; k = min(5, int((i + j) / 3)); o = glyph(R.choice("0123456789ABCDEF"), .78, sm[k], .02, (x, y, -4.2), (0, 0, 0))
            tw = WIPE + .05 * (i + j) + R.uniform(0, .05); dx, dy = R.uniform(-1, 1), R.uniform(-1, 1)
            for f in frames(A, B): t = f / FPS; q = max(0, t - tw); key(o, f, loc=(x + dx * q * 2, y + dy * q * 2, -4.2 + .06 * math.sin(t * 4 + i + j) + 5 * q * q), rot=(q * 5 * dx, q * 5 * dy, 0), sc=max(0.001, 1 - q / .34), hide=q > .34)
    keyv(E_(rd_), [(A, 0), (RIP - .01, 0)] + [(RIP + .02 + .2727 * k, (5., .5)[k % 2]) for k in range(11)] + [(B, 1.)]); [bx("led", (x - .4, x + .4, y - .4, y + .4, -5.4, -4.9), rd_, .1) for x in (-6, 6) for y in (-6, 6)]
    for i in range(3): keyv(E[i], [(A, 1.2), (WIPE, 1.6), (WIPE + .1, 6.), (WIPE + .75, .0), (B, .0)])
    al = alight((0, -5, 4), (0, 0, -5), 6, .1, (1., .04, .02)); lkey(al, [(A, 0), (RIP - .01, 0)] + [(RIP + .02 + .2727 * k, (4200, 700)[k % 2]) for k in range(11)] + [(B, 900)])
    K3 = key3((0, 0, 0), 28, .8); alight((-10, -9, 8), (0, 0, -5), 6, 4., (1., .78, .5), 2); bokeh(0, 44, -2, 26, 26, 40, (.6, 2.), 16, 2.2)
    cuts([(A, [(28.50, (-15, -15.5, 9.0), (-2.4, 0, .2), 46), (29.4, (-13.4, -16, 9.0), (-1.4, 0, .4), 46), (30.2, (-8.0, -17, 11.5), (.4, 0, -2.4), 46), (31.2, (-3.4, -13.6, 9.4), (0, 0, -4.2), 48), (32.46, (-1.0, -11.0, 7.0), (0, 0, -4.6), 48)])], a, b); focus([(A, (-7, -1, .2)), (29.5, (-6, 0, .5)), (30.3, (0, 0, -4)), (B, (0, 0, -4.4))], 2.4); linear()
