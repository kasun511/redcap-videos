# shel.py: the shelter itself and what is in the rooms.  corridor x -.6...6, rooms to x = +-3.6, three rows
from kit3 import *
XW = 3.6; ROW = [(0, 2.8), (3.0, 5.8), (6.0, 8.8)]; YE = 8.8
def structure():
    A = dict(floor=[], outer=[], part=[], roof=[]); y = -1.75; n = 6; w = (YE + .25 + 1.75) / n
    for i in range(n): x1 = 5.0 if i == 0 else XW + .25; A["floor"].append(boxes("floor", [(-XW - .25, x1, y + i * w + .004, y + (i + 1) * w - .004, Z_FB, Z_FL)], M.con))
    L = (YE + .25 + .3) / 3
    for s in (-1, 1):
        for i in range(3): A["outer"].append(boxes("wall", [(min(s * XW, s * (XW + .25)), max(s * XW, s * (XW + .25)), -.3 + i * L + .004, -.3 + (i + 1) * L - .004, Z_FL, Z_CEIL)], M.con))
    A["outer"].append(boxes("back", [(-XW, XW, YE, YE + .25, Z_FL, Z_CEIL)], M.con)); D = Z_FL + 1.95
    A["outer"].append(boxes("front", [(-XW, -.45, -.3, 0, Z_FL, Z_CEIL), (.45, XW, -.3, 0, Z_FL, Z_CEIL), (-.45, .45, -.3, 0, D, Z_CEIL)], M.con))
    for s in (-1, 1):
        for a, b in ROW:
            x = sorted((s * .6, s * .8)); m = (a + b) / 2; A["part"].append(boxes("part", [(x[0], x[1], a, m - .45, Z_FL, Z_CEIL), (x[0], x[1], m + .45, b, Z_FL, Z_CEIL), (x[0], x[1], m - .45, m + .45, D, Z_CEIL)], M.con2))
        for a, b in ((2.8, 3.0), (5.8, 6.0)): x = sorted((s * .6, s * XW)); A["part"].append(boxes("cross", [(x[0], x[1], a, b, Z_FL, Z_CEIL)], M.con2))
    # stairs: 17 steps of 19.5 cm, outside the front wall, so you turn 90 degrees to go in
    S = [(.65 + i * .25, .65 + (i + 1) * .25 + .002, -1.5, -.3, Z_FL, Z_FL + (i + 1) * 3.31 / 17) for i in range(17)]; A["stairs"] = boxes("stairs", S, M.con2, .004)
    A["swall"] = boxes("swall", [(-.95, 5.0, -1.75, -1.5, Z_FL, .06), (-.95, -.65, -1.5, -.3, Z_FL, .06), (-.65, 5.0, -.36, -.3, Z_CEIL, .06)], M.con)
    n = 6; w = (YE + .25 + .3) / n
    for i in range(n):
        a, b = -.3 + i * w + .004, -.3 + (i + 1) * w - .004; X = XW + .25
        if i == n - 1: h = .29; q = 8.38; A["roof"].append(boxes("roof", [(-X, -h, a, b, Z_CEIL, Z_ROOF), (h, X, a, b, Z_CEIL, Z_ROOF), (-h, h, a, q - h, Z_CEIL, Z_ROOF), (-h, h, q + h, b, Z_CEIL, Z_ROOF)], M.con))
        else: A["roof"].append(boxes("roof", [(-X, X, a, b, Z_CEIL, Z_ROOF)], M.con))
    return A
