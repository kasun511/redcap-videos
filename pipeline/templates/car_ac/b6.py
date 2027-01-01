# inside the compressor: a tilted disc pushes seven pistons, the gas gets tight and hot
from ac import *
from tl import S, E_
A, B = E_("b6"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    v = [(0, .95), (B, .95)]; an = lambda t: spun(t, v); wh, pl, cg = pulley(); E(cg).default_value = 5.; g, sh, P = compressor(None, True); turn(wh, 1, an, a, b); turn(pl, 1, an, a, b); run_comp(sh, P, an, a, b); squeeze(P, an, a, b, None, 10)
    rod("rear", (0, 13.9, 0), (0, 17.4, 0), 5.0, T.xh, None, 56, .5); hp = [(0, 15.8, 2), (0, 16, 5), (0, 16.2, 8), (2, 17, 12), (8, 18, 15), (20, 20, 17)]; tube(hp, 1.0, T.x); flow(hp, 46, T.hot, 1.5, .17, .62, 3, S(37.5)); cp = [(-20, 14, -14), (-9, 14, -11), (-3, 15, -8), (-1, 15.6, -5), (-.5, 15.6, -2)]; tube(cp, 1.25, T.x); flow(cp, 34, T.cold, 1.9, .14, .8, 4); [ring(1., 1.5, .8, T.alu, (lambda h: (setattr(h, "location", p), h)[1])(empty())) for p in ((0, 16, 5.3), (-1, 15.6, -5.3))]
    key3((0, 8, 0), 36, 1.1); alight((-16, 6, 12), (0, 9, 0), 8, 5., (1., .84, .64), 4); alight((0, 30, 4), (0, 12, 0), 7, 4., (1., .42, .12)); bokeh(0, 70, 4, 40, 40, 46, (.8, 2.6), 14, 2.4)
    c1, c2 = S(41), S(46); cuts([(A, [(A, (-27, -3, 12), (0, 7, 0), 42), (c1, (-22, 5, 10), (0, 9, .3), 42)]), (c1, [(c1 + .01, (-5.5, 6.4, 9.8), (0, 10.4, 2.4), 48), (S(43.5), (-7.2, 9.6, 8.4), (0, 11.6, 2.6), 50), (c2, (-7.2, 11.4, 7.6), (0, 12.3, 2.7), 50)]), (c2, [(c2 + .01, (-21, 12, 15), (0, 13, 2), 42), (B, (-14, 6, 20), (3, 15, 7), 40)])], a, b); focus([(A, (-3, 7, 1)), (c1 - .02, (-3, 8, 1)), (c1, (0, 10.5, 3)), (c2 - .02, (0, 12, 3.2)), (c2, (0, 14, 2)), (B, (1, 15, 7))], 2.8); linear()
