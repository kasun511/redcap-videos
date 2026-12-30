# zi: 36.55 to 40.95. the hand pump, day and night
from props import *
A, B = 36.55, 40.95; EXP = .5
def build(f0, f1):
    begin(f0, f1); crank(.95); dark(.05); L = lamp(2.1, 4.4, Z_CEIL - .05, 30); W_ = area((1.2, 3.4, -1.5), (3., 4.3, -2.3), 12); N_ = area((1.3, 5.4, -1.4), (3., 4.4, -2.3), 0, (.35, .55, 1.), .5); e = M.lamp.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    P = lambda d, n: [(f0 / FPS, d), (38.62, d), (38.80, n), (39.45, n), (39.63, d), (40.25, d), (40.43, n), (f1 / FPS, n)]; fade(L, P(30, 1.2)); fade(W_, P(12, .5)); fade(N_, P(0, 9))
    for t, v in P(26, 1.2): e.default_value = v; e.keyframe_insert("default_value", frame=int(t * FPS))
    cuts([(36.55, [(36.55, (1.15, 3.55, -1.60), (3.0, 4.65, -2.25), 20), (38.6, (1.60, 3.45, -1.95), (3.0, 4.40, -2.27), 23), (40.95, (1.78, 3.42, -2.12), (3.0, 4.28, -2.27), 26)])], f0, f1); linear()
PTS = dict(a=(XW - .62, 4.4, Z_FL + 1.75))
