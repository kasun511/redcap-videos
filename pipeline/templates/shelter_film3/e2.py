# e2: 45.2 to 51.1. boards on the wall, fresh air, and a machine that takes water out of the air
from mod import *
A, B = 45.20, 51.12; EXP = .5
def build(f0, f1):
    begin(f0, f1); bounce(); dark(.05); lamp(2.1, DY, Z_CEIL - .05, 26); area((1.5, 6.3, -1.5), (3.4, 7.4, -2.4), 14)
    foil = paint("foil", (.62, .63, .64), .22, .75, .10, 5.); foam = paint("foam", (.62, .42, .12), .8, 0, .15); T = []
    for i in range(6):
        c, r_ = i % 3, i // 3; y = 6.03 + .92 * c + .455; z = Z_FL + .04 + 1.015 * r_; o = add(lambda b: box(b, -.050, -.004, -.452, .452, 0, 1.0), "brd", foam, .003, (XW, y, z)); add(lambda b: box(b, -.054, -.050, -.448, .448, .004, .996), "foil", foil, .001, par=o); add(lambda b: [box(b, -.0555, -.054, -.448, .448, .2 * k + .10, .2 * k + .103) for k in range(5)], "ln", M.dsteel, 0, par=o); add(lambda b: [cyl(b, (-.060, u, v), (-.054, u, v), .028, 24) for u in (-.38, .38) for v in (.07, .93)], "plg", M.white, .001, par=o); t = 45.75 + .15 * i; put(o, t, (-.95, 0, .10), .42); T.append(round(t, 2))
    # air grille, high on the wall
    g = add(lambda b: [box(b, -.075, -.052, -.27, .27, 0, .24)], "grf", M.white, .006, (XW, 8.10, -1.62)); add(lambda b: [box(b, -.082, -.074, -.24, .24, .03 + .03 * i, .045 + .03 * i) for i in range(6)], "slt", M.blk, 0, par=g); put(g, 46.72, (-.5, 0, .05), .32); air = clear("airm", (.45, .80, 1.), .7, .5, 1.5)
    for k in range(4): stream([(3.50, 7.92 + .12 * k, -1.50), (3.1, 7.85 + .10 * k, -1.56), (2.4, 7.5 + .12 * k, -1.85), (1.5, 6.9 + .15 * k, -2.2)], air, 9, 46.85, 52, 1.15, .13, .006, .035, seed=k)
    # the drying machine
    D = emp("dry", (2.98, 7.28, Z_FL)); w = paint("dw", (.62, .63, .64), .35, 0, .06); add(lambda b: [box(b, -.16, .16, -.21, .21, .05, .78)], "db", w, .03, par=D, seg=4); add(lambda b: [cyl(b, (x, y - .02, .03), (x, y + .02, .03), .03, 20) for x in (-.12, .12) for y in (-.17, .17)], "wh", M.blk, .003, par=D); add(lambda b: [box(b, -.168, -.158, -.17, .17, .50 + .028 * i, .514 + .028 * i) for i in range(8)], "gr", M.blk, 0, par=D); gl = glow("dled", (.1, 1., .3), 0.); add(lambda b: box(b, -.163, -.158, -.05, .05, .455, .472), "dl", gl, 0, par=D); tk = clear("tank", (.75, .88, .95), .22, .05); add(lambda b: box(b, -.185, -.155, -.15, .15, .09, .42), "tnk", tk, .004, par=D); wa = clear("tw", (.02, .20, .50), .92, .06, .25); W = add(lambda b: box(b, -.182, -.158, -.145, .145, 0, 1), "wat", wa, 0, (0, 0, .095), par=D); D["dest"] = list(D.location); D["top"] = .8; D["sx"] = D["sy"] = .3; put(D, 47.85, (-.9, -.3, 0), .5)
    for f in range(f0, f1 + 1, 2): key(W, f, sc=(1, 1, .004 + .27 * ease((f / FPS - 48.5) / 2.4)))
    keyv(em(gl), [(45.2, 0), (48.0, 0), (48.04, 9), (52, 9)]); dr = clear("dropa", (.25, .60, .95), .9, .05, .8); r = random.Random(5); me = ball(dr, 12)
    for i in range(150):                                  # drops out of the air into the machine
        t = 48.05 + 2.8 * i / 150; o = obj("dp", me); p0 = Vector((r.uniform(1.6, 2.5), r.uniform(6.6, 8.0), r.uniform(-2.9, -1.9))); p1 = Vector((2.80, 7.28 + r.uniform(-.15, .15), Z_FL + r.uniform(.52, .72))); f_ = int(t * FPS); key(o, f0, hide=True); key(o, f_, hide=False); key(o, f_ + 40, hide=True); k = r.uniform(.006, .011)
        for f in range(f_, min(f1, f_ + 40) + 1, 2): u = (f - f_) / 40; q = p0.lerp(p1, u * u); q.z += .10 * math.sin(u * 3.14); key(o, f, loc=q, sc=k * min(1, u / .2))
    cuts([(45.2, [(45.2, (1.15, 6.55, -1.85), (3.4, 7.42, -2.15), 21), (47.2, (1.0, 6.80, -1.85), (3.4, 7.50, -2.10), 21), (48.6, (1.35, 6.75, -2.15), (3.1, 7.34, -2.62), 23), (51.12, (1.72, 6.85, -2.45), (3.0, 7.28, -2.82), 25)])], f0, f1); linear()
PTS = dict(d=(2.98, 7.28, Z_FL + .92), g=(3.5, 8.1, -1.34))
