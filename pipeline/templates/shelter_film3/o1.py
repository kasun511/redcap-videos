# o1: 117.0 to 121.55. a storm over the garden, and the power is gone
from p1 import *
A, B = 117.00, 121.56; EXP = .85; TX = 119.92
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); bounce(40); lawn(); yard(1.); sk = evening(1.1); meadow((-12, 12), (-1.5, 17), skip=lambda x, y: (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8) or (abs(x - .2) < 1.8 and abs(y - 2.6) < 1.5), h=.10, n=320); meadow((-1.9, 2.3), (.8, 4.4), s=.3, skip=lambda x, y: (abs(x - .9) < .50 and abs(y - 2.6) < .50) or math.hypot(x + .55, y - 2.8) < .18, h=.085, n=200)
    M.door.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 1.; add(lambda b: [box(b, .45, 1.35, 2.15, 3.05, -.02, .11), box(b, .49, 1.31, 2.19, 3.01, .11, .15)], "hat", M.door, .012); add(lambda b: [tube(b, ring(.14, (.9, 2.6, .21), "z"), .012, True)] + [cyl(b, (.9, 2.6, .15), (.9, 2.6, .22), .025, 20)] + [cyl(b, (.9, 2.6, .21), (.9 + .14 * math.cos(a), 2.6 + .14 * math.sin(a), .21), .009, 10) for a in (.4, 2.5, 4.6)], "hw", M.steel, 0); add(lambda b: [cyl(b, (-.55, 2.8, -.1), (-.55, 2.8, .62), .085, 40)] + [cyl(b, (-.40 - .15 * math.cos(p), 2.8, .62 + .15 * math.sin(p)), (-.40 - .15 * math.cos(q), 2.8, .62 + .15 * math.sin(q)), .085, 32) for p, q in zip(np.linspace(0, math.pi, 12)[:-1], np.linspace(0, math.pi, 12)[1:])] + [cyl(b, (-.25, 2.8, .62), (-.25, 2.8, .48), .085, 32, r2=.13)], "gp", M.pipe, 0)
    rain(9000, (-5, 5), (-1.6, 9), (.0, 8.)); em(bpy.data.materials["rainm"]).default_value = .5; K = [(116.9, 1), (TX, 1), (TX + .04, .12), (TX + .10, .8), (TX + .17, 0), (122, 0)]
    for m in bpy.data.materials:
        if m.name.endswith("_w"): e0 = em(m).default_value; keyv(em(m), [(t, e0 * k) for t, k in K])
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.name.startswith("door"): e0 = o.data.energy; fade(o.data, [(t, e0 * k) for t, k in K])
    # lightning: a real branching line far behind the houses, and its light
    bo = glow("bolt", (.80, .88, 1.), 0.); r = random.Random(11)
    def grow(b, p, d, L, w, lv):
        for i in range(int(L / 9)): q = p + (d + Vector((r.uniform(-.75, .75), 0, r.uniform(-.2, .2)))).normalized() * 9; cyl(b, p, q, w, 6); p = q; lv < 2 and r.random() < .16 and grow(b, p.copy(), Vector((r.choice([-1, 1]) * .8, 0, -.6)), L * r.uniform(.2, .45), w * .5, lv + 1)
    bl = add(lambda b: grow(b, Vector((-60, 520, 330)), Vector((.10, 0, -1)), 330, 1.1, 0), "bolt", bo, 0, smooth=False); FL = (118.72, 119.80, 121.05); P = [(116.9, 0)] + [(t + a, v) for t in FL for a, v in ((0, 0), (.03, 1), (.08, .15), (.13, .8), (.20, .1), (.24, .5), (.42, 0))] + [(122, 0)]; keyv(em(bo), [(t, 90 * v) for t, v in P]); key(bl, f0, hide=True)
    for t in FL: key(bl, int(t * FPS), hide=False); key(bl, int((t + .36) * FPS), hide=True)
    fl = bpy.data.lights.new("li", "SUN"); fl.color = (.75, .85, 1.); fl.angle = .05; o = link(bpy.data.objects.new("li", fl)); o.rotation_euler = Vector((-.35, .55, .75)).to_track_quat("Z", "Y").to_euler(); fade(fl, [(t, 7 * v) for t, v in P]); keyv(sk, [(t, 1.1 + 4 * v) for t, v in P])
    cuts([(117.0, [(117.0, (.35, -1.9, 1.35), (-.5, 17, 4.2), 23), (119.3, (.45, -1.7, 1.25), (-.2, 12, 2.6), 23), (121.56, (.60, -.6, .95), (.45, 5.0, .55), 24)])], f0, f1); linear()
PTS = dict(a=(0, 17, 6))
