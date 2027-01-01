# cold air from the vent
from ac import *
from tl import S, E_
A, B = E_("b20"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    bx("pan", [(-60, 60, 0, 8, 6.2, 30), (-60, 60, 0, 8, -30, -6.2), (-60, -19, 0, 8, -6.2, 6.2), (19, 60, 0, 8, -6.2, 6.2)], plast("leather", (.055, .032, .020), .55), 1.); q = empty("q"); q.rotation_euler = (math.pi / 2, 0, 0); sheet("fr", [rr(38.6, 13, 2.2), rr(37.4, 11.8, 1.8)], 1., T.copper, .12, (0, 0, .2), q); S_ = []
    for i in range(4): z = -4.2 + 2.8 * i; e = empty("sl"); e.location = (0, 1.6, z); bx("s", (-18.4, 18.4, -1.3, 1.3, -.16, .16), T.alud, .1, e); S_.append(e); wire("sc", [(-18, -1.34, 0), (18, -1.34, 0)], .07, T.copper, e, False, False)
    for f in frames(A, B): [key(e, f, rot=(.35 * ease((f / FPS - S(173)) / .7) - .25, 0, 0)) for e in S_]
    bx("dk", (-20, 20, 5, 6, -8, 8), T.black, 0); cl = alight((0, 6, 0), (0, -10, 0), 12, 1.6, (.40, .76, 1.), 8); R = random.Random(9)
    for i in range(46): x, z = R.uniform(-17, 17), R.choice((-5.4, -2.8, 0, 2.8, 5.4)); flow([(x, 4.6, z), (x, 0, z), (x * 1.06, -10, z + .6), (x * 1.25, -30, z * 1.3 + 2), (x * 1.6, -62, z * 1.8 + 4)], 8, T.cold, 1.9, .13, .8, i, None, None, True, 3)
    key3((0, 0, 0), 56, 2.2); alight((-14, -34, 10), (0, 0, 0), 12, 5., (.55, .82, 1.), 4); alight((6, -40, 26), (0, 0, 0), 18, 4., (1., .80, .55), 5); cuts([(A, [(A, (-36, -46, 18), (-2, 0, 0), 36), (B, (-12, -66, 9), (0, 0, .5), 38)])], a, b); focus([(A, (-4, -.5, 0)), (B, (0, -.5, 0))], 1.8); linear()
