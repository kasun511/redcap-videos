# l2: 98.75 to 102.05. the air goes through a metal honeycomb, the pulse does not
from mod import *
A, B = 98.76, 102.06; EXP = .5
def build(f0, f1):
    begin(f0, f1, False); bounce(40); dark(.05); X = 0.; st = paint("sheet", (.46, .48, .50), .28, .92, .16, 3.); H = .23; add(lambda b: [box(b, 0, .03, -3, -H, -2, 2), box(b, 0, .03, H, 3, -2, 2), box(b, 0, .03, -H, H, H, 2), box(b, 0, .03, -H, H, -2, -H)], "wl", st, 0, smooth=False); add(lambda b: [box(b, -.03, .06, -H - .035, H + .035, H, H + .035), box(b, -.03, .06, -H - .035, H + .035, -H - .035, -H), box(b, -.03, .06, -H - .035, -H, -H, H), box(b, -.03, .06, H, H + .035, -H, H)], "fr", M.steel, .004); add(lambda b: [cyl(b, (-.040, a * (H + .017), c * .115), (-.030, a * (H + .017), c * .115), .010, 6) for a in (-1, 1) for c in (-2, -1, 0, 1, 2)] + [cyl(b, (-.040, c * .115, a * (H + .017)), (-.030, c * .115, a * (H + .017)), .010, 6) for a in (-1, 1) for c in (-1, 0, 1)], "bl", M.dsteel, .001)
    hx = paint("hex", (.62, .60, .52), .25, .95, .08); R = .0215; s3 = math.sqrt(3); C = []
    def comb(b):
        dy, dz = R * s3, R * 1.5; ny, nz = int(H / dy) + 2, int(H / dz) + 2
        for j in range(-nz, nz + 1):
            for i in range(-ny, ny + 1):
                y, z = i * dy + (j % 2) * dy / 2, j * dz
                if abs(y) > H + R or abs(z) > H + R: continue
                C.append((y, z)); V = [[b.verts.new((x, min(H, max(-H, y + R * .975 * math.sin(k * math.pi / 3))), min(H, max(-H, z + R * .975 * math.cos(k * math.pi / 3))))) for k in range(6)] for x in (-.018, .045)]
                [b.faces.new((V[0][k], V[0][(k + 1) % 6], V[1][(k + 1) % 6], V[1][k])) for k in range(6)]
    o = add(comb, "hexs", hx, 0, smooth=False); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .0022; s.offset = 0
    area((-1.2, -.9, .9), (0, 0, 0), 26); area((1.0, .4, .6), (0, 0, 0), 30, (.55, .75, 1.), .9); area((-.9, 1.0, -.3), (0, 0, 0), 6, (.7, .82, 1.)); add(lambda b: box(b, 1.6, 1.62, -3, 3, -3, 3), "bg", plain("bg", (.10, .16, .22), .9), 0); r = random.Random(2)
    air = clear("airm", (.40, .80, 1.), .85, .5, 1.8); U = [c for c in C if abs(c[0]) < H - .03 and abs(c[1]) < H - .03]; r.shuffle(U)
    for k, (y, z) in enumerate(U[:26]): stream([(.75, y * 1.7, z * 1.7), (.25, y * 1.08, z * 1.08), (.045, y, z), (-.03, y, z), (-.30, y * 1.12, z * 1.12 - .01), (-1.0, y * 1.9, z * 1.9 - .08)], air, 3, 98.2, 103, 1.0, .055, .0022, .001, seed=k)
    # the pulse hits the steel and is thrown back
    for i in range(7):
        m = clear("pu%d" % i, (1., .45, .05), .9, .5, 2.4); al = m.node_tree.nodes["Principled BSDF"].inputs["Alpha"]; w = add(lambda b: tube(b, [(0, .55 * math.sin(a), .55 * math.cos(a)) for a in np.linspace(0, 6.2832, 90)[:-1]], .006, True, n=8), "pw", m, 0); t0 = 99.0 + .44 * i; key(w, f0, hide=True); key(w, int(t0 * FPS), hide=False); key(w, int((t0 + .62) * FPS), hide=True)
        for f in frames(t0, t0 + .62): u = (f / FPS - t0) / .62; x = 1.1 - 1.02 * min(1, u / .55) if u < .55 else .08 + .35 * (u - .55) / .45; key(w, f, loc=(x, 0, 0), sc=.35 + .45 * u); al.default_value = .9 * min(1, u / .15) * (1 if u < .55 else max(0, 1 - (u - .55) / .4)); al.keyframe_insert("default_value", frame=f)
    cuts([(98.76, [(98.76, (-.92, -.62, .34), (.02, -.02, .0), 34), (100.6, (-.72, -.10, .12), (.02, 0, .0), 34), (102.06, (-.62, .24, .06), (.02, .01, .0), 34)])], f0, f1); linear()
PTS = dict(a=(0, 0, .3))
