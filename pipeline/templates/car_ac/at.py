# at.py : the bank card and the cash machine. 1 unit = 1 cm. x right, y into the machine, z up
from kit3 import *
from mathutils import Euler, Matrix
import os
HERE_ = os.path.dirname(os.path.abspath(__file__)) + "/"
SX, SZ = 12., 100.          # card slot
PY = 9.; CHX, CHY = -2.35, .25   # chip place on the card (card: length = local x, chip at -x end, front = +z)
# ------------------------------------------------ materials
def metal(name, c, r=.25, br=0., sc=6., bump=.03):
    m, t, s = nt(name); L = t.links.new; tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; a = N(t, "ShaderNodeTexNoise", Scale=sc, Detail=8., Roughness=.65); mp = N(t, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1 + 30 * br, 1); L(tc, mp.inputs[0]); L(mp.outputs[0], a.inputs["Vector"])
    s.inputs["Metallic"].default_value = 1.; L(ramp(t, a.outputs[0], [(.3, tuple(x * .86 for x in c)), (.6, c)]), s.inputs["Base Color"]); L(ramp(t, a.outputs[0], [(.3, (min(1, r + .18),) * 3), (.65, (r,) * 3)]), s.inputs["Roughness"]); bp = N(t, "ShaderNodeBump", Strength=bump * 4, Distance=.01); L(a.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"]); return m
def plast(name, c, r=.4, coat=0.):
    m, t, s = nt(name); s.inputs["Base Color"].default_value = (*c, 1); s.inputs["Roughness"].default_value = r
    if coat: s.inputs["Coat Weight"].default_value = coat; s.inputs["Coat Roughness"].default_value = .06
    return m
def xray(name="xray", c=(.50, .72, 1.), k=.42, base=.010, pw=3.6):
    """a glass shell: clear in the middle, bright at the rim. no real refraction, so it renders fast"""
    m, t, s = nt(name); L = t.links.new; t.nodes.remove(s); out = [n for n in t.nodes if n.type == "OUTPUT_MATERIAL"][0]; lw = N(t, "ShaderNodeLayerWeight", Blend=.5); p = N(t, "ShaderNodeMath", operation="POWER"); p.inputs[1].default_value = pw; L(lw.outputs["Facing"], p.inputs[0]); q = N(t, "ShaderNodeMath", operation="MULTIPLY_ADD"); q.inputs[1].default_value = k; q.inputs[2].default_value = base; L(p.outputs[0], q.inputs[0])
    e = N(t, "ShaderNodeEmission", Strength=1.); e.inputs["Color"].default_value = (*c, 1); g = N(t, "ShaderNodeBsdfGlossy", Roughness=.3); g.inputs["Color"].default_value = (*c, 1); ad = N(t, "ShaderNodeMixShader"); ad.inputs[0].default_value = .18; L(e.outputs[0], ad.inputs[1]); L(g.outputs[0], ad.inputs[2]); tr = N(t, "ShaderNodeBsdfTransparent"); mx = N(t, "ShaderNodeMixShader"); L(q.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(ad.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0]); return m
def lit(name, c, e):
    m, t, s = nt(name); s.inputs["Base Color"].default_value = (*[x * .3 for x in c], 1); s.inputs["Emission Color"].default_value = (*c, 1); s.inputs["Emission Strength"].default_value = e; return m
def keyv(sock, L):
    for t, v in L: sock.default_value = v; sock.keyframe_insert("default_value", frame=t * FPS)
def cardm():
    """dark green card, thin gold lines, a clear coat on top"""
    m, t, s = nt("card"); L = t.links.new; tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; w = N(t, "ShaderNodeTexWave", Scale=.42, Distortion=5.5, Detail=1.5); w.inputs["Detail Scale"].default_value = .35; L(tc, w.inputs["Vector"]); ln = ramp(t, w.outputs["Fac"], [(.485, (0, 0, 0)), (.5, (1, 1, 1)), (.515, (0, 0, 0))]); n = N(t, "ShaderNodeTexNoise", Scale=90., Detail=3.); L(tc, n.inputs["Vector"])
    g = N(t, "ShaderNodeTexGradient"); mp = N(t, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.115, .1, .1); mp.inputs["Location"].default_value = (.5, 0, 0); mp.inputs["Rotation"].default_value = (0, 0, .5); L(tc, mp.inputs[0]); L(mp.outputs[0], g.inputs[0]); b = ramp(t, g.outputs[0], [(0, (.004, .035, .030)), (.55, (.006, .085, .066)), (1, (.012, .17, .12))]); L(mix(t, ln, b, (.95, .62, .24)), s.inputs["Base Color"]); L(ln, s.inputs["Metallic"]); s.inputs["Roughness"].default_value = .33; s.inputs["Coat Weight"].default_value = .28; s.inputs["Coat Roughness"].default_value = .16
    bp = N(t, "ShaderNodeBump", Strength=.05, Distance=.004); L(n.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"]); return m
def wave_gold(name="goldw", c=(1., .62, .20)):
    """gold that can carry a ring of light: R = radius of the ring, P = its centre (world), E = glow of everything"""
    m = metal(name, c, .2, 0, 5., .012); t = m.node_tree; L = t.links.new; s = t.nodes["Principled BSDF"]; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; d = N(t, "ShaderNodeVectorMath", operation="DISTANCE"); L(g, d.inputs[0]); R = N(t, "ShaderNodeValue"); R.label = "R"; sb = N(t, "ShaderNodeMath", operation="SUBTRACT"); L(d.outputs["Value"], sb.inputs[0]); L(R.outputs[0], sb.inputs[1]); ab = N(t, "ShaderNodeMath", operation="ABSOLUTE"); L(sb.outputs[0], ab.inputs[0]); rr = ramp(t, ab.outputs[0], [(0, (1, 1, 1)), (.16, (0, 0, 0))]); E = N(t, "ShaderNodeValue"); E.label = "E"; ml = N(t, "ShaderNodeMath", operation="MULTIPLY_ADD"); ml.inputs[1].default_value = 5.; L(rr, ml.inputs[0]); L(E.outputs[0], ml.inputs[2]); s.inputs["Emission Color"].default_value = (1., .58, .16, 1); L(ml.outputs[0], s.inputs["Emission Strength"]); R.outputs[0].default_value = -5; E.outputs[0].default_value = 0; m["d"] = 1; return m, R.outputs[0], E.outputs[0], d.inputs[1]
class T: pass
def mt():
    T.sil2 = metal("silver", (.80, .80, .78), .22, 0, 9., .01); T.gold = metal("gold", (1., .60, .19), .20, 0, 5., .012); T.copper = metal("copper", (1., .36, .14), .18, 0, 20.); T.steel = metal("steel", (.55, .56, .58), .28, .6, 1.2); T.dark = metal("darkm", (.075, .078, .085), .34, .5, .8); T.black = plast("black", (.012, .012, .014), .38, .5); T.rub = plast("rub", (.016, .016, .017), .78); T.epoxy = plast("epoxy", (.010, .028, .020), .4, .4); T.white = plast("white", (.62, .60, .56), .45); T.card = cardm(); T.pvc = plast("pvc", (.55, .53, .48), .5); T.or_ = plast("orange", (.75, .16, .02), .35, .6); T.pcb = plast("pcb", (.008, .05, .03), .4, .6); T.x = xray(); T.xc = xray("xcard", (.45, .68, 1.), .10, .004, 3.); T.xw = xray("xwarm", (1., .46, .14), .55, .016, 3.); T.red = lit("led_r", (1, .05, .02), 2.4); T.grn = lit("led_g", (.05, .9, .30), 1.8); T.warm = lit("warm", (1., .42, .08), 3.4); T.scr = lit("scr", (.010, .030, .036), 1.); T.ui = lit("ui", (1., .50, .14), 1.5); T.ui2 = lit("ui2", (.20, .62, .66), .7); T.sil = metal("silicon", (.30, .33, .40), .16, 0, 30.)
# ------------------------------------------------ shapes
def rr(w, h, r, n=7, cx=0, cy=0):
    P = []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)): P += [(cx + sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * i / n)), cy + sy * (h / 2 - r) + r * math.sin(math.radians(a0 + 90 * i / n))) for i in range(n + 1)]
    return P