def rebar_mat(): pass
def door(t_close=None):
    """steel door: turns on its hinge and closes onto the frame"""
    bm = bmesh.new(); box(bm, 0, .96, -.05, .05, 0, 1.98); [box(bm, .10, .86, -.075, -.05, z, z + .06) for z in (.35, 1.0, 1.6)]; [cyl(bm, (-.02, 0, z), (-.02, 0, z + .16), .035) for z in (.25, 1.55)]; o = fin(bm, "door", M.door, .008, (-.48, -.36, Z_FL + .02)); bm = bmesh.new(); bmesh.ops.create_circle(bm, segments=8, radius=.001)
    me = bpy.data.meshes.new("wh"); bm.free(); bm = bmesh.new(); R = .17
    for i in range(28): a, b = [k / 28 * 2 * math.pi for k in (i, i + 1)]; cyl(bm, (math.cos(a) * R, -.14, math.sin(a) * R), (math.cos(b) * R, -.14, math.sin(b) * R), .014, 10)
    [cyl(bm, (0, -.14, 0), (math.cos(a) * R, -.14, math.sin(a) * R), .011, 10) for a in (.5, .5 + 2.094, .5 + 4.189)]; cyl(bm, (0, -.17, 0), (0, -.04, 0), .028); w = fin(bm, "wheel", M.steel, 0, (.60, 0, 1.02)); w.parent = o
    if t_close is not None:
        for f in frames(F0[0] / FPS, F1[0] / FPS):
            t = f / FPS; u = ease((t - t_close + 1.0) / 1.0); key(o, f, rot=(0, 0, math.radians(-104 * (1 - u)))); key(w, f, rot=(0, 2 * math.pi * ease((t - t_close - .05) / .7), 0))
    return o
def rack(s, a, b, zs, d=.48, x=None):
    x = s * XW if x is None else x; X = sorted((x - s * .04, x - s * d)); L = []
    for yy in (a, b - .04):
        for xx in (X[0], X[1] - .04): L.append((xx, xx + .04, yy, yy + .04, Z_FL, Z_FL + zs[-1] + .42))
    L += [(X[0], X[1], a, b, Z_FL + z - .03, Z_FL + z) for z in zs]; return boxes("rack", L, M.dsteel, .004)
def water(t0=None, dt=.045):
    a, b = ROW[0]; Z = (.18, .74, 1.30); rack(1, a + .15, b - .15, Z); bm = bmesh.new(); box(bm, -.18, .18, -.108, .108, 0, .33); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.035, segments=4, affect="EDGES"); cyl(bm, (-.10, 0, .32), (-.10, 0, .385), .028); [box(bm, -.03, .15, -.012, .012, .37, .39), box(bm, .13, .15, -.012, .012, .32, .39), box(bm, -.03, -.01, -.012, .012, .32, .39)]
    [box(bm, -.184, .10, -.111, .111, z, z + .012) for z in (.09, .17, .25)]; o0 = fin(bm, "jug", M.jug, 0); me = o0.data; bpy.data.objects.remove(o0); k = 0; T = []
    for z in Z:
        for i in range(10):
            o = obj("jug", me, (XW - .26, a + .15 + .125 + i * .2495, Z_FL + z)); o["dest"] = list(o.location); o["top"] = .4; o["sx"] = o["sy"] = .3; o.modifiers.new("wn", "WEIGHTED_NORMAL")
            if t0 is not None: arrive(o, t0 + k * dt, (-.62, 0, .05), .32, rig=False); T.append(t0 + k * dt)
            k += 1
    return T
