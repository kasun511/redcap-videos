# m2: 105.35 to 109.95. the CO2 meter climbs
from mod import *
A, B = 105.36, 109.96; EXP = .5
def meter(y=7.40, z=-2.02):
    """wall meter with a black display (the number is drawn later) and a row of lights"""
    e = emp("co2", (WX, y, z)); add(lambda b: box(b, -.055, 0, -.175, .175, -.145, .145), "mb", M.white, .022, par=e, seg=4); add(lambda b: box(b, -.0575, -.054, -.150, .150, -.035, .115), "md", plain("mdk", (.004, .005, .006), .12), .002, par=e); add(lambda b: [box(b, -.057, -.054, -.10 + .012 * i, -.093 + .012 * i, -.130, -.095) for i in range(6)], "mg", M.blk, 0, par=e); L = []
    for i in range(8): m = glow(f"ml{i}", ((.1, 1., .25), (.1, 1., .25), (.7, 1., .05), (1., .75, .02), (1., .45, .02), (1., .2, .02), (1., .05, .02), (1., .02, .02))[i], 0.); add(lambda b: box(b, -.058, -.054, .140 - .037 * i - .013, .140 - .037 * i + .013, -.072, -.052), "mbr", m, .001, par=e); L.append(em(m))
    return e, L
def co2(n, t0, t1, box_, seed=3, out=None):
    """CO2: one dark ball, two red ones"""
    r = random.Random(seed); c, o_ = paint("cb", (.06, .06, .065), .35, 0, .1), paint("ob", (.62, .03, .02), .30, 0, .1); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=.0125); k = len(bm.faces); [bmesh.ops.create_uvsphere(bm, u_segments=18, v_segments=10, radius=.0105, matrix=Matrix.Translation((s * .0185, 0, 0))) for s in (-1, 1)]; bm.faces.ensure_lookup_table()
    for f in bm.faces[k:]: f.material_index = 1
    me = bpy.data.meshes.new("co2m"); bm.to_mesh(me); bm.free(); me.materials.append(c); me.materials.append(o_); me.shade_smooth()
    for i in range(n):
        o = obj("mo", me); t = t0 + (t1 - t0) * (i / n) ** .8; p = Vector([r.uniform(*q) for q in box_]); a, b, g = [r.uniform(0, 6.28) for _ in range(3)]; w = r.uniform(.5, 1.1); key(o, F0[0], hide=t * FPS > F0[0]); t * FPS > F0[0] and key(o, int(t * FPS), hide=False)
        for f in range(max(F0[0], int(t * FPS)), F1[0] + 1, 2): u = f / FPS; q = p + Vector((.05 * math.sin(u * w + a), .07 * math.sin(u * w * .8 + b), .05 * math.sin(u * w * 1.2 + g))); k_ = ease((u - t) / .35) if t * FPS > F0[0] else 1; (out and (lambda v: (q.__iadd__(v[0]), v))(out(p, u))); key(o, f, loc=q, rot=(u * w + a, u * w * .7 + b, g), sc=max(.001, k_ * (out(p, u)[1] if out else 1)))
def build(f0, f1):
    begin(f0, f1); bounce(); dark(.05); L = lamp(2.1, DY, Z_CEIL - .05, 22); fade(L, [(105.3, 22), (107.0, 22), (109.6, 15), (110, 15)]); area((2.0, 6.5, -1.5), (3.5, 7.4, -2.1), 11); e, ML = meter(); r_ = bpy.data.lights.new("rd", "POINT"); r_.color = (1, .10, .05); r_.shadow_soft_size = .1; o = link(bpy.data.objects.new("rd", r_)); o.location = (WX - .25, 7.4, -2.05); fade(r_, [(105.3, 0), (108.1, 0)] + [(108.2 + .28 * i, 1.6 if i % 2 == 0 else .15) for i in range(7)])
    for i, q in enumerate(ML): t = 105.0 + .1 if i < 2 else 105.7 + .42 * (i - 1); keyv(q, [(105.3, 0 if i >= 2 else 7), (max(105.31, t), 0 if i >= 2 else 7), (max(105.32, t + .03), 7), (110, 7)])
    co2(170, 104.2, 109.2, ((2.95, 3.48), (6.55, 8.25), (-2.85, -1.40)))
    cuts([(105.36, [(105.36, (2.05, 6.92, -1.95), (3.5, 7.42, -2.05), 25), (107.6, (2.30, 7.12, -1.98), (3.5, 7.41, -2.03), 27), (109.96, (2.62, 7.30, -1.99), (3.5, 7.40, -2.02), 30)])], f0, f1); linear()
PTS = dict(n=(WX - .058, 7.40, -1.98), c=(WX - .058, 7.55, -2.055), d=(WX - .058, 7.25, -1.905))
