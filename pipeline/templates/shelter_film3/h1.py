# h1: 66.1 to 68.65. a steel frame with rubber blocks. every cable gets its own tight block
from mod import *
A, B = 66.10, 68.66; EXP = .5
CY, CZ, S_ = 7.40, -2.12, .118; CAB = {(0, 0): (.70, .06, .02), (2, 0): (.03, .12, .42), (1, 1): (.62, .42, .02), (0, 2): (.05, .30, .10), (2, 2): (.45, .45, .44)}
def cell(i, k): return CY + (1 - i) * S_, CZ + (1 - k) * S_
def frame(t0=None, t_bolt=67.75):
    """3 x 3 blocks. t0: the moment the blocks start to close. returns the block halves"""
    h = 1.5 * S_ + .006; X = WX - .10; add(lambda b: [box(b, X, WX, CY - h - .03, CY + h + .03, CZ + h + .055, CZ + h + .085), box(b, X, WX, CY - h - .03, CY + h + .03, CZ - h - .03, CZ - h), box(b, X, WX, CY - h - .03, CY - h, CZ - h, CZ + h + .055), box(b, X, WX, CY + h, CY + h + .03, CZ - h, CZ + h + .055)] + [box(b, WX - .012, WX, CY - h - .10, CY + h + .10, CZ - h - .10, CZ - h - .03), box(b, WX - .012, WX, CY - h - .10, CY + h + .10, CZ + h + .085, CZ + h + .15), box(b, WX - .012, WX, CY - h - .10, CY - h - .03, CZ - h - .03, CZ + h + .085), box(b, WX - .012, WX, CY + h + .03, CY + h + .10, CZ - h - .03, CZ + h + .085)], "frame", M.steel, .003); add(lambda b: [cyl(b, (WX - .024, CY + a * (h + .065), CZ + c * (h + .07) + .02), (WX - .012, CY + a * (h + .065), CZ + c * (h + .07) + .02), .016, 6) for a in (-1, 0, 1) for c in (-1, 1)], "bolts", M.dsteel, .002); add(lambda b: box(b, WX - .002, WX - .001, CY - h, CY + h, CZ - h, CZ + h + .055), "dark", plain("dk", (.004, .004, .004), .9), 0)
    rub = paint("rub", (.022, .024, .028), .55, 0, .15, 30.); blu = paint("rubb", (.02, .16, .42), .5, 0, .1, 30.); n = 0
    for (i, k) in [(i, k) for k in range(3) for i in range(3)]:
        y, z = cell(i, k); c = CAB.get((i, k)); a = S_ / 2 - .0015
        for s in (1, -1):
            o = emp("hf", (X, y, z)); f = lambda q0, q1: (min(q0, q1), max(q0, q1))
            if c: add(lambda b: half(b, a, .0225, s, .095), "blk", rub, .002, par=o); [add(lambda b: arcs(b, R, s, .0012), "ring", blu if j % 2 else rub, 0, (-.0008, 0, 0), par=o) for j, R in enumerate((.026, .030, .034, .038, .042))]
            else: add(lambda b: [box(b, 0, .095, -a, a, *f(s * .0008, s * a))], "blk", rub, .003, par=o); s > 0 and add(lambda b: cyl(b, (-.001, 0, 0), (.001, 0, 0), .020, 32), "mark", blu, 0, par=o)
            if t0 is not None:
                t = t0 + n * .075; W = Vector((-.34 - .05 * (n % 3), 0, s * .10)); key(o, F0[0], loc=Vector((X, y, z)) + W)
                for f_ in frames(t, t + .55): u = f_ / FPS - t; a1 = ease(u / .32); a2 = ease((u - .30) / .18); key(o, f_, loc=(X + W.x * (1 - a1), y, z + W.z * (1 - a2)))
                for c_ in o.children: key(c_, F0[0], hide=True); key(c_, int(t * FPS), hide=False)
        n += 1
        if c:
            cm = bpy.data.materials.get("cc%d%d" % (i, k)) or paint("cc%d%d" % (i, k), c, .42, 0, .1); at, L = along([(WX + .2, y, z), (WX - .10, y, z), (WX - .19, y, z - .004), (WX - .30, y - .005, z - .06), (WX - .36, y - .01, z - .22), (WX - .37, y - .01, z - .8), (WX - .40, y - .02, Z_FL + .02)]); add(lambda b: tube(b, [at(L * j / 60) for j in range(61)], .021, n=20), "cable", cm, 0)
    # wedge on top: goes in, two bolts turn
    w = add(lambda b: [box(b, 0, .09, CY - h + .004, CY + h - .004, 0, .048)], "wedge", paint("wdg", (.10, .10, .11), .4, .2, .2), .004, (X, 0, CZ + h + .003)); B2 = [add(lambda b: [cyl(b, (-.03, 0, 0), (0, 0, 0), .013, 6), cyl(b, (-.004, 0, 0), (.0, 0, 0), .020, 24)], "wb", M.steel, .001, (X, CY + s * .09, CZ + h + .027)) for s in (-1, 1)]
    if t0 is not None:
        for f_ in range(F0[0], F1[0] + 1):
            t = f_ / FPS; u = ease((t - t_bolt + .55) / .40); key(w, f_, loc=(X - .40 * (1 - u), 0, CZ + h + .003))
            for j, o in enumerate(B2): key(o, f_, loc=(X - .40 * (1 - u) - .018 * (1 - ease((t - t_bolt) / .7)), CY + (2 * j - 1) * .09, CZ + h + .027), rot=(9.4 * ease((t - t_bolt) / .75), 0, 0))
    return X
def half(b, a, r, s, d, n=18):
    P = [(a * -1, 0), (-r, 0)] + [(-r * math.cos(q), r * math.sin(q)) for q in np.linspace(0, math.pi, n)[1:-1]] + [(r, 0), (a, 0), (a, a), (-a, a)]; P = [(y, z * s + s * .0008) for y, z in P]
    F_, K = [[b.verts.new((x, y, z)) for y, z in P] for x in (0, d)]; m = len(P); [b.faces.new((F_[i], F_[(i + 1) % m], K[(i + 1) % m], K[i])) for i in range(m)]
    for V in (F_, K):                                    # end faces as a fan of quads, so the round cut stays clean
        mid = n // 2; top = [V[-1], V[-2]]; arc = V[1:1 + n]; b.faces.new([V[0]] + arc[:mid] + [V[-1]]); b.faces.new(arc[mid - 1:] + [V[-3], V[-2]][:2] + [V[-1]])
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:])
def arcs(b, R, s, r, n=20): tube(b, [(0, -R * math.cos(q), s * R * math.sin(q) + s * .001) for q in np.linspace(.03, math.pi - .03, n)], r, n=8)
def build(f0, f1):
    begin(f0, f1); bounce(); dark(.05); lamp(2.1, DY, Z_CEIL - .05, 20); area((2.2, 6.5, -1.6), (3.5, 7.4, -2.1), 10); area((2.6, 8.2, -2.0), (3.5, 7.4, -2.1), 4, (.7, .82, 1.)); frame(66.2)
    cuts([(66.1, [(66.1, (2.55, 6.95, -1.95), (3.5, 7.40, -2.12), 34), (67.4, (2.62, 7.05, -1.98), (3.5, 7.40, -2.11), 36), (68.66, (2.78, 7.12, -1.96), (3.5, 7.40, -2.06), 38)])], f0, f1); linear()
PTS = dict(a=(3.5, 7.4, -1.85))
