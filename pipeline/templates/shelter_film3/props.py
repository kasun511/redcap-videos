# props.py: the small things of part 2. front looks to -x (to the camera in front of the desk), z up, origin at the bottom centre
from shel import *
ZT = Z_FL + .78; DY = 7.4; WX = XW - .005                # desk top, desk centre, wall behind the desk
def add(fn, name, mat, bev=.003, loc=(0, 0, 0), par=None, **k):
    bm = bmesh.new(); fn(bm); o = fin(bm, name, mat, bev, loc, **k)
    if par: o.parent = par
    o["dest"] = list(o.location); o["top"] = .2; o["sx"] = o["sy"] = .2; return o
def put(o, t, way=(-.55, 0, .12), dur=.42):
    """comes in and stops in its place at t. children stay hidden with it"""
    arrive(o, t, way, dur, rig=False); f0 = int((t - dur) * FPS)
    def ch(p):
        for c in p.children: key(c, F0[0], hide=f0 > F0[0]); f0 > F0[0] and key(c, f0, hide=False); ch(c)
    ch(o); return o
def fall(o, t, h=.6, spin=0., bounce=.02):
    """drops on its place and lands at t"""
    d = Vector(o["dest"]); r0 = o.rotation_euler.copy(); tf = math.sqrt(2 * h / 9.8); f0 = int((t - tf) * FPS); key(o, F0[0], hide=f0 > F0[0]); f0 > F0[0] and key(o, f0, hide=False)
    def ch(p):
        for c in p.children: key(c, F0[0], hide=f0 > F0[0]); f0 > F0[0] and key(c, f0, hide=False); ch(c)
    ch(o)
    for f in frames(t - tf, t + .3):
        u = f / FPS - t; z = h - 4.9 * (u + tf) ** 2 if u < 0 else bounce * max(0, 1 - ((u - .07) / .07) ** 2) if u < .14 else 0; key(o, f, loc=d + Vector((0, 0, z)), rot=(r0[0] + (spin * -u if u < 0 else 0), r0[1], r0[2]))
    return o
def tube(bm, P, r, closed=False, n=12, caps=True):
    """a smooth round bar along points"""
    P = [Vector(p) for p in P]; m = len(P); R = []; up = None
    for i in range(m):
        a = P[(i - 1) % m] if closed or i else P[i]; b = P[(i + 1) % m] if closed or i < m - 1 else P[i]; d = (b - a).normalized()
        u = d.orthogonal().normalized() if up is None else (up - d * up.dot(d)).normalized(); up = u; w = d.cross(u); R.append([bm.verts.new(P[i] + (u * math.cos(k / n * 6.283185) + w * math.sin(k / n * 6.283185)) * r) for k in range(n)])
    [bm.faces.new((A[k], A[(k + 1) % n], B_[(k + 1) % n], B_[k])) for A, B_ in zip(R, R[1:] + ([R[0]] if closed else [])) for k in range(n)]
    if not closed and caps: bm.faces.new(R[0][::-1]); bm.faces.new(R[-1])