def food(t0=None, dt=.05):
    a, b = ROW[1]; Z = (.18, .62, 1.06, 1.50); rack(-1, a + .15, b - .15, Z); cols = [paint("lab%d" % i, c, .5, 0, .12) for i, c in enumerate(((.45, .05, .03), (.12, .20, .05), (.55, .33, .05), (.08, .15, .28)))]; mes = []
    for c in cols:
        bm = bmesh.new()
        for i in range(6): y = (i - 2.5) * .112; cyl(bm, (0, y, 0), (0, y, .125), .050, 28)
        n = len(bm.faces)
        for i in range(6): y = (i - 2.5) * .112; cyl(bm, (0, y, .016), (0, y, .109), .0512, 28)
        bm.faces.ensure_lookup_table()
        for q in bm.faces[n:]: q.material_index = 1
        o = fin(bm, "cans", [M.can, c], .003); mes.append(o.data); bpy.data.objects.remove(o)
    k = 0; T = []
    for zi, z in enumerate(Z[1:]):
        for lay in range(2):
            for dep in range(2):
                for i in range(3):
                    o = obj("cans", mes[(i + zi + lay // 2) % 4], (-XW + .12 + dep * .125 + .02, a + .15 + .42 + i * .80, Z_FL + z + lay * .127)); o["dest"] = list(o.location); o["top"] = .13; o["sx"] = o["sy"] = .3
                    if t0 is not None: arrive(o, t0 + k * dt, (.55, 0, .04), .30, rig=False); T.append(t0 + k * dt)
                    k += 1
    for i in range(5):
        o = boxes("crate", [(-XW + .06, -XW + .44, a + .2 + i * .49, a + .2 + i * .49 + .44, Z_FL + .18, Z_FL + .50)], M.wood, .012)
    return T
def crank(speed=1.25):
    a, b = ROW[1]; y = (a + b) / 2; x = XW - .62; z = Z_FL + 1.02; bm = bmesh.new(); cyl(bm, (x, y - .15, z), (x, y + .15, z), .34, 48); cyl(bm, (x, y - .19, z), (x, y - .15, z), .12, 24); box(bm, x + .04, x + .34, y - .13, y + .13, z + .02, z + .42); [box(bm, x + dx - .03, x + dx + .03, y - .13, y + .13, Z_FL, z - .22) for dx in (-.22, .22)]; box(bm, x - .3, x + .3, y - .18, y + .18, Z_FL, Z_FL + .04); fin(bm, "blower", M.green, .008)
    bm = bmesh.new(); cyl(bm, (x + .19, y, z + .42), (x + .19, y, -.02), .0625, 28); [cyl(bm, (x + .19, y, h), (x + .19, y, h + .035), .105, 28) for h in (z + .46, Z_CEIL - .05)]; cyl(bm, (x + .25, y + .95, Z_FL + .06), (x + .25, y + .95, Z_FL + .98), .235, 40); [cyl(bm, (x + .25, y + .95, Z_FL + h), (x + .25, y + .95, Z_FL + h + .03), .25, 40) for h in (.06, .5, .95)]; cyl(bm, (x + .25, y + .95, Z_FL + .98), (x + .25, y + .95, Z_FL + 1.32), .055, 24); cyl(bm, (x + .25, y + .95, Z_FL + 1.30), (x + .19, y, Z_FL + 1.30), .055, 24); fin(bm, "pipes", M.pipe, .004)
    bm = bmesh.new(); cyl(bm, (0, -.10, 0), (0, .02, 0), .03); box(bm, -.022, .022, -.115, -.09, -.02, .30); cyl(bm, (0, -.29, .28), (0, -.10, .28), .022); o = fin(bm, "crank", M.steel, .004, (x, y - .20, z)); bm = bmesh.new(); cyl(bm, (0, -.30, .28), (0, -.13, .28), .032, 20); h = fin(bm, "grip", M.red, .006); h.parent = o
    [key(o, f, rot=(0, speed * 2 * math.pi * f / FPS, 0)) for f in frames(F0[0] / FPS, F1[0] / FPS)]
    bm = bmesh.new(); [cyl(bm, (x + .19 + math.cos(k) * .0, y, 0), (x + .19, y, 0), .01) for k in ()]; bm.free(); return (x, y, z)
def beds(t0=None):
    a, b = ROW[2]; T = []; Q = [(-XW + .02, (a + b) / 2, z, 0) for z in (.38, .98, 1.58)] + [(-1.85, b - .02, z, 1) for z in (.62, 1.32)]
    for i, (x, y, z, k) in enumerate(Q):
        W, L = .72, 2.0; bm = bmesh.new(); box(bm, 0, W, -L / 2, L / 2, -.03, .0); [box(bm, 0, W, sy * L / 2 - .025, sy * L / 2 + .025, -.05, .03) for sy in (-1, 1)]; box(bm, W - .04, W, -L / 2, L / 2, -.05, .03); f = fin(bm, "bed", M.dsteel, .006, (x, y, Z_FL + z)); bm = bmesh.new(); box(bm, .03, W - .05, -L / 2 + .04, L / 2 - .04, .0, .10); m = fin(bm, "mattress", M.mat, .035, seg=4); m.parent = f; bm = bmesh.new(); box(bm, .10, W - .12, L / 2 - .42, L / 2 - .08, .10, .19); p = fin(bm, "pillow", M.cloth, .045, seg=4); p.parent = f; bm = bmesh.new(); box(bm, .025, W - .035, -L / 2 + .06, -.05, .09, .125); q = fin(bm, "blanket", M.blanket, .015, seg=3); q.parent = f; rz = -math.pi / 2 if k else 0
        if t0 is None: f.rotation_euler = (0, 0, rz)
        else:
            ti = t0 + i * .24; T.append(ti)                 # folds down from the wall, stops level with a small bounce
            for fr in frames(F0[0] / FPS, F1[0] / FPS): t = fr / FPS; u = (t - ti + .42) / .42; an = -84 * (1 - ei(u)) if u < 1 else -3.2 * abs(math.sin((t - ti) * 14)) * math.exp(-(t - ti) * 9); f.rotation_mode = "ZYX" if False else "XYZ"; e = (Matrix.Rotation(rz, 3, "Z") @ Matrix.Rotation(math.radians(an), 3, "Y")).to_euler(); key(f, fr, rot=e)
    return T
def radio(t0=None):
    a, b = ROW[2]; y = (a + b) / 2; zt = Z_FL + .78; boxes("desk", [(XW - .66, XW - .02, y - 1.05, y + 1.05, zt - .05, zt), (XW - .62, XW - .56, y - 1.0, y - .94, Z_FL, zt - .05), (XW - .62, XW - .56, y + .94, y + 1.0, Z_FL, zt - .05), (XW - .10, XW - .04, y - 1.0, y - .94, Z_FL, zt - .05), (XW - .10, XW - .04, y + .94, y + 1.0, Z_FL, zt - .05)], M.wood, .006); T = []
    def put(o, i, w=(-.5, 0, .0)):
        for q in [o]: o["dest"] = list(o.location)
        if t0 is not None: arrive(o, t0 + i * .22, w, .42, rig=False); T.append(t0 + i * .22)
    # radio set
    bm = bmesh.new(); box(bm, -.15, .15, -.27, .27, 0, .30); o = fin(bm, "radio", M.dsteel, .012, (XW - .30, y - .12, zt)); 
    def sub(f, mat, bev=.003): b_ = bmesh.new(); f(b_); q = fin(b_, "s", mat, bev); q.parent = o
    sub(lambda q: [cyl(q, (-.175, -.17 + .11 * i, .07), (-.14, -.17 + .11 * i, .07), .026 if i else .036) for i in range(4)], M.blk); sub(lambda q: box(q, -.158, -.14, -.05, .22, .14, .25), M.glass); sub(lambda q: [box(q, -.162, -.150, -.03 + i * .045, .0 + i * .045, .17, .17 + .03 + .012 * (i * 5 % 4)) for i in range(5)], M.led2, 0); sub(lambda q: [box(q, -.156, -.145, -.23, -.09, .14 + .018 * i, .149 + .018 * i) for i in range(6)], M.blk, 0); sub(lambda q: cyl(q, (.08, .22, .30), (.08, .30, .95), .005, 8), M.steel, 0); put(o, 0)
    # radiation meter
    bm = bmesh.new(); box(bm, -.07, .07, -.10, .10, 0, .10); [cyl(bm, (0, sy, .10), (0, sy, .165), .009, 10) for sy in (-.06, .06)]; cyl(bm, (0, -.07, .165), (0, .07, .165), .014, 12); o = fin(bm, "meter", M.yel, .010, (XW - .44, y + .42, zt)); sub(lambda q: box(q, -.076, -.066, -.06, .06, .035, .085), M.white, .001); sub(lambda q: cyl(q, (-.079, 0, .038), (-.079, -.032, .076), .002, 6), M.red, 0); put(o, 1)
    # first aid box: white with a green cross, on the wall
    bm = bmesh.new(); box(bm, -.07, .07, -.20, .20, 0, .30); o = fin(bm, "aid", M.white, .012, (XW - .075, y - .62, zt + .42)); g = paint("gcross", (.02, .30, .07), .5, 0, .1); sub(lambda q: [box(q, -.076, -.069, -.03, .03, .07, .23), box(q, -.0765, -.0695, -.08, .08, .12, .18)], g, .001); put(o, 2, (0, 0, .0) if False else (-.4, 0, 0))
    # torch, tools and batteries
    bm = bmesh.new(); cyl(bm, (0, -.09, .03), (0, .06, .03), .024); cyl(bm, (0, .06, .03), (0, .11, .03), .024, r2=.040); o = fin(bm, "torch", M.red, .003, (XW - .46, y - .62, zt)); put(o, 3); bm = bmesh.new(); box(bm, -.14, .14, -.24, .24, 0, .17); box(bm, -.012, .012, -.18, .18, .24, .265); [box(bm, -.012, .012, sy - .012, sy + .012, .17, .26) for sy in (-.17, .17)]; o = fin(bm, "tools", M.red, .010, (XW - .28, y + .78, zt)); put(o, 4)
    bm = bmesh.new(); cyl(bm, (0, 0, .42), (0, 0, .46), .17, 32); [cyl(bm, (math.cos(k) * .08, math.sin(k) * .08, .42), (math.cos(k) * .17, math.sin(k) * .17, 0), .012, 10) for k in (.8, 2.37, 3.94, 5.5)]; fin(bm, "stool", M.wood, .006, (XW - 1.05, y - .1, Z_FL)); return T
def wash():
    a, b = ROW[0]; bm = bmesh.new(); cyl(bm, (0, 0, 0), (0, 0, .40), .16, 36, r2=.18); cyl(bm, (0, 0, .40), (0, 0, .44), .20, 36); fin(bm, "toilet", M.white, .008, (-XW + .45, a + .5, Z_FL)); boxes("basin", [(-XW, -XW + .42, a + 1.5, a + 2.2, Z_FL + .75, Z_FL + .92)], M.steel, .03); boxes("bags", [(-XW + .05, -XW + .35, a + .9, a + 1.2, Z_FL, Z_FL + .28)], M.blk, .05); bm = bmesh.new(); cyl(bm, (-XW + .06, a + 1.85, Z_FL + .9), (-XW + .06, a + 1.85, Z_FL + 1.7), .014); cyl(bm, (-XW + .06, a + 1.85, Z_FL + 1.7), (-XW + .36, a + 1.85, Z_FL + 1.7), .014); cyl(bm, (-XW + .36, a + 1.85, Z_FL + 1.7), (-XW + .36, a + 1.85, Z_FL + 1.63), .02, r2=.06); fin(bm, "shower", M.steel, .002)
def lamps(w=26.):
    out = []
    for s in (-1, 1):
        for a, b in ROW: out.append(lamp(s * 2.1, (a + b) / 2, Z_CEIL - .05, w))
    out += [lamp(0, y, Z_CEIL - .05, w * .45, .3) for y in (1.4, 4.4, 7.2)]; return out
def exit_shaft(t_fall=None, t_lid=None):
    """escape way: a 58 cm shaft full of sand above the end of the corridor"""
    q = 8.38; h = .29; boxes("shaft", [(-h - .03, -h, q - h - .03, q + h + .03, Z_CEIL - .02, .06), (h, h + .03, q - h - .03, q + h + .03, Z_CEIL - .02, .06), (-h, h, q - h - .03, q - h, Z_CEIL - .02, .06), (-h, h, q + h, q + h + .03, Z_CEIL - .02, .06)], M.steel, .003)
    bm = bmesh.new(); [cyl(bm, (sx * .19, q + h - .035, Z_FL), (sx * .19, q + h - .035, .02), .016, 12) for sx in (-1, 1)]; [cyl(bm, (-.19, q + h - .035, Z_FL + .28 * i), (.19, q + h - .035, Z_FL + .28 * i), .013, 12) for i in range(1, 12)]; fin(bm, "ladder", M.steel, 0)
    bm = bmesh.new(); box(bm, -.36, .36, -.72, 0, 0, .025); [cyl(bm, (sx, -.0, .0), (sx + .1, -.0, .0), .018, 12) for sx in (-.3, .2)]; lid = fin(bm, "lid", M.steel, .004, (0, q + .36, .065))
    if t_lid is not None: [key(lid, f, rot=(math.radians(-112 * ease((f / FPS - t_lid) / .6)), 0, 0)) for f in frames(F0[0] / FPS, F1[0] / FPS)]
    if t_fall is None: return
    r = random.Random(4); me = rock("grain", .02, .02, .02, 3, M.sand, cuts=1, amp=.001, chip=0, bev=.004); D = 1.05; pile = bpy.data.meshes.new("pile"); n = 60; vs = []
    for i in range(n):
        for j in range(n): x, y = (i / (n - 1) - .5) * 1.7, (j / (n - 1) - .5) * 1.7; d = math.hypot(x, y); vs.append((x, y, max(-.02, .60 - d * .78 + noise.noise(Vector((x * 5, y * 5, 0))) * .05)))
    pile.from_pydata(vs, [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); pile.materials.append(M.sand); pile.shade_smooth(); p = obj("pile", pile, (0, q - .05, Z_FL)); bm = bmesh.new(); box(bm, -h + .002, h - .002, q - h + .002, q + h - .002, 0, .90); pl = fin(bm, "plug", M.sand, .0, (0, 0, Z_CEIL + .31))
    key(p, F0[0], hide=True); key(p, int((t_fall + .30) * FPS), hide=False)
    for f in frames(F0[0] / FPS, F1[0] / FPS):
        u = ease((f / FPS - t_fall - .25) / D); key(p, f, sc=(.25 + .75 * u ** .4, .25 + .75 * u ** .4, max(.001, u))); v = max(0, min(1, (f / FPS - t_fall) / D)); key(pl, f, loc=(0, 0, Z_CEIL + .02), sc=(1, 1, max(.001, 1 - v)))
        key(pl, f, hide=v >= .995)
    for i in range(1500):
        t = t_fall + D * (i / 1500) + r.uniform(0, .02); R = .09 * math.sqrt(r.random()) + .16 * (i % 5 == 0) * r.random(); a = r.uniform(0, 6.28); x, y = R * math.cos(a), q + R * math.sin(a); u = ease((t + .5 - t_fall - .25) / D); zl = Z_FL + .52 * u; H = Z_CEIL - zl; tf = math.sqrt(2 * H / 9.8); o = obj("gr", me, (x, y, -50), r.uniform(0, 6)); o.scale = (r.uniform(.5, 1.1),) * 3; f0, f1 = int(t * FPS), int((t + tf) * FPS)
        if f1 < F0[0] or f0 > F1[0]: continue
        key(o, F0[0], hide=True); key(o, f0, hide=False)
        for f in range(f0, f1 + 2, 2): tt = f / FPS - t; key(o, f, loc=(x * (1 + tt * .6), q + (y - q) * (1 + tt * .6), max(zl, Z_CEIL - 4.9 * tt * tt)))
        key(o, f1 + 2, hide=True)
