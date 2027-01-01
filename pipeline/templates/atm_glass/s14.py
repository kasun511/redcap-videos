# rubber cups suck one note off the pack
from fx import *
A, B = 36.90, 39.72; EXP = .15; PTS = dict(c=(0, 0, 0)); HIT = 37.33; CUT = 38.62
def build(a, b):
    reset(); mt(); T.note = billm(); F0[0], F1[0] = a, b; world((.010, .008, .008)); cassette(); pile(T.note, 190, (0, .02 + .06 * 190, NH / 2), (math.pi / 2, 0, 0), 4, .06, None, .05); R = rollers(-1.62, 9.3); [rod("gr", (x, -2.0 + .5, 11), (x, -1.5, 26), .18, T.steel) for x in (-7, 7)]
    s0 = lambda t: 15.5 * ei((t - 37.98) / 1.15) if t < 39.13 else 15.5 + 14 * (t - 39.13)
    top = on(UP, s0)
    def fn(t, u, v):
        k = ease((t - 37.50) / .34); p = np.array(top(t, u, v)); q = np.array(((u - .5) * NW, -.03, v * NH)); w = 1 - .35 * abs(2 * u - 1) ** 2 * (1 - ease((t - 37.7) / .3)); r = q * (1 - k * w) + p * k * w; r[1] -= .16 * math.sin(max(0, t - 37.5) * 26) * math.exp(-max(0, t - 37.5) * 7) * v * v; return tuple(r)
    flex(T.note, fn, a, b); bar = empty("bar"); [cone_cup(bar, x) for x in (-3.6, 3.6)]; rod("mb", (-8.6, -2.9, 0), (8.6, -2.9, 0), .42, T.or_, bar, 32, .06); [wire("hose", [(x, -2.7, 0), (x * 1.1, -4.4, -.6), (x * 1.5, -6, -3), (x * 1.8, -6.5, -9)], .3, T.rub, bar) for x in (-3.6, 3.6)]
    V = .62
    for f in frames(A, B):
        t = f / FPS; i = ease((t - 36.86) / (HIT - 36.86)); p = fn(min(t, 38.22), .27, V); q = ease((t - 38.2) / .3); sq = .12 * math.exp(-max(0, t - HIT) * 10) if t > HIT else 0; key(bar, f, loc=(0, p[1] - .03 - 5.2 * (1 - i) - 4.6 * q + 0 * sq, p[2]), rot=(.10 * ease((t - 37.6) / .3) * (1 - q), 0, 0))
    spin(R, lambda t: s0(t))
    key3((0, 0, 6), 28, .85); alight((-10, -14, 10), (0, 0, 4), 6, 6., (1., .8, .55), 2); alight((2, -6, 20), (0, -1, 6), 8, 4., (1., .75, .5)); bokeh(0, 60, 8, 26, 40, 40, (.6, 2.), 21, 2.6)
    cuts([(A, [(36.90, (-15, -15.5, 8.0), (0, -.8, 3.8), 46), (37.6, (-12.5, -17, 7.2), (0, -.6, 4.2), 46), (38.62, (-9.0, -20, 8.2), (0, -.6, 7.0), 44)]), (CUT, [(38.63, (8.5, -20.5, 17.5), (0, -1.8, 11.0), 38), (39.1, (6.4, -21.5, 20), (0, -2, 15.6), 37), (39.72, (3.8, -22.5, 24), (0, -2, 20.6), 36)])], a, b); focus([(A, (-2, -.6, 4)), (CUT - .02, (-1, -.8, 6.5)), (CUT, (0, -2, 12)), (B, (0, -2, 17))], 2.4); linear()
