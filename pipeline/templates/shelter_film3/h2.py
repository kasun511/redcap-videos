# h2: 68.6 to 74.85. a loudspeaker inside, a sound camera outside: the picture shows the last leak
from h1 import *
A, B = 68.60, 74.86; EXP = .5
def heat(name, off, sc=1., par=None):
    """a glowing spot: blue, green, yellow, red, one on top of the other"""
    e = emp(name, off, par)
    for j, (R, c, k) in enumerate(((.075, (.02, .10, .9), .9), (.058, (.02, .7, .55), 1.), (.044, (.35, .9, .03), 1.1), (.031, (1., .65, .01), 1.4), (.018, (1., .04, .01), 2.0))):
        def f(b): V = [b.verts.new((-.0010 * j * sc, sc * R * (1 + .13 * math.sin(3 * a + j)) * math.cos(a), sc * R * (1 + .10 * math.sin(2 * a + 1)) * math.sin(a))) for a in np.linspace(0, 6.2832, 41)[:-1]]; b.faces.new(V)
        add(f, "ht", clear(f"{name}{j}", c, .80, .5, k), 0, par=e)
    return e
def build(f0, f1):
    begin(f0, f1); bounce(40); dark(.05); lamp(2.1, DY, Z_CEIL - .05, 20); area((2.2, 6.5, -1.6), (3.5, 7.4, -2.1), 8); frame(); y, z = cell(1, 1); yl, zl = cell(2, 0); X = WX - .10
    # loudspeaker on a stand: one ball with many small drivers
    sp = emp("spk", (2.25, 8.05, Z_FL)); add(lambda b: [cyl(b, (0, 0, 0), (0, 0, .03), .17, 40), cyl(b, (0, 0, .03), (0, 0, .92), .018, 20)], "stn", M.dsteel, .004, par=sp); add(lambda b: bmesh.ops.create_icosphere(b, subdivisions=4, radius=.15, matrix=Matrix.Translation((0, 0, 1.07))), "sb", M.blk, 0, par=sp); tw = paint("cone", (.55, .56, .58), .3, .7, .1); ic = bmesh.new(); bmesh.ops.create_icosphere(ic, subdivisions=2, radius=1.); D = [v.co.copy() for v in ic.verts]; ic.free(); add(lambda b: [cyl(b, Vector((0, 0, 1.07)) + d * .140, Vector((0, 0, 1.07)) + d * .154, .030, 20, r2=.026) for d in D], "drv", tw, .001, par=sp); add(lambda b: [cyl(b, Vector((0, 0, 1.07)) + d * .150, Vector((0, 0, 1.07)) + d * .157, .012, 14, r2=.008) for d in D], "drc", M.blk, 0, par=sp); c0 = Vector((2.25, 8.05, Z_FL + 1.07))
    for i in range(20):
        t0 = 69.75 + .14 * i; m = clear("sw%d" % i, (.55, .30, 1.), .3, .5, 2.2); al = m.node_tree.nodes["Principled BSDF"].inputs["Alpha"]; o = add(lambda b: [tube(b, ring(1., (0, 0, 0), "x", 64), .010, True, n=8)], "wave", m, 0); d = (Vector((X, y, z)) - c0).normalized(); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("X", "Z"); key(o, f0, hide=True); key(o, int(t0 * FPS), hide=False); key(o, int((t0 + 1.05) * FPS), hide=True)
        for f in frames(t0, t0 + 1.05): u = (f / FPS - t0) / 1.05; key(o, f, loc=c0 + d * (.16 + 1.18 * u), sc=.05 + .30 * u); al.default_value = .85 * min(1, u / .1) * max(0, 1 - u) ** .7; al.keyframe_insert("default_value", frame=f)
    # the sound camera: a flat round plate with many tiny microphones, and a screen on the back
    cam = emp("cam", (2.72, 7.40, -2.20)); add(lambda b: [box(b, -.012, .012, -.17, .17, -.11, .125)], "cb", M.blk, .014, par=cam, seg=4); add(lambda b: box(b, -.0145, -.0118, -.150, .150, -.090, .105), "cs", glow("cs", (.008, .022, .06), 1.0), 0, par=cam); add(lambda b: [cyl(b, (.012, 0, .0), (.030, 0, .0), .125, 48)], "cr", M.dsteel, .003, par=cam); add(lambda b: [cyl(b, (.030, .012 * math.sqrt(k) * math.cos(k * 2.4), .012 * math.sqrt(k) * math.sin(k * 2.4)), (.033, .012 * math.sqrt(k) * math.cos(k * 2.4), .012 * math.sqrt(k) * math.sin(k * 2.4)), .0035, 10) for k in range(2, 90)], "mic", M.steel, 0, par=cam); add(lambda b: [box(b, -.02, .02, s * .195 - .022, s * .195 + .022, -.12, .10) for s in (-1, 1)], "hnd", M.red, .012, par=cam); add(lambda b: [cyl(b, (0, 0, -.11), (0, 0, -.30), .014, 16)] + [cyl(b, (0, 0, -.30), (.30 * math.cos(a), .30 * math.sin(a), Z_FL + 2.20), .012, 12) for a in (.6, 2.7, 4.8)], "tri", M.dsteel, 0, par=cam); k_ = .46
    ln = glow("csl", (.10, .42, .75), 1.2); add(lambda b: [box(b, -.0160, -.0145, (i - 1.5) * S_ * k_ - .001, (i - 1.5) * S_ * k_ + .001, -1.5 * S_ * k_ + .008, 1.5 * S_ * k_ + .008) for i in range(4)] + [box(b, -.0160, -.0145, -1.5 * S_ * k_, 1.5 * S_ * k_, (i - 1.5) * S_ * k_ - .001 + .008, (i - 1.5) * S_ * k_ + .001 + .008) for i in range(4)] + [q for (i, j) in CAB for q in [tube(b, ring(.0115, (-.0155, (1 - i) * S_ * k_, (1 - j) * S_ * k_ + .008), "x", 28), .0010, True, n=6)] if q], "csg", ln, 0, par=cam)
    h1_ = heat("hs", (-.0165, (yl - CY) * k_, (zl - CZ) * k_ + .008), .55, cam); h2_ = heat("hw", (X - .012, yl, zl), 1.1); fix = 73.95
    for e, a in ((h1_, 71.65), (h2_, 72.75)):
        for f in range(f0, f1 + 1): t = f / FPS; g = ease((t - a) / .35) * (1 - ease((t - fix) / .45)) * (1 + .16 * math.sin(t * 13) + .06 * math.sin(t * 31)); key(e, f, sc=max(.001, g))
    av = clear("lkw", (1., .45, .20), .85, .5, 1.6)
    for k in range(9): a = k * .698; stream([(X, yl + .03 * math.cos(a), zl + .03 * math.sin(a)), (X - .10, yl + .05 * math.cos(a), zl + .05 * math.sin(a)), (X - .26, yl + .10 * math.cos(a), zl + .10 * math.sin(a))], av, 2, 70.6, fix, .7, .05, .0028, .003, seed=k)
    ok = glow("okl", (.1, 1., .3), 0.); keyv(em(ok), [(68, 0), (74.3, 0), (74.34, 9), (75, 9)]); add(lambda b: cyl(b, (-.018, .135, .092), (-.0145, .135, .092), .007, 20), "ok", ok, 0, par=cam)
    cuts([(68.6, [(68.6, (1.35, 7.10, -1.75), (2.75, 7.90, -2.20), 25), (70.4, (1.20, 7.05, -1.80), (2.85, 7.72, -2.18), 25), (71.45, (1.45, 7.18, -1.98), (3.1, 7.45, -2.16), 28), (72.6, (2.02, 7.24, -2.06), (3.1, 7.40, -2.18), 28), (73.7, (2.08, 7.18, -1.94), (3.4, 7.36, -2.12), 29), (74.86, (2.12, 7.18, -1.92), (3.4, 7.36, -2.12), 30)])], f0, f1); linear()
PTS = dict(l=(3.48, 7.28, -1.90), s=(2.25, 8.05, Z_FL + 1.30))