def sheet(name, polys, th, mat, bev=.004, loc=(0, 0, 0), par=None):
    """flat plate from closed outlines (first = outside, others = holes), centre plane z = 0"""
    c = bpy.data.curves.new(name, "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = max(.0005, th / 2 - bev); c.bevel_depth = bev; c.bevel_resolution = 2; c.offset = -bev
    for P in polys:
        s = c.splines.new("POLY"); s.points.add(len(P) - 1); s.use_cyclic_u = True
        for q, p in zip(s.points, P): q.co = (p[0], p[1], 0, 1)
    c.materials.append(mat); o = link(bpy.data.objects.new(name, c)); o.location = loc
    if par: o.parent = par
    return o
def wire(name, P, r, mat, par=None, cyc=False, smooth=True, flat=None):
    c = bpy.data.curves.new(name, "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 3; c.resolution_u = 6; s = c.splines.new("NURBS" if smooth else "POLY"); s.points.add(len(P) - 1); s.use_cyclic_u = cyc
    for q, p in zip(s.points, P): q.co = (*p, 1)
    if smooth: s.order_u = 3; s.use_endpoint_u = True
    c.use_fill_caps = True; c.materials.append(mat); o = link(bpy.data.objects.new(name, c))
    if par: o.parent = par
    return o
def empty(name="e"): o = link(bpy.data.objects.new(name, None)); return o
def bx(name, d, mat, bev=.05, par=None, loc=(0, 0, 0)):
    bm = bmesh.new(); [box(bm, *q) for q in (d if hasattr(d[0], "__len__") else [d])]; o = fin(bm, name, mat, bev, loc)
    if par: o.parent = par
    return o
def rod(name, p, q, r, mat, par=None, n=32, bev=.03, r2=None):
    bm = bmesh.new(); cyl(bm, p, q, r, n, r2); o = fin(bm, name, mat, bev)
    if par: o.parent = par
    return o
def alight(p, q, size, k, col=(1., .70, .42), sy=None, gl=True):
    d = bpy.data.lights.new("a", "AREA"); d.size = size; d.color = col
    if sy: d.shape = "RECTANGLE"; d.size_y = sy
    p, q = Vector(p), Vector(q); d.energy = k * (p - q).length ** 2; o = link(bpy.data.objects.new("a", d)); look(o, p, q); o.visible_glossy = gl; o.visible_camera = False; return o
def world(c=(.012, .010, .009), k=1.):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes.get("Background") or w.node_tree.nodes.new("ShaderNodeBackground"); b.inputs[0].default_value = (*c, 1); b.inputs[1].default_value = k
def bokeh(cx, y, cz, w, h, n=26, r=(.6, 1.6), seed=2, k=5.):
    """far lights, out of focus: a street at night behind glass"""
    R = random.Random(seed); M_ = [lit(f"bk{i}", c, k * e * .30) for i, (c, e) in enumerate((((1., .52, .18), 1.), ((1., .30, .10), .8), ((1., .75, .45), .7), ((.25, .75, .85), .35)))]
    for i in range(n): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=R.uniform(*r)); me = bpy.data.meshes.new("b"); bm.to_mesh(me); bm.free(); me.materials.append(M_[R.choice((0, 0, 0, 1, 2, 2, 3))]); obj("b", me, (cx + R.uniform(-w, w), y + R.uniform(-.1, .1) * w, cz + R.uniform(-h, h)))
def focus(P, f=2.8):
    """P: (t, point or distance). the far things go soft"""
    c = bpy.context.scene.camera; c.data.dof.use_dof = True; c.data.dof.aperture_fstop = f; e = empty("focus"); [key(e, t * FPS, loc=p) for t, p in P]; c.data.dof.focus_object = e; return e
# ------------------------------------------------ the card
def chip(par, gm=None, wires=True, glassy=False):
    """the gold square: 8 contacts and the middle, on a thin plate; the real computer hangs under it"""
    e = empty("chip"); e.parent = par; gm = gm or T.gold; g = .034; H = 1.18; h = (H - 3 * g) / 4; R = []
    for sx in (-1, 1):
        for r in range(4):
            y = H / 2 - h / 2 - r * (h + g); a, b = (.215, .65); P = rr(b - a, h, .045, 5, sx * (a + b) / 2, y); R.append(sheet("pad", [P], .016, gm, .004, (0, 0, .012), e))
    sheet("mid", [rr(.36, H, .05, 5)], .016, gm, .004, (0, 0, .012), e)
    if not glassy: sheet("plate", [rr(1.36, 1.24, .13)], .016, T.epoxy, .003, (0, 0, -.004), e)
    return e, R
def die(par, z=-.05, seed=4, w=.46):
    """the computer: a grain of silicon with its blocks. three groups that can light up one after the other"""
    e = empty("die"); e.parent = par; e.location = (0, 0, z); sheet("sil", [rr(w, w, .012, 2)], .03, T.sil, .002, (0, 0, 0), e); R = random.Random(seed); G = [lit(f"blk{i}", c, .02) for i, c in enumerate(((1., .50, .12), (1., .68, .28), (.20, .95, .75)))]; n = 13; q = (w - .05) / n; occ = set()
    for i in range(n):
        for j in range(n):
            if (i, j) in occ: continue
            a, b = R.choice(((1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (2, 2), (4, 2), (1, 1)));
            if i + a > n or j + b > n or any((i + u, j + v) in occ for u in range(a) for v in range(b)): a = b = 1
            occ |= {(i + u, j + v) for u in range(a) for v in range(b)}; x = -w / 2 + .025 + q * i; y = -w / 2 + .025 + q * j; hh = R.uniform(.002, .011); bx("blk", (x + .003, x + q * a - .003, y + .003, y + q * b - .003, -.0155 - hh, -.0145), R.choice((T.sil, T.sil, T.gold, G[0], G[1], G[2], T.dark)), .0012, e)
    return e, [g.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"] for g in G]
def bonds(par, gm, z=-.05, w=.46):
    for sx in (-1, 1):
        for r in range(4):
            y0 = .44 - r * .293; y1 = .17 - r * .113; wire("bond", [(sx * .19, y1, z - .016), (sx * .22, y1 * 1.05, z - .062), (sx * .33, (y0 + y1) / 2, z - .058), (sx * .43, y0, -.012)], .0075, gm, par); rod("ball", (sx * .19, y1, z - .012), (sx * .19, y1, z - .024), .016, gm, par, 16, .003); rod("ball", (sx * .43, y0, -.012), (sx * .43, y0, -.02), .018, gm, par, 16, .003)
def coil(par, mat, n=4):
    P = []
    for k in range(n):
        w, h = 8.1 - .16 * k, 4.95 - .16 * k; P += [(x, y, 0) for x, y in rr(w, h, .3 - .03 * k, 4, -.02 * k)]
    o = wire("coil", P, .016, mat, par, False, False); wire("lead", [P[-1], (CHX + .9, CHY + 1.2, 0), (CHX + .45, CHY + .5, 0)], .016, mat, par, False, False); wire("lead", [P[0], (CHX + 3.1, CHY - .9, 0), (CHX + .45, CHY - .5, 0)], .016, mat, par, False, False); return o
def card(gm=None, glassy=False):
    """all layers of the card, each with its own empty so that they can move apart along z"""
    e = empty("card"); L = {}; W, H = 8.56, 5.4; mod = rr(1.40, 1.28, .14, 7, CHX, CHY)
    for k, z, th in (("front", .034, .026), ("core", 0, .036), ("back", -.034, .026)):
        g = empty(k); g.parent = e; g.location = (0, 0, z); L[k] = g; m = T.xc if glassy else {"front": T.card, "core": T.pvc, "back": T.card}[k]
        if not (glassy and k == "core"): sheet(k, [rr(W, H, .32), mod] if k != "back" else [rr(W, H, .32)], th, m, .008, (0, 0, 0), g)
    if not glassy:   # the print of a normal bank card. no real bank and no real number
        f = L["front"]; sv = T.sil2; z = .016; glyph("YOUR BANK", .50, T.gold, .004, (-3.85, 2.12, z), (0, 0, 0), f, FB, "LEFT"); glyph("DEBIT", .36, sv, .004, (3.85, 2.12, z), (0, 0, 0), f, FB, "RIGHT"); glyph("1234 5678 9012 3456", .60, sv, .012, (0, -.98, z), (0, 0, 0), f, FM, "CENTER", .004); glyph("VALID THRU  12/30", .23, sv, .006, (-.2, -1.58, z), (0, 0, 0), f, FM); glyph("RED CAP", .36, sv, .010, (-3.85, -2.14, z), (0, 0, 0), f, FM, "LEFT", .003)
        for r in (.16, .30, .44, .58): wire("wave", [(-1.32 + r * math.cos(q), CHY + r * math.sin(q), z + .004) for q in np.linspace(-.8, .8, 12)], .022, sv, f, False, False)
    g = empty("ant"); g.parent = e; g.location = (0, 0, .0185); L["ant"] = g; coil(g, T.copper); g = empty("mod"); g.parent = e; g.location = (CHX, CHY, .040); L["mod"] = g; c, pads = chip(g, gm, glassy=glassy); d, E = die(g); bonds(g, gm or T.gold); return e, L, pads, E
def seat(y, x=SX, z=SZ): return (x, y, z), (0, 0, -math.pi / 2)   # card pose in the machine: the chip end goes first (+y)
def cy(ychip): return ychip + CHX          # card centre for a given place of the chip along y
# ------------------------------------------------ the machine
NW, NH = 15.6, 6.63
def billm(dark=1., name="bill"):
    """a real 20 dollar bill, front and back: public-domain scans from Wikimedia Commons, US $20 Series 2006 Obverse/Reverse"""
    m, t, s = nt(name); L = t.links.new; uv = N(t, "ShaderNodeUVMap"); uv.uv_map = "uv"; o = []
    for f in ("bill_f", "bill_b"):
        im = bpy.data.images.get(f + ".jpg") or bpy.data.images.load(HERE_ + f"tex/{f}.jpg"); im.pack() if not im.packed_file else None; n = N(t, "ShaderNodeTexImage"); n.image = im; o.append(n)
    L(uv.outputs[0], o[0].inputs[0]); mp = N(t, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (-1, 1, 1); mp.inputs["Location"].default_value = (1, 0, 0); L(uv.outputs[0], mp.inputs[0]); L(mp.outputs[0], o[1].inputs[0]); hs = N(t, "ShaderNodeHueSaturation", Saturation=.9, Value=.95); hs.inputs["Hue"].default_value = .5; L(o[1].outputs[0], hs.inputs["Color"]); g = N(t, "ShaderNodeNewGeometry"); c = mix(t, g.outputs["Backfacing"], o[0].outputs[0], hs.outputs[0]); c = mix(t, 1., c, (dark * .92, dark * .90, dark * .84), "MULTIPLY"); L(c, s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .72; bp = N(t, "ShaderNodeBump", Strength=.12, Distance=.01); L(o[0].outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"]); return m
def bill(mat, nx=1, ny=1):
    """one bill lying in x (long) and y (short), centre at 0"""
    vs = [(-NW / 2 + NW * i / nx, -NH / 2 + NH * j / ny, 0) for j in range(ny + 1) for i in range(nx + 1)]; fs = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]; me = bpy.data.meshes.new("bill"); me.from_pydata(vs, [], fs); u = me.uv_layers.new(name="uv")
    for l in me.loops: v = vs[l.vertex_index]; u.data[l.index].uv = (v[0] / NW + .5, v[1] / NH + .5)
    me.materials.append(mat); me.shade_smooth(); return me
def flex(mat, fn, a, b, nx=6, ny=28):
    """a bill that bends: fn(t, u, v) -> point. u, v = 0..1 along the long and the short side. one shape for every picture"""
    me = bill(mat, nx, ny); o = obj("flex", me); o.shape_key_add(name="b"); K = me.shape_keys; K.use_relative = False; G = [(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]
    for f in range(a, b + 1):
        k = o.shape_key_add(name="k", from_mix=False); t = f / FPS; k.data.foreach_set("co", np.array([fn(t, u, v) for u, v in G], "f4").ravel())
    fr0 = K.key_blocks[1].frame; d = K.key_blocks[2].frame - fr0
    for f in range(a, b + 1, max(1, b - a)): K.eval_time = fr0 + d * (f - a); K.keyframe_insert("eval_time", frame=f)
    return o
class Path_:
    """a way for notes in the y-z plane, measured in cm along the way"""
    def __init__(s, P):
        from scipy.interpolate import CubicSpline as C; P = np.array(P, float); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; c = C(q, P); x = c(np.linspace(0, q[-1], 1500)); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(x, axis=0), axis=1))]; s.x, s.l, s.L = x, l, l[-1]
    def p(s, a):
        if a < 0: d = (s.x[1] - s.x[0]) / (s.l[1]); return s.x[0] + d * a
        if a > s.L: d = (s.x[-1] - s.x[-2]) / (s.l[-1] - s.l[-2]); return s.x[-1] + d * (a - s.L)
        return np.array([np.interp(a, s.l, s.x[:, 0]), np.interp(a, s.l, s.x[:, 1])])
    def n(s, a): d = s.p(a + .02) - s.p(a - .02); d /= np.linalg.norm(d); return np.array([-d[1], d[0]])
def pile(mat, n, loc=(0, 0, 0), rot=None, seed=1, th=.022, par=None, mess=.10):
    """a pack of bills: every bill is there, edges a little uneven"""
    R = random.Random(seed); e = empty("pile"); me = bill(mat); eg = [plast(f"edge{seed}{i}", c, .8) for i, c in enumerate(((.50, .52, .42), (.36, .39, .30), (.62, .62, .52)))]
    for i in range(n):
        q = (R.uniform(-mess, mess), R.uniform(-mess, mess), th * i); o = obj("n", me, q); o.parent = e; bm = bmesh.new(); box(bm, -NW / 2, NW / 2, -NH / 2, NH / 2, -th * .9, -.002); m2 = bpy.data.meshes.new("e"); bm.to_mesh(m2); bm.free(); m2.materials.append(eg[i % 3]); w = obj("e", m2, q); w.parent = e
    e.location = loc; e.rotation_euler = rot or (0, 0, 0)
    if par: e.parent = par
    return e
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def glyph(s, size, mat, ex=.01, loc=(0, 0, 0), rot=(0, 0, 0), par=None, font=FM, al="CENTER", bev=0.):
    c = bpy.data.curves.new("txt", "FONT"); c.body = s; c.font = bpy.data.fonts.load(font, check_existing=True); c.size = size; c.extrude = ex; c.bevel_depth = bev; c.align_x = al; c.align_y = "CENTER"; o = bpy.data.objects.new("txt", c); link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(mat); o = obj("txt", me, loc); o.rotation_euler = rot
    if par: o.parent = par
    return o
def slot(gl=None):
    """the mouth for the card: a glowing frame on a brushed steel face"""
    gl = gl or T.warm; face = [(-46, SX - 3.6, 0, 1.2, SZ - 40, SZ + 40), (SX + 3.6, 46, 0, 1.2, SZ - 40, SZ + 40), (SX - 3.6, SX + 3.6, 0, 1.2, SZ + 1.1, SZ + 40), (SX - 3.6, SX + 3.6, 0, 1.2, SZ - 40, SZ - 1.1)]; f = [bx("face", q, T.dark, .02) for q in face]
    def ring(w, h, w2, h2, y0, y1, mat, r=.7, r2=.35): o = sheet("ring", [rr(w, h, r, 8), rr(w2, h2, r2, 8)], y1 - y0, mat, .06, (SX, (y0 + y1) / 2, SZ)); o.rotation_euler = (math.pi / 2, 0, 0); return o
    ring(8.6, 3.6, 6.9, 1.9, -1.0, .3, T.black, .9, .5); g = ring(7.0, 2.0, 6.5, 1.5, -.85, -.2, gl, .5, .3); ring(6.6, 1.6, 5.7, .42, -.55, 3., T.black, .3, .12); ring(9.4, 4.4, 8.5, 3.5, -.3, .2, T.steel, 1.1, .8); return f, g
def reader(px=False):
    """inside: rollers that pull the card, and the block with 8 gold springs that comes down on the chip"""
    R = {}; ax = []
    for y in (3.3, 6.9):
        for z, s in ((SZ + .55, 1), (SZ - .55, -1)):
            e = empty("rol"); e.location = (SX, y, z); rod("ax", (-3.6, 0, 0), (3.6, 0, 0), .13, T.steel, e); [rod("wh", (q - .45, 0, 0), (q + .45, 0, 0), .50, T.rub, e, 40, .06) for q in (-1.95, 1.95)]; [rod("hub", (q - .47, 0, 0), (q + .47, 0, 0), .27, T.or_, e, 24, .03) for q in (-1.95, 1.95)]; [bx("sp", (q - .475, q + .475, -.03, .03, -.24, .24), T.steel, .01, e) for q in (-1.95, 1.95)]; ax.append((e, s))
    R["rol"] = ax; [bx("rail", (SX + s * 3.05 - .22, SX + s * 3.05 + .22, 1.4, 13.5, SZ - .35, SZ + .30), T.dark, .05) for s in (-1, 1)]; bx("bed", [(SX - 1.1, SX + 1.1, 7.8, 12.6, SZ - .75, SZ - .06)], T.black, .05); bx("stop", (SX - 1.4, SX + 1.4, 11.02, 11.4, SZ - .3, SZ + .6), T.or_, .06)
    c = empty("carr"); cx = SX + CHY; c.location = (cx, PY, SZ); bx("block", (-1.15, 1.15, -1.2, 1.5, .62, 1.10), T.black, .06, c); bx("cap", (-.95, .95, -1.0, 1.3, 1.10, 1.52), T.or_, .05, c); rod("sol", (0, .15, 1.5), (0, .15, 2.9), .52, T.copper, c, 40, .05); rod("sol2", (0, .15, 1.45), (0, .15, 3.1), .2, T.steel, c); [rod("coilr", (0, .15, 1.62 + .1 * i), (0, .15, 1.69 + .1 * i), .56, T.copper, c, 40, .02) for i in range(13)]
    # card front +z, rotated -90 deg: card x -> -y, card y -> +x. a pad at (px, py) on the chip sits at (cx + py, PY - px)
    g = .034; h = (1.18 - 3 * g) / 4; tips = []
    for sx in (-1, 1):
        for r in range(4):
            py = .59 - h / 2 - r * (h + g); px_ = sx * .43; X, Y = py, -px_; k = 1 if Y > 0 else -1; b = [(X, Y + k * .95, .66), (X, Y + k * .80, .40), (X, Y + k * .30, .13), (X, Y, .0045 + .058), (X, Y - k * .16, .12), (X, Y - k * .24, .19)]; o = wire("pin", b, .042, T.gold, c); tips.append((cx + X, PY + Y))
    R["carr"] = c; R["tips"] = tips; return R
