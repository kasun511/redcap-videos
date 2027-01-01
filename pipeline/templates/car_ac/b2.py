# the signal runs down the wire to the computer
from ac import *
from tl import S, E_
A, B = E_("b2"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    R = random.Random(4); W = [[(-46, -3 + .0, 5), (-34, -1, 6), (-24, 2, 2), (-14, 1, -1), (-6, 0, .2), (0, 0, .2)]]; cols = (T.black, T.copper, T.white, plast('wb', (.03, .10, .22), .4, .5), T.or_, plast('wy', (.55, .34, .04), .4, .5), T.or_)
    for i, m in enumerate(cols): oy, oz = 1.0 * math.cos(i * .9), 1.0 * math.sin(i * .9); wire("w", [(x, y + oy * (.5 if x > -3 else 1), z + oz * (.5 if x > -3 else 1)) for x, y, z in W[0]], .42, m)
    [ring(1.5, 1.9, .7, T.dark, (lambda h: (setattr(h, "location", p), setattr(h, "rotation_euler", (0, math.pi / 2, r)), h)[2])(empty())) for p, r in (((-34, -1, 6), -.1), ((-24, 1.8, 2.2), .2), ((-14, 1, -.9), 0))]
    pb = lit("pulse", (1., .55, .15), 14.); P = Path3([(x, y + 1.0, z) for x, y, z in W[0]])
    for k in range(5):
        o = obj("pu", bead(.66 - .08 * k, (0, 0, 0), pb, 3)); l = None
        for f in frames(A, B): u = (f / FPS - S(7.2) - .035 * k) / (S(10.5) - S(7.2)); p = P(ease(u) * P.L); key(o, f, loc=tuple(p), hide=not 0 < u < 1)
    pl = bpy.data.lights.new("p", "POINT"); pl.color = (1., .6, .25); pl.energy = 9000; pl.shadow_soft_size = .6; lo = link(bpy.data.objects.new("p", pl))
    for f in frames(A, B): u = (f / FPS - S(7.2)) / (S(10.5) - S(7.2)); p = P(ease(u) * P.L); key(lo, f, loc=(p[0], p[1] - 1.6, p[2] + 1.6), hide=not 0 < u < 1)
    bx("plug", (-3.4, .6, -2.4, 2.4, -1.4, 1.8), T.dark, .3); bx("plug2", (-2.6, -1.0, -2.6, 2.6, -1.6, 2.0), T.or_, .2); bx("case", (0, 22, -11, 11, -2.2, 3.2), T.x, .8); ecu((11, 0, -1.2), S(10.5)); bx("lug", [(3, 6, -13, -11, -2.2, -1.6), (16, 19, -13, -11, -2.2, -1.6), (3, 6, 11, 13, -2.2, -1.6), (16, 19, 11, 13, -2.2, -1.6)], T.alu, .2)
    key3((0, 0, 0), 40, 1.1); key3((-28, 0, 4), 34, 1.5); alight((-30, -22, 16), (-28, 0, 4), 9, 5., (1., .82, .6), 3); bokeh(-10, 60, 8, 50, 30, 50, (.8, 2.6), 6, 2.6)
    cuts([(A, [(A, (-44, -15, 11), (-34, 0, 5), 40), (S(9), (-24, -18, 9), (-17, 0, 1), 38), (S(10.5), (-6, -21, 13), (3, 0, .4), 36), (B, (7, -23, 22), (9.5, 0, 0), 38)])], a, b); focus([(A, (-32, 0, 5)), (S(9), (-16, 0, 0)), (S(10.5), (0, 0, 0)), (B, (9, -2, 0))], 2.2); linear()
