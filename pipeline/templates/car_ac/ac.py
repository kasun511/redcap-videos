# ac.py : parts of a car air conditioning. 1 unit = 1 cm. x right, y away from us, z up
from fx import *
BT = 60 / 110
HOTC, COLDC, LIQC = (1., .30, .05), (.16, .55, 1.), (.10, .80, .85)
def mta():
    mt(); T.alu = metal("alu", (.66, .68, .70), .30, .3, 1.6, .02); T.alud = metal("alud", (.30, .31, .33), .36, .2, 1.4, .03); T.brass = metal("brass", (.95, .66, .28), .24, 0, 5., .012); T.iron = metal("iron", (.30, .31, .33), .42, 0, 9., .05); T.hot = lit("hot", HOTC, 4.); T.cold = lit("cold", COLDC, 3.2); T.liq = lit("liq", LIQC, 2.2); T.gls = plast("glossb", (.008, .008, .010), .07, 1.); T.xh = xray("xhot", (1., .42, .12), .5, .014, 3.2); T.xl = xray("xliq", (.20, .80, 1.), .62, .03, 2.6); T.belt = plast("belt", (.012, .012, .013), .6); T.foam = plast("foam", (.34, .33, .30), .9)
def E(m): return m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
def posm(name, axis, L, e=3.5):
    """a glowing colour that depends on the place: L = [(coordinate, colour)]. hot gas turns into cold liquid on its way"""
    m, t, s = nt(name); K = t.links.new; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; sp = N(t, "ShaderNodeSeparateXYZ"); K(g, sp.inputs[0]); lo, hi = L[0][0], L[-1][0]; mr = N(t, "ShaderNodeMapRange"); mr.inputs["From Min"].default_value = lo; mr.inputs["From Max"].default_value = hi; K(sp.outputs[axis], mr.inputs["Value"]); c = ramp(t, mr.outputs["Result"], [((x - lo) / (hi - lo), c) for x, c in L]); K(c, s.inputs["Emission Color"]); K(c, s.inputs["Base Color"]); s.inputs["Emission Strength"].default_value = e; return m
def xpos(name, axis, L, k=.62, base=.03, pw=2.6):
    """glass whose rim glows in the colour of the place"""
    m = xray(name, (1, 1, 1), k, base, pw); t = m.node_tree; K = t.links.new; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; sp = N(t, "ShaderNodeSeparateXYZ"); K(g, sp.inputs[0]); lo, hi = L[0][0], L[-1][0]; mr = N(t, "ShaderNodeMapRange"); mr.inputs["From Min"].default_value = lo; mr.inputs["From Max"].default_value = hi; K(sp.outputs[axis], mr.inputs["Value"]); c = ramp(t, mr.outputs["Result"], [((x - lo) / (hi - lo), c) for x, c in L])
    for n in t.nodes:
        if n.type in ("EMISSION", "BSDF_GLOSSY"): K(c, n.inputs["Color"])
    return m
def fcs(o):
    for l in o.animation_data.action.layers:
        for st in l.strips:
            for cb in st.channelbags: yield from cb.fcurves
def path(P, smooth=True, cyc=False):
    o = wire("path", P, 0., T.dark, None, cyc, smooth); o.data.bevel_depth = 0; o.data.use_path = True; o.data.resolution_u = 12; o.hide_render = True; return o
_bm = {}
def bead(r, off, mat, seg=2):
    k = (round(r, 3), tuple(round(x, 3) for x in off), mat.name, seg)
    if k not in _bm or _bm[k][0] is not bpy.context.scene:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=seg, radius=r); bmesh.ops.translate(bm, verts=bm.verts, vec=off); me = bpy.data.meshes.new("bead"); bm.to_mesh(me); bm.free(); me.materials.append(mat); me.shade_smooth(); _bm[k] = (bpy.context.scene, me)
    return _bm[k][1]
def flow(P, n, mat, cyc, r=.12, spread=.4, seed=1, on=None, off=None, smooth=True, var=14, seg=2, flat=1., par=None):
    """n beads run along P, one trip takes cyc seconds. on / off: the flow starts at the beginning of the way / dries up"""
    R = random.Random(seed); c = path(P, smooth) if isinstance(P, list) else P; O = []; V = []
    if par: c.parent = par
    for i in range(var): a, q = R.uniform(0, 2 * math.pi), spread * math.sqrt(R.random()); V.append(bead(r * R.uniform(.6, 1.3), (q * math.cos(a), 0, q * math.sin(a) * flat), mat, seg))
    for i in range(n):
        o = obj("fl", R.choice(V)); k = o.constraints.new("FOLLOW_PATH"); k.target = c; k.use_fixed_location = True; k.use_curve_follow = True; k.forward_axis = "FORWARD_Y"; k.up_axis = "UP_Z"; C = cyc * FPS; f0 = F0[0] - (i + R.random() * .6) / n * C; k.offset_factor = 0.; k.keyframe_insert("offset_factor", frame=f0); k.offset_factor = 1.; k.keyframe_insert("offset_factor", frame=f0 + C - .01)
        for fc in fcs(o): m = fc.modifiers.new("CYCLES")
        if on is not None: w = f0 + math.ceil((on * FPS - f0) / C) * C; key(o, F0[0], hide=True); key(o, int(math.ceil(w)) + 1, hide=False)
        if off is not None: w = f0 + math.ceil((off * FPS - f0) / C) * C; key(o, int(w), hide=True)
        O.append(o)
    return O
def tube(P, r, mat=None, smooth=True, par=None): o = wire("tube", P, r, mat or T.x, par, False, smooth); o.data.bevel_resolution = 6; o.data.use_fill_caps = False; o.data.resolution_u = 10; return o
def turn(o, axis, fn, a, b, step=1):
    for f in range(a, b + 1, step): r = [0, 0, 0]; r[axis] = fn(f / FPS); key(o, f, rot=tuple(r))
def spun(t, L):
    """angle of a wheel whose speed changes: L = [(t, turns per second)], straight lines between"""
    s = 0.
    for (t0, v0), (t1, v1) in zip(L, L[1:]):
        if t <= t0: break
        q = min(t, t1); v = v0 + (v1 - v0) * (q - t0) / max(1e-6, t1 - t0); s += (v0 + v) / 2 * (q - t0)
    if t > L[-1][0]: s += L[-1][1] * (t - L[-1][0])
    return s * 2 * math.pi
def ring(r0, r1, th, mat, par=None, loc=(0, 0, 0), n=64, holes=(), bev=.03):
    c = lambda r, x=0, y=0, m=n: [(x + r * math.cos(2 * math.pi * i / m), y + r * math.sin(2 * math.pi * i / m)) for i in range(m)]; return sheet("ring", [c(r1)] + ([c(r0)] if r0 else []) + [c(h[2], h[0], h[1], 28) for h in holes], th, mat, bev, loc, par)
def bolt(p, r=.35, par=None, h=.3, mat=None): o = rod("bolt", (p[0], p[1], p[2]), (p[0], p[1], p[2] + h), r, mat or T.steel, par, 6, .04); return o
def snow(s, mat, par=None, w=.05, th=.02, loc=(0, 0, 0)):
    e = empty("snow"); e.location = loc; e.parent = par
    for k in range(6):
        g = empty("arm"); g.parent = e; g.rotation_euler = (0, 0, k * math.pi / 3); wire("a", [(0, 0, 0), (0, s, 0)], w, mat, g, False, False)
        for q in (.45, .72): [wire("b", [(0, s * q, 0), (d * s * .24, s * (q + .22), 0)], w * .85, mat, g, False, False) for d in (-1, 1)]
    return e
