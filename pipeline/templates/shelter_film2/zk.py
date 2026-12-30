# zk: 49.4 to 55.15. the bucket
from props import *
A, B = 49.40, 55.15; EXP = .55
def bag(name="bag", s=1.):
    def f(b):
        bmesh.ops.create_uvsphere(b, u_segments=48, v_segments=32, radius=1.)
        for v in b.verts:
            z = (v.co.z + 1) / 2; a = math.atan2(v.co.y, v.co.x); n_ = 1 - .92 * ease((z - .62) / .30) + .0; k = 1 + .10 * noise.noise(Vector((math.cos(a) * 2, math.sin(a) * 2, z * 2))) + .05 * math.sin(a * 11 + z * 5) * ease((z - .25) / .5); R = math.hypot(v.co.x, v.co.y); h = .15 * s * k * (n_ if z < .92 else .08 + .5 * (z - .92) / .08); v.co = Vector((math.cos(a) * h * min(1, R * 1.6 + .1), math.sin(a) * h * min(1, R * 1.6 + .1), z * .36 * s))
        tube(b, ring(.017 * s, (0, 0, .325 * s), "z", 20), .006 * s, True)
    o = add(f, name, bagm[0], 0); o.data.shade_smooth(); return o
bagm = [None]
def build(f0, f1):
    begin(f0, f1); wash(); dark(.04); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name in ("toilet", "bags")]; bagm[0] = paint("bagm", (.022, .023, .026), .22, 0, .1, 20.); L = lamp(-2.1, 1.4, Z_CEIL - .05, 30); K = area((-1.0, .5, -1.7), (-3.0, .7, -3.0), 9); x, y = -XW + .62, .52
    def pail(b): cyl(b, (0, 0, 0), (0, 0, .40), .150, 56, r2=.185); [b.faces.remove(f) for f in list(b.faces) if f.normal.z > .9 and f.calc_center_median().z > .3]
    p = add(pail, "pail", M.white, 0, (x, y, Z_FL)); p.modifiers.new("s", "SOLIDIFY").thickness = .008; add(lambda b: [tube(b, ring(.187, (0, 0, .40), "z"), .010, True), tube(b, ring(.180, (0, 0, .34), "z"), .006, True)], "rim", M.white, 0, par=p); add(lambda b: tube(b, [(.19 * math.cos(a), .19 * math.sin(a) , .335 - .16 * math.sin(a / 1.0) if False else .335 - .0) for a in ()] or [(.196, .0, .34), (.20, .0, .33)], .008), "lug", M.steel, 0, par=p)
    H = [(0, .193 * math.cos(a), .335 - .175 * math.sin(a)) for a in np.linspace(0, math.pi, 30)]; add(lambda b: tube(b, [(.10 + .10 * math.sin(math.acos(max(-1, min(1, q[1] / .193)))), q[1], q[2]) for q in H], .005), "bail", M.steel, 0, par=p); hz = plain("hz", (.02, .02, .02), .5)
    cx, cy = -XW + .62, 1.20                                     # the big can for the tied bags
    def can(b): cyl(b, (0, 0, 0), (0, 0, .62), .25, 56, r2=.265); [b.faces.remove(f) for f in list(b.faces) if f.normal.z > .9 and f.calc_center_median().z > .5]
    c = add(can, "can", M.pipe, 0, (cx, cy, Z_FL)); c.modifiers.new("s", "SOLIDIFY").thickness = .01; add(lambda b: [tube(b, ring(.268, (0, 0, .62), "z"), .011, True)] + [tube(b, ring(.253 + .010 * i, (0, 0, .16 + .20 * i), "z"), .008, True) for i in range(3)], "cr", M.pipe, 0, par=c)
    ld = add(lambda b: [cyl(b, (0, 0, 0), (0, 0, .035), .282, 56, r2=.262), tube(b, [(0, -.07, .035), (0, -.06, .085), (0, .06, .085), (0, .07, .035)], .010)], "clid", M.pipe, .004, (cx, cy, Z_FL + .62)); a1 = bag("b1", .98); a1.location = (cx + .02, cy - .02, Z_FL + .02); a2 = bag("b2", .95)
    top = Vector((x, y, Z_FL + .05)); up = Vector((x, y, Z_FL + .86)); ov = Vector((cx, cy, Z_FL + .86)); dn = Vector((cx, cy, Z_FL + .24))
    for f in range(f0, f1 + 1):
        t = f / FPS
        if t < 51.45: q = top
        elif t < 51.95: q = top.lerp(up, ease((t - 51.45) / .5))
        elif t < 52.30: q = up.lerp(ov, ease((t - 51.95) / .35))
        else: u = min(1, (t - 52.30) / .33); q = ov.lerp(dn, u * u)
        tw = ease((t - 51.35) / .45); key(a2, f, loc=q, rot=(.10 * math.sin(t * 9) * (51.6 < t < 52.4), 0, 2.4 * tw))
        lz = Z_FL + .62; h0 = Vector((cx + .62, cy + .18, Z_FL + .30)); h1 = Vector((cx + .10, cy, lz + .52)); h2 = Vector((cx, cy, lz)); s = Vector((0, 0, 0))
        if t < 52.35: key(ld, f, loc=h0, rot=(0, math.radians(82), 0))
        elif t < 52.72: v = ease((t - 52.35) / .37); key(ld, f, loc=h0.lerp(h1, v), rot=(0, math.radians(82 * (1 - v)), 0))
        else: v = min(1, (t - 52.72) / .20); key(ld, f, loc=h1.lerp(h2, v * v), rot=(0, 0, 0))
    e = M.lamp.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    fade(L, [(f0 / FPS, 30), (54.35, 30), (54.40, 2), (54.46, 20), (54.52, 0), (f1 / FPS, 0)]); fade(K, [(f0 / FPS, 9), (54.35, 9), (54.40, 1), (54.46, 6), (54.52, .25), (f1 / FPS, .25)])
    for t, v in ((f0 / FPS, 26), (54.35, 26), (54.40, 2), (54.46, 17), (54.52, 0), (f1 / FPS, 0)): e.default_value = v; e.keyframe_insert("default_value", frame=int(t * FPS))
    cuts([(49.4, [(49.4, (-1.55, .35, -2.30), (-3.0, .55, -3.0), 26), (51.2, (-1.40, .45, -2.10), (-3.0, .62, -2.95), 23), (52.8, (-1.15, .62, -1.95), (-3.0, .92, -2.85), 22), (53.6, (-1.10, .66, -1.95), (-3.0, .95, -2.86), 22), (55.15, (-.92, .78, -1.80), (-3.0, .95, -2.8), 20)])], f0, f1); linear()
PTS = dict(a=(-2.98, .52, Z_FL + .45))
