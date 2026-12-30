# pt.py: 80.3 to 123.7 s. every room is fitted piece by piece, one camera flies from room to room, then the way out through the sand
from shel import *
from yard import yard
A, B = 80.30, 123.74; T_IN = 117.20; EXP = .42
def bring(objs, t, way=(0, 0, 2.6), dur=.6):
    """parts that stand still in the room come in from above (or the side) and stop in their place"""
    for o in objs:
        if o.parent: continue
        o["dest"] = list(o.location); o["top"] = .3; o["sx"] = o["sy"] = .3; arrive(o, t, way, dur, rig=False)
def new(fn, *a, **k): n0 = set(bpy.data.objects); r = fn(*a, **k); return r, [o for o in bpy.data.objects if o not in n0]
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); r = random.Random(5); T = {}
    hole = lambda x, y: 3.95 if (-4.0 < x < 4.0 and -.42 < y < 9.2) or (-1.1 < x < 5.15 and -1.9 < y < -.2) else 0
    ter, ks = terrain([hole, lambda x, y: 1.5 if abs(x) < .36 and abs(y - 8.38) < .36 else 0], col=ground_m()); ks[0].value = 1.; G = structure(); lamps(); boxes("under", [(-4.2, 5.2, -2.0, 9.4, -4.2, Z_FB - .01)], M.grav, 0); yard(.08)
    T["door"] = 88.62; door(88.62); lamp(-.1, -1.38, Z_CEIL - .15, 30, .4); by = lambda O, n: [o for o in O if o.name.split(".")[0] == n]
    # wash room
    _, O = new(wash); T["wash"] = [90.75, 91.1, 93.35, 94.0]; bring(by(O, "basin"), 90.75); bring(by(O, "shower"), 91.1); bring(by(O, "toilet"), 93.35); bring(by(O, "bags"), 94.0); a, b = ROW[0]; bm = bmesh.new(); cyl(bm, (0, 0, 0), (0, 0, .62), .24, 44, r2=.27); hb = [f for f in bm.faces if f.normal.z > .9]; bmesh.ops.delete(bm, geom=hb, context="FACES"); bn = fin(bm, "bin", M.yel, 0, (-2.62, 1.75, Z_FL)); bn.modifiers.new("s", "SOLIDIFY").thickness = .012; bring([bn], 91.35)
    T["cloth"] = []
    for i, (t, m_, dz) in enumerate(((91.75, M.blanket, .10), (92.0, M.red, .22), (92.25, M.mat, .34))):
        bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=40, y_segments=40, size=.30)
        for v in bm.verts: d_ = v.co.length; v.co.z = .15 * math.cos(min(1.5, d_ * 5.)) + .05 * noise.noise(v.co * 9 + Vector((i * 7, 0, 0))) + .03 * noise.noise(v.co * 21); v.co.xy *= .62
        o = fin(bm, "cloth", m_, 0, (-2.62, 1.75, Z_FL + dz)); o.modifiers.new("s", "SOLIDIFY").thickness = .010; o["dest"] = list(o.location); o["top"] = .1; o["sx"] = o["sy"] = .3; T["cloth"].append(t); L_ = Vector(o["dest"]); key(o, f0, hide=True); key(o, int((t - .5) * FPS), hide=False); [key(o, f, loc=L_ + Vector((0, 0, max(0, 1.25 - 4.9 * max(0, f / FPS - t + .5) ** 2))), rot=(.3 * i, .2, i + 2 * max(0, t - f / FPS))) for f in frames(t - .5, t + .05)]
    # water, food, air
    T["water"], O = new(water, 96.75, .066); bring(by(O, "rack"), 96.2, (0, 0, 2.8)); T["rack"] = [96.2, 100.75]; T["food"], O = new(food, 101.75, .055); bring(by(O, "rack"), 100.75, (0, 0, 2.8)); [bring([o], 101.15 + .11 * i, (.9, 0, .1), .45) for i, o in enumerate(by(O, "crate"))]
    _, O = new(crank, 1.1); T["air"] = [106.6, 107.05, 107.5]; bring(by(O, "blower"), 106.6); bring(by(O, "pipes"), 107.05); bring(by(O, "crank"), 107.5, (-.9, -.3, .2), .5)
    T["beds"] = beds(111.75); T["radio"], O = new(radio, 114.55); bring(by(O, "desk"), 114.0); bring(by(O, "stool"), 114.3); T["sand"] = 120.75; T["lid"] = 121.95; exit_shaft(120.75, 121.95)
    # the lid: soil, grass and roof, cut in two. up, then apart. it closes again before the exit
    X = XW + .25; halves = {}
    for s in (-1, 1):
        e = bpy.data.objects.new("half", None); link(e); x0, x1 = sorted((0, s * X)); n = 90; m_ = 60; bm = bmesh.new(); q = 8.38; h = .30
        for bx in ([(x0, x1, -.3, q - h, -.91, -.012), (x0, x1, q + h, YE + .25, -.91, -.012)] + [(s * h if s > 0 else x0, x1 if s > 0 else s * h, q - h, q + h, -.91, -.012)]): box(bm, *bx)
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=14, use_grid_fill=True)
        for v in bm.verts:
            if v.co.z < -.03 and abs(abs(v.co.x) - 0) < .01 or abs(v.co.x) > X - .01: v.co.x += (noise.noise(v.co * 3) * .05 + noise.noise(v.co * 9) * .02) * (0 if abs(v.co.x) < .01 and False else 1)
        so = fin(bm, "lidsoil", [soil("ls%d" % s), ], 0, smooth=False); so.parent = e; L = [so]; bm = bmesh.new(); [box(bm, *bx) for bx in ([(x0, x1, -.3, q - .29, Z_CEIL, Z_ROOF), (x0, x1, q + .29, YE + .25, Z_CEIL, Z_ROOF), (s * .29 if s > 0 else x0, x1 if s > 0 else s * .29, q - .29, q + .29, Z_CEIL, Z_ROOF)])]; ro = fin(bm, "lidroof", M.con, .006); ro.parent = e
        tp = boxes("turf", [(x0, x1, -.3, q - .36, -.012, -.002), (x0, x1, q + .36, YE + .25, -.012, -.002), (s * .32 if s > 0 else x0, x1 if s > 0 else s * .32, q - .361, q + .361, -.012, -.002)], bpy.data.materials["turf"], 0); tp.parent = e
        for o in meadow((-3.6, 0) if s < 0 else (0, 3.6), (-.3, 9.0), skip=lambda x, y: (abs(x) < .42 and abs(y - q) < .5), h=.10, n=260): o.parent = e
        halves[s] = e
    for o in G["roof"]: bpy.data.objects.remove(o)
    for f in range(f0, f1 + 1):
        t = f / FPS
        for s, e in halves.items():
            up = ease((t - 80.45) / .6); ap = ease((t - 80.9) / 1.25); key(e, f, loc=(s * 8.6 * ap, 0, 1.45 * up) if t < T_IN else (0, 0, 0))
    ins = lambda x, y: hole(x, y) > 0; meadow((-15.6, 12.6), (-12, 17), skip=lambda x, y: ins(x, y) or ins(x + .25, y) or ins(x - .25, y) or ins(x, y + .25) or ins(x, y - .25) or (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8), h=.10, n=260)
    ray = glow("ray", (.35, 1., .10), 16.); T["rays"] = []
    for i in range(44):
        t0 = 84.0 + i * .085; y = -.9 + (i * 7 % 5 - 2) * .17; dz = (i * 3 % 4) * .16; p0 = Vector((4.9, y, .95 + dz - .1)); p1 = Vector((-.64, y, Z_FL + .85 + dz)); d = p1 - p0; bm = bmesh.new(); cyl(bm, (0, 0, -.22), (0, 0, .22), .007, 10); o = fin(bm, "ray", ray, 0, p0); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); key(o, f0, hide=True); key(o, int(t0 * FPS), hide=False); T["rays"].append(t0)
        for f in frames(t0, t0 + .60): u = min(1, (f / FPS - t0) / .55); key(o, f, loc=p0 + d * (u * .965), sc=(1, 1, 1 if u < .96 else .3))
        key(o, int((t0 + .57) * FPS), hide=True)
    # after the camera has gone into the shaft the ground above is whole again
    TX = 122.92; fx = int(TX * FPS)
    for f, v in ((f0, 0), (fx - 1, 0), (fx, 1), (f1, 1)):
        for q_, w_ in zip(ks, (1 - v, v)): q_.value = w_; q_.keyframe_insert("value", frame=f)
    for e in halves.values():
        for o in e.children: key(o, f0, hide=False); key(o, fx, hide=True)
    n_ = set(bpy.data.objects); q = 8.38; boxes("ring", [(-.75, -.315, q - .75, q + .75, -.03, -.003), (.315, .75, q - .75, q + .75, -.03, -.003), (-.315, .315, q - .75, q - .315, -.03, -.003), (-.315, .315, q + .315, q + .75, -.03, -.003)], bpy.data.materials["turf"], 0)
    meadow((-4.2, 4.2), (-.6, 9.6), skip=lambda x, y: abs(x) < .75 and abs(y - q) < .75, h=.10, n=300); meadow((-.9, .9), (q - .9, q + .9), s=.2, skip=lambda x, y: abs(x) < .41 and abs(y - q) < .41, h=.09, n=70)
    for o in set(bpy.data.objects) - n_: key(o, f0, hide=True); key(o, fx, hide=False)
    # small parts stay hidden as long as the thing they sit on is hidden
    def hk(o):
        ad = o.animation_data
        if not ad or not ad.action: return None
        for L in ad.action.layers:
            for st in L.strips:
                for cb in st.channelbags:
                    if cb.slot_handle == ad.action_slot.handle:
                        for fc in cb.fcurves:
                            if fc.data_path == "hide_render": return [(int(k.co[0]), k.co[1] > .5) for k in fc.keyframe_points]
    n_ = 0
    for o in list(bpy.data.objects):
        p = o.parent
        while p:
            K = hk(p)
            if K and not hk(o):
                for f, h in K: key(o, f, hide=h)
                n_ += 1; print("HK", o.name, p.name, K[:3]); break
            p = p.parent
    json.dump(T, open("times_tour.json", "w")); sky(40, -58, 3.7, .17)
    cuts([(80.3, [(80.3, (-2.0, -7.8, 5.7), (.25, 3.2, -.7), 25), (81.6, (-1.2, -5.8, 7.6), (.1, 3.6, -1.9), 25), (82.5, (.2, -3.4, 7.6), (.2, 3.0, -2.5), 26), (83.4, (1.9, -3.2, 5.0), (1.3, -.8, -2.2), 24), (85.2, (1.7, -2.35, 3.1), (.8, -.85, -2.4), 22), (87.0, (1.25, -1.5, .3), (.0, -.6, -2.5), 20), (87.9, (1.0, -1.22, -1.12), (-.04, -.30, -2.35), 19), (89.35, (1.0, -1.18, -1.06), (.0, -.28, -2.35), 19),
                  (89.95, (.35, -.55, .65), (-2.2, 1.1, -2.3), 20), (90.5, (.36, .98, -.80), (-3.2, 1.45, -2.5), 20), (91.0, (-.52, 1.16, -1.60), (-3.4, 1.5, -2.55), 20), (91.6, (-.98, 1.22, -1.68), (-3.4, 1.65, -2.65), 21), (92.6, (-1.15, 1.15, -1.75), (-3.0, 1.70, -2.85), 23), (93.3, (-1.25, 1.25, -1.75), (-3.2, .75, -2.95), 22), (94.8, (-1.55, 1.15, -2.0), (-3.2, .62, -3.0), 24),
                  (95.5, (-.3, .95, -.45), (2.4, 1.4, -2.2), 20), (96.2, (.35, 1.3, -1.25), (3.55, 1.42, -2.45), 20), (98.7, (1.2, 1.38, -1.85), (3.6, 1.42, -2.4), 23), (99.75, (.95, 1.65, -1.6), (3.6, 1.55, -2.4), 22),
                  (100.03, (1.02, 2.0, -.92), (2.6, 2.4, -2.3), 21), (100.35, (.2, 3.2, -.45), (-2.4, 4.2, -2.3), 20), (100.95, (-.3, 4.3, -1.3), (-3.5, 4.4, -2.42), 20), (103.6, (-1.3, 4.42, -1.9), (-3.6, 4.42, -2.3), 23), (105.3, (-1.0, 4.15, -1.6), (-3.6, 4.5, -2.3), 22),
                  (105.57, (-1.03, 4.12, -.98), (-2.4, 4.5, -2.25), 21), (106.0, (.1, 4.0, -.55), (2.5, 4.6, -2.1), 20), (106.38, (.97, 3.72, -.86), (2.85, 4.7, -2.2), 20), (106.7, (1.04, 3.55, -1.35), (3.0, 4.8, -2.3), 20), (108.7, (1.62, 3.5, -1.85), (3.0, 4.5, -2.2), 24), (110.2, (1.3, 3.35, -1.6), (3.0, 4.75, -2.2), 21),
                  (110.8, (.1, 5.5, -.5), (-2.3, 7.4, -2.3), 20), (111.4, (-1.0, 6.65, -1.25), (-3.1, 7.7, -2.45), 19), (113.0, (-1.25, 6.55, -1.5), (-3.0, 7.7, -2.45), 20),
                  (113.27, (-1.05, 6.72, -1.02), (-1.6, 7.6, -2.4), 20), (113.6, (.2, 7.1, -.65), (2.6, 7.4, -2.3), 20), (113.92, (.95, 7.05, -.98), (3.1, 7.43, -2.38), 20), (114.2, (1.12, 7.0, -1.5), (3.4, 7.45, -2.42), 20), (116.1, (1.75, 7.15, -1.95), (3.4, 7.35, -2.38), 24), (117.2, (1.6, 7.2, -1.85), (3.4, 7.35, -2.38), 23)]),
          (117.2, [(117.2, (0, 1.35, -2.05), (0, -.4, -2.32), 19), (118.72, (0, 2.6, -2.1), (0, -.4, -2.30), 20)]),
          (118.72, [(118.72, (0, 4.4, -2.2), (0, 8.4, -2.1), 20), (120.5, (0, 6.5, -2.45), (0, 8.4, -1.85), 19), (121.6, (0, 6.8, -2.5), (0, 8.4, -1.75), 19), (122.25, (0, 7.75, -2.45), (0, 8.36, -.6), 19), (122.75, (0, 8.24, -1.6), (0, 8.36, .8), 20), (123.2, (0, 8.27, -.2), (0, 8.95, 2.2), 21), (123.74, (0, 7.6, 1.0), (0, 13., 1.9), 22)])], f0, f1); linear()
a_, b_ = ROW[1]
PTS = dict(wc=(XW - .5, 1.4, Z_FL + 1.93), fc=(-XW + .5, 4.4, Z_FL + 2.0), ac=(XW - .62, 4.4, Z_FL + 1.75), st=(-.2, -.9, -1.3), bd=(-XW + .4, 7.4, Z_FL + 2.0), rd=(XW - .3, 7.35, Z_FL + 1.75), ws=(-2.9, 1.7, Z_FL + 1.75), tl=(-3.15, .55, Z_FL + .75), x0=(-.29, 8.1, Z_CEIL - .02), x1=(.29, 8.1, Z_CEIL - .02))