def ring(R, c=(0, 0, 0), ax="x", n=48): return [Vector(c) + (Vector((0, math.cos(a), math.sin(a))) if ax == "x" else Vector((math.cos(a), 0, math.sin(a))) if ax == "y" else Vector((math.cos(a), math.sin(a), 0))) * R for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]]
def heart(bm, s, d=.004, c=(0, 0, 0)):
    P = []
    for i in range(40): a = i / 40 * 2 * math.pi; P.append((16 * math.sin(a) ** 3 / 34 * s, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 34 * s))
    A = [bm.verts.new((c[0] - d, c[1] + y, c[2] + z)) for y, z in P]; B = [bm.verts.new((c[0], c[1] + y, c[2] + z)) for y, z in P]; bm.faces.new(A); bm.faces.new(B[::-1]); [bm.faces.new((A[i], B[i], B[(i + 1) % 40], A[(i + 1) % 40])) for i in range(40)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
def text(s, size, mat, loc, par=None, ext=.0015, rz=-math.pi / 2):
    c = bpy.data.curves.new("txt", "FONT"); c.body = s; c.size = size; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = ext; o = link(bpy.data.objects.new("txt", c)); c.materials.append(mat); o.location = loc; o.rotation_euler = (math.pi / 2, 0, rz)
    if par: o.parent = par
    return o
def mug(y, x=XW - .36, col=None, hrt=True):
    col = col or M.white; g = add(lambda b: [cyl(b, (0, 0, 0), (0, 0, .095), .042, 40), cyl(b, (0, 0, .094), (0, 0, .097), .044, 40)], "mug", col, .003, (x, y, ZT)); add(lambda b: tube(b, [(0, .038 + .030 * math.sin(p), .048 + .030 * math.cos(p)) for p in np.linspace(.05, 3.09, 26)], .0062), "ear", col, 0, par=g); add(lambda b: cyl(b, (0, 0, .0975), (0, 0, .0985), .037, 32), "tea", plain("tea", (.05, .018, .006), .1), 0, par=g)
    if hrt: add(lambda b: heart(b, .034, .003, (-.0405, 0, .048)), "mh", M.red, 0, par=g)
    return g
def calendar(y=DY, z=ZT + .62, w=.70, h=.44, last=True, marks=None):
    """14 squares. returns the list of the marks"""
    p = add(lambda b: box(b, -.012, 0, -w / 2, w / 2, -h / 2, h / 2), "cal", paint("paper", (.70, .67, .58), .8, 0, .08), .002, (WX, y, z)); ink = plain("ink", (.03, .03, .03), .6); add(lambda b: box(b, -.016, 0, -w / 2, w / 2, h / 2 - .075, h / 2), "calt", M.red, .002, par=p); cw = w / 7; ch = (h - .095) / 2; g = lambda i: (w / 2 - cw * (i % 7 + .5), h / 2 - .085 - ch * (i // 7 + .5))
    add(lambda b: [box(b, -.0135, -.011, w / 2 - cw * i - .0012, w / 2 - cw * i + .0012, -h / 2 + .01, h / 2 - .08) for i in range(1, 7)] + [box(b, -.0135, -.011, -w / 2 + .01, w / 2 - .01, h / 2 - .085 - ch - .0012, h / 2 - .085 - ch + .0012)], "cell", ink, 0, par=p); X = []
    for i in range(14):
        cy, cz = g(i); text(str(i + 1), .036, ink, (-.0135, cy + cw * .28, cz + ch * .31), p, .0005); q = .030
        o = add(lambda b: [cyl(b, (0, -q, -q), (0, q, q), .0045, 8), cyl(b, (0, -q, q), (0, q, -q), .0045, 8)], "x", M.red, 0, (-.015, cy, cz - .012), p); X.append(o)
    if last: cy, cz = g(13); add(lambda b: heart(b, .058, .004, (-.0145, cy, cz - .012)), "ch", M.red, 0, par=p)
    for i, o in enumerate(X):
        t = marks[i] if marks and i < len(marks) else None; key(o, F0[0], hide=not (t is not None and t * FPS <= F0[0]))
        if t is not None and t * FPS > F0[0]: key(o, int(t * FPS), hide=False)
    return p, X
def bottle(x, y, m):
    o = add(lambda b: [cyl(b, (0, 0, 0), (0, 0, .19), .040, 32), cyl(b, (0, 0, .19), (0, 0, .235), .040, 32, r2=.016), cyl(b, (0, 0, .235), (0, 0, .25), .015, 20), cyl(b, (0, 0, .05), (0, 0, .058), .0415, 32), cyl(b, (0, 0, .13), (0, 0, .138), .0415, 32)], "bottle", m, .002, (x, y, ZT)); add(lambda b: cyl(b, (0, 0, .25), (0, 0, .272), .017, 24), "cap", M.cap, .002, par=o); return o
def tin(x, y, z, m, lab="BEANS"):
    o = add(lambda b: [cyl(b, (0, 0, 0), (0, 0, .115), .0405, 44), cyl(b, (0, 0, 0), (0, 0, .004), .0425, 44), cyl(b, (0, 0, .111), (0, 0, .115), .0425, 44)], "tin", M.can, .001, (x, y, z)); add(lambda b: cyl(b, (0, 0, .012), (0, 0, .103), .0412, 44), "label", m, 0, par=o); ink = plain("cream", (.75, .70, .55), .6)
    for i, c in enumerate(lab): a = (i - (len(lab) - 1) / 2) * -.36; text(c, .030, ink, (-math.cos(a) * .0416, math.sin(a) * .0416, .060), o, .0006, -math.pi / 2 - a)
    return o
def opener():
    o = add(lambda b: [box(b, -.006, .006, -.012, .012, 0, .15), box(b, -.006, .006, .016, .040, .0, .15), cyl(b, (-.012, .010, .165), (.012, .010, .165), .020, 28), cyl(b, (-.020, .034, .155), (-.004, .034, .155), .013, 22)], "opener", M.steel, .003); add(lambda b: [box(b, -.010, .010, -.016, .016, -.004, .085), box(b, -.010, .010, .013, .044, -.004, .085)], "og", M.red, .005, par=o); add(lambda b: [box(b, -.040, -.030, -.028, .048, .158, .174), cyl(b, (-.04, .010, .166), (-.008, .010, .166), .006, 12)], "key", M.steel, .002, par=o); return o
def scissors():
    e = link(bpy.data.objects.new("sc", None)); H = []
    for s in (-1, 1):
        o = add(lambda b: [box(b, -.002 + .003 * s, .002 + .003 * s, -.010, .010, 0, .13), box(b, -.004 + .003 * s, .004 + .003 * s, -.006, .006, -.06, 0)], "blade", M.steel, .002, par=e); add(lambda b: tube(b, [(.003 * s, .018 * s + math.cos(p) * .024, -.085 + math.sin(p) * .030) for p in np.linspace(0, 6.2832, 37)[:-1]], .006, True), "ring", M.red, 0, par=o); H.append(o)
    e["dest"] = [0, 0, 0]; e["top"] = .1; e["sx"] = e["sy"] = .1; return e, H
def desk(x0=XW - .66, w=1.05): return boxes("desk", [(x0, XW - .02, DY - w, DY + w, ZT - .05, ZT)] + [(xx, xx + .06, yy, yy + .06, Z_FL, ZT - .05) for xx in (x0 + .04, XW - .10) for yy in (DY - w + .05, DY + w - .11)], M.wood, .006)
def dark(v=.05, c=(.02, .03, .05)):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get("Background"); bg.inputs[0].default_value = (*c, 1); bg.inputs[1].default_value = v
def area(loc, to, e, col=(1, .80, .55), s=.6):
    l = bpy.data.lights.new("ar", "AREA"); l.energy = e; l.color = col; l.size = s; o = link(bpy.data.objects.new("ar", l)); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return l
def fade(l, P):
    for t, v in P: l.energy = v; l.keyframe_insert("energy", frame=int(t * FPS))
def begin(f0, f1, st=True): reset(); F0[0], F1[0] = f0, f1; mats(); st and structure()
def ease_key(o, t0, t1, a, b, what="loc"):
    a, b = Vector(a), Vector(b)
    for f in frames(t0 - .02, t1 + .02): u = ease((f / FPS - t0) / (t1 - t0)); key(o, f, **{what: a.lerp(b, u)})