# ------------------------------------------------ the dashboard with the button
def dash():
    """a modern dashboard: a wide flat screen and a row of glass buttons. the AC button sits at 0,0,0 and faces us (-y)"""
    e = empty("dash"); W = 46; bx("slab", (-W, W, 1.0, 9, -5.2, 2.6), T.gls, .5, e); lth = plast("leather", (.055, .032, .020), .55); bx("pad", (-W, W, .4, 16, -19, -5.5), lth, 1.6, e); wire("st", [(-W, .35, -6.6), (W, .35, -6.6)], .055, T.copper, e, False, False); bx("trim", (-W, W, .75, 1.3, 2.55, 2.85), T.copper, .08, e)
    s = empty("scr"); s.parent = e; s.location = (0, 1.3, 12.2); s.rotation_euler = (math.pi / 2 - .12, 0, 0); sheet("glass", [rr(38, 17, 1.4)], .7, T.gls, .12, (0, 0, 0), s); sc = lit("scrb", (.012, .022, .034), 1.); sheet("pan", [rr(36.6, 15.6, 1.)], .05, sc, .01, (0, 0, .37), s); ui, u2, u3 = lit("u1", (1., .52, .16), 1.5), lit("u2", (.30, .62, .75), .8), lit("u3", (.85, .88, .9), 1.1); glyph("22°", 4.4, u3, .01, (-11.5, .6, .41), (0, 0, 0), s, FB); glyph("CLIMATE", .9, u2, .01, (-11.5, 5.6, .41), (0, 0, 0), s, FB); sheet("cd", [rr(15, 11.8, 1.2), rr(14.8, 11.6, 1.1)], .03, u2, .005, (8.2, 0, .41), s)
    for i, h in enumerate((1.2, 2., 3.2, 4.4, 3.4, 2.4, 1.5)): sheet("bar", [rr(1.1, h, .3)], .03, ui if i == 3 else u2, .005, (4.1 + 1.4 * i, -3.4 + h / 2, .41), s)
    B = []; led = lit("led", (1., .46, .10), .12); led.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.03, .02, .015, 1); ic = lit("icon", (.80, .86, .92), .55); fr = metal("rimm", (.55, .40, .26), .25)
    for i, x in enumerate((-15.2, -7.6, 0, 7.6, 15.2)):
        g = empty("btn"); g.parent = e; g.location = (x, 0, 0); q = empty("face"); q.parent = g; q.rotation_euler = (math.pi / 2, 0, 0); sheet("rim", [rr(6.6, 4.2, .9), rr(6.3, 3.9, .78)], .5, fr, .05, (0, 0, -.75), q); k = empty("cap"); k.parent = q; sheet("cap", [rr(6.2, 3.8, .74)], .9, plast(f"cap{i}", (.018, .018, .022), .16, .8), .14, (0, 0, 0), k); B.append(k); z = .47
        m = ic if i != 2 else lit("icac", (.80, .86, .92), .6)
        if i == 2: snow(.78, m, k, .045, .02, (-1.35, .28, z)); glyph("A/C", 1.15, m, .01, (1.05, .28, z), (0, 0, 0), k, FB); sheet("ledb", [rr(2.2, .22, .10)], .04, led, .005, (0, -1.28, z), k); T.acic = m
        elif i == 1:
            for j in range(4): a = j * math.pi / 2; wire("fb", [(0, 0, z), (.5 * math.cos(a), .5 * math.sin(a), z), (.85 * math.cos(a + .8), .85 * math.sin(a + .8), z)], .09, m, k)
        elif i == 3: wire("ar", [(-1.1, .1, z), (-.5, .75, z), (.7, .75, z), (1.1, .2, z), (.7, -.5, z), (-.7, -.5, z)], .07, m, k); wire("ah", [(-.35, -.15, z), (-.75, -.5, z), (-.35, -.85, z)], .07, m, k, False, False)
        elif i == 0: wire("se", [(-.8, .9, z), (-.65, -.5, z), (.8, -.5, z)], .11, m, k); [wire("sa", [(-.1 + .42 * j, .1, z), (0 + .42 * j, .4, z), (-.1 + .42 * j, .7, z)], .05, m, k) for j in range(3)]
        else: [wire("wi", [(-.9, .6 - .45 * j, z), (.9, .6 - .45 * j, z)], .07, m, k, False, False) for j in range(3)]
    v = empty("vent"); v.parent = e; return e, B, led
def press(k, t, dur=.16, d=.34):
    """a button goes down and comes back"""
    for f in frames(t - .1, t + .7): q = f / FPS - t; u = ease((q + .07) / .07) * (1 - ease((q - .10) / dur)); key(k, f, loc=(0, 0, -d * u))
def dash_light(k=1.):
    alight((-16, -26, 16), (0, 0, 0), 12, 6. * k, (1., .74, .46), 6, False); alight((18, -16, 8), (0, 0, 0), 5, 7. * k, (1., .45, .16), 16); alight((-12, -14, -10), (0, 0, 0), 6, 3.2 * k, (.36, .72, .90), 12); alight((2, -22, 4), (0, 0, 0), 9, 2.4 * k, (1., .84, .66), 2); bokeh(0, 46, 26, 44, 16, 26, (.8, 2.6), 5, 2.2)
# ------------------------------------------------ compressor: pulley with magnet clutch (axis = y, front = -y) and the glass body
def pulley(par=None):
    """returns (wheel that the belt turns, plate that turns the compressor, coil glow)"""
    g = empty("pul"); g.parent = par; wh = empty("wh"); wh.parent = g; q = empty("q"); q.parent = wh; q.rotation_euler = (math.pi / 2, 0, 0)
    for i in range(7): ring(4.6, 6.35 if i % 2 == 0 else 6.0, .32, T.iron, q, (0, 0, -1.9 + .32 * i), 72)
    ring(3.0, 6.1, .35, T.alu, q, (0, 0, .2), 72, [(4.6 * math.cos(a), 4.6 * math.sin(a), .42) for a in np.arange(8) * math.pi / 4]); cg = lit("coil", (1., .42, .08), .0); co = empty("co"); co.parent = g; co.rotation_euler = (math.pi / 2, 0, 0)
    for i in range(6): wire("cw", [(3.9 * math.cos(a), 3.9 * math.sin(a), -2.0 + .26 * i) for a in np.linspace(0, 2 * math.pi, 48, False)], .13, T.copper, co, True)
    wire("cg", [(3.9 * math.cos(a), 3.9 * math.sin(a), -.38) for a in np.linspace(0, 2 * math.pi, 48, False)], .10, cg, co, True); pl = empty("pl"); pl.parent = g; p = empty("p"); p.parent = pl; p.rotation_euler = (math.pi / 2, 0, 0); ring(1.5, 5.2, .30, T.steel, p, (0, 0, .62), 72, [(3.5 * math.cos(a), 3.5 * math.sin(a), .36) for a in np.arange(6) * math.pi / 3 + .5]); ring(0, 1.9, .5, T.alud, p, (0, 0, .85), 40); [bx("sp", (1.2, 4.4, -.42, .42, .80, .92), T.brass, .03, h) for h in [(lambda h: (setattr(h, "parent", p), setattr(h, "rotation_euler", (0, 0, k * 2 * math.pi / 3)), h)[2])(empty("h")) for k in range(3)]]; bolt((0, 0, 1.1), .6, p, .45, T.brass); return wh, pl, cg
