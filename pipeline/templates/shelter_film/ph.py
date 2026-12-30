# ph.py: 123.7 to 134.6 s. two weeks go by on the lawn. the needle of the meter falls
from night import *
A, B = 123.70, 134.62; EXP = .5
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); gm = ground_m(); me = bpy.data.meshes.new("lawn"); n = 60; g = np.linspace(-1, 1, n); g = np.sign(g) * (np.abs(g) * 30 + np.abs(g) ** 4 * 3500); me.from_pydata([(x, y, -.004) for x in g for y in g], [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); me.materials.append(gm); obj("lawn", me); q = 8.38; exit_shaft()
    meadow((-15.6, 12.6), (-2, 17), skip=lambda x, y: (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8) or (abs(x) < .9 and abs(y - q) < .9), h=.10, n=300); meadow((-.9, .9), (q - .9, q + .9), s=.2, skip=lambda x, y: abs(x) < .42 and abs(y - q) < .46, h=.09, n=75); yard(0.)
    a, b = ROW[1]; bm = bmesh.new(); cyl(bm, (0, 0, -.2), (0, 0, .5), .0625, 28); [cyl(bm, (math.cos(p) * -.13 + .13, 0, .5 + math.sin(p) * .13), (math.cos(w) * -.13 + .13, 0, .5 + math.sin(w) * .13), .0625, 24) for p, w in zip(np.linspace(0, math.pi, 9)[:-1], np.linspace(0, math.pi, 9)[1:])]; cyl(bm, (.26, 0, .5), (.26, 0, .36), .0625, 28, r2=.12); fin(bm, "goose", M.pipe, 0, (XW - .43, 4.4, 0))
    # the meter, on the lid
    e = bpy.data.objects.new("meter", None); link(e); e.location = (0, q - .02, .092); e.rotation_euler = (0, 0, .10); ink = plain("ink", (.01, .01, .01), .5); face = paint("dial", (.78, .77, .72), .4, 0, .08); P = lambda bm, nm, mt, bv=0: (lambda o: setattr(o, "parent", e))(fin(bm, nm, mt, bv))
    bm = bmesh.new(); box(bm, -.150, .150, -.075, .075, 0, .200); P(bm, "case", M.yel, .012); bm = bmesh.new(); cyl(bm, (-.10, 0, .20), (-.10, 0, .262), .010, 14); cyl(bm, (.10, 0, .20), (.10, 0, .262), .010, 14); cyl(bm, (-.118, 0, .262), (.118, 0, .262), .014, 18); P(bm, "handle", M.blk); bm = bmesh.new(); box(bm, -.112, .112, -.082, -.070, .062, .180); P(bm, "bezel", M.blk, .004); bm = bmesh.new(); box(bm, -.104, .104, -.0835, -.080, .070, .172); P(bm, "face", face); bm = bmesh.new(); [cyl(bm, (x, -.092, .034), (x, -.075, .034), r_, 24) for x, r_ in ((-.085, .016), (-.03, .011), (.03, .011))]; P(bm, "knobs", M.blk, .002); bm = bmesh.new(); cyl(bm, (.095, -.086, .034), (.095, -.076, .034), .007, 16); P(bm, "ledm", M.led2)
    cx, cz, R = 0, .080, .078; AN = lambda v: math.radians(148 - 116 * v); bm = bmesh.new()
    for i in range(31): v = i / 30; L = .013 if i % 5 == 0 else .007; a_ = AN(v); box_ = [(math.cos(a_) * (R - k), math.sin(a_) * (R - k)) for k in (0, L)]; cyl(bm, (cx + box_[0][0], -.0842, cz + box_[0][1]), (cx + box_[1][0], -.0842, cz + box_[1][1]), .0011 if i % 5 else .0018, 8)
    P(bm, "ticks", ink); red = paint("rz", (.62, .03, .02), .5, 0, .1); grn = paint("gz", (.05, .36, .08), .5, 0, .1)
    for v0, v1, m in ((.0, .22, grn), (.62, 1., red)):
        bm = bmesh.new(); K = [AN(v0 + (v1 - v0) * i / 24) for i in range(25)]; [bm.faces.new([bm.verts.new((cx + math.cos(x) * rr, -.0838, cz + math.sin(x) * rr)) for x, rr in ((p, R + .004), (w, R + .004), (w, R + .011), (p, R + .011))]) for p, w in zip(K, K[1:])]; P(bm, "zone", m)
    nd = bpy.data.objects.new("piv", None); link(nd); nd.parent = e; nd.location = (cx, -.0862, cz); bm = bmesh.new(); cyl(bm, (-.012, 0, 0), (R - .004, 0, 0), .0016, 10, r2=.0006); cyl(bm, (0, -.002, 0), (0, .002, 0), .006, 20); o = fin(bm, "needle", red, 0); o.parent = nd
    r = random.Random(3)
    def val(t): v = .93; v += (.62 - .93) * ease((t - 126.75) / 1.2); v += (.32 - .62) * ease((t - 130.1) / 1.2); v += (.045 - .32) * ease((t - 132.25) / 1.1); return v + (.022 * v) * noise.noise(Vector((t * 9, 0, 0))) + .012 * v * noise.noise(Vector((t * 23, 4, 0)))
    for f in range(f0, f1 + 1): key(nd, f, rot=(0, -AN(val(f / FPS)), 0))
    # days: the sun runs, the light goes and comes back
    rk.sun_sky(35, -60, energy=3.2, sky=.15, haze=3.0); S = [o for o in bpy.data.objects if o.name.startswith("sun")][0]; bg = bpy.context.scene.world.node_tree.nodes["Background"].inputs[1]
    def day(t): return .34 + .06 * ease((t - 123.7) / 2.9) + .30 * ease((t - 126.6) / 1.6) + 1.7 * ease((t - 129.8) / 1.9) + 3.0 * ease((t - 131.95) / 2.1)
    for f in range(f0, f1 + 1, 1):
        p = day(f / FPS) % 1.; an = p * 2 * math.pi; el = math.sin(an); az = math.radians(-150 + 170 * min(p * 2, 1)); h = max(.06, el); d = Vector((math.cos(az), math.sin(az), 1.15 * h)); S.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); S.keyframe_insert("rotation_euler", frame=f); lv = ease((el + .12) / .4); S.data.energy = .5 + 3.2 * lv; S.data.keyframe_insert("energy", frame=f); S.data.color = (1, .62 + .30 * lv, .36 + .46 * lv); S.data.keyframe_insert("color", frame=f); bg.default_value = .055 + .11 * lv; bg.keyframe_insert("default_value", frame=f)
    ash_all(lambda t: .45 + .5 * ease((t - 123.7) / 5)); ashfall((-1.3, 1.5), (7.0, 11.), (.0, 1.5), 1500, 120., sz=(.0022, .0065), v=(.30, .5))
    for o in bpy.data.objects:
        if o.name.split(".")[0] == "ash": key(o, int(131.6 * FPS), hide=True) if False else None
    cuts([(123.7, [(123.7, (1.9, 5.3, .95), (.1, 9.2, .55), 26), (125.9, (.62, 7.05, .46), (.02, 8.4, .24), 30), (127.2, (.30, 7.55, .30), (.0, 8.36, .215), 34), (134.62, (-.20, 7.62, .27), (.0, 8.36, .21), 35)])], f0, f1); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = nd; c.dof.aperture_fstop = 5.; linear()
PTS = dict(a=(0, 0, 0))
