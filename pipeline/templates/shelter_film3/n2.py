# n2: 113.0 to 117.05. the power dies, the hand pump turns
from mod import *
A, B = 113.00, 117.06; EXP = .55; TX = 113.62
def build(f0, f1):
    begin(f0, f1); bounce(); crank(0.); dark(.05); L = lamp(2.1, 4.4, Z_CEIL - .05, 30); W_ = area((1.2, 3.4, -1.5), (3., 4.3, -2.3), 12); N_ = area((1.3, 5.4, -1.4), (3., 4.4, -2.3), 0, (.35, .55, 1.), .5); K = [(112.9, 1), (TX, 1), (TX + .04, .15), (TX + .1, .8), (TX + .17, 0), (118, 0)]; fade(L, [(t, 30 * k) for t, k in K]); fade(W_, [(t, 12 * k + .6) for t, k in K]); keyv(em(M.lamp), [(t, 26 * k + .3) for t, k in K]); fade(N_, [(112.9, 0), (TX + .1, 0), (TX + .3, 15), (118, 15)])
    c = [o for o in bpy.data.objects if o.name == "crank"][0]; c.animation_data_clear(); a = 0; sp = lambda t: 1.15 * ease((t - 114.55) / .45)
    for f in range(f0, f1 + 1): a += sp(f / FPS) / FPS * 6.283; key(c, f, rot=(0, a + 2.4, 0))
    x, y, z = XW - .62, 4.4, Z_FL + 1.02; to = area((1.5, 3.0, -1.25), (3.0, 4.2, -2.3), 0, (1., .80, .52), .12); fade(to, [(112.9, 0), (114.35, 0), (114.42, 20), (118, 20)])     # a torch comes on
    air = clear("airm", (.40, .80, 1.), .8, .5, 1.8); [stream([(x + .25, y + .95, Z_FL + 1.25), (x + .2, y + .3, Z_FL + 1.32), (x, y - .10, z + .05), (x - .36, y - .05, z - .02), (x - .9, y - .25, z + .08), (x - 1.5, y - .5, z + .25)], air, 7, 114.75, 118, 1.25, .10, .006, .05, seed=k) for k in range(5)]
    cuts([(113.0, [(113.0, (1.15, 3.50, -1.65), (3.0, 4.55, -2.22), 20), (114.6, (1.45, 3.45, -1.85), (3.0, 4.38, -2.25), 22), (117.06, (1.75, 3.42, -2.05), (3.0, 4.28, -2.26), 25)])], f0, f1); linear()
PTS = dict(a=(XW - .62, 4.4, Z_FL + 1.75))
