# sh2.py: 3.75 to 13.0 s. dig, gravel, floor, walls, roof, soil
from shel import *
A, B = 3.75, 13.0
def pitd(x, y):
    dx = max(-4.15 - x, x - 5.3, 0); dy = max(-2.1 - y, y - 9.35, 0); d = math.hypot(dx, dy); return max(0, 3.83 * (1 - d / 2.9)) ** 1.0 * (1 + .05 * noise.noise(Vector((x, y, 0)) * .8)) + (noise.noise(Vector((x * 1.7, y * 1.7, 3))) * .06 if d < 2.6 else 0) if d < 2.9 else 0
def stw(x, y): return 3.9 if (-1.1 < x < 5.15 and -1.9 < y < -.2) else 0
def excavator(K):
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
    return X0, Y0
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); r = random.Random(5); M_ = lambda y: ease((y - 1.8) / 3.6)
    ter, ks = terrain([lambda x, y: pitd(x, y) * (1 - M_(y)), lambda x, y: pitd(x, y) * M_(y), stw], col=ground_m())
    fill = lambda t: 1 - ease((t - 10.72) / 1.55)
    for f in range(f0, f1 + 1):
        t = f / FPS; a = (.42 * ease((t - 4.55) / .5) + .58 * ease((t - 5.45) / .5)); b = (.5 * ease((t - 6.0) / .45) + .5 * ease((t - 6.7) / .45)); k = fill(t)
        for q, v in zip(ks, (a * k, b * k, 1 - k)): q.value = v; q.keyframe_insert("value", frame=f)
    dig = lambda t0, y: [(t0 - .30, .8, 1.0, y, -70, 0), (t0, 2.4, -2.0, y, -95, 0), (t0 + .30, -1.8, -3.3, y, -170, .7), (t0 + .52, -5.0, .8, y, -205, 1), (t0 + .72, -6.6, 2.6, y - 6.5, -215, 1), (t0 + .82, -6.7, 2.7, y - 7., -120, .0)]
    K = [(3.7, 1.5, 1.5, 1.6, -75, 0)] + dig(4.70, 1.4)[1:] + dig(5.72, 2.4)[1:] + dig(6.72, 6.2)[1:] + [(8.0, -5.5, 3.6, -1.5, -150, 0), (13.2, -5.4, 3.7, -1.2, -150, 0)]; K = [K[0]] + [k for i, k in enumerate(K[1:]) if k[0] > K[i][0] + .01]; X0, Y0 = excavator(K)
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=70, y_segments=70, size=1)
    for v in bm.verts: d = v.co.length; v.co.z = max(-.05, (1 - d) * .8 + noise.noise(v.co * 4) * .12 * (d < 1)) if d < 1.2 else -.05
    heap = fin(bm, "heap", M.soil, 0, (-6.9, -4.6, 0))
    for f in frames(A, B): t = f / FPS; g = .02 + .4 * ease((t - 5.4) / .25) + .3 * ease((t - 6.42) / .25) + .28 * ease((t - 7.42) / .25); g *= 1 - .97 * ease((t - 10.8) / 1.5); key(heap, f, sc=(2.3 * g ** .4, 2.3 * g ** .4, 2.1 * g ** .5))
    # gravel
    S = [rock(f"p{i}", 1, .9, .75, i, M.grav, cuts=2, amp=.12, chip=.2, bev=.16) for i in range(6)]; bed = boxes("bed", [(-4.0, 5.1, -1.95, 9.2, Z_GR - .1, Z_FB - .035)], M.grav, 0); key(bed, f0, hide=True); key(bed, int(8.02 * FPS), hide=False)
    for i in range(2600):
        u = r.random(); x, y = r.uniform(-3.95, 5.0), -1.9 + 11.0 * u; tl = 7.50 + .62 * u + r.uniform(-.05, .10); k = r.uniform(.05, .10); o = obj("peb", S[i % 6], (x, y, 0)); o.scale = (k,) * 3; o.rotation_euler = (r.random() * 6, r.random() * 6, r.random() * 6); z = Z_FB - .05 - r.uniform(0, .02) - k * .3
        key(o, f0, hide=True); key(o, int((tl - .5) * FPS), hide=False); [key(o, int((tl - d) * FPS), loc=(x, y - .3 * d, z + 4.9 * (.5 ** 2 - (.5 - d) ** 2) * 2.4)) for d in (.5, .4, .3, .2, .1, 0)]
    G = structure(); T = {}
    def go(L, t0, dt, dur=.8, way=(0, 0, 5.2)): return [arrive(o, t0 + i * dt, way, dur) and round(t0 + i * dt, 3) for i, o in enumerate(L)]
    T["floor"] = go(G["floor"], 8.30, .075, .55); T["outer"] = go(G["outer"], 8.98, .085, .62); T["part"] = go(G["part"], 9.42, .055, .55); T["stairs"] = go([G["swall"], G["stairs"]], 9.62, .12, .6); T["roof"] = go(G["roof"], 10.12, .085, .55)
    json.dump(T, open("times2.json", "w")); exit_shaft(); [key(o, f0, hide=True) or key(o, int(10.6 * FPS), hide=False) for o in bpy.data.objects if o.name.split(".")[0] in ("shaft", "lid", "ladder")]
    a, b = ROW[1]; bm = bmesh.new(); cyl(bm, (0, 0, -1.2), (0, 0, .5), .0625, 28); [cyl(bm, (math.cos(p) * -.13 + .13, 0, .5 + math.sin(p) * .13), (math.cos(q) * -.13 + .13, 0, .5 + math.sin(q) * .13), .0625, 24) for p, q in zip(np.linspace(0, math.pi, 9)[:-1], np.linspace(0, math.pi, 9)[1:])]; cyl(bm, (.26, 0, .5), (.26, 0, .36), .0625, 28, r2=.12); g = fin(bm, "goose", M.pipe, 0, (XW - .43, (a + b) / 2, 0)); g["dest"] = list(g.location); g["top"] = .6; g["sx"] = g["sy"] = .3; arrive(g, 10.85, (0, 0, 3.), .5, rig=False)
    # grass grows back
    ins = lambda x, y: pitd(x, y) > 0; keep = meadow((-13, 13), (-11, 20), skip=lambda x, y: ins(x, y) or (abs(x + 11) < 3 and abs(y - 3.6) < 2.2) or math.hypot(x + 6.9, y + 4.6) < 2.1, h=.13, n=260); back_ = meadow((-7.2, 8.4), (-5, 12.2), skip=lambda x, y: not ins(x, y) or stw(x, y) or (-1.4 < x < 5.4 and -2.2 < y < .1) or math.hypot(x, y - 8.38) < .55, h=.12, n=260)
    for o in back_:
        tg = 12.12 + .4 * r.random() + .02 * abs(o.location.y - 2); key(o, f0, hide=True); key(o, int(tg * FPS), hide=False); [key(o, int((tg + d) * FPS), sc=(1, 1, max(.02, eo(d / .5)))) for d in (0, .1, .2, .3, .4, .5)]
    sky(40, -58, 3.6, .17)
    camera([(3.7, (8.6, -11.5, 7.4), (-3.0, 2.8, -.4), 25), (5.2, (7.2, -11.2, 7.4), (-2.8, 2.6, -.9), 25), (7.2, (5.8, -9.6, 7.2), (-1.4, 2.9, -1.9), 25), (8.6, (4.6, -7.2, 5.6), (.1, 3.2, -3.0), 25), (10.0, (.6, -8.2, 5.4), (.2, 3.4, -2.3), 25), (11.4, (-3.6, -8.4, 4.8), (.2, 3.2, -1.0), 25), (13.0, (-2.4, -7.6, 5.6), (.25, 3.1, -.9), 25)], f0, f1); linear()
PTS = dict(d0=(5.3, -2.1, 0), d1=(5.3, -2.1, Z_GR), g0=(1.6, -1.75, Z_GR), g1=(1.6, -1.75, Z_FB), f1=(1.6, -1.75, Z_FL), w0=(-2.5, -.32, Z_FL), w1=(-2.5, -.32, Z_CEIL), r1=(-3.85, -.3, Z_ROOF), e1=(-3.85, -.3, 0), q0=(-2.2, -.32, Z_CEIL), q1=(-2.2, -.32, Z_ROOF), t1=(-2.2, -.32, 0))
