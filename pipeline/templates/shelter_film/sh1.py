# sh1.py: 0 to 3.75 s. straight down through grass, soil and concrete into the warm room
from shel import *
A, B = 0, 3.80
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); W = 1.75; r = random.Random(2)
    # the cut face of the ground
    nx, nz = 420, 330; vs, fs = [], []; X = np.linspace(-5, 5, nx); Zz = np.linspace(-6.5, 0, nz); inside = lambda x, z: abs(x) < W + .25 - .01 and Z_FB + .01 < z < Z_ROOF - .01
    for x in X:
        for z in Zz: q = Vector((x, 0, z)); vs.append((x, .05 + noise.noise(q * 2.1) * .07 + noise.noise(q * 7) * .035 + noise.noise(q * 23) * .012 + (.05 if z > -.02 else 0), z if z > -6.4 else -6.5))
    for i in range(nx - 1):
        for j in range(nz - 1):
            if not inside((X[i] + X[i + 1]) / 2, (Zz[j] + Zz[j + 1]) / 2): k = i * nz + j; fs.append((k, k + nz, k + nz + 1, k + 1))
    me = bpy.data.meshes.new("face"); me.from_pydata(vs, [], fs); me.materials.append(M.soil); me.shade_smooth(); obj("face", me); gm = ground_m(); me = bpy.data.meshes.new("top"); me.from_pydata([(-60, .06, 0), (60, .06, 0), (60, 90, 0), (-60, 90, 0)], [], [(0, 1, 2, 3)]); me.materials.append(gm); obj("top", me)
    dk = soil("darktop", .5); boxes("humus", [(-5, 5, .035, .4, -.10, -.004)], dk, .0)
    S = [rock(f"r{i}", 1, .9, .7, i, M.grav, cuts=5, amp=.10, chip=.2, bev=.16) for i in range(5)]
    for i in range(900):
        z = -r.random() ** .8 * 5; x = r.uniform(-2.6, 2.6)
        if inside(x * .99, z) or (abs(x) < W + .33 and Z_FB - .08 < z < Z_ROOF + .05): continue
        k = r.uniform(.006, .03) * (1 + 2.2 * (r.random() < .10)); o = obj("st", S[i % 5], (x, .04, z)); o.scale = (k,) * 3; o.rotation_euler = (r.uniform(0, 6), r.uniform(0, 6), r.uniform(0, 6))
    root = paint("root", (.20, .12, .06), .9, 0, .4, 30.)
    for i in range(70):
        x = r.uniform(-1.6, 1.6); p = Vector((x, .015, -.01)); L = r.uniform(.08, .42); bm = bmesh.new(); d = Vector((r.uniform(-.5, .5), 0, -1)).normalized(); n = 9; rad = r.uniform(.0012, .004)
        for j in range(n): d = (d + Vector((r.uniform(-.5, .5), 0, r.uniform(-.2, .1)))).normalized(); q = p + d * L / n; q.y = .012 + noise.noise(q * 9) * .02 - .012; cyl(bm, p, q, rad * (1 - j / n) + .0006, 6); p = q
        fin(bm, "root", root, 0)
    # the shelter in cross-section
    c = concrete("cutcon", (.44, .425, .395), 1.4); boxes("roof", [(-W - .25, W + .25, 0, 3.2, Z_CEIL, Z_ROOF)], c, .006); boxes("w1", [(-W - .25, -W, 0, 3.2, Z_FL, Z_CEIL)], c, .006); boxes("w2", [(W, W + .25, 0, 3.2, Z_FL, Z_CEIL)], c, .006); boxes("fl", [(-W - .25, W + .25, 0, 3.2, Z_FB, Z_FL)], c, .006); boxes("back", [(-W, W, 2.9, 3.2, Z_FL, Z_CEIL)], M.con2, .006)
    rust = paint("rust", (.23, .10, .05), .7, .5, .5, 30.); bm = bmesh.new()
    for i in range(24): x = -W - .15 + i * .15; [cyl(bm, (x, -.012, z), (x, .10, z), .009, 14) for z in (Z_ROOF - .05, Z_CEIL + .05)]
    fin(bm, "bars", rust, 0); boxes("grav", [(-W - .25, W + .25, .0, .3, Z_GR, Z_FB)], M.grav, 0)
    for i in range(700): o = obj("peb", S[i % 5], (r.uniform(-W - .2, W + .2), r.uniform(-.02, .05), r.uniform(Z_GR, Z_FB - .02))); k = r.uniform(.02, .05); o.scale = (k,) * 3; o.rotation_euler = (r.random() * 6, r.random() * 6, 0)
    # what is inside: shelf with water and food, bed, table with a lamp
    import shel
    sv = (shel.XW,); shel.XW = W; shel.ROW = [(.1, 2.9)] * 3; T = shel.water(); 
    o = boxes("bedf", [(-W + .02, -W + .80, .75, 2.75, Z_FL + .36, Z_FL + .42), (-W + .02, -W + .06, .75, .79, Z_FL, Z_FL + 1.7), (-W + .76, -W + .80, .75, .79, Z_FL, Z_FL + 1.7), (-W + .02, -W + .80, .75, 2.75, Z_FL + 1.20, Z_FL + 1.26), (-W + .76, -W + .80, 2.71, 2.75, Z_FL, Z_FL + 1.7)], M.dsteel, .004)
    for z in (.42, 1.26): boxes("ma", [(-W + .05, -W + .77, .80, 2.70, Z_FL + z, Z_FL + z + .11)], M.mat, .035); boxes("bl", [(-W + .04, -W + .785, .82, 1.9, Z_FL + z + .10, Z_FL + z + .13)], M.blanket, .012); boxes("pi", [(-W + .12, -W + .66, 2.3, 2.62, Z_FL + z + .11, Z_FL + z + .20)], M.cloth, .04)
    boxes("tab", [(-.42, .42, 2.3, 2.85, Z_FL + .70, Z_FL + .74), (-.40, -.36, 2.34, 2.38, Z_FL, Z_FL + .7), (.36, .40, 2.34, 2.38, Z_FL, Z_FL + .7)], M.wood, .005); boxes("rad", [(-.22, .22, 2.5, 2.75, Z_FL + .74, Z_FL + 1.0)], M.dsteel, .012); boxes("dial", [(-.04, .18, 2.49, 2.505, Z_FL + .86, Z_FL + .95)], M.led2, 0)
    T1 = [boxes('tin', [(x, x + .1, 2.42, 2.52, Z_FL + .74, Z_FL + .86)], M.can, .02) for x in (-.40, -.29)]; lamp(0, 1.4, Z_CEIL - .05, 34, .6); lamp(0, 2.5, Z_CEIL - .05, 12, .3)
    meadow((-3, 3), (.03, 9), h=.12, n=850); meadow((-1.2, 1.2), (.0, .5), s=.3, h=.10, n=420)
    ash = paint("ash", (.30, .29, .28), .95, 0, .3); fl = rock("flake", 1, .8, .25, 5, ash, cuts=2, amp=.1, chip=.1, bev=.1)
    for i in range(420):
        x, y = r.uniform(-1.4, 1.4), r.uniform(-.7, 2.5); k = r.uniform(.002, .006); o = obj("ash", fl, (0, 0, 0)); o.scale = (k,) * 3; z0 = r.uniform(.0, 1.9); v = r.uniform(.35, .7); ph = r.random() * 6
        for f in range(f0, min(f1, 110) + 1, 4): t = f / FPS; z = z0 + .3 - v * t; key(o, f, loc=(x + .05 * math.sin(ph + t * 3), y, z if (z > .02 or y < 0) else .02), rot=(t * 3 + ph, ph, 0))
    sky(13, -70, 3.4, .17)
    camera([(0, (.05, -1.02, .34), (.0, 1.2, .16), 24), (.55, (.04, -1.05, .30), (0, 1.0, .06), 24), (1.25, (0, -1.35, -.35), (0, .4, -.55), 25), (2.0, (0, -1.75, -1.35), (0, .6, -1.65), 24), (2.7, (0, -1.5, -2.15), (.05, 1.6, -2.3), 22), (3.8, (.0, .15, -2.2), (.12, 2.8, -2.42), 20)], f0, f1); linear()
PTS = dict(s0=(.34, -.03, 0), s1=(.34, -.03, Z_ROOF), c0=(.34, -.03, Z_ROOF), c1=(.34, -.03, Z_CEIL))
