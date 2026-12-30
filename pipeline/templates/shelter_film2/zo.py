# zo: 76.8 to 84.05. nothing to do: a flickering lamp, a window drawn with chalk, a house of cards, a calendar
from props import *
A, B = 76.80, 84.05; EXP = .55
def build(f0, f1):
    begin(f0, f1); desk(); dark(.05); a_ = area((1.9, 6.9, -1.5), (3.4, 7.4, -2.4), 13); b_ = area((2.4, 8.7, -1.9), (3.4, 7.4, -2.3), 5, (.7, .82, 1.)); L = lamp(2.1, DY, Z_CEIL - .05, 16); chalk = plain("chalk", (.86, .86, .82), .95); ys = plain("chalky", (.90, .72, .18), .95); r = random.Random(3)
    # the chalk window, drawn line by line
    cy, cz, w, h = DY + .02, ZT + .86, .46, .52; S = []
    def line(p, q, m=chalk, t=.007):
        n = max(3, int((Vector(q) - Vector(p)).length / .018)); return [(Vector(p).lerp(Vector(q), i / n), Vector(p).lerp(Vector(q), (i + 1) / n), m, t) for i in range(n)]
    c = lambda y, z: (cy + y, cz + z)
    for p, q in (((w / 2, h / 2), (-w / 2, h / 2)), ((-w / 2, h / 2), (-w / 2, -h / 2)), ((-w / 2, -h / 2), (w / 2, -h / 2)), ((w / 2, -h / 2), (w / 2, h / 2)), ((0, h / 2), (0, -h / 2)), ((w / 2, 0), (-w / 2, 0)), ((w / 2 + .05, -h / 2 - .02), (-w / 2 - .05, -h / 2 - .02))): S += line(p, q)
    sx, sz = -.115, .13; S += [((sx + .045 * math.cos(a), sz + .045 * math.sin(a)), (sx + .045 * math.cos(a + .26), sz + .045 * math.sin(a + .26)), ys, .006) for a in np.arange(0, 6.28, .2618)]
    for a in np.arange(0, 6.2, .785): S += line((sx + .06 * math.cos(a), sz + .06 * math.sin(a)), (sx + .088 * math.cos(a), sz + .088 * math.sin(a)), ys, .006)
    for i, (p, q, m, t) in enumerate(S):
        j = lambda v: (v[0] + r.gauss(0, .0011), v[1] + r.gauss(0, .0011)); p, q = j(p), j(q); o = add(lambda b: tube(b, [(-.001, cy + p[0], cz + p[1]), (-.001, cy + q[0], cz + q[1])], t * r.uniform(.38, .55), n=6), "ck", m, 0, (WX, 0, 0)); f = int((78.75 + 1.95 * i / len(S)) * FPS); key(o, F0[0], hide=True); key(o, f, hide=False); key(o, int(81.02 * FPS), hide=True)
    tip = add(lambda b: cyl(b, (0, 0, 0), (-.05, .0, .02), .006, 14), "chalkp", chalk, .001)
    for f in frames(78.6, 81.0): i = min(len(S) - 1, max(0, int((f / FPS - 78.75) / 1.95 * len(S)))); q = S[i][1]; key(tip, f, loc=(WX - .002, cy + q[0], cz + q[1]))
    key(tip, F0[0], hide=True); key(tip, int(78.6 * FPS), hide=False); key(tip, int(80.75 * FPS), hide=True)
    # calendar and cards for the last shot
    objs0 = set(bpy.data.objects); calendar(DY, ZT + .74, marks=[82.05 + .13 * i for i in range(10)]); new = [o for o in bpy.data.objects if o not in objs0]
    for o in new:
        if o.name.split(".")[0] != "x": key(o, F0[0], hide=True); key(o, int(81.02 * FPS), hide=False)
    cm = plain("card", (.80, .79, .74), .4); cr = paint("cback", (.50, .03, .03), .4, 0, .1); H, W = .088, .063; an = math.radians(17); hx = H * math.cos(an); wx = H * math.sin(an); xx = XW - .42; K = []
    def card(y, z, a, t, flat=False):
        o = add(lambda b: box(b, -W / 2, W / 2, -.0006, .0006, 0, H), "cardo", cm, 0, (xx, y, z)); add(lambda b: box(b, -W / 2 + .004, W / 2 - .004, -.0009, .0009, .004, H - .004), "cb", cr, 0, par=o); o.rotation_euler = (a, 0, 0); o["dest"] = [xx, y, z]; K.append((o, t, a)); return o
    t = 81.12; yy = DY + .03
    for lev, n in ((0, 3), (1, 2), (2, 1)):
        z = ZT + .001 + lev * (hx + .003)
        for i in range(n): y = yy + ((n - 1) / 2 - i) * 2.12 * wx; card(y + wx, z, an, t); card(y - wx, z, -an, t + .04); t += .10
        for i in range(n - 1): y = yy + ((n - 1) / 2 - i - .5) * 2.12 * wx; card(y + H / 2, z + hx + .0015, math.pi / 2, t); t += .06
    TF = 83.20
    for i, (o, t, a) in enumerate(K):
        d = Vector(o["dest"]); ch = o.children[0]; key(o, F0[0], hide=True); key(ch, F0[0], hide=True); key(o, int((t - .3) * FPS), hide=False); key(ch, int((t - .3) * FPS), hide=False); hh = d.z - ZT; vy, vx = r.uniform(-.5, .5), r.uniform(-.55, .10); ts = TF + .18 * (1 - hh / .25) * 0 + r.uniform(0, .12); tf = math.sqrt(2 * (hh + .05) / 9.8) + .06; ra = r.uniform(-3, 3)
        for f in frames(t - .32, f1 / FPS):
            q = f / FPS; u = eo((q - t + .3) / .3); p = d + Vector((-.25, 0, .10)) * (1 - u); rt = (a, 0, 0)
            if q > ts: v = min(1, (q - ts) / tf); p = d + Vector((vx * v * tf * 2, vy * v * tf * 2, -(hh - .002 - .0015 * (i % 4)) * v ** 2 + .02 * math.sin(v * math.pi))); rt = (a + ((math.pi / 2 if a > -.1 else -math.pi / 2) - a) * ease(v), 0, ra * v)
            key(o, f, loc=p, rot=rt)
    P = [(f0 / FPS, 1), (77.05, 1), (77.09, .15), (77.16, .9), (77.55, 1), (77.60, .05), (77.70, .6), (77.76, .1), (77.9, 1), (f1 / FPS, 1)]; fade(L, [(t, 16 * k) for t, k in P]); fade(a_, [(t, 13 * (.25 + .75 * k)) for t, k in P]); e = M.lamp.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for t, k in P: e.default_value = 26 * k; e.keyframe_insert("default_value", frame=int(t * FPS))
    cuts([(76.8, [(76.8, (1.15, 6.55, -2.35), (3.2, 7.6, -1.75), 18), (78.6, (1.35, 6.75, -2.25), (3.3, 7.5, -1.80), 19)]), (78.6, [(78.6, (2.05, 7.62, -1.95), (3.6, 7.42, -1.70), 26), (81.02, (2.30, 7.44, -1.78), (3.6, 7.42, -1.70), 27)]), (81.02, [(81.02, (2.25, 7.62, -2.12), (3.4, 7.42, -2.12), 27), (84.05, (2.42, 7.44, -2.08), (3.4, 7.41, -2.08), 27)])], f0, f1); linear()
PTS = dict(a=(XW - .42, DY, ZT + .3))
