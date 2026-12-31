# two notes stick together. then the sensor feels how thick one note is
from fx import *
A, B = 39.60, 45.32; EXP = .15; PTS = dict(c=(0, 0, 0)); CUT = 41.66; Y2 = Path_([(-2, -30), (-2, 0), (-2, 40), (-2, 80)])
def build(a, b):
    reset(); mt(); T.note = billm(); F0[0], F1[0] = a, b; world((.010, .008, .008)); OFF = 200.
    # 1. two notes, one behind the other, peel apart a little and snap back together
    pz = lambda t: OFF + .5 * (t - 39.6)
    def pair(k):
        def fn(t, u, v):
            q = (.55 + .45 * math.sin((t - 39.72) * 7)) * ease((t - 39.8) / .3) * (1 - ease((t - 40.80) / .16)); c = (1 - v * .15) * ease((abs(u - (1. if k else 0)) - .35) / .65) ** 2 if k else 0; w = .20 * math.sin(u * 5 + t * 2.2) + .12 * math.sin(v * 4 + t * 3); return ((u - .5) * NW + .35 * k, -2 + w + (.07 + 3.2 * q * c) * k, pz(t) + v * NH + .28 * k)
        return fn
    for k in (0, 1): flex(T.note, pair(k), a, int(41.7 * FPS), 26, 10)
    R = random.Random(2); fb = lit("fib", (1., .72, .4), .7)
    key3((0, -2, OFF + 3.5), 24, .9); alight((-8, 12, OFF + 9), (0, -1, OFF + 4), 6, 7., (1., .55, .2), 3); bokeh(0, 50, OFF + 3, 22, 34, 44, (.6, 2.), 23, 3.)
    # 2. the sensor
    S, arm, nd, ok, red = sensor(); guide(); T0 = 43.12; sp = 5.2; s0 = lambda t: (20 - NH) + 33 + sp * (t - T0) if t < T0 else 20 - NH + 33 + (sp * (t - T0) if t < 44.95 else sp * 1.83 + 0 + 30 * (t - 44.95) ** 2 + sp * (t - 44.95))
    s1 = lambda t: s0(t) - 0; base = lambda t: 20 - NH + sp * (t - T0) if t < 44.3 else 20 - NH + sp * 1.18 + sp * (t - 44.3) + 9 * (t - 44.3) ** 2
    flex(T.note, on(Y2, lambda t: base(t) + 30), int(41.6 * FPS), b, 6, 24); spin(S, lambda t: base(t)); T1 = T0 + 0; d = lambda t: ease((t - T0) / .10) * (1 - ease((base(t) - 20) / .3))
    for f in frames(41.6, B): key(arm, f, loc=(0, -2.95 - .14 * d(f / FPS), 20))
    needle(nd, lambda t: -.72 + .72 * d(t) + .10 * math.sin(max(0, t - T0) * 24) * math.exp(-max(0, t - T0) * 5) * (t > T0), a, b); keyv(E_(ok), [(A, .5), (T0 + .08, .5), (T0 + .16, 7.), (T0 + .6, 3.), (B, 3.)])
    key3((0, -2, 21), 28, .85); alight((-9, -13, 26), (0, -2, 20), 6, 5., (1., .8, .55), 2); alight((0, 14, 24), (0, -2, 21), 8, 6., (1., .5, .18)); bokeh(0, 60, 22, 26, 40, 40, (.6, 2.), 25, 2.6)
    cuts([(A, [(39.60, (-10, -21, OFF + 9.5), (0, -2, OFF + 3.4), 44), (40.8, (-5, -20, OFF + 9), (1., -2, OFF + 4), 46), (41.66, (4, -18, OFF + 7), (1.4, -2, OFF + 4.6), 48)]), (CUT, [(41.67, (-16, -26, 15), (0, -2, 18.4), 42), (43.1, (-10.5, -25, 20), (0, -2.6, 21.6), 42), (44.2, (-5.5, -24, 23.5), (0, -3.4, 23.8), 44), (45.32, (-3, -23, 25.5), (0, -3.8, 24.8), 44)])], a, b); focus([(A, (0, -2, OFF + 4)), (CUT - .02, (0, -2, OFF + 5)), (CUT, (0, -3, 19)), (43.4, (0, -3.5, 21)), (44.0, (0, -4.4, 26)), (B, (0, -4.4, 26))], 2.6); linear()