NC, RC, TLT = 7, 3.0, .33
def compressor(par=None, glass=True):
    """axis = y: the shaft runs from the pulley (y = 0) back to the valve plate (y = 14). pistons stand around it"""
    g = empty("comp"); g.parent = par; body = T.x if glass else T.alud; q = empty("q"); q.parent = g; q.rotation_euler = (-math.pi / 2, 0, 0)   # local z = world y
    if glass: o = rod("shell", (0, 2.2, 0), (0, 15.4, 0), 5.3, T.x, g, 64, .3); [ring(4.9, 5.5, .5, T.alud, q, (0, 0, z), 64) for z in (2.4, 7.2, 13.6, 17.)]
    sh = empty("sh"); sh.parent = g; rod("shaft", (0, -.5, 0), (0, 13.4, 0), .62, T.steel, sh, 32, .04); sw = empty("sw"); sw.parent = sh; sw.location = (0, 5., 0); sw.rotation_euler = (TLT, 0, 0); s2 = empty("s2"); s2.parent = sw; s2.rotation_euler = (math.pi / 2, 0, 0); ring(.7, 4.2, .55, T.brass, s2, (0, 0, 0), 72, (), .08); ring(.7, 1.5, 1.5, T.steel, s2, (0, 0, 0), 40); PI_ = []
    for i in range(NC):
        a = 2 * math.pi * i / NC; x, z = RC * math.sin(a), RC * math.cos(a); p = empty("pis"); p.parent = g; p.location = (x, 5, z); p.rotation_euler = (0, a, 0); rod("hd", (0, 4.9, 0), (0, 7.3, 0), 1.02, T.alu, p, 36, .06); [wire("rg", [(1.03 * math.cos(w), y, 1.03 * math.sin(w)) for w in np.linspace(0, 2 * math.pi, 28, False)], .05, T.dark, p, True) for y in (6.6, 6.95)]; rod("nk", (0, .9, 0), (0, 5., 0), .50, T.alu, p, 24, .05); [bx("jw", (-.5, .5, y, y + .5, -.3, 1.6), T.alu, .1, p) for y in (-1.15, .65)]; bx("br", (-.5, .5, -1.15, 1.15, 1.35, 1.65), T.alu, .1, p); PI_.append((p, a)); rod("bore", (x, 8.6, z), (x, 13.5, z), 1.12, T.xc if glass else body, g, 36, .02)
    ring(0, 4.9, .3, T.steel, q, (0, 0, 13.7), 64, [(RC * math.sin(2 * math.pi * i / NC) * k, -RC * math.cos(2 * math.pi * i / NC) * k, .26) for i in range(NC) for k in (.84, 1.16)]); return g, sh, PI_
def swy(w, th): return -RC * math.tan(TLT) * math.cos(w - th)   # where the tilted disc stands along y at the angle w, when the shaft has turned by th
def run_comp(sh, P, fn, a, b):
    for f in range(a, b + 1):
        th = fn(f / FPS); key(sh, f, rot=(0, th, 0))
        for p, w in P: key(p, f, loc=(RC * math.sin(w), 5. + swy(w, th), RC * math.cos(w)))
def squeeze(P, fn, a, b, par=None, n=9, seed=2):
    """gas beads in every cylinder: sucked in, squeezed, pushed out. blue when it has room, orange when it is tight"""
    R = random.Random(seed); M_ = []
    for p, w in P:
        m = lit("gas", COLDC, 2.); s = m.node_tree.nodes["Principled BSDF"]; B = [(R.uniform(-.7, .7), R.random(), R.uniform(-.7, .7)) for _ in range(n)]; O = [obj("g", bead(.15, (0, 0, 0), m)) for _ in B]
        for o in O: o.parent = par
        for f in range(a, b + 1):
            th = fn(f / FPS); y0 = 12.3 + swy(w, th) + .18; y1 = 13.45; q = 1 - (y1 - y0) / 2.1; up = math.sin(w - th) < 0; k = max(0, min(1, q)) ** 1.6 * (1 if up else .25)
            if f % 2 == 0: c = [COLDC[i] + (HOTC[i] - COLDC[i]) * k for i in range(3)]; s.inputs["Emission Color"].default_value = (*c, 1); s.inputs["Emission Color"].keyframe_insert("default_value", frame=f); s.inputs["Emission Strength"].default_value = 2 + 5 * k; s.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
            for o, (x, u, z) in zip(O, B): key(o, f, loc=(RC * math.sin(w) + x, y0 + (y1 - y0) * u, RC * math.cos(w) + z))
# ------------------------------------------------ heat exchangers
def core(w, h, d, nt_=9, mat=None, fin=None, par=None, glass=True, fp=.34):
    """a radiator block in the x-z plane: flat tubes along x, thin fins between them"""
    g = empty("core"); g.parent = par; fin = fin or T.alu; gap = h / nt_; th = gap * .30; Z = [-h / 2 + gap * (i + .5) for i in range(nt_)]
    for z in Z: bx("ft", (-w / 2, w / 2, -d / 2, d / 2, z - th / 2, z + th / 2), mat or T.xl if glass else fin, th * .42, g)
    bm = bmesh.new(); n = int(w / fp)
    for z in Z[:-1]:
        z0, z1 = z + th / 2, z + gap - th / 2; L = []
        for i in range(n + 1): x = -w / 2 + .1 + (w - .2) * i / n; zz = z0 if i % 2 else z1; L.append((bm.verts.new((x, -d / 2 + .05, zz)), bm.verts.new((x, d / 2 - .05, zz))))
        for (a, b_), (c, e) in zip(L, L[1:]): bm.faces.new((a, b_, e, c))
    me = bpy.data.meshes.new("fins"); bm.to_mesh(me); bm.free(); me.materials.append(fin); o = obj("fins", me); so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = .018; o.parent = g; return g, Z
def fan(r, n=7, mat=None, par=None, hub=.3, th=.25):
    """a fan that blows along y"""
    e = empty("fan"); e.parent = par; rod("hub", (0, -.7, 0), (0, .7, 0), r * hub, mat or T.dark, e, 40, .12); bm = bmesh.new()
    for k in range(n):
        a0 = 2 * math.pi * k / n; L = []
        for i in range(9): q = i / 8; rr_ = r * (hub * .9 + (1 - hub * .9) * q); sw = a0 + .35 * q ** 1.5; w = .50 * (1 - .25 * q); tl = .75 - .35 * q; L.append([bm.verts.new((rr_ * math.sin(sw + w * u), tl * r * .28 * u, rr_ * math.cos(sw + w * u))) for u in (-1, -.33, .33, 1)])
        for A_, B_ in zip(L, L[1:]): [bm.faces.new((A_[j], A_[j + 1], B_[j + 1], B_[j])) for j in range(3)]
    me = bpy.data.meshes.new("bl"); bm.to_mesh(me); bm.free(); me.materials.append(mat or T.dark); me.shade_smooth(); o = obj("bl", me); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = th; o.parent = e; return e
