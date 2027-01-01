# the engine turns faster first. the belt drives the AC wheel, but the plate in front of it stands still
from ac import *
from tl import S, E_
A, B = E_("b4"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    belt_drive(a, b, [(0, 1.0), (S(22), 1.0), (S(23.5), 2.1)]); key3((0, 0, 0), 62, 2.6); alight((-14, -60, 30), (0, 0, 0), 26, 7., (1., .80, .58), 9); alight((30, -50, -14), (6, 0, -6), 16, 5., (.45, .75, .92), 6); bokeh(0, 70, 10, 50, 50, 50, (1., 3.), 10, 2.2)
    sh_ = lambda t: .10 * math.sin(t * 70) * (1 if t > S(22) else .4)
    cuts([(A, [(A, (-34, -72, 20), (0, 0, 1), 36), (S(23), (-20, -72, 8), (2, 0, 0), 36), (B, (0, -42, -3), (14, 0, -8), 38)])], a, b); focus([(A, (0, -1, 0)), (B, (8, -1, -8))], 1.8); linear()
