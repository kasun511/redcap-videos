# zd: 10.25 to 17.05. the dusty clothes fall in the bin, nine of ten grains of dust go with them
from props import *
A, B = 10.25, 17.05; EXP = .55
def build(f0, f1):
    begin(f0, f1); wash(); dark(.05); lamp(-2.1, 1.4, Z_CEIL - .05, 34); area((-.95, 1.2, -1.5), (-2.7, 1.75, -2.8), 10); bx, by = -2.62, 1.75
    bm = bmesh.new(); cyl(bm, (0, 0, 0), (0, 0, .62), .24, 44, r2=.27); hb = [f for f in bm.faces if f.normal.z > .9]; bmesh.ops.delete(bm, geom=hb, context="FACES"); bn = fin(bm, "bin", M.yel, 0, (bx, by, Z_FL)); bn.modifiers.new("s", "SOLIDIFY").thickness = .012; hz = plain("hz", (.02, .02, .02), .5)
    text("DUST", .13, hz, (bx + .262, by, Z_FL + .33), None, .002, math.pi / 2)
    for i, (t, m_, dz, sc) in enumerate(((11.95, M.blanket, .16, 1.0), (12.45, M.red, .27, .95), (12.95, M.cloth, .37, .9), (13.75, paint("coat", (.09, .12, .17), .9, 0, .3, 20.), .48, 1.25))):
        bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=54, y_segments=54, size=.34)
        for v in bm.verts: d_ = v.co.length; v.co.z = .20 * math.cos(min(1.5, d_ * 4.6)) + .06 * noise.noise(v.co * 8 + Vector((i * 7, 0, 0))) + .035 * noise.noise(v.co * 19 + Vector((0, i, 0))); v.co.xy *= .62 * sc * (1 if i < 3 else .92); q_ = math.hypot(v.co.x, v.co.y); lim_ = .205 if i < 3 else .215; f_ = lim_ / q_ if q_ > lim_ else 1; v.co.x *= f_; v.co.y *= f_
        o = fin(bm, "clothf", m_, 0, (bx, by, Z_FL + dz)); o.modifiers.new("s", "SOLIDIFY").thickness = .010; o["dest"] = list(o.location); o["top"] = .1; o["sx"] = o["sy"] = .3; o.rotation_euler = (0, 0, i); fall(o, t, 1.45, 1.6, 0)
        if i == 3: coat = o
    ray = glow("ray", (.16, 1., .03), 2.6); r = random.Random(4)
    for i in range(10):                                         # ten grains: nine ride down on the coat, one stays in the air
        o = add(lambda b: bmesh.ops.create_icosphere(b, subdivisions=2, radius=.017), "grain", ray, 0, (bx, by, 0)); a = i * 2.4; rr = .06 + .16 * (i / 9) ** .5; p = Vector((bx + rr * math.cos(a), by + rr * math.sin(a), 0)); tf = 13.75; key(o, F0[0], hide=True); key(o, int((tf - .54) * FPS), hide=False)
        for f in frames(tf - .56, f1 / FPS):
            t = f / FPS; u = t - tf; z = Z_FL + .48 + .22 + (1.45 - 4.9 * (u + .544) ** 2 if u < 0 else 0)
            if i == 9: z = Z_FL + .48 + .22 + 1.45 - .42 * ease((u + .5) / 1.2) - .10 * max(0, u - .7) ** .8; p = Vector((bx + .20 + .05 * math.sin(t * 1.5), by - .16 + .05 * math.cos(t * 1.2), 0))
            key(o, f, loc=(p.x, p.y, z))
    m = paint("ashf", (.42, .40, .38), .95, 0, .3); S = [rock(f"q{i}", 1, .8, .5, i, m, cuts=1, amp=.1, chip=.1, bev=.1) for i in range(3)]
    for i in range(240):                                        # ordinary dust shaken off
        t0 = r.choice((11.95, 12.45, 12.95, 13.75)) - r.uniform(.05, .35); o = obj("du", S[i % 3]); k = r.uniform(.002, .006); o.scale = (k,) * 3; x, y = bx + r.gauss(0, .16), by + r.gauss(0, .16); z0 = Z_FL + r.uniform(.7, 1.5); vv = r.uniform(.18, .42); vx, vy = r.gauss(0, .10), r.gauss(0, .10); key(o, F0[0], hide=True); key(o, int(t0 * FPS), hide=False)
        for f in range(int(t0 * FPS), min(F1[0], int((t0 + 5) * FPS)) + 1, 6): u = f / FPS - t0; key(o, f, loc=(x + vx * (1 - math.exp(-u * 1.4)), y + vy * (1 - math.exp(-u * 1.4)), max(Z_FL + .004, z0 - vv * u)))
    cuts([(10.25, [(10.25, (-.95, .55, -1.62), (-3.0, 1.75, -2.55), 20), (11.8, (-1.15, .85, -1.75), (-2.85, 1.75, -2.72), 21), (13.7, (-1.35, 1.10, -1.72), (-2.7, 1.75, -2.55), 22), (15.2, (-1.45, 1.22, -1.80), (-2.66, 1.74, -2.45), 24), (17.05, (-1.50, 1.28, -1.88), (-2.62, 1.70, -2.42), 26)])], f0, f1); linear()
PTS = dict(b=(-2.62, 1.75, Z_FL + 1.02), g=(-2.40, 1.58, Z_FL + 1.5))