def cage(r, h, n=36, mat=None, par=None):
    """the blower wheel: a drum of small blades, axis = z"""
    e = empty("cage"); e.parent = par; bm = bmesh.new()
    for k in range(n):
        a = 2 * math.pi * k / n; L = [[bm.verts.new((rr_ * math.cos(a + w), rr_ * math.sin(a + w), z)) for rr_, w in ((r * .80, 0), (r * .90, .05), (r, .17))] for z in (-h / 2, h / 2)]; [bm.faces.new((L[0][j], L[0][j + 1], L[1][j + 1], L[1][j])) for j in range(2)]
    me = bpy.data.meshes.new("cg"); bm.to_mesh(me); bm.free(); me.materials.append(mat or T.alud); o = obj("cg", me); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .10; o.parent = e; ring(r * .78, r * 1.01, .3, mat or T.alud, e, (0, 0, h / 2)); ring(0, r * 1.01, .3, mat or T.alud, e, (0, 0, -h / 2)); return e
def tile(c, s=8., par=None, rim=None):
    e = empty("tile"); e.parent = par; e.location = c; e.rotation_euler = (math.pi / 2, 0, 0); sheet("tg", [rr(s, s, s * .17)], .6, T.x, .1, (0, 0, 0), e); sheet("tb", [rr(s * .97, s * .97, s * .16)], .1, T.gls, .02, (0, 0, -.4), e); sheet("te", [rr(s * 1.03, s * 1.03, s * .18), rr(s * .985, s * .985, s * .165)], .3, rim, .04, (0, 0, .2), e); return e
def drops(pts, r, mat): return [obj("dr", bead(r * q, (0, 0, 0), mat, 3), p) for p, q in pts]
def waterm(name="water"):
    return xray(name, (.62, .86, 1.), .95, .10, 1.5)
class Path3:
    """a smooth way in space, measured in cm"""
    def __init__(s, P):
        from scipy.interpolate import PchipInterpolator as I; P = np.array(P, float); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; x = I(q, P)(np.linspace(0, q[-1], 1200)); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(x, axis=0), axis=1))]; s.x, s.l, s.L = x, l, l[-1]
    def __call__(s, a): return np.array([np.interp(a, s.l, s.x[:, i]) for i in range(3)])
def ecu(c, t0, sc=1.):
    """the computer: a green board with chips; a wave of light runs over it at t0"""
    e = empty("ecu"); e.location = c; e.scale = (sc,) * 3; bx("pcb", (-9.6, 9.6, -9.6, 9.6, -.3, 0), T.pcb, .05, e); R = random.Random(3); bx("cpu", (-3, 3, -3, 3, .05, .8), T.black, .1, e); d, G = die(e, 0, 5); d.location = (0, 0, .84); d.scale = (9.5, 9.5, 8); d.rotation_euler = (math.pi, 0, 0)
    for i, s in enumerate(G): keyv(s, [(t0 - 1, .05), (t0 + .25 + .08 * i, .05), (t0 + .32 + .08 * i, 7.), (t0 + .7, 1.4)] + [q for k in range(1, 18) for q in ((t0 + .7 + .2727 * k, 1.2), (t0 + .74 + .2727 * k, 4.5 - i))])
    for s in (-1, 1): [bx("leg", (x - .09, x + .09, s * 3 if s > 0 else -3.6, 3.6 if s > 0 else -3, 0, .16), T.gold, .02, e) for x in np.linspace(-2.7, 2.7, 13)]; [bx("leg", (s * 3 if s > 0 else -3.6, 3.6 if s > 0 else -3, x - .09, x + .09, 0, .16), T.gold, .02, e) for x in np.linspace(-2.7, 2.7, 13)]
    tr = lit("trace", (1., .50, .12), .2); keyv(E(tr), [(t0 - 1, .15), (t0, .15), (t0 + .1, 6.), (t0 + .5, 1.5), (t0 + 9, 1.2)])
    for i in range(26): y = R.uniform(-8.5, 8.5); x1 = R.uniform(-5, -3.7); wire("tr", [(-9.5, y, .03), (x1 - abs(y * .25) * .5, y, .03), (x1, y * .32, .03), (-3.6, y * .32, .03)], .05, tr if i % 3 == 0 else T.copper, e, False, False)
    for i in range(46):
        x, y = R.uniform(-9, 9), R.uniform(-9, 9)
        if max(abs(x), abs(y)) < 4.3: continue
        w, h = R.choice(((.5, .3), (.9, .5), (1.3, .9), (.4, .8))); bx("c", (x - w, x + w, y - h, y + h, 0, R.choice((.25, .4, .7))), R.choice((T.black, T.black, T.gold, T.steel, T.or_, T.pvc)), .05, e)
    for x, y in ((7, 6.6), (7, 3.4), (-7.2, -7.4)): rod("cap", (x, y, 0), (x, y, 2.2), 1.1, T.alu, e, 32, .12)
    return e
def belt_path(C):
    """outer line around wheels (x, z, r) given in order, clockwise seen from the front. returns points of the closed belt"""
    P = []; n = len(C)
    def tan(a, b):
        (x0, z0, r0), (x1, z1, r1) = a, b; d = math.hypot(x1 - x0, z1 - z0); th = math.atan2(z1 - z0, x1 - x0); q = math.acos(max(-1, min(1, (r0 - r1) / d))); return th + q
    A_ = [tan(C[i], C[(i + 1) % n]) for i in range(n)]
    for i in range(n):
        x, z, r = C[i]; a0, a1 = A_[i - 1], A_[i]
        while a1 > a0: a1 -= 2 * math.pi
        m = max(2, int((a0 - a1) / .12)); P += [(x + r * math.cos(a0 + (a1 - a0) * k / m), z + r * math.sin(a0 + (a1 - a0) * k / m)) for k in range(m + 1)]
    return P
