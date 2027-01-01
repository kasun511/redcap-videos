# the air box: a flap mixes in warm air, three more flaps choose window, face or feet
from ac import *
from tl import S, E_
A, B = E_("b15"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    hvac(a, b); key3((8, 0, 4), 74, 1.0); bokeh(10, 120, 10, 90, 70, 22, (1.2, 3.6), 24, 1.4); alight((-24, -40, 20), (-20, 0, 0), 14, 4., (.60, .84, 1.), 6); alight((0, -40, -6), (-2, 0, -8), 9, 4., (1., .6, .3), 4); c1 = S(125.5)
    cuts([(A, [(A, (-44, -78, 22), (-14, 0, 0), 34), (c1, (-26, -80, 12), (-8, 0, 0), 35)]), (c1, [(c1 + .01, (46, -112, 26), (20, 0, 2), 34), (B, (26, -118, 16), (18, 0, 2), 34)])], a, b); focus([(A, (0, -7, 0)), (c1 - .02, (8, -7, 2)), (c1, (26, -6, 8)), (B, (24, -6, 6))], 1.8); linear()
