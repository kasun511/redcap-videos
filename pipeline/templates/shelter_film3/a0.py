# a0: 0 to 6.35. night. the work lamps die and the hole fills with water
from mod import *
A, B = 0., 6.36; EXP = 1.15
def pitd(x, y):
    dx = max(-4.15 - x, x - 5.3, 0); dy = max(-2.1 - y, y - 9.35, 0); d = math.hypot(dx, dy); return max(0, 3.83 * (1 - d / 2.9)) * (1 + .05 * noise.noise(Vector((x, y, 0)) * .8)) + (noise.noise(Vector((x * 1.7, y * 1.7, 3))) * .06 if d < 2.6 else 0) if d < 2.9 else 0
def mast(x, y, to, off):
    """tripod with two floodlights"""
    e = emp("mast", (x, y, 0)); a = math.atan2(to[1] - y, to[0] - x); e.rotation_euler = (0, 0, a); add(lambda b: [cyl(b, (0, 0, .5), (0, 0, 2.35), .022, 16), cyl(b, (0, 0, 1.2), (0, 0, 1.3), .034, 16)] + [cyl(b, (0, 0, 1.0), (.62 * math.cos(k), .62 * math.sin(k), 0), .016, 12) for k in (.6, 2.7, 4.8)] + [cyl(b, (0, -.42, 2.35), (0, .42, 2.35), .018, 12)], "tri", M.yel, 0, par=e); g = glow("fl%d" % int(x * 10 + 99), (1., .88, .68), 40.)
    for s in (-1, 1):
        h = emp("h", (0, s * .30, 2.42), e); h.rotation_euler = (0, math.radians(32), 0); add(lambda b: [box(b, -.06, .05, -.17, .17, -.12, .12)] + [box(b, -.10, -.06, -.15 + .05 * i, -.14 + .05 * i, -.10, .10) for i in range(7)], "fb", M.dsteel, .008, par=h); add(lambda b: box(b, .045, .056, -.15, .15, -.10, .10), "fg", g, .002, par=h)
    l = bpy.data.lights.new("sp", "SPOT"); l.color = (1., .84, .62); l.spot_size = 1.9; l.spot_blend = .6; l.shadow_soft_size = .15; o = link(bpy.data.objects.new("sp", l)); o.location = Vector((x, y, 2.45)) + (Vector(to) - Vector((x, y, 2.45))).normalized() * .15; o.rotation_euler = (Vector(to) - o.location).to_track_quat("-Z", "Y").to_euler()
    K = [(0, 1), (off, 1), (off + .05, .15), (off + .11, .75), (off + .18, .0), (B, 0)]; fade(l, [(t, 1500 * k) for t, k in K]); keyv(em(g), [(t, 40 * k) for t, k in K]); return e
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); bounce(); ter, ks = terrain([pitd], col=ground_m()); ks[0].value = 1.; r = random.Random(3)
    meadow((-13, 12.6), (-9, 17), skip=lambda x, y: pitd(x, y) > 0 or (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8), h=.10, n=300); yard(1.); sk = evening(1.5); keyv(sk, [(0, 1.5), (B, 1.5)])
    for m in bpy.data.materials:                       # the whole street goes dark
        if m.name.endswith("_w"): e0 = em(m).default_value; keyv(em(m), [(0, e0), (2.02, e0), (2.06, .2 * e0), (2.12, .7 * e0), (2.2, 0), (B, 0)])
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.name.startswith("door"): fade(o.data, [(0, o.data.energy), (2.02, o.data.energy), (2.12, 0), (B, 0)])
    mast(6.9, -4.4, (1.5, 3.6, -3.6), 1.74); mast(-6.1, 10.6, (0, 4, -3.6), 1.92); mo = bpy.data.lights.new("moon", "SUN"); mo.energy = 3.4; mo.color = (.55, .70, 1.); mo.angle = .02; q = link(bpy.data.objects.new("moon", mo)); q.rotation_euler = Vector((-.45, .75, .62)).to_track_quat("Z", "Y").to_euler()
    wl = lambda t: -3.72 + 1.22 * ease(t / 6.6) ** .9; me = bpy.data.meshes.new("w"); me.from_pydata([(-9, -6.5, 0), (10, -6.5, 0), (10, 14, 0), (-9, 14, 0)], [], [(0, 1, 2, 3)]); me.materials.append(waterm(st=.30, sc=1.7, sp=.8)); w = obj("wat", me); [key(w, f, loc=(0, 0, wl(f / FPS))) for f in range(f0, f1 + 1, 2)]
    # the pump that has no power: yellow body, hose up the slope, red light goes out
    P = emp("pump", (2.4, .1, -3.80)); add(lambda b: [cyl(b, (0, 0, .10), (0, 0, .95), .24, 40), cyl(b, (0, 0, .95), (0, 0, 1.03), .20, 40), cyl(b, (0, 0, 0), (0, 0, .10), .30, 40), cyl(b, (.20, 0, .3), (.42, 0, .3), .07, 20)], "pb", M.yel, .012, par=P); add(lambda b: [cyl(b, (0, 0, .02 + .012), (0, 0, .09), .305, 40)] + [box(b, -.255, .255, -.012, .012, .3 + .1 * i, .33 + .1 * i) for i in range(5)], "pg", M.dsteel, 0, par=P); add(lambda b: tube(b, [(-.12, 0, 1.03), (-.10, 0, 1.17), (.10, 0, 1.17), (.12, 0, 1.03)], .018), "ph", M.steel, 0, par=P); rl = glow("prun", (.15, 1., .3), 14.); keyv(em(rl), [(0, 14), (1.74, 14), (1.8, 0), (B, 0)]); add(lambda b: bmesh.ops.create_uvsphere(b, u_segments=16, v_segments=10, radius=.035, matrix=Matrix.Translation((.0, -.17, 1.05))), "pl", rl, 0, par=P)
    bm = bmesh.new(); at, L = along([(2.82, .1, -3.5), (3.4, -.1, -3.35), (4.4, -.6, -3.45), (5.6, -1.2, -3.0), (6.9, -1.6, -1.35), (8.0, -1.9, .10), (9.2, -2.1, .09), (10.5, -2.2, .08)]); tube(bm, [at(L * i / 70) for i in range(71)], .065, n=18); fin(bm, "phose", paint("hoseb", (.05, .14, .34), .5, 0, .2), 0)
    # ladder, a stack of steel bars, things that float
    bm = bmesh.new(); a, b_ = Vector((-3.1, -1.6, -3.8)), Vector((-3.1, -4.75, .55)); d = b_ - a; [cyl(bm, a + Vector((s * .22, 0, 0)), b_ + Vector((s * .22, 0, 0)), .025, 12) for s in (-1, 1)]; [cyl(bm, a + d * i / 17 - Vector((.22, 0, 0)), a + d * i / 17 + Vector((.22, 0, 0)), .016, 10) for i in range(1, 17)]; fin(bm, "lad", M.steel, 0)
    for i in range(26): bm = bmesh.new(); cyl(bm, (-1.9, 0, 0), (1.9, 0, 0), .012, 8); o = fin(bm, "rb", paint("rust%d" % i, (.23, .10, .05), .7, .5, .5, 30.), 0, (-1.2 + r.uniform(-.1, .1), 3.6 + (i % 9) * .04, -3.79 + (i // 9) * .03)); o.rotation_euler = (0, 0, r.uniform(-.02, .02))
    ht = emp("hat", (0, 0, 0)); hy = paint("haty", (.75, .30, .01), .28, 0, .06); add(lambda b: [bmesh.ops.create_uvsphere(b, u_segments=40, v_segments=20, radius=.135, matrix=Matrix.Diagonal((1.12, .92, .95, 1))), cyl(b, (0, 0, -.012), (0, 0, .0), .150, 40), box(b, .10, .205, -.075, .075, -.012, .0), box(b, -.13, .13, -.012, .012, .10, .136)], "hh", hy, .003, par=ht)
    pl = add(lambda b: box(b, -.9, .9, -.075, .075, -.02, .02), "plank", M.wood, .004); bk = add(lambda b: [cyl(b, (0, 0, -.14), (0, 0, .16), .12, 40, r2=.155)], "buck", M.blk, .004)
    for f in range(f0, f1 + 1, 2):
        t = f / FPS; z = wl(t); b1 = .018 * math.sin(t * 2.1); key(ht, f, loc=(1.15 - .06 * t, -.55 - .03 * t, z + .012 + b1), rot=(.10 * math.sin(t * 1.7), .08 * math.sin(t * 1.3 + 1), .5 + .10 * t)); key(pl, f, loc=(.1 - .05 * t, .75 + .02 * t, z + .012 * math.sin(t * 1.8 + 1)), rot=(.02 * math.sin(t * 2), .015 * math.sin(t * 1.5), .35 + .03 * t)); key(bk, f, loc=(2.0 - .02 * t, -1.0 + .02 * t, z + .015 * math.sin(t * 2 + 2)), rot=(.35 + .1 * math.sin(t * 1.4), .15, t * .12))
    # water that runs in from the slope
    wt = clear("runw", (.10, .16, .18), .55, .03); wt.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 1.
    for i, (x, w_) in enumerate(((-1.9, .10), (.55, .16), (3.6, .12))):
        P_ = [(x + .10 * math.sin(k * 1.3 + i), -2.15 - 2.75 * (1 - k / 16)) for k in range(17)]; bm = bmesh.new(); V = [[bm.verts.new((px + s * w_ * (.55 + .3 * math.sin(k * 1.9 + i)), py, -pitd(px, py) + .025)) for s in (-.5, -.2, .2, .5)] for k, (px, py) in enumerate(P_) if py > -4.3]; [bm.faces.new((V[k][j], V[k][j + 1], V[k + 1][j + 1], V[k + 1][j])) for k in range(len(V) - 1) for j in range(3)]; fin(bm, "run", wt, 0)
    foam = puffm("foam", (.75, .85, .9), .30); 
    cuts([(0, [(0, (4.9, -7.6, 2.9), (1.6, .8, -1.9), 25), (1.7, (4.3, -6.9, 2.5), (1.6, .6, -2.2), 25), (3.3, (2.6, -4.2, -.2), (1.2, .3, -2.9), 25), (5.0, (1.75, -2.35, -1.75), (1.05, -.2, -2.68), 27), (6.36, (1.55, -2.05, -1.62), (.95, .0, -2.55), 27)])], f0, f1); linear()
PTS = dict(h=(1, -.6, -2.5))