def belt(P, y, a, b, sp, w=2.1):
    """a flat belt with ribs that really run. sp(t) = length that has passed by"""
    Q = np.array(P + P[:1]); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; L = l[-1]; bm = bmesh.new(); V = []
    for i, (x, z) in enumerate(P):
        d = Q[(i + 1) % len(P)] - Q[i - 1 if i else len(P) - 1]; d /= np.linalg.norm(d); n = np.array([-d[1], d[0]]) * .17; V.append([bm.verts.new((x + s * n[0], y + u, z + s * n[1])) for s, u in ((-1, -w / 2), (1, -w / 2), (1, w / 2), (-1, w / 2))])
    for i in range(len(V)): A_, B_ = V[i], V[(i + 1) % len(V)]; [bm.faces.new((A_[j], A_[(j + 1) % 4], B_[(j + 1) % 4], B_[j])) for j in range(4)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("belt"); bm.to_mesh(me); bm.free(); me.materials.append(T.belt); obj("belt", me); mk = plast("mark", (.50, .46, .40), .6); N_ = int(L / 5.2); rb = []
    for k in range(N_):
        o = bx("mk", (-.35, .35, -w / 2 * .8, w / 2 * .8, .10, .215), mk, .03); rb.append(o)
        for f in range(a, b + 1): s = (k * L / N_ - sp(f / FPS)) % L; i = min(len(l) - 2, int(np.searchsorted(l, s, "right")) - 1); d = Q[i + 1] - Q[i]; u = (s - l[i]) / max(1e-6, l[i + 1] - l[i]); p = Q[i] + d * u; an = math.atan2(d[1], d[0]); key(o, f, loc=(p[0], y, p[1]), rot=(0, -an + (0 if 1 else 0), 0))
    return rb
def belt_on(r, c, a, b, v):
    """the belt that comes from below and goes back down around one wheel"""
    P = [(c[0] + r * math.cos(w), c[2] + r * math.sin(w)) for w in np.linspace(0, math.pi, 30)]; P = [(c[0] + r, c[2] - 60)] + P + [(c[0] - r, c[2] - 60)]; belt(P[::-1] if 0 else P, c[1], a, b, lambda t: -spun(t, v) * r)
def grooved(x, z, r, y, par=None, hub=True, mat=None):
    e = empty("wl"); e.location = (x, y, z); q = empty("q"); q.parent = e; q.rotation_euler = (math.pi / 2, 0, 0)
    for i in range(7): ring(r * .62, r - (.0 if i % 2 == 0 else .28), .32, mat or T.iron, q, (0, 0, -.95 + .32 * i), 72)
    if hub: ring(0, r * .66, .4, T.alud, q, (0, 0, .0), 64, [(r * .44 * math.cos(w), r * .44 * math.sin(w), r * .11) for w in np.arange(5) * 2 * math.pi / 5]); ring(0, r * .2, .9, T.steel, q, (0, 0, .3), 40); bolt((0, 0, .7), r * .12, q, .5)
    return e
def belt_drive(a, b, v):
    """front of the engine: crank wheel, water pump, alternator, tensioner and the AC wheel"""
    C = [(-4, -14, 8.2), (-16, 2, 5.5), (-9, 17, 3.8), (4, 12, 5.0), (15, 15, 3.6), (16, -8, 6.35)]; r0 = C[0][2]; W = []
    for i, (x, z, r) in enumerate(C[:-1]): e = grooved(x, z, r, 0, mat=(T.iron, T.alud, T.iron, T.alud, T.iron)[i]); turn(e, 1, (lambda r: lambda t: spun(t, v) * r0 / r)(r), a, b); W.append(e)
    g = empty("acw"); g.location = (C[-1][0], -1, C[-1][1]); wh, pl, cg = pulley(g); turn(wh, 1, lambda t: spun(t, v) * r0 / 6.35, a, b); pl.location = (0, -.55, 0); cp, sh, P = compressor(g, True); belt(belt_path([(x, z, r + .17) for x, z, r in C]), 0, a, b, lambda t: spun(t, v) * r0)
    blk = metal("block", (.34, .35, .37), .42, 0, 1.2, .10); bx("bl", (-22, 22, 5, 30, -24, 6), blk, 1.2); bx("hd", (-20, 20, 6, 30, 6.5, 16), T.alud, 1.); bx("cv", (-18, 18, 7, 29, 16.5, 22), plast("cvr", (.035, .035, .04), .5, .4), 1.6); bx("cvs", (-12, 12, 6.7, 7.2, 18, 20.6), T.or_, .3); [bx("rib", (x - .5, x + .5, 4.2, 5.2, -22, 4), blk, .3) for x in (-19, -11, 6, 12)]; bx("pan", (-18, 18, 7, 28, -32, -24), T.dark, 1.)
    for x, z in ((-20, 4), (-20, -20), (20, -21), (20, 4), (-2, 4), (8, -20)): h = empty(); h.location = (x, 4.9, z); h.rotation_euler = (math.pi / 2, 0, 0); bolt((0, 0, 0), 1., h, .7)
    rod("alt", (-9, 1.4, 17), (-9, 12, 17), 5.6, T.alu, None, 56, .6)
def hvac(a, b):
    """the air box under the dashboard, cut open: evaporator, heater, mixing flap, three ways out"""
    from tl import S
    bx("wl", [(-34, 20, -8, 8, 15.4, 16), (-34, 20, -8, 8, -16, -15.4)], T.x, .2); bx("bk", (-34, 44, 8, 8.5, -16, 30), T.x, .1); e = core(28, 28, 6, 9, T.xl, T.alu, None, True, .8)[0]; e.location = (-24, 0, 0); e.rotation_euler = (0, 0, math.pi / 2); e.scale = (.55, 1, 1); hh = lit("hh", (1., .30, .05), 1.6); h = core(14, 13, 5, 6, hh, T.copper, None, False, .8)[0]; h.location = (-2, 0, -8.4); h.rotation_euler = (0, 0, math.pi / 2); h.scale = (1, 1, 1); bx("dv", (-7, 20, -8, 8, -1.2, -.7), T.x, .1)
    t1 = S(122.2); fl = empty("mix"); fl.location = (-8, 0, -1); bx("mf", (-10.5, 0, -7.4, 7.4, -.3, .3), T.or_, .1, fl); rod("mx", (0, -8.6, 0), (0, 8.6, 0), .5, T.steel, fl, 24, .05); opn = lambda t: ease((t - t1) / .5)
    for f in frames(0, 1e4): key(fl, f, rot=(0, .80 * 0 - .95 + .78 * opn(f / FPS), 0))
    W_ = [((20, 0, 15), (26, 0, 30), (20, 0, 46)), ((26, 0, 4), (40, 0, 6), (58, 0, 8)), ((20, 0, -12), (26, 0, -24), (32, 0, -44))]; T0 = [S(125.9), S(127.6), S(129.3)]; R = random.Random(4); mxm = lit("mixed", (.35, .75, 1.), 2.8); og = lit("wa", (1., .42, .08), 3.4)
    for (p0, p1, p2), t0, n in zip(W_, T0, range(3)):
        tube([p0, p1, p2], 5.2, T.x); d = empty("dr"); d.location = p0; v = Vector(p1) - Vector(p0); an = math.atan2(v.x, v.z); q = empty("dq"); q.parent = d; q.rotation_euler = (0, an, 0); k = empty("dk"); k.parent = q; ring(0, 5.0, .4, T.or_, k, (0, 0, 0), 48); rod("ax", (0, -6, 0), (0, 6, 0), .35, T.steel, k, 20, .04)
        nx = T0[n + 1] if n < 2 else 1e3
        for f in frames(0, 1e4): t = f / FPS; u = ease((t - t0) / .22) * (1 if n == 2 else 1 - ease((t - nx) / .22)); key(k, f, rot=(0, 1.35 * u, 0))
        for i in range(16): y, z = R.uniform(-4, 4), R.uniform(-3, 3); flow([(6, y, 3 + z), (13, y, 3 + z), tuple(Vector(p0) + Vector((0, y * .8, 0))), tuple(Vector(p1) + Vector((z * .6, y * .8, z * .6))), tuple(Vector(p2) + Vector((z, y, z)) * 1.1)], 7, mxm, 1.5, .28, .8, 200 + 20 * n + i, t0, None if n == 2 else nx, True, 3)
    for i in range(36):
        y, z = R.uniform(-7, 7), R.uniform(-13, 13); hi = z > -3; flow([(-50, y, z), (-34, y, z), (-27, y, z)], 4, og, 1.3, .28, .8, i, None, None, True, 3); flow([(-21, y, z), (-15, y, z * .9), (-8, y, 5 + z * .28), (4, y, 5 + z * .28), (16, y, 4 + z * .3)], 8, T.cold, 1.8, .28, .8, 50 + i, None, None, True, 3)
    for i in range(18): y, z = R.uniform(-6, 6), R.uniform(-3, 3); flow([(-16, y, -8 + z), (-8, y, -8.4 + z), (-2, y, -8.4 + z), (6, y, -8 + z), (14, y, -5 + z * .6), (19, y, 1 + z * .5)], 7, og, 1.8, .28, .7, 120 + i, t1 + .1, None, True, 3)
    dy = {}
def pillow(name, w, l, h, mat, bol=3.4, n=44, crown=1.0, par=None, seam=True):
    """a seat cushion: soft edges and raised sides. w along x, l along y, top near z = h"""
    bm = bmesh.new(); m = int(n * l / w); V = {}
    f = lambda q: (1 - abs(q) ** 6) ** (1 / 3) if abs(q) < 1 else 0
    for i in range(n + 1):
        for j in range(m + 1):
            u, v = math.sin(math.pi / 2 * (-1 + 2 * i / n)), math.sin(math.pi / 2 * (-1 + 2 * j / m)); e = f(u) * f(v); z = h * (.25 + .75 * e) + bol * (abs(u) ** 5 if 1 else 0) * e * (1 - .35 * abs(v) ** 3) + crown * (1 - v * v) * (1 - u * u) * .8
            if seam:
                for s in (-.56, .56): z -= .75 * math.exp(-((u - s) / .020) ** 2) * e
                for s in (-.34, .36): z -= (.6 if abs(u) < .56 else 0) * math.exp(-((v - s) / .022) ** 2) * e
            V[i, j] = bm.verts.new((u * w / 2, v * l / 2, z)); V[i, j, 1] = bm.verts.new((u * w / 2 * .97, v * l / 2 * .97, 0 if e else h * .12))
    for i in range(n):
        for j in range(m): bm.faces.new((V[i, j], V[i + 1, j], V[i + 1, j + 1], V[i, j + 1])); bm.faces.new((V[i, j, 1], V[i, j + 1, 1], V[i + 1, j + 1, 1], V[i + 1, j, 1]))
    for i in range(n):
        for j in (0, m): q = (V[i, j], V[i + 1, j], V[i + 1, j, 1], V[i, j, 1]); bm.faces.new(q if j else q[::-1])
    for j in range(m):
        for i in (0, n): q = (V[i, j], V[i, j + 1], V[i, j + 1, 1], V[i, j, 1]); bm.faces.new(q[::-1] if i else q)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat); me.shade_smooth(); o = obj(name, me)
    if par: o.parent = par
    return o
