# the magnet clutch: coil on, the plate jumps onto the turning wheel, now the compressor turns too
from ac import *
from tl import S, E_
A, B = E_("b5b"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    ON = S(32); v = [(0, 1.5), (B, 1.5)]; wh, pl, cg = pulley(); g, sh, P = compressor(None, True); turn(wh, 1, lambda t: spun(t, v), a, b); w0 = spun(ON, v)
    an = lambda t: 0 if t < ON else (spun(t, v) - w0) - .5 * (1 - math.exp(-(t - ON) * 9)) * 1.
    for f in range(a, b + 1): t = f / FPS; u = ei((t - ON + .06) / .06); key(pl, f, loc=(0, -.55 * (1 - u), 0), rot=(0, an(t), 0))
    run_comp(sh, P, an, a, b); keyv(E(cg), [(A, 0), (S(30.5), 0), (S(30.5) + .1, 9.), (ON, 7.), (B, 6.)]); sk = lit("sp", (1., .7, .3), 0.); keyv(E(sk), [(A, 0), (ON - .01, 0), (ON + .02, 30), (ON + .16, 0), (B, 0)]); q = empty("q"); q.rotation_euler = (math.pi / 2, 0, 0); ring(5.2, 5.32, .06, sk, q, (0, 0, .42))
    cl = alight((0, -6, 3), (0, 0, 0), 4, .1, (1., .5, .14)); lkey(cl, [(A, 0), (S(30.5), 0), (S(30.5) + .1, 1500), (B, 1000)]); belt_on(6.5, (0, 1, 0), a, b, v)
    key3((0, 2, 0), 34, 1.1); alight((-16, -14, 8), (0, 0, 0), 8, 5., (1., .84, .64), 4); bokeh(0, 60, 6, 34, 40, 46, (.8, 2.6), 13, 2.5)
    cuts([(A, [(A, (-22, -19, 9), (0, -.4, 0), 44), (S(30.5), (-19.5, -9.5, 6), (0, -.3, 0), 46), (S(32), (-17.5, -6.8, 4.6), (0, -.2, .2), 48)]), (S(33), [(S(33) + .01, (-28, -30, 13), (0, 3, 0), 38), (S(35), (-33, -9, 11), (0, 5, 0), 36), (B, (-32, 5, 9), (0, 7.5, 0), 36)])], a, b); focus([(A, (-3, -1, 2)), (S(32), (-5, -.3, 1)), (S(33), (-2, 0, 2)), (B, (-3, 8, 1))], 2.4); linear()
