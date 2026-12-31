# the card comes apart in the air, closes again, and falls asleep
from at import *
A, B = 2.96, 6.88; EXP = .15; PTS = dict(c=(0, 0, 0)); CUT = 4.64
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world((.012, .009, .008)); e, L, p, E = card(); off = dict(front=2.7, mod=4.5, ant=1.0, core=-.9, back=-2.6); base = {k: o.location.z for k, o in L.items()}
    def pose(t): return Euler((-.10 + .05 * math.sin(t * 1.1), .07 * math.sin(t * .9), .62 - .16 * (t - 3)))
    def spot(t, h=.1): return tuple(pose(t).to_matrix() @ Vector((CHX, CHY, h)) + Vector((0, 0, .12 * math.sin(t * 1.7))))
    for f in frames(A, B):
        t = f / FPS; u = eo((t - 3.05) / .80) * (1 - ease((t - 4.40) / .75)); key(e, f, loc=(0, 0, .12 * math.sin(t * 1.7)), rot=pose(t))
        for k, o in L.items(): key(o, f, loc=(*o.location[:2], base[k] + off[k] * u))
    bokeh(0, 60, -8, 26, 34, 34, (.5, 1.7), 7, 3.2); bx("fl", (-90, 90, -60, 120, -8.2, -8), metal("fl", (.05, .04, .035), .25, 0, .3), 0)
    K = [alight((-14, -10, 17), (0, 0, 0), 9, 7., (1., .76, .50), 4, False), alight((15, 5, 7), (0, 0, 0), 4, 9., (1., .42, .13), 16), alight((-13, 12, 5), (0, 0, 0), 4, 5., (.35, .72, .86), 14), alight((0, -16, -5), (0, 0, 0), 9, 2.2, (1., .6, .3), None, False), alight((2, 16, 9), (0, 0, 0), 14, 2.4, (1., .62, .3), 2)]
    for l in K:
        w = l.data.energy
        for t, q in ((A, 1), (5.95, 1), (6.55, .16), (B, .16)): l.data.energy = w * q; l.data.keyframe_insert("energy", frame=t * FPS)
    q0, q1, q2 = spot(4.65), spot(5.6), spot(6.88); D = lambda p, d: (p[0] + d[0], p[1] + d[1], p[2] + d[2])
    cuts([(A, [(2.96, (-1.5, -25, 10.5), (0, 0, .3), 50), (3.8, (1.5, -25.5, 11), (0, 0, 1.0), 50), (4.64, (4.6, -24.4, 11.6), (0, 0, 1.0), 53)]), (CUT, [(4.65, D(q0, (-2.6, -6.2, 4.4)), q0, 54), (5.6, D(q1, (-1.7, -4.9, 3.6)), q1, 56), (6.88, D(q2, (-.8, -4.0, 3.1)), q2, 60)])], a, b)
    focus([(A, (0, -1.4, 1.)), (CUT - .02, (0, -1.4, 1.)), (CUT, q0), (5.6, q1), (B, q2)], 2.2); linear()
