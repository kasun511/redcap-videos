# sh2.py: 3.75 to 13.0 s. dig, gravel, floor, walls, roof, soil
from shel import *
from yard import yard
A, B = 18.30, 71.10; EXP = .42
def pitd(x, y):
    dx = max(-4.15 - x, x - 5.3, 0); dy = max(-2.1 - y, y - 9.35, 0); d = math.hypot(dx, dy); return max(0, 3.83 * (1 - d / 2.9)) ** 1.0 * (1 + .05 * noise.noise(Vector((x, y, 0)) * .8)) + (noise.noise(Vector((x * 1.7, y * 1.7, 3))) * .06 if d < 2.6 else 0) if d < 2.9 else 0
def stw(x, y): return 3.9 if (-1.1 < x < 5.15 and -1.9 < y < -.2) else 0
def excavator(K, drive=None):
    """tracked digger. K: (t, reach x, height z, side y, bucket angle)"""
    X0, Y0 = -11.0, 3.6; bm = bmesh.new()
    for s in (-1, 1): box(bm, -2.1, 2.1, s * 1.25 - .32, s * 1.25 + .32, .12, .88); [cyl(bm, (sx, s * 1.25 - .32, .5), (sx, s * 1.25 + .32, .5), .42, 28) for sx in (-2.0, 2.0)]; [box(bm, -2.1 + i * .21, -2.0 + i * .21, s * 1.25 - .36, s * 1.25 + .36, z, z + .07) for i in range(21) for z in (.03, .90)]
    box(bm, -1.1, 1.1, -1.0, 1.0, .4, .8); cyl(bm, (0, 0, .7), (0, 0, 1.08), .75, 36); fin(bm, "tracks", M.blk, .02, (X0, Y0, 0)); up = bpy.data.objects.new("up", None); link(up); up.location = (X0, Y0, 1.08)
    def part(f, m, bev, par=up, loc=(0, 0, 0)): b = bmesh.new(); f(b); o = fin(b, "ex", m, bev, loc); o.parent = par; return o
    part(lambda b: [box(b, -2.3, 1.5, -1.35, 1.35, 0, .28), box(b, -2.3, .2, -1.35, 1.35, .28, 1.30), box(b, -2.62, -2.0, -1.33, 1.33, .1, 1.18)], M.yel, .07); part(lambda b: box(b, .22, 1.62, .42, 1.36, .28, 1.95), M.yel, .08); part(lambda b: [box(b, 1.56, 1.65, .52, 1.26, .85, 1.82), box(b, .45, 1.45, 1.33, 1.385, .85, 1.80), box(b, .45, 1.45, .395, .45, .85, 1.80)], M.glass, .02); part(lambda b: [cyl(b, (-1.6, -.7, 1.3), (-1.6, -.7, 1.85), .07), box(b, -1.9, -.4, -1.36, -1.30, .45, 1.1)], M.blk, .01)
    P = Vector((1.1, -.1, .45)); L1, L2 = 6.3, 3.9
    def beam(b, L, h0, h1, h2, w):                 # box girder, thick in the middle
        v = [(0, -h0), (L * .42, -h1 * .35), (L, -h2), (L, h2), (L * .42, h1), (0, h0)]; a = [b.verts.new((x, -w, z)) for x, z in v]; c = [b.verts.new((x, w, z)) for x, z in v]; b.faces.new(a); b.faces.new(c[::-1]); [b.faces.new((a[i], c[i], c[(i + 1) % 6], a[(i + 1) % 6])) for i in range(6)]
    bo = part(lambda b: (beam(b, L1, .22, .78, .17, .20), bmesh.ops.recalc_face_normals(b, faces=b.faces[:])), M.yel, .03, up, P); stk = part(lambda b: ([box(b, -.75, L2, -.16, .16, -.19, .19)], cyl(b, (0, -.27, 0), (0, .27, 0), .13)), M.yel, .04, bo, (L1, 0, 0))
    def bk(b):
        n = 9; R = .82; pts = [(math.cos(k) * R * .95 + .15, math.sin(k) * R - .15) for k in np.linspace(math.radians(95), math.radians(-105), n)]; W = .72; a = [b.verts.new((x, -W, z)) for x, z in pts]; c = [b.verts.new((x, W, z)) for x, z in pts]; [b.faces.new((a[i], c[i], c[i + 1], a[i + 1])) for i in range(n - 1)]; b.faces.new(a); b.faces.new(c[::-1])
    bu = part(bk, M.dsteel, 0, stk, (L2, 0, 0)); bu.modifiers.new("s", "SOLIDIFY").thickness = .05; part(lambda b: [box(b, -.36, .02, y - .05, y + .05, -1.03, -.93) for y in np.linspace(-.62, .62, 5)], M.steel, .01, bu)
    cy = [part(lambda b: cyl(b, (0, 0, 0), (1.9, 0, 0), .10), M.yel, .004), part(lambda b: cyl(b, (0, 0, 0), (1.9, 0, 0), .055), M.steel, 0)]; load = part(lambda b: bmesh.ops.create_icosphere(b, subdivisions=4, radius=.68), M.soil, 0, bu, (.12, 0, -.12)); load.scale = (.95, .98, .8)
    for v in load.data.vertices: v.co *= 1 + .22 * noise.noise(v.co * 3)
    from scipy.interpolate import PchipInterpolator as I; fn = I([k[0] for k in K], np.array([k[1:] for k in K]), axis=0); o0 = Vector((X0, Y0, 1.08))
    for f in frames(A, B):
        t = min(max(f / FPS, K[0][0]), K[-1][0]); x, z, y, an, ld = fn(t); d = Vector((x, y, 0)) - Vector((X0, Y0, 0)); yaw = math.atan2(d.y, d.x) + .015; key(up, f, rot=(0, 0, yaw)); h = d.length - P.x; v = z - o0.z - P.z; D = min(math.hypot(h, v), L1 + L2 - .02); b0 = math.atan2(v, h); q = math.acos(max(-1, min(1, (L1 ** 2 + D * D - L2 ** 2) / (2 * L1 * D)))); b1 = b0 + q; e = Vector((math.cos(b1) * L1, math.sin(b1) * L1)); b2 = math.atan2(v - e.y, h - e.x)
        key(bo, f, rot=(0, -b1, 0)); key(stk, f, rot=(0, -(b2 - b1), 0)); key(bu, f, rot=(0, -(math.radians(an) - b2), 0)); key(load, f, sc=(.95 * max(.01, ld), .98 * max(.01, ld), .8 * max(.01, ld)))
        p0 = Vector((1.35, -.1, -.0)); p1 = P + Vector((math.cos(b1) * 2.5 - math.sin(b1) * .1, 0, math.sin(b1) * 2.5 + math.cos(b1) * -.1)); dd = p1 - p0; r = (0, -math.atan2(dd.z, dd.x), 0); key(cy[0], f, loc=p0, rot=r); key(cy[1], f, loc=p1 - dd.normalized() * 1.9, rot=r)
    
    if drive:                                      # the digger rolls in on its tracks
        tr = bpy.data.objects["tracks"]
        for f in frames(A, B): t = f / FPS; dx = -17 * (1 - ease((t - drive[0]) / (drive[1] - drive[0]))) - 16 * ease((t - drive[2]) / 2.2); key(tr, f, loc=(X0 + dx, Y0, 0)); key(up, f, loc=(X0 + dx, Y0, 1.08))
    return X0, Y0
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); r = random.Random(5); My = lambda y: ease((y - 1.8) / 3.6); T = {}
    ter, ks = terrain([lambda x, y: pitd(x, y) * (1 - My(y)), lambda x, y: pitd(x, y) * My(y), stw], col=ground_m())
    fs, fe = 67.55, 70.0; fill = lambda t: 1 - ease((t - fs) / (fe - fs)); SC = [24.75, 25.95, 27.15, 28.35]
    for f in range(f0, f1 + 1):
        t = f / FPS; e = [ease((t - q + .05) / .6) for q in SC]; a = .5 * e[0] + .5 * e[1]; b = .5 * e[2] + .5 * e[3]; k = fill(t)
        for q, v in zip(ks, (a * k, b * k, 1 - k)): q.value = v; q.keyframe_insert("value", frame=f)
    # the place is marked: four stakes and a string
    st_ = [(-4.1, -2.0), (5.3, -2.0), (5.3, 9.3), (-4.1, 9.3)]; 
    for i, (x, y) in enumerate(st_):
        t = 19.55 + .28 * i; bm = bmesh.new(); cyl(bm, (0, 0, -.35), (0, 0, .55), .03, 10, r2=.035); o = fin(bm, "stake", M.wood, 0, (x, y, 0)); o["dest"] = [x, y, 0]; o["top"] = .5; o["sx"] = o["sy"] = .1; arrive(o, t, (0, 0, 1.5), .25, rig=False); key(o, int(24.55 * FPS), hide=True)
        x2, y2 = st_[(i + 1) % 4]; d = Vector((x2 - x, y2 - y, 0)); bm = bmesh.new(); cyl(bm, (0, 0, 0), (0, 0, 1), .011, 8); s = fin(bm, "string", M.yel, 0, (x, y, .45)); s.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); key(s, f0, hide=True); key(s, int((t + .3) * FPS), hide=False); [key(s, f, sc=(1, 1, max(.001, d.length * ease((f / FPS - t - .3) / .5)))) for f in frames(t + .25, t + .9)]; key(s, int(24.55 * FPS), hide=True)
    def dig(t0, y): return [(t0 - .34, .9, 1.4, y, -70, 0), (t0, 2.4, -1.4, y, -95, 0), (t0 + .38, -1.8, -3.2, y, -170, .7), (t0 + .60, -5.0, .9, y - .6, -205, 1), (t0 + .80, -8.8, 2.9, -3.4, -215, 1), (t0 + .90, -10.6, 2.9, -4.6, -120, .0)]
    K = [(18.2, -3.0, 2.6, 3.4, -140, 0), (23.6, -2.0, 2.4, 2.6, -120, 0)] + dig(SC[0], 1.2) + dig(SC[1], 3.0) + dig(SC[2], 5.0) + dig(SC[3], 6.6) + [(30.4, -8.5, 3.6, -3.0, -150, 0), (71.2, -5.4, 3.7, -.9, -150, 0)]; K = [k for i, k in enumerate(K) if i == 0 or k[0] > K[i - 1][0] + .01]; excavator(K, (20.6, 23.5, 30.5))
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=70, y_segments=70, size=1)
    for v in bm.verts: d = v.co.length; v.co.z = max(-.05, (1 - d) * .8 + noise.noise(v.co * 4) * .12 * (d < 1)) if d < 1.2 else -.05
    heap = fin(bm, "heap", M.soil, 0, (-11.4, -5.4, 0))
    for f in frames(A, B): t = f / FPS; g = .001 + .27 * sum(ease((t - q - .80) / .25) for q in SC); g *= 1 - .985 * ease((t - fs) / (fe - fs - .3)); key(heap, f, sc=(2.5 * g ** .4, 2.5 * g ** .4, 2.2 * g ** .5))
    # 2 gravel, pipe
    S = [rock(f"p{i}", 1, .9, .75, i, M.grav, cuts=2, amp=.12, chip=.2, bev=.16) for i in range(6)]; bed = boxes("bed", [(-4.0, 5.1, -1.95, 9.2, Z_GR - .1, Z_FB - .075)], gravel_m(), 0); key(bed, f0, hide=True); key(bed, int(31.95 * FPS), hide=False)
    for i in range(6500):
        u = r.random(); x, y = r.uniform(-3.95, 5.0), -1.9 + 11.0 * u; tl = 30.72 + 1.2 * (1 - u) + r.uniform(-.06, .12); k = r.uniform(.05, .10); o = obj("peb", S[i % 6], (x, y, 0)); o.scale = (k,) * 3; o.rotation_euler = (r.random() * 6, r.random() * 6, r.random() * 6); z = Z_FB - .05 - r.uniform(0, .02) - k * .3
        key(o, f0, hide=True); key(o, int((tl - .5) * FPS), hide=False); [key(o, int((tl - d) * FPS), loc=(x, y - .3 * d, z + 4.9 * (.5 ** 2 - (.5 - d) ** 2) * 2.4)) for d in (.5, .4, .3, .2, .1, 0)]
    T["pipe"] = []
    for i in range(4):
        L = 2.45; bm = bmesh.new(); cyl(bm, (-L / 2, 0, .06), (L / 2, 0, .06), .062, 26); [cyl(bm, (-L / 2 + .06 + .06 * j, 0, .06), (-L / 2 + .085 + .06 * j, 0, .06), .069, 26) for j in range(40)]; o = fin(bm, "drain", paint("drainp%d" % i, (.55, .24, .03), .5, 0, .15), 0, (-3.0 + i * 2.46, -1.95, Z_FB - .05)); o["dest"] = list(o.location); o["top"] = .13; o["sx"] = L; o["sy"] = .1; arrive(o, 32.35 + i * .33, (0, -.0, 3.0), .6); T["pipe"].append(32.35 + i * .33)
    # 3 plastic sheet: a roll that runs from back to front and leaves the sheet behind it
    m, t_, s_ = nt("sheet"); s_.inputs["Base Color"].default_value = (.05, .10, .16, 1); s_.inputs["Roughness"].default_value = .22; s_.inputs["Coat Weight"].default_value = .4; n = 90; ys, ye = 9.05, -1.80; me = bpy.data.meshes.new("sheet"); vs = [(-3.92 + 8.98 * i / (n - 1), ys + (ye - ys) * j / (n - 1), Z_FB + .012 + .014 * noise.noise(Vector((i * .22, j * .5, 0))) + .012 * noise.noise(Vector((i * .9, j * .3, 3)))) for i in range(n) for j in range(n)]
    me.from_pydata(vs, [], [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n - 1) for j in range(n - 1)]); me.materials.append(m); me.shade_smooth(); sh = obj("sheet", me, (0, 0, 0)); sh.location = (0, ys, 0); sh.data.transform(Matrix.Translation((0, -ys, 0))); bm = bmesh.new(); cyl(bm, (-3.95, 0, 0), (5.1, 0, 0), 1, 40); ro = fin(bm, "roll", m, 0); a_, b_ = 39.45, 41.35; T["sheet"] = [a_, b_]
    key(sh, f0, hide=True); key(sh, int(a_ * FPS), hide=False); key(ro, f0, hide=True); key(ro, int((a_ - .55) * FPS), hide=False); key(ro, int((b_ + .02) * FPS), hide=True)
    for f in frames(a_ - .6, b_ + .1): t = f / FPS; u = ease((t - a_) / (b_ - a_)); key(sh, f, sc=(1, max(.001, u), 1)); R = .05 + .15 * math.sqrt(1 - u); dz = 2.6 * (1 - eo((t - a_ + .55) / .5)) if t < a_ - .05 else 0; key(ro, f, loc=(0, ys + (ye - ys) * u, Z_FB + .01 + R + dz), rot=((ys - ye) * u / .15, 0, 0), sc=(1, R, R))
    # 4 steel bars: one by one, two directions, lying on small blocks
    rust = paint("rust", (.20, .095, .05), .6, .6, .45, 30.); T["bars"] = []; bm = bmesh.new(); cyl(bm, (-4.35, 0, 0), (4.35, 0, 0), .0115, 10); bx = fin(bm, "bx", rust, 0).data; bm = bmesh.new(); cyl(bm, (0, -5.32, 0), (0, 5.32, 0), .0115, 10); by = fin(bm, "by", rust, 0).data; [bpy.data.objects.remove(o) for o in [q for q in bpy.data.objects if q.name in ("bx", "by")]]
    for i in range(36):
        t = 43.10 + i * .021; o = obj("bar", bx, (.57, -1.6 + i * .30, Z_FB + .072)); o["dest"] = list(o.location); o["top"] = .02; o["sx"] = o["sy"] = 1; arrive(o, t, (-3.0, 0, 1.6), .35, rig=False); T["bars"].append(t)
    for i in range(30):
        t = 43.78 + i * .021; o = obj("bar", by, (-3.72 + i * .30, 3.62, Z_FB + .097)); o["dest"] = list(o.location); o["top"] = .02; o["sx"] = o["sy"] = 1; arrive(o, t, (0, -3.0, 1.6), .35, rig=False); T["bars"].append(t)
    # 5 the floor is poured: a wet front runs from the back to the front
    wet = concrete("wetcon", (.30, .29, .27)); wet.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .34; nx, ny = 70, 110; X = np.linspace(-3.86, 5.02, nx); Y = np.linspace(9.06, -1.76, ny); p0, p1 = 45.05, 47.25; T["pour"] = [p0, p1]; me = bpy.data.meshes.new("pour"); co = lambda u: [(x, y, Z_FB + .20 * ease(((9.06 - y) * -1 + u * 12.6 + noise.noise(Vector((x * .9, u * 3, 0))) * .9 - .4 + .04 * x) / 1.5) * (0 if i in (0, nx - 1) or j in (0, ny - 1) else 1) + .006 * noise.noise(Vector((x * 5, y * 5, u * 2))) * (0 < u < 1) - .002) for i, x in enumerate(X) for j, y in enumerate(Y)]
    me.from_pydata(co(0), [], [(i * ny + j, i * ny + j + 1, (i + 1) * ny + j + 1, (i + 1) * ny + j) for i in range(nx - 1) for j in range(ny - 1)]); me.materials.append(wet); me.shade_smooth(); po = obj("pour", me); po.shape_key_add(name="b"); KK = 23
    for q in range(1, KK + 1):
        kb = po.shape_key_add(name=f"k{q}"); kb.data.foreach_set("co", np.array(co(q / KK), "f4").ravel())
        for f, v in ((f0, 0.), (int((p0 + (p1 - p0) * (q - 1) / KK) * FPS), 0.), (int((p0 + (p1 - p0) * q / KK) * FPS), 1.)) + (((int((p0 + (p1 - p0) * (q + 1) / KK) * FPS), 0.),) if q < KK else ()): kb.value = v; kb.keyframe_insert("value", frame=f)
    key(po, f0, hide=True); key(po, int((p0 - .02) * FPS), hide=False); bm = bmesh.new(); cyl(bm, (0, 0, .55), (0, 0, 2.0), .085, 24); cyl(bm, (0, 0, 2.0), (0, -1.2, 5.2), .085, 24); hose = fin(bm, "hose", M.blk, .0); bm = bmesh.new(); cyl(bm, (0, 0, -.30), (0, 0, .58), .062, 18, r2=.075); jet = fin(bm, "jet", wet, 0)
    for o in (hose, jet): key(o, f0, hide=True); key(o, int((p0 - (.7 if o is hose else .05)) * FPS), hide=False); key(o, int((p1 + (.35 if o is hose else -.05)) * FPS), hide=True)
    for f in frames(p0 - .8, p1 + .5): t = f / FPS; u = (t - p0) / (p1 - p0); u = max(0, min(1, u)); p = Vector((.6 + 3.3 * math.sin(t * 5.2), 8.4 - 9.6 * u, Z_FB + .30 + 2.2 * (1 - ease((t - p0 + .75) / .6)) + 2.6 * ease((t - p1 - .02) / .35))); key(hose, f, loc=p); key(jet, f, loc=p)
    dry = boxes("dry", [(-3.86, 5.02, -1.76, 9.06, Z_FB, Z_FL + .0015)], M.con, .012); key(dry, f0, hide=True); key(dry, int(47.80 * FPS), hide=False)
    G = structure(); [bpy.data.objects.remove(o) for o in G["floor"]]
    def go(L, t0, dt, dur=.8, way=(0, 0, 4.6)): return [arrive(o, t0 + i * dt, way, dur) and round(t0 + i * dt, 3) for i, o in enumerate(L)]
    ou = G["outer"]; T["outer"] = go([ou[0], ou[3], ou[1], ou[4], ou[2], ou[5], ou[6], ou[7]], 48.72, .135, .75); T["part"] = go(G["part"], 50.32, .125, .62); T["stairs"] = go([G["swall"], G["stairs"]], 52.05, .62, .8); T["roof"] = go(G["roof"], 55.0, .36, .85)
    # 10 black tar: a roller goes over the roof, the walls get their coat from the bottom up
    tar, t_, s_ = nt("tar"); s_.inputs["Base Color"].default_value = (.012, .012, .013, 1); nn = N(t_, "ShaderNodeTexNoise", Scale=26., Detail=8.); t_.links.new(N(t_, "ShaderNodeTexCoord").outputs["Object"], nn.inputs[0]); t_.links.new(ramp(t_, nn.outputs[0], [(.35, (.24,) * 3), (.65, (.5,) * 3)]), s_.inputs["Roughness"]); bp = N(t_, "ShaderNodeBump", Strength=.35, Distance=.01); t_.links.new(nn.outputs[0], bp.inputs["Height"]); t_.links.new(bp.outputs[0], s_.inputs["Normal"]); XO = XW + .25; T["tar"] = [57.95, 60.6]
    def coat(b_, org, ax, ta, tb):
        bm = bmesh.new(); [box(bm, *q) for q in b_]; o = fin(bm, "tar", tar, 0, org, smooth=False); key(o, f0, hide=True); key(o, int(ta * FPS), hide=False)
        for f in frames(ta, tb + .05): u = max(.002, ease((f / FPS - ta) / (tb - ta))); key(o, f, sc=(1, u, 1) if ax == 1 else (1, 1, u))
        return o
    Ly = YE + .25 + .3; q_ = 8.38 + .3; coat([(-XO - .012, XO + .012, 0, q_ - .29, 0, .012), (-XO - .012, -.29, q_ - .29, q_ + .29, 0, .012), (.29, XO + .012, q_ - .29, q_ + .29, 0, .012), (-XO - .012, XO + .012, q_ + .29, Ly + .01, 0, .012)], (0, -.3, Z_ROOF), 1, 58.9, 60.6); H = Z_ROOF - Z_FB
    for sx in (-1, 1): coat([(sx * XO if sx > 0 else -XO - .012, XO + .012 if sx > 0 else -XO, 0, Ly, 0, H)], (0, -.3, Z_FB), 2, 57.95, 59.0)
    coat([(-XO, -.95, -.012, 0, 0, Z_ROOF - Z_FL)], (0, -.3, Z_FL), 2, 57.95, 59.0); coat([(-XO, XO, 0, .012, 0, H)], (0, YE + .25, Z_FB), 2, 57.95, 59.0); coat([(-.95 - .012, 5.0, -.012, 0, 0, 2.55)], (0, -1.75, Z_FL), 2, 58.15, 59.2)
    bm = bmesh.new(); cyl(bm, (-1.1, 0, 0), (1.1, 0, 0), .13, 40); rl = fin(bm, "roller", tar, .01); bm = bmesh.new(); cyl(bm, (-1.2, 0, 0), (1.2, 0, 0), .025); cyl(bm, (1.2, 0, 0), (1.2, -.5, .5), .02); cyl(bm, (1.2, -.5, .5), (0, -.9, .9), .02); cyl(bm, (0, -.9, .9), (0, -2.6, 2.5), .024); hd = fin(bm, "rollh", M.steel, 0)
    for o in (rl, hd): key(o, f0, hide=True); key(o, int(58.4 * FPS), hide=False); key(o, int(60.95 * FPS), hide=True)
    for f in frames(58.3, 61.0): t = f / FPS; u = ease((t - 58.9) / 1.7); p = Vector((2.6 * math.sin((t - 58.9) * 7.5) * ease((t - 58.7) / .3), -.3 + Ly * u, Z_ROOF + .145 + 2.4 * (1 - ease((t - 58.4) / .45)) + 3. * ease((t - 60.6) / .35))); key(rl, f, loc=p, rot=(-Ly * u / .13, 0, 0)); key(hd, f, loc=p)
    # 11 air pipe and the way out
    n0 = set(bpy.data.objects); exit_shaft(); sh_ = [o for o in set(bpy.data.objects) - n0]; T["shaft"] = 64.72; key_z = 64.72
    for o in sh_:
        l0 = o.location.copy(); key(o, f0, hide=True); key(o, int((key_z - .85) * FPS), hide=False)
        for f in frames(key_z - .85, key_z + .1): key(o, f, loc=l0 + Vector((0, 0, 3.6 * (1 - eo((f / FPS - key_z + .85) / .85)))))
    a, b = ROW[1]; bm = bmesh.new(); cyl(bm, (0, 0, -1.2), (0, 0, .5), .0625, 28); [cyl(bm, (math.cos(p) * -.13 + .13, 0, .5 + math.sin(p) * .13), (math.cos(q) * -.13 + .13, 0, .5 + math.sin(q) * .13), .0625, 24) for p, q in zip(np.linspace(0, math.pi, 9)[:-1], np.linspace(0, math.pi, 9)[1:])]; cyl(bm, (.26, 0, .5), (.26, 0, .36), .0625, 28, r2=.12); g = fin(bm, "goose", M.pipe, 0, (XW - .43, (a + b) / 2, 0)); g["dest"] = list(g.location); g["top"] = .6; g["sx"] = g["sy"] = .3; arrive(g, 63.75, (0, 0, 3.2), .8, rig=False); T["goose"] = 63.75; T["soil"] = [fs, fe]
    # grass
    ins = lambda x, y: pitd(x, y) > 0; meadow((-15.6, 12.6), (-17.4, 17), skip=lambda x, y: ins(x, y) or (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8), h=.10, n=260); G1 = meadow((-7.2, 8.4), (-5, 12.2), skip=lambda x, y: not ins(x, y), h=.10, n=260)
    for o in G1:                                    # the old grass goes with the first soil of its place
        y = o.location.y; key(o, f0, hide=False); key(o, int((SC[0] + .12 + (1.9 if My(y) > .5 else .0) + .25 * r.random()) * FPS), hide=True)
    G2 = meadow((-7.2, 8.4), (-5, 12.2), skip=lambda x, y: not ins(x, y) or stw(x, y) or (-1.4 < x < 5.4 and -2.2 < y < .1) or math.hypot(x, y - 8.38) < .55, h=.10, n=260)
    for o in G2: tg = 69.75 + .45 * r.random() + .02 * abs(o.location.y - 2); key(o, f0, hide=True); key(o, int(tg * FPS), hide=False); [key(o, int((tg + d) * FPS), sc=(1, 1, max(.02, eo(d / .5)))) for d in (0, .1, .2, .3, .4, .5)]
    json.dump(T, open("times_build.json", "w")); sky(42, -58, 4.4, .19); yard(.10)
    cuts([(18.3, [(18.3, (-7.5, -15, 1.3), (0, 3, .3), 26), (20.2, (-3., -14.5, 3.2), (0, 3, .0), 26), (23.35, (4.5, -13.0, 6.6), (-2.0, 2.8, .0), 25)]),
          (23.35, [(23.35, (8.2, -11.6, 7.2), (-3.2, 2.8, -.2), 25), (29.5, (5.4, -9.6, 7.0), (-1.4, 2.9, -1.8), 25)]),
          (29.5, [(29.5, (5.6, -7.2, 4.2), (.2, 2.4, -3.2), 24), (31.9, (4.6, -6.0, 2.4), (.3, 1.2, -3.5), 24), (34.95, (2.6, -4.9, .4), (.4, -1.4, -3.45), 26)]),
          (34.95, [(34.95, (0, -9, 5), (0, 3, -3), 25), (38.35, (0, -9, 5), (0, 3, -3), 25)]),
          (38.35, [(38.35, (7.4, -5.6, 3.6), (.6, 4.2, -3.3), 24), (42.35, (5.4, -6.6, 3.2), (.6, 2.6, -3.4), 25)]),
          (42.35, [(42.35, (4.4, -3.9, -1.2), (.4, 2.2, -3.5), 23), (44.15, (2.6, -3.7, -1.35), (.2, 2.4, -3.5), 23)]),
          (44.15, [(44.15, (6.2, -6.0, 3.9), (.5, 4.6, -3.2), 24), (47.75, (3.2, -6.9, 3.6), (.5, 2.4, -3.3), 24)]),
          (47.75, [(47.75, (7.2, -8.4, 5.6), (.4, 3.4, -2.6), 24), (50.6, (2.6, -9.0, 5.4), (.4, 3.2, -2.5), 24), (53.7, (-1.6, -7.4, 5.2), (1.3, 1.6, -2.4), 24)]),
          (53.7, [(53.7, (-6.2, -6.4, 4.4), (0, 3.6, -1.4), 24), (57.05, (-6.6, -3.6, 3.6), (0, 4.0, -1.2), 24)]),
          (57.05, [(57.05, (-6.4, -6.2, 1.5), (-.4, 2.6, -1.9), 24), (59.2, (-6.6, -4.4, 2.2), (-.2, 2.8, -1.5), 24), (61.95, (-5.4, -4.6, 3.8), (0, 4.2, -1.2), 24)]),
          (61.95, [(61.95, (.6, -1.8, 1.6), (2.4, 4.8, -.4), 25), (63.7, (1.0, -.8, 1.3), (2.7, 4.8, -.4), 25), (64.9, (1.6, 2.4, 1.3), (.1, 8.3, -.4), 26), (66.2, (1.3, 3.0, 1.1), (.05, 8.35, -.3), 27)]),
          (66.2, [(66.2, (-5.6, -8.6, 4.6), (.2, 3.0, -1.2), 25), (69.2, (-3.4, -8.6, 4.9), (.2, 3.2, -.9), 25), (71.1, (-2.0, -7.8, 5.6), (.25, 3.2, -.8), 25)])], f0, f1); linear()
PTS = dict(d0=(5.3, -2.1, 0), d1=(5.3, -2.1, Z_GR), g0=(-1.4, -1.75, Z_GR), g1=(-1.4, -1.75, Z_FB), f1=(-1.4, -1.75, Z_FL), w0=(-2.5, -.32, Z_FL), w1=(-2.5, -.32, Z_CEIL), q0=(-3.86, -.3, Z_CEIL), q1=(-3.86, -.3, Z_ROOF), t0=(-2.4, -.32, Z_ROOF), t1=(-2.4, -.32, 0), gp=(3.2, 4.4, .85), sp=(0, 8.38, .5))