def leather(name="leath", c=(.30, .125, .050), holes=(.56, 1.25), w=46.):
    """soft leather. the middle of the seat is full of small holes"""
    m, t, s = nt(name); L = t.links.new; tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; sp = N(t, "ShaderNodeSeparateXYZ"); L(tc, sp.inputs[0]); n = N(t, "ShaderNodeTexVoronoi", Scale=5.5); n.feature = "DISTANCE_TO_EDGE"; L(tc, n.inputs["Vector"]); b = N(t, "ShaderNodeBump", Strength=.16, Distance=.05); L(n.outputs[0], b.inputs["Height"]); s.inputs["Roughness"].default_value = .42; s.inputs["Coat Weight"].default_value = .12
    def M(op, a, b_=None, c_=None):
        q = N(t, "ShaderNodeMath", operation=op)
        for i, v in enumerate((a, b_, c_)):
            if v is None: continue
            if hasattr(v, "is_output"): L(v, q.inputs[i])
            else: q.inputs[i].default_value = v
        return q.outputs[0]
    g = holes[1]; row = M("FLOOR", M("DIVIDE", sp.outputs[1], g * .5)); sh = M("MULTIPLY", M("MODULO", M("ABSOLUTE", row), 2.), .5); fx_ = M("SUBTRACT", M("FRACT", M("ADD", M("DIVIDE", sp.outputs[0], g), M("ADD", sh, 100.))), .5); fy = M("SUBTRACT", M("FRACT", M("DIVIDE", sp.outputs[1], g * .5)), .5); d = M("SQRT", M("ADD", M("POWER", M("MULTIPLY", fx_, 2.), 2.), M("POWER", fy, 2.))); ins = M("LESS_THAN", M("ABSOLUTE", sp.outputs[0]), w / 2 * holes[0] - .8); hole = M("MULTIPLY", M("LESS_THAN", d, .34), ins)
    col = mix(t, hole, c, (.004, .003, .003)); L(col, s.inputs["Base Color"]); L(M("MULTIPLY_ADD", hole, .5, .42), s.inputs["Roughness"]); b2 = N(t, "ShaderNodeBump", Strength=.8, Distance=.12); b2.invert = True; L(hole, b2.inputs["Height"]); L(b.outputs[0], b2.inputs["Normal"]); L(b2.outputs[0], s.inputs["Normal"]); return m
def seat(a, b, t_duct, t_up):
    """a modern seat. the leather of the cushion lifts for a moment: duct, fan and channels under it"""
    le = leather(); lb = leather("leathb", (.30, .125, .050), (.56, 1.25), 46.); dk = plast("dkl", (.030, .026, .024), .5, .2); from tl import S
    bx("rail", [(-20, -17, -26, 26, -10, -8), (17, 20, -26, 26, -10, -8)], T.steel, .3); bx("fl", (-300, 300, -300, 400, -12, -11), metal("flo", (.05, .045, .042), .3, 0, .05), 0); bx("base", [(-23, 23, -25, 25, -4, 2)], T.x, 2.); [bx("sd", (s * 25 - 1.6, s * 25 + 1.6, -24, 26, -7, 9), dk, 1.2) for s in (-1, 1)]
    c = empty("cush"); pc = pillow("cu", 48, 50, 12, le, 4.5, 60, 1.2, c); foam = empty("fo"); foam.location = (0, 0, 2); bx("fm", (-22, 22, -24, 23, 0, 6.5), T.xc, 1.5, foam); up = lambda t: ease((t - S(142.7)) / .5) * (1 - ease((t - S(146.0)) / .55))
    for f in frames(0, 1e4): key(c, f, loc=(0, 0, 11 + 17 * up(f / FPS)), rot=(-.16 * up(f / FPS), 0, 0))
    bk = empty("back"); bk.location = (0, 26, 14); bk.rotation_euler = (math.pi / 2 - .28, 0, 0); pb = pillow("bk", 50, 62, 9, lb, 5.5, 60, 1., bk); pb.location = (0, 31, 0); sh = pillow("shell", 49, 62, 5, dk, 0, 30, .5, bk, False); sh.location = (0, 31, -1); sh.rotation_euler = (math.pi, 0, 0); hr = pillow("hr", 27, 17, 8, lb, 1.5, 30, 1., bk, False); hr.location = (0, 75, 0); [rod("hp", (x, 60, 2), (x, 70, 2), .8, T.steel, bk, 24, .1) for x in (-6, 6)]
    f_ = empty("fan"); f_.location = (0, 0, -.5); cg = cage(6.5, 3.6, 30, T.alud, f_); turn(cg, 2, lambda t: spun(t, [(0, 0), (t_duct, 0), (t_duct + .5, 2.2)]), a, b); ring(7.6, 8.4, 4.2, T.or_, f_, (0, 0, 0)); du = [(-4, -75, -6), (-4, -50, -7), (-2, -28, -7), (0, -12, -5.5), (0, -2, -4)]; tube(du, 3.0, T.x); flow(du, 70, T.cold, 1.5, .34, 2.2, 1, t_duct); R = random.Random(5)
    for i in range(46):
        x, y = R.uniform(-12.5, 12.5), R.uniform(-20, 18); z = 24.5; flow([(0, 0, 0), (x * .5, y * .5, 2.2), (x, y, 3.2), (x, y, 8), (x, y, 16), (x, y, z), (x * 1.03, y, 34), (x * 1.1, y - 2, 48)], 9, T.cold, 2.3, .25, .5, 20 + i, t_up, None, True, 4)
    for i in range(26):
        x, v = R.uniform(-13, 13), R.uniform(6, 54); k = Matrix.Rotation(math.pi / 2 - .28, 3, "X"); p = lambda q, h: tuple(k @ Vector((x, q, h)) + Vector((0, 26, 14))); flow([p(v, 0), p(v, 9), p(v, 11), p(v, 20), p(v - 3, 34)], 7, T.cold, 2.0, .25, .5, 90 + i, t_up + .5, None, True, 4)
