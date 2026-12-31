# under the gold: the computer wakes up
from at import *
A, B = 11.16, 13.14; EXP = .15; PTS = dict(c=(0, 0, 0)); W0 = 11.55
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world((.010, .008, .008)); gm, RR_, EE, PC = wave_gold(); e, L, p, E = card(gm, True); e.rotation_euler = (math.pi, 0, 0); X, Y = CHX, -CHY
    PC.default_value = (X, Y, 0); keyv(RR_, [(A, 1.1), (W0, .10), (W0 + .02, 1.3), (W0 + .5, .10), (W0 + .52, 1.3), (W0 + 1.05, .10), (B, .10)]); keyv(EE, [(A, .12), (B, .25)])
    for i, s in enumerate(E): t0 = W0 + .02 + .17 * i; keyv(s, [(A, .02), (t0, .02), (t0 + .06, 5.5 - i), (t0 + .22, .9), (t0 + .5, 4 - .6 * i), (t0 + .72, 1.2), (t0 + 1.0, 3.4 - .5 * i), (B, 1.8)])
    pl = bpy.data.lights.new("pl", "POINT"); pl.color = (1., .66, .30); pl.shadow_soft_size = .12; lo = link(bpy.data.objects.new("pl", pl)); lo.location = (X, Y, .55)
    for t, v in ((A, .2), (W0, .3), (W0 + .08, 9), (W0 + .25, 2.5), (W0 + .5, 6), (B, 4)): pl.energy = v; pl.keyframe_insert("energy", frame=t * FPS)
    bokeh(X, 26, -2, 12, 14, 40, (.4, 1.1), 12, 2.4); alight((X - 4, -3, 5), (X, Y, 0), 2.5, 7., (1., .74, .46), 1.2); alight((X + 5, 1, 2.5), (X, Y, 0), 1.6, 7., (1., .45, .16), 4); alight((X - 2, 6, 3), (X, Y, 0), 3, 5., (.40, .74, .86))
    cuts([(A, [(11.16, (X - 1.9, Y - 3.3, 2.5), (X, Y, .03), 58), (12.0, (X - .75, Y - 1.75, 1.35), (X, Y, .04), 60), (13.1, (X + .25, Y - 1.15, .95), (X + .02, Y + .01, .05), 62)])], a, b); focus([(A, (X, Y - .1, .06))], 11.); linear()
