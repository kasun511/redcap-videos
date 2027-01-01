# the gold square lifts, turns over: the computer hangs under it
from fx import *
A, B = 13.05, 16.42; EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world((.012, .009, .008)); e, L, p, E = card(); mod = L["mod"]; z0 = .040; [o.__setattr__("hide_render", True) for o in ()]
    for f in frames(A, B):
        t = f / FPS; u = ease((t - 13.35) / .95); r = ease((t - 13.95) / .75); key(mod, f, loc=(CHX + .10 * u, CHY, z0 + 1.55 * u + .04 * math.sin(t * 3) * u), rot=(math.pi * r + .10 * math.sin(t * 1.3) * u, .06 * math.sin(t) * u, 0), sc=1 + .45 * u)
    for i, s in enumerate(E): t0 = 15.27 + .136 * i; keyv(s, [(A, .02), (t0, .02), (t0 + .05, 5 - i), (t0 + .24, 1.), (t0 + .54, 3.6), (t0 + .8, 1.2), (B, 1.6)])
    K = key3((CHX, CHY, .8), 9, 1.5); alight((CHX + 2.5, CHY + 5, 5), (CHX, CHY, .2), 3, 7., (1., .74, .42), 3); alight((CHX, CHY - 7, 3), (CHX, CHY, 1.5), 3, 4., (1., .8, .6), 2); alight((CHX - 1, CHY - 4, 5), (CHX, CHY, 1.4), 2.2, 6., (1., .8, .55), .8); bokeh(CHX, 26, 2, 12, 12, 36, (.4, 1.2), 11, 3.)
    c1, c2 = (CHX, CHY, .3), (CHX + .1, CHY, 1.5)
    cuts([(A, [(13.05, (CHX - 1.7, CHY - 4.4, 3.3), c1, 58), (13.9, (CHX - 1.2, CHY - 5.0, 3.7), (CHX, CHY, .95), 56), (14.7, (CHX - .3, CHY - 4.1, 4.2), c2, 58), (16.42, (CHX + .9, CHY - 2.3, 3.6), c2, 60)])], a, b); focus([(A, (CHX, CHY, .06)), (13.6, (CHX, CHY, .5)), (14.4, c2), (B, c2)], 5.); linear()