def seat_simple(c, k=1.):
    e = empty("ss"); e.location = c; e.scale = (k,) * 3; e.rotation_euler = (0, 0, -math.pi / 2); m = bpy.data.materials.get("xseat") or xray("xseat", (1., .62, .34), .5, .03, 2.2); q = pillow("c", 44, 46, 12, m, 4, 22, 1., e, False); q.location = (0, 0, 4); h = empty(); h.parent = e; h.location = (0, -20 * -1, 12); h.rotation_euler = (math.pi / 2 - .3, 0, 0); q = pillow("b", 44, 58, 9, m, 5, 22, 1., h, False); q.location = (0, 29, 0); q = pillow("hr", 24, 15, 7, m, 1, 16, 1., h, False); q.location = (0, 68, 0); return e
def car(a, b):
    """the whole car, 1 unit = 5 cm, front = -x. body of glass, every AC part in its real place"""
    from scipy.interpolate import PchipInterpolator as I; bodym = xray("xbody", (.42, .66, 1.), .62, .006, 3.0); win = xray("xwin", (.30, .80, 1.), .40, .004, 4.)
    X = np.array([-47, -46, -43, -36, -26, -17, -8, 2, 14, 24, 33, 40, 45, 47.]); top = np.array([8, 10.5, 12.2, 13.8, 15.2, 16.3, 22, 26.6, 27.6, 27, 24.6, 20.5, 18.5, 15]); wd = np.array([12, 15, 17, 18, 18.4, 18.6, 18.6, 18.6, 18.6, 18.6, 18.3, 17.6, 16.4, 14]); zb = np.array([5, 4, 3.6, 3.4, 3.4, 3.4, 3.4, 3.4, 3.4, 3.4, 3.6, 4.4, 5.6, 7]); bl = np.array([7.6, 9.8, 11.2, 12.6, 13.9, 15, 15.7, 16.1, 16.5, 16.8, 17, 17, 16.6, 14]); rf = np.array([.80, .82, .84, .86, .86, .84, .74, .69, .68, .68, .70, .76, .82, .8]); F = [I(X, q) for q in (top, wd, zb, bl, rf)]; bm = bmesh.new(); N1 = 96; rows = []
    for x in np.linspace(-47, 47, N1):
        t, w, z0, be, r = [float(f(x)) for f in F]; pr = [(0, z0), (w * .8, z0), (w * .97, z0 + 1.2), (w, (z0 + be) / 2), (w * .985, be - .4), (w * .95, be), (w * (.95 + r) / 2, (be + t) / 2 + .2), (w * r, t - 1.1 if t - be > 2 else t - .4), (w * r * .82, t - .25), (0, t)]; full = [(y, z) for y, z in pr] + [(-y, z) for y, z in pr[-2:0:-1]]; rows.append([bm.verts.new((x, y, z)) for y, z in full])
    for A_, B_ in zip(rows, rows[1:]): [bm.faces.new((A_[j], A_[(j + 1) % len(A_)], B_[(j + 1) % len(A_)], B_[j])) for j in range(len(A_))]
    bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("body"); bm.to_mesh(me); bm.free(); me.materials.append(bodym); me.shade_smooth(); o = obj("body", me); s = o.modifiers.new("s", "SUBSURF"); s.levels = s.render_levels = 1
    ln = lit("line", (.45, .74, 1.), 1.1); lw = lit("lw", (1., .62, .30), 1.3); P = lambda x, k, e=.15: (lambda t, w, z0, be, r: {"belt": (x, w * .95 + e, be), "roof": (x, w * r + e, t - .9), "top": (x, 0, t + e), "sill": (x, w * .97 + e, z0 + 1.6)}[k])(*[float(f(x)) for f in F])
    for s in (1, -1):
        m_ = lambda p: (p[0], s * p[1], p[2]); wire("bl", [m_(P(x, "belt")) for x in np.linspace(-44, 45, 40)], .12, ln, None, False, True); wire("rf", [m_(P(x, "roof")) for x in np.linspace(-13, 39, 30)], .12, ln, None, False, True); wire("sl", [m_(P(x, "sill")) for x in np.linspace(-26, 27, 12)], .12, ln)
        for x0, x1 in ((-13, -10.5), (8, 9.5), (26, 24), (38, 37)): wire("pl", [m_(P(x0 if x0 > -12 else -14, "belt")), m_(P(x1, "roof"))] if x0 > -12 else [m_(P(-16, "belt")), m_(P(-4, "roof"))], .10, ln, None, False, False)
        for x0 in (-16, 8.6, 26): wire("dr", [m_(P(x0, "belt")), m_((x0, float(F[1](x0)) + .15, 9)), m_(P(x0 + (1 if x0 < 20 else -2), "sill"))], .06, ln)
        for wx in (-30, 30):
            e = empty("wh"); e.location = (wx, s * 16.2, 6.9); rod("ty", (0, -2.3, 0), (0, 2.3, 0), 6.9, T.rub, e, 64, .7); q = empty("rq"); q.parent = e; q.rotation_euler = (-s * math.pi / 2, 0, 0); ring(4.4, 5.3, .7, T.alu, q, (0, 0, 2.1), 56); [bx("sp", (.9, 4.7, -.42, .42, 1.7, 2.3), T.alu, .1, (lambda h: (setattr(h, "parent", q), setattr(h, "rotation_euler", (0, 0, k * 2 * math.pi / 5 + d)), h)[2])(empty())) for k in range(5) for d in (-.13, .13)]; ring(0, 1.1, .8, T.alud, q, (0, 0, 2.1), 32); wire("arch", [(wx + 8.2 * math.cos(w), s * (float(F[1](wx)) + .2), 6.9 + 8.2 * math.sin(w)) for w in np.linspace(-.25, math.pi + .25, 30)], .13, ln); turn(e, 1, lambda t: 0, a, a)
        wire("hl", [(-45.6, s * 14.6, 9.6), (-44, s * 16.4, 10.6), (-40, s * 17.5, 11.5)], .32, lit("hlw", (1., .92, .8), 6.)); wire("tl", [(46.4, s * 14, 15.6), (45.2, s * 16.2, 15.9), (41.5, s * 17.3, 16.1)], .30, lit("tlr", (1., .05, .02), 5.))
    [wire("hz", [(x, y, float(F[0](x)) + .1 - .012 * y * y * .2) for y in np.linspace(-15, 15, 9)], .09, ln) for x in (-43, -17)]; wire("tail", [(46.6, y, 15.6) for y in (-14, 0, 14)], .22, lit("tlr2", (1., .05, .02), 4.)); bx("floor", (-900, 900, -700, 900, -1, 0), metal("fl", (.055, .05, .048), .20, 0, .02), 0)
    # the parts, each in its place
    def put(g, loc, k, rot=(0, 0, 0)): e = empty("put"); e.location = loc; e.scale = (k,) * 3; e.rotation_euler = rot; g.parent = e; return e
    blk = metal("block", (.20, .21, .22), .46, 0, 1.2, .10); bx("eng", (-34, -24, -7, 7, 4.5, 11), blk, .6); bx("ecv", (-33, -25, -6, 6, 11.2, 13), T.dark, .6); g = empty("c0"); G, sh, Pp = compressor(g, True); wh, pl, cg = pulley(g); E(cg).default_value = 6.; put(g, (-35.5, -9, 6.5), .36); an = lambda t: spun(t, [(0, 1.2), (400., 1.2)]); run_comp(sh, Pp, an, a, b); turn(wh, 1, an, a, b); turn(pl, 1, an, a, b)
    c0 = core(54, 22, 3, 8, T.xl, T.alu, None, True, 1.3)[0]; put(c0, (-42.3, 0, 7.6), .42, (0, 0, math.pi / 2)); f0 = empty("f0"); fn = fan(11, 9, T.dark, f0); put(f0, (-40.2, 0, 7.6), .40, (0, 0, math.pi / 2)); turn(fn, 1, lambda t: 11 * t, a, b); rod("dri", (-41, -11.6, 4.8), (-41, -11.6, 11), 1.1, T.x, None, 40, .3); rod("dri2", (-41, -11.6, 5.3), (-41, -11.6, 8), .8, lit("des", (1., .75, .4), .6), None, 32, .2)
    bx("hv", (-17, -8, -6, 6, 9, 16), T.x, .7); ev = core(24, 15, 4, 6, T.xl, T.alu, None, True, 1.3)[0]; put(ev, (-13, 0, 12.4), .42, (0, 0, math.pi / 2)); f1 = empty("f1"); c2 = cage(5, 5, 24, T.alud, f1); put(f1, (-15.3, 8.2, 12), .42, (math.pi / 2, 0, 0)); turn(c2, 2, lambda t: 12 * t, a, b); bx("xv", (-18.6, -17.2, -5.4, -3.8, 11, 13.4), T.brass, .15); bx("dashb", (-10, -5.4, -15.5, 15.5, 13.4, 16.6), xray("xd", (1., .55, .25), .5, .02, 2.4), .8); q = empty("sq"); q.location = (-5.9, 0, 17.6); q.rotation_euler = (math.pi / 2, 0, math.pi / 2); sheet("scr", [rr(8, 4, .4)], .25, lit("sc", (.25, .60, .85), 1.6), .05, (0, 0, 0), q)
    wire("sw", [(-3.6 - .5 * math.cos(w), -8 + 2.9 * math.cos(w), 16 + 2.9 * math.sin(w)) for w in np.linspace(0, 2 * math.pi, 40, False)], .28, T.dark, None, True)
    for x, y in ((6, -8), (6, 8), (25, -7.6), (25, 7.6)): seat_simple((x - (2 if x > 9 else 0), y, 5), .205)
    hm = T.hot; lq = T.liq; cd = T.cold; gb = lit("gasb", (.40, .62, 1.), 2.)
    L_ = [([(-35.5, -4.2, 8), (-37.5, -5, 11), (-41.5, -10, 11.2), (-42.3, -11.4, 10.8)], hm, .9), ([(-42.3, -11.3, 10.6), (-42.3, 0, 10.6), (-42.3, 11, 9.8), (-42.3, 11, 8.2), (-42.3, 0, 7.8), (-42.3, -11, 7.2), (-42.3, -11, 5.6), (-42.3, 0, 4.9), (-42.3, 10, 4.9), (-42.3, -8, 4.6), (-41, -11.6, 5)], posm("cm", 2, [(4, (.05, .75, .85)), (6.6, (.1, .7, .8)), (8.2, (.9, .5, .25)), (11.5, HOTC)], 4.), 3.6), ([(-41, -11.6, 11), (-38, -12.6, 11.8), (-28, -12.4, 11.4), (-20, -8, 11.6), (-18, -4.6, 12)], lq, 1.5), ([(-17.3, -4.6, 12.2), (-13, -4, 9.8), (-13, 4.5, 10.6), (-13, -4, 12), (-13, 4.5, 13.6), (-13, -4, 15), (-17.3, -4.6, 13)], cd, 2.), ([(-17.6, -4.6, 13), (-22, -6, 13), (-28, -9.6, 12.6), (-33, -10, 10), (-34.4, -6, 8)], gb, 1.5)]
    for i, (P_, m, c_) in enumerate(L_): tube(P_, .42 if i not in (1, 3) else .22, T.x); flow(P_, int(26 * c_) + 10, m, c_ * 1.1, .17, .22, 300 + i)
    R = random.Random(6)
    for i in range(34): y = R.uniform(-10, 10); z = R.uniform(4.8, 10.6); flow([(-62, y * 1.2, z), (-44, y, z), (-41, y * .8, z)], 4, cd, 1.6, .15, .5, 400 + i, None, None, True, 3); flow([(-41, y * .8, z), (-37, y * .9, z + 1), (-30, y * 1.4, 15 + z * .3), (-22, y * 1.5, 19 + z * .3)], 4, hm, 1.6, .15, .5, 440 + i, None, None, True, 3)
    for i in range(30):   # cold air in the cabin: from the vents and through the seats
        y0 = R.choice((-12, -4, 4, 12)); q = R.uniform(-2, 2); flow([(-12, y0 * .4, 13), (-7, y0, 15.4), (-3, y0, 16.4), (8, y0 + q, 19 + q), (22, y0 * .9 + q, 19 + q), (34, y0 * .8, 15 + q)], 8, cd, 2.6, .16, .7, 480 + i, None, None, True, 3)
    for x, y in ((6, -8), (6, 8), (25, -7.6), (25, 7.6)):
        du = [(-13, 0, 9.4), (-9, y * .3, 4.6), (0, y * .7, 4.2), (x - 3, y, 4.3), (x - .5, y, 6)]; tube(du, .45, T.x); flow(du, 30, cd, 2. + (x > 9) * .9, .15, .24, int(520 + x + y))
        for i in range(8): dx, dy = R.uniform(-3, 2.4), R.uniform(-3, 3); flow([(x + dx * .3, y + dy * .3, 7), (x + dx, y + dy, 9.4), (x + dx, y + dy, 12), (x + dx * 1.2, y + dy * 1.2, 16)], 6, cd, 1.6, .13, .3, int(560 + i + x * 3 + y), None, None, True, 3)
B_ = [400.]
