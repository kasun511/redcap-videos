# the gas goes home, and the oil rides along with it
from ac import *
from tl import S, E_
A, B = E_("b18"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    P = [(70, 30, 20), (50, 20, 22), (34, 6, 20), (22, 0, 12), (8, 0, 6), (-8, 0, 7), (-22, 2, 4), (-31, 6, -1), (-37, 9.6, -2.8)]; tube(P, 2.6, T.x); gb = lit("gasb", (.40, .62, 1.), 1.8); flow(P, 260, gb, 2.6, .24, 2.1, 1); oil = plast("oil", (.95, .48, .05), .12, 1.); flow(P, 46, oil, 3.0, .46, 2.0, 2, None, None, True, 14, 3); [ring(2.6, 3.5, 2., T.alu, (lambda h: (setattr(h, "location", p), setattr(h, "rotation_euler", r), h)[2])(empty())) for p, r in (((15, 0, 8.6), (0, 1.15, 0)), ((-15, .8, 5.9), (0, 1.75, -.1)))]
    g = empty("cm"); g.location = (-51, 17.7, -3); g.rotation_euler = (0, 0, -2.094); G, sh, Pp = compressor(g, True); wh, pl, cg = pulley(g); E(cg).default_value = 5.; an = lambda t: spun(t, [(0, 1.1), (B, 1.1)]); run_comp(sh, Pp, an, a, b); turn(wh, 1, an, a, b); turn(pl, 1, an, a, b)
    key3((0, 0, 6), 46, 1.15); key3((-42, 14, -4), 40, 1.); bokeh(0, 130, 6, 110, 60, 24, (1.2, 3.4), 27, 1.4); cuts([(A, [(A, (22, -26, 20), (12, 0, 8), 42), (S(154.3), (-4, -26, 13), (-8, 0, 6.2), 40), (S(156.4), (-58, -34, 16), (-38, 10, -2), 36), (B, (-72, -24, 14), (-43, 13, -3), 36)])], a, b); focus([(A, (12, -2, 8)), (S(154.3), (-6, -2, 6.6)), (S(156.4), (-38, 8, -3)), (B, (-42, 12, -4))], 2.2); linear()
