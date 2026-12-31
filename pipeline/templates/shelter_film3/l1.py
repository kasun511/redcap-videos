# l1: 94.85 to 98.8. steel sheets on every side of the room, every seam is welded
from mod import *
A, B = 94.86, 98.80; EXP = .55
def build(f0, f1):
    begin(f0, f1); bounce(); dark(.05); L = lamp(2.1, DY, Z_CEIL - .12, 30); area((1.2, 6.3, -1.6), (3.4, 7.6, -2.3), 16); st = paint("sheet", (.46, .48, .50), .28, .92, .16, 3.); P = []; n = 0; y0, y1 = 6.02, 8.78; x0, x1 = .82, XW - .01
    def sheet(bx, way, t):
        c = [(bx[0] + bx[1]) / 2, (bx[2] + bx[3]) / 2, (bx[4] + bx[5]) / 2]; o = add(lambda b: box(b, bx[0] - c[0], bx[1] - c[0], bx[2] - c[1], bx[3] - c[1], bx[4] - c[2], bx[5] - c[2]), "sh", st, .003, c); return put(o, t, way, .5)
    g = .004; ys = np.linspace(y0, y1, 4); xs = np.linspace(x0, x1, 4); zm = (Z_FL + Z_CEIL) / 2
    for i in range(3): sheet((xs[i] + g, xs[i + 1] - g, y0, y1, Z_FL, Z_FL + .014), (0, -.5, .9), 95.55 + .10 * i)                           # floor
    for i in range(3):                                                                                                   # right wall, two rows
        for k in range(2): sheet((x1 - .014, x1, ys[i] + g, ys[i + 1] - g, (Z_FL + .016, zm + g)[k], (zm - g, Z_CEIL - .016)[k]), (-1.1, 0, .1), 95.80 + .11 * n); n += 1
    for i in range(3): sheet((xs[i] + g, xs[i + 1] - g, y1 - .014, y1, Z_FL + .016, Z_CEIL - .016), (0, -1.1, .1), 96.35 + .12 * i)                       # back wall
    for i in range(3): sheet((xs[i] + g, xs[i + 1] - g, y0, y1, Z_CEIL - .014, Z_CEIL), (0, 0, -.34), 96.70 + .12 * i)                     # ceiling
    add(lambda b: [box(b, x1 - .016, x1 - .013, y0, y1, zm - .012, zm + .012)] + [box(b, x1 - .016, x1 - .013, y - .012, y + .012, Z_FL, Z_CEIL) for y in ys[1:3]] + [box(b, x - .012, x + .012, y1 - .016, y1 - .013, Z_FL, Z_CEIL) for x in xs[1:3]], "bk", M.dsteel, 0) if False else None
    # welding: a white point runs along the seams, the seam glows orange and cools down
    X = x1 - .017; SE = [((X, ys[1], Z_FL + .05), (X, ys[1], Z_CEIL - .05), 97.35, .75), ((X, y0 + .1, zm), (X, y1 - .05, zm), 97.55, 1.0), ((X, ys[2], Z_CEIL - .05), (X, ys[2], Z_FL + .05), 97.75, .75), ((X, y1 - .02, Z_CEIL - .05), (X, y1 - .02, Z_FL + .05), 97.45, .85)]; r = random.Random(4); arc_ = glow("wpt", (.80, .90, 1.), 60.); spm = glow("wsp", (1., .55, .12), 22.)
    for n, (a, b_, t0, d) in enumerate(SE):
        a, b_ = Vector(a), Vector(b_); N_ = 36
        for i in range(N_):
            m = glow(f"we{n}_{i}", (1., .24, .03), 0.); p, q = a.lerp(b_, i / N_), a.lerp(b_, (i + 1.1) / N_); o = add(lambda b: tube(b, [p, q], .0075, n=8, caps=False), "seam", m, 0); t = t0 + d * i / N_; key(o, f0, hide=True); key(o, int(t * FPS), hide=False); keyv(em(m), [(t, 9), (t + .25, 3.5), (t + .8, .7), (99, .15)]); m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.30, .29, .28, 1); m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = .8
        w = obj("wp", ball(arc_, 12)); key(w, f0, hide=True); key(w, int(t0 * FPS), hide=False); key(w, int((t0 + d) * FPS), hide=True); l = bpy.data.lights.new("wl", "POINT"); l.color = (.75, .87, 1.); l.shadow_soft_size = .02; lo = link(bpy.data.objects.new("wl", l)); fl = [(94.8, 0), (t0, 0)] + [(t0 + .03 + .04 * j, r.uniform(5, 15)) for j in range(int(d / .04))] + [(t0 + d, 0), (99, 0)]; fade(l, fl)
        for f in frames(t0, t0 + d): p = a.lerp(b_, max(0, min(1, (f / FPS - t0) / d))); key(w, f, loc=p, sc=r.uniform(.010, .018)); lo.location = p + Vector((-.06, 0, 0)); lo.keyframe_insert("location", frame=f)
        for i in range(60): t = t0 + d * i / 60; p = a.lerp(b_, i / 60); o = obj("sp", ball(spm, 6)); k = r.uniform(.0012, .003); v = (-r.uniform(.2, 1.3), r.uniform(-.7, .7), r.uniform(-.3, .9)); key(o, f0, hide=True); key(o, int(t * FPS), hide=False); [key(o, f, loc=(p.x + v[0] * u, p.y + v[1] * u, max(Z_FL + .02, p.z + v[2] * u - 4.9 * u * u)), sc=k * max(.1, 1 - u / .6), hide=u > .6) for f in frames(t, t + .65) for u in [f / FPS - t]]
    cuts([(94.86, [(94.86, (.98, 6.22, -1.85), (3.4, 7.75, -2.25), 19), (96.9, (1.02, 6.30, -1.90), (3.4, 7.70, -2.28), 19), (98.8, (1.45, 6.55, -1.98), (3.5, 7.55, -2.26), 22)])], f0, f1); linear()
PTS = dict(a=(3.5, 7.4, -1.7))
