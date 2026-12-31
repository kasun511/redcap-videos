# the PIN: every number falls into the locking computer and comes out as nonsense
from pin import *
A, B = 24.74, 28.62; EXP = .15; PTS = dict(c=(0, 0, 0)); PR = [((1, 0), 25.36, "4"), ((2, 2), 26.18, "9"), ((0, 1), 26.73, "2"), ((2, 0), 27.27, "7")]; NO = "#%&?"; CUT = 26.05
def build(a, b):
    reset(); mt(); mt2(); F0[0], F1[0] = a, b; world((.010, .008, .008)); lid, K = pad(); g, E = low(); nu = lit("num", (1., .52, .12), 3.); sc = lit("scr2", (.16, .95, .80), 2.2)
    for (r, c), t0, n in PR:
        e = K[(r, c)]; x, y = KX(c), KY(r); o = glyph(n, 1.7, nu, .10, (0, 0, 0), (0, 0, 0), None, FB, "CENTER", .02)
        for f in frames(A, B):
            t = f / FPS; d = .42 * ease((t - t0 + .09) / .09) * (1 - ease((t - t0 - .12) / .14)); key(e, f, loc=(x, y, .25 - d)); u = (t - t0 - .02) / .62; k = ease(u); key(o, f, loc=(x * (1 - k * k), y * (1 - k * k) - 0, -.9 - 3.9 * k), rot=(.55 * (1 - .5 * k), 0, .5 * k), sc=1 - .55 * k, hide=not 0 < u < 1)
    for i in range(3): keyv(E[i], [(A, .3)] + [q for _, t0, _n in PR for q in ((t0 + .56 + .03 * i, .5), (t0 + .62 + .03 * i, 5. - i), (t0 + .80, .9))] + [(B, 1.)])
    for i, (_, t0, n) in enumerate(PR):   # the nonsense runs out along the board
        o = glyph(NO[i], 1.7, sc, .08, (0, 0, 0), (0, 0, 0), None, FB, "CENTER", .02)
        for f in frames(A, B): t = f / FPS; u = (t - t0 - .60); q = eo(u / .55); key(o, f, loc=(2.0 * q + (1.5 * (1.5 - i)) * q * .9, -5.4 * q, -4.8 + 1.0 * q), rot=(.95 * q, 0, 0), sc=max(.02, .25 + .62 * q), hide=u < 0)
    pl = [bpy.data.lights.new("p", "POINT") for _ in range(1)][0]; pl.color = (1., .6, .25); pl.shadow_soft_size = .4; lo = link(bpy.data.objects.new("p", pl)); lo.location = (0, 0, -3.8)
    for t, v in [(A, 60)] + [q for _, t0, _n in PR for q in ((t0 + .55, 60), (t0 + .62, 1100), (t0 + .85, 120))] + [(B, 200)]: pl.energy = v; pl.keyframe_insert("energy", frame=t * FPS)
    key3((0, 0, 0), 26, .9); alight((4, -12, -1), (0, 0, -4), 5, 5., (1., .7, .4), 2); alight((-12, -6, -2), (0, 0, -4), 5, 4., (.4, .75, .9), 2); alight((-2, 6, 13), (0, 0, 0), 9, 5., (1., .82, .6), 2.5); bokeh(0, 44, -2, 26, 26, 40, (.6, 2.), 15, 2.6)
    cuts([(A, [(24.74, (-7.5, -11.5, 13.5), (.2, .2, -.2), 50), (26.05, (-4.4, -11, 10.4), (-1.2, -.2, 0), 54)]), (CUT, [(26.06, (-7.6, -19.0, 1.6), (0, -.6, -2.6), 50), (27.4, (-3.6, -20.4, 1.0), (.2, -1.2, -3.0), 50), (28.62, (.6, -18.4, .4), (.8, -2.2, -3.6), 52)])], a, b); focus([(A, (0, 0, .5)), (CUT - .02, (-2.4, 0, .5)), (CUT, (0, -1.5, -2.8)), (B, (.6, -4.0, -4))], 2.4); linear()
