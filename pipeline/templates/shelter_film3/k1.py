# k1: 88.3 to 92.62. a blast very high in the sky. a ring runs over the town and the lights die
from mod import *
A, B = 88.30, 92.64; EXP = .75; TB = 90.18; C0 = Vector((-60, 900, 620))
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); bounce(40); lawn(); yard(1.); sk = evening(1.9); meadow((-13, 12), (-6, 17), skip=lambda x, y: (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8), h=.10, n=300)
    r = random.Random(8); wl = [siding_(c) for c in ((.42, .42, .40), (.62, .57, .46), (.20, .27, .33))]; from yard import house, shingle; sh = shingle("sh3")
    for i in range(16): x = -75 + (i % 8) * 20 + r.uniform(-4, 4); y = 72 + (i // 8) * 34 + r.uniform(-5, 5); house(x, y, w=11, wall=wl[i % 3], roof=sh, lit=1.1, name=f"t{i}", face=r.uniform(-.1, .1), detail=False)
    lg = glow("street", (1., .66, .28), 14.); LT = []                            # street lights
    for i in range(14): x, y = -65 + i * 10, 60 + (i % 2) * 40; m = glow(f"stl{i}", (1., .66, .28), 16.); add(lambda b: cyl(b, (x, y, 0), (x, y, 6), .08, 8), "pole", M.dsteel, 0); add(lambda b: bmesh.ops.create_uvsphere(b, u_segments=12, v_segments=8, radius=.32, matrix=Matrix.Translation((x, y, 6.1))), "bulb", m, 0); LT.append((m, y))
    V = 420.; td = lambda y: TB + .55 + (170 - y) / 230.                             # the ring comes from far to near
    def off(q, t): e0 = q.default_value; keyv(q, [(88.3, e0), (t, e0), (t + .04, e0 * 2.0), (t + .08, .1 * e0), (t + .13, .8 * e0), (t + .18, 0), (B, 0)])
    pos = {o.name: o.location.y for o in bpy.data.objects if o.type == "EMPTY"}
    for m in bpy.data.materials:
        if m.name.endswith("_w") and m.name[:-2] in pos: off(em(m), td(pos[m.name[:-2]]))
    for m, y in LT: off(em(m), td(y))
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.name.startswith("door"): e0 = o.data.energy; t = td(17); fade(o.data, [(88.3, e0), (t, e0), (t + .1, 0), (B, 0)])
    # the flash: small, white and blue, and very bright
    core = puffm("core", (.80, .90, 1.), 1., 1., .9); keyv(em(core), [(88.3, 0), (TB, 0), (TB + .04, 60), (TB + .5, 22), (TB + 1.6, 7), (B, 4)]); b_ = obj("coreb", ball(core, 40), C0); b_.color = (1, 1, 1, 1); key(b_, f0, hide=True); key(b_, int(TB * FPS), hide=False); [key(b_, f, sc=10 + 75 * ease((f / FPS - TB) / .25) - 74 * ease((f / FPS - TB - .3) / 1.6)) for f in frames(TB, B)]
    ha = puffm("halo", (.45, .66, 1.), .55, 1.6, 4.5); h = obj("halob", ball(ha, 40), C0 + Vector((0, 40, 0))); key(h, f0, hide=True); key(h, int(TB * FPS), hide=False); [key(h, f, sc=60 + 260 * eo((f / FPS - TB) / 1.6)) for f in frames(TB, B)]; dn = [x for x in ha.node_tree.nodes if x.type == "MATH" and x.operation == "MULTIPLY"][-1].inputs[1]; keyv(dn, [(88.3, .55), (TB + .5, .55), (TB + 1.4, .16), (B, .05)])
    su = bpy.data.lights.new("fl", "SUN"); su.color = (.72, .84, 1.); su.angle = .03; o = link(bpy.data.objects.new("fl", su)); o.rotation_euler = (C0.normalized()).to_track_quat("Z", "Y").to_euler(); fade(su, [(88.3, 0), (TB, 0), (TB + .04, 16), (TB + .3, 5), (TB + 1.2, 1.6), (B, 1.2)]); keyv(sk, [(88.3, 1.9), (TB, 1.9), (TB + .04, 7), (TB + .4, 2.4), (B, 1.0)])
    for i in range(3):
        m = clear(f"rg{i}", (.40, .75, 1.), .9, .5, 2.6 - .7 * i); al = m.node_tree.nodes["Principled BSDF"].inputs["Alpha"]; o = add(lambda b: tube(b, ring(1., (0, 0, 0), "z", 160), .010, True, n=8), "rng", m, 0); t0 = TB + .12 + .16 * i; key(o, f0, hide=True); key(o, int(t0 * FPS), hide=False)
        for f in frames(t0, B): u = f / FPS - t0; k = u / 1.25; key(o, f, loc=(C0.x * (1 - min(1, k)), C0.y * (1 - .92 * min(1, k)) , C0.z * (1 - .985 * min(1.0, k) ** 1.0) + 2), sc=(60 + 430 * u,) * 2 + (90,)); al.default_value = max(0, .95 - .35 * u); al.keyframe_insert("default_value", frame=f)
    cuts([(88.3, [(88.3, (2.2, -4.6, 1.6), (-2.0, 17, 5.2), 22), (90.0, (2.0, -5.2, 2.6), (-2.2, 17, 8.2), 21), (92.64, (1.6, -5.9, 3.4), (-2.0, 17, 7.6), 21)])], f0, f1); linear()
def siding_(c): from yard import siding; return siding("sd%d" % int(c[0] * 100), c)
PTS = dict(a=(-2, 17, 7))
