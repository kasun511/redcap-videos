# recirculation: the door to the outside closes, the cool cabin air goes round again
from ac import *
from tl import S, E_
A, B = E_("b16"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    SW = S(133); body = T.x; wire("cab", [(-52, 0, -4), (-44, 0, 6), (-30, 0, 21), (-6, 0, 26), (20, 0, 26), (40, 0, 20), (52, 0, 4), (54, 0, -14), (-52, 0, -16)], .35, T.ui2, None, True); bx("box", (-44, -20, -7, 7, -12, 6), T.x, 1.); fa = empty("f"); fa.location = (-27, 0, -3); fa.rotation_euler = (math.pi / 2, 0, 0); cg = cage(5, 7, 30, T.alud, fa); turn(cg, 2, lambda t: 9 * t, a, b); fl = empty("fl"); fl.location = (-40, 0, 6.3); bx("fp", (0, 11, -6.4, 6.4, -.3, .3), T.or_, .1, fl)
    for f in frames(A, B): u = ease((f / FPS - SW) / .22); key(fl, f, rot=(0, -1.15 + 1.15 * u, 0))
    R = random.Random(8); wa = lit("wa", (1., .46, .12), 3.)
    for i in range(14): y = R.uniform(-5, 5); q = R.uniform(-3, 3); flow([(-74, y, 20 + q), (-52, y, 14 + q * .6), (-36, y, 8), (-31, y, 1), (-27, y, -3)], 7, wa, 2.0, .26, .8, i, None, SW, True, 3)
    for i in range(26):
        y = R.uniform(-9, 9); q = R.uniform(-4, 4); d = R.uniform(0, 1); flow([(-22, y * .5, 0), (-12, y, 4 + q * .6), (6, y, 9 + q), (26, y, 9 + q), (40, y, 2 + q), (38, y, -9 + q * .4), (18, y, -12 + q * .3), (-8, y, -11), (-18, y * .7, -13), (-42, y * .6, -14), (-47, y * .5, -4), (-43, y * .5, 2), (-34, y * .5, 0), (-27, y * .5, -3)], 14, T.cold, 4.4, .34, .9, 40 + i, None if i < 8 else SW, None, True, 4)
    for x in (4, 26): seat_simple((x, 0, -14), .41)
    key3((0, 0, 4), 90, .95); bokeh(0, 150, 10, 120, 70, 20, (1.4, 4.), 25, 1.3); alight((0, -90, 50), (0, 0, 0), 30, 2.4, (1., .82, .6), 8); cuts([(A, [(A, (-54, -64, 24), (-32, 0, 4), 38), (S(134), (-40, -74, 20), (-24, 0, 3), 36), (B, (4, -196, 26), (1, 0, 3), 36)])], a, b); focus([(A, (-36, -6, 4)), (S(133.6), (-30, -6, 3)), (B, (0, -6, 3))], 1.8); linear()
