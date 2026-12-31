from at import *
A, B = 0., 1.45; EXP = .15; PTS = dict(c=(SX, -6, SZ))
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world(); slot(); e, L, p, E = card(); bokeh(SX, -60, SZ, 10, 10, 1)
    for f in frames(A, B): t = f / FPS; y = -10.6 + 4.9 * ease((t + .15) / 1.75); l, r = seat(y); key(e, f, loc=l, rot=r)
    alight((SX - 16, -10, SZ + 20), (SX, -4, SZ), 9, 9., (1., .74, .46), 3, False); alight((SX + 20, -2, SZ + 9), (SX, -5, SZ), 6, 6., (1., .46, .16), 14); alight((SX - 9, -26, SZ + 5), (SX, 0, SZ), 5, 3., (.45, .75, .85), 9); alight((SX, -9, SZ + 30), (SX, -7, SZ), 5, 5., (1., .85, .65), 2.)
    alight((SX + .6, -1.8, SZ + 6.4), (SX + .2, -7, SZ), 8, 3.6, (1., .80, .54), 2.4)
    cuts([(0, [(0, (SX + 2.4, -14.2, SZ + 5.6), (SX + .3, -7.6, SZ), 74), (.75, (SX + 2.9, -15.6, SZ + 7.6), (SX + .2, -6.0, SZ), 58), (1.45, (SX + 2.2, -16.4, SZ + 8.6), (SX, -4.2, SZ + .1), 50)])], a, b); focus([(0, (SX + .25, -8.2, SZ)), (1.45, (SX + .25, -3.4, SZ))], 1.1)
    linear()
