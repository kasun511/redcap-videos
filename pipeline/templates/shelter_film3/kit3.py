# kit3.py: shelter kit. All sizes in metres, ground level z = 0. SOIL .91, ROOF .30, ROOM 2.10, FLOOR .20, GRAVEL .30
import bpy, bmesh, math, random, json, sys, numpy as np
from mathutils import Vector, Matrix, noise, Euler
import rk
from rk import nt, N, ramp, mix, link, obj, plain, look, haze, stone, sand, wood, rock, chips
FPS = 60; Z_ROOF = -.91; Z_CEIL = -1.21; Z_FL = -3.31; Z_FB = -3.51; Z_GR = -3.81
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def eo(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def ei(x): x = max(0., min(1., x)); return x ** 2
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(3)
# ---------------- materials
def concrete(name="concrete", c=(.42, .405, .38), sc=1.):
    m, t, s = nt(name); L = t.links.new; tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; oi = N(t, "ShaderNodeObjectInfo"); off = N(t, "ShaderNodeVectorMath", operation="ADD"); q = N(t, "ShaderNodeVectorMath", operation="SCALE", Scale=31.); L(oi.outputs["Random"], q.inputs[0]); L(tc, off.inputs[0]); L(q.outputs[0], off.inputs[1]); v = off.outputs[0]
    a = N(t, "ShaderNodeTexNoise", Scale=1.1 * sc, Detail=9., Roughness=.65); b = N(t, "ShaderNodeTexNoise", Scale=34. * sc, Detail=5.); vo = N(t, "ShaderNodeTexVoronoi", Scale=21. * sc)
    for n in (a, b, vo): L(v, n.inputs["Vector"])
    col = ramp(t, a.outputs[0], [(.3, tuple(x * .66 for x in c)), (.55, c), (.75, tuple(min(1, x * 1.22) for x in c))]); col = mix(t, .35, col, ramp(t, b.outputs[0], [(.38, (.6, .6, .6)), (.6, (1, 1, 1))]), "MULTIPLY"); pits = ramp(t, vo.outputs[0], [(.05, (.35, .35, .35)), (.10, (1, 1, 1))]); col = mix(t, .8, col, pits, "MULTIPLY"); L(col, s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .82
    bp = N(t, "ShaderNodeBump", Strength=.35, Distance=.008); L(b.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"]); return m
def soil(name="soil", dark=1., bump=.9, sc=1.):
    m, t, s = nt(name); L = t.links.new; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; a = N(t, "ShaderNodeTexNoise", Scale=1.4 * sc, Detail=10., Roughness=.7); b = N(t, "ShaderNodeTexNoise", Scale=22. * sc, Detail=8., Roughness=.75); v = N(t, "ShaderNodeTexVoronoi", Scale=13. * sc)
    for n in (a, b, v): L(g, n.inputs["Vector"])
    c = ramp(t, a.outputs[0], [(.3, tuple(x * dark for x in (.055, .031, .017))), (.52, tuple(x * dark for x in (.135, .080, .043))), (.75, tuple(x * dark for x in (.235, .15, .085)))]); c = mix(t, .6, c, ramp(t, b.outputs[0], [(.35, (.42, .4, .38)), (.6, (1, 1, 1))]), "MULTIPLY"); L(c, s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .97
    ad = N(t, "ShaderNodeMath", operation="MULTIPLY_ADD"); ad.inputs[1].default_value = -.5; L(v.outputs[0], ad.inputs[0]); L(b.outputs[0], ad.inputs[2]); bp = N(t, "ShaderNodeBump", Strength=bump, Distance=.05); L(ad.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"]); return m
def ground_m(name="turf"):
    m, t, s = nt(name); L = t.links.new; g = N(t, "ShaderNodeNewGeometry"); a = N(t, "ShaderNodeTexNoise", Scale=.12, Detail=9., Roughness=.65); b = N(t, "ShaderNodeTexNoise", Scale=6., Detail=9., Roughness=.75)
    for n in (a, b): L(g.outputs["Position"], n.inputs["Vector"])
    gr = ramp(t, a.outputs[0], [(.35, (.045, .075, .018)), (.55, (.085, .125, .03)), (.7, (.16, .165, .055))]); gr = mix(t, .6, gr, ramp(t, b.outputs[0], [(.35, (.4, .42, .35)), (.62, (1, 1, 1))]), "MULTIPLY")
    c2 = ramp(t, b.outputs[0], [(.3, (.05, .028, .015)), (.55, (.135, .08, .043)), (.75, (.225, .145, .08))]); sx = N(t, "ShaderNodeSeparateXYZ"); L(g.outputs["Position"], sx.inputs[0]); k = N(t, "ShaderNodeMapRange"); k.inputs["From Min"].default_value = -.10; k.inputs["From Max"].default_value = -.035; L(sx.outputs[2], k.inputs[0]); ln = N(t, "ShaderNodeVectorMath", operation="LENGTH"); L(g.outputs["Position"], ln.inputs[0]); k2 = N(t, "ShaderNodeMapRange"); k2.inputs["From Min"].default_value = 17.; k2.inputs["From Max"].default_value = 19.; L(ln.outputs["Value"], k2.inputs[0]); mx = N(t, "ShaderNodeMath", operation="MAXIMUM"); L(k.outputs[0], mx.inputs[0]); L(k2.outputs[0], mx.inputs[1]); L(mix(t, mx.outputs[0], c2, gr), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .95; bp = N(t, "ShaderNodeBump", Strength=.9, Distance=.06); L(b.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"]); return m
def paint(name, c, r=.42, metal=0., wear=.5, sc=8.):
    m, t, s = nt(name); L = t.links.new; tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; a = N(t, "ShaderNodeTexNoise", Scale=sc, Detail=9., Roughness=.7); L(tc, a.inputs[0]); L(ramp(t, a.outputs[0], [(.30, tuple(x * (1 - wear) for x in c)), (.5, c), (1, tuple(min(1, x * 1.1) for x in c))]), s.inputs["Base Color"]); s.inputs["Metallic"].default_value = metal; L(ramp(t, a.outputs[0], [(.3, (min(1, r + .3),) * 3), (.6, (r,) * 3)]), s.inputs["Roughness"]); bp = N(t, "ShaderNodeBump", Strength=.12, Distance=.004); L(a.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"]); return m
def glow(name, c, e):
    m, t, s = nt(name); s.inputs["Emission Color"].default_value = (*c, 1); s.inputs["Emission Strength"].default_value = e; s.inputs["Base Color"].default_value = (*c, 1); return m
class M: pass
def mats():
    M.con = concrete(); M.con2 = concrete("con_in", (.50, .48, .44)); M.soil = soil(); M.steel = paint("steel", (.30, .31, .32), .38, .85, .35); M.dsteel = paint("dsteel", (.10, .105, .11), .45, .8, .4); M.door = paint("doorp", (.10, .17, .13), .45, .2, .35); M.yel = paint("yellow", (.62, .33, .022), .4, 0, .35, 3.); M.blk = paint("black", (.018, .018, .02), .6, 0, .3); M.wood = wood(); M.can = paint("tin", (.55, .55, .54), .25, .95, .2); M.jug = paint("jug", (.10, .27, .42), .35, 0, .15); M.cap = plain("cap", (.75, .75, .72), .5); M.red = paint("red", (.42, .03, .02), .45, 0, .25); M.green = paint("olive", (.10, .13, .05), .6, 0, .3); M.sand = sand("sandx"); M.grav = stone("grav", a=(.16, .155, .15), b=(.29, .28, .265), c=(.44, .43, .40)); M.lamp = glow("lamp", (1., .80, .55), 26.); M.white = paint("white", (.62, .62, .60), .5, 0, .12); M.pipe = paint("pipe", (.34, .35, .36), .35, .6, .3); M.glass = plain("glass", (.01, .015, .02), .06); M.led = glow("led", (.2, 1., .35), 8.); M.led2 = glow("led2", (1., .45, .08), 6.); M.cloth = rk.cloth(); M.blanket = paint("blanket", (.12, .14, .11), .95, 0, .4, 14.); M.mat = paint("mattress", (.30, .33, .37), .95, 0, .25, 10.)
# ---------------- shapes
def box(bm, x0, x1, y0, y1, z0, z1):
    return bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)))["verts"]
def cyl(bm, p, q, r, n=20, r2=None):
    p, q = Vector(p), Vector(q); d = q - p; return bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=d.length, matrix=Matrix.Translation((p + q) / 2) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4())["verts"]
def fin(bm, name, mat, bev=.008, loc=None, smooth=True, seg=2):
    if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > .7], offset=bev, segments=seg, affect="EDGES", clamp_overlap=True)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); [me.materials.append(x) for x in (mat if isinstance(mat, (list, tuple)) else [mat])]
    if smooth: me.shade_smooth(); 
    o = obj(name, me, loc or (0, 0, 0)); 
    if smooth and bev: w = o.modifiers.new("wn", "WEIGHTED_NORMAL"); w.keep_sharp = False
    return o
def boxes(name, L, mat, bev=.008):
    """several boxes as one part; origin = its bottom centre, so it can be moved as one thing"""
    x0 = min(b[0] for b in L); x1 = max(b[1] for b in L); y0 = min(b[2] for b in L); y1 = max(b[3] for b in L); z0 = min(b[4] for b in L); c = Vector(((x0 + x1) / 2, (y0 + y1) / 2, z0)); bm = bmesh.new()
    for b in L: box(bm, b[0] - c.x, b[1] - c.x, b[2] - c.y, b[3] - c.y, b[4] - c.z, b[5] - c.z)
    o = fin(bm, name, mat, bev, c); o["dest"] = list(c); o["top"] = max(b[5] for b in L) - z0; o["sx"] = x1 - x0; o["sy"] = y1 - y0; return o
def key(o, f, loc=None, rot=None, sc=None, hide=None):
    if loc is not None: o.location = loc; o.keyframe_insert("location", frame=f)
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert("rotation_euler", frame=f)
    if sc is not None: o.scale = (sc,) * 3 if not hasattr(sc, "__len__") else sc; o.keyframe_insert("scale", frame=f)
    if hide is not None: o.hide_render = o.hide_viewport = hide; o.keyframe_insert("hide_render", frame=f)
def linear():
    for a in bpy.data.actions:
        for l in getattr(a, "layers", []):
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points: k.interpolation = "CONSTANT" if "hide" in fc.data_path else "LINEAR"
F0, F1 = [0], [0]
def frames(a, b): return range(max(int(a * FPS), F0[0]), min(int(math.ceil(b * FPS)), F1[0]) + 1)
def arrive(o, t1, way=(0, 0, 3.4), dur=.8, rig=True, swing=.0):
    """o travels from dest + way, slows down and rests exactly in its place at t1. rig: two cables and a beam from a crane, which leave after the part sits"""
    d = Vector(o["dest"]); W = Vector(way); t0 = t1 - dur; hid = F0[0]; key(o, hid, hide=t0 * FPS > hid)
    if t0 * FPS > hid: key(o, int(t0 * FPS), hide=False)
    cb = None
    if rig:
        bm = bmesh.new(); s = max(.25, o["sx"] * .36) if o["sx"] >= o["sy"] else 0; u = 0 if s else max(.25, o["sy"] * .36); [cyl(bm, (k * s, k * u, 0), (k * s * .35, k * u * .35, 1.1), .006, 8) for k in (-1, 1)]; cyl(bm, (-s * .38, -u * .38, 1.1), (s * .38, u * .38, 1.1), .028, 10); cyl(bm, (0, 0, 1.1), (0, 0, 14), .009, 8); cb = fin(bm, "crane", M.dsteel, 0); key(cb, hid, hide=t0 * FPS > hid); t0 * FPS > hid and key(cb, int(t0 * FPS), hide=False)
    for f in frames(t0, t1 + .5):
        t = f / FPS; u = eo((t - t0) / dur); p = d + W * (1 - u) + Vector((swing * math.sin((t - t0) * 9) * (1 - u), 0, 0)); p = d if t >= t1 else p; key(o, f, loc=p)
        if cb: key(cb, f, loc=p + Vector((0, 0, o["top"] + (13 * ei((t - t1 - .05) / .42) if t > t1 + .05 else 0))))
    if cb: key(cb, int((t1 + .48) * FPS), hide=True)
    return o
def lamp(x, y, z, w=30., sx=.5, face=None, col=(1., .80, .55)):
    bm = bmesh.new(); box(bm, -sx / 2, sx / 2, -.05, .05, -.02, .02); o = fin(bm, "lamp", M.lamp, .006, (x, y, z)); bm = bmesh.new(); box(bm, -sx / 2 - .03, sx / 2 + .03, -.07, .07, 0, .03); fin(bm, "lampbox", M.dsteel, .006, (x, y, z + .022)); l = bpy.data.lights.new("a", "AREA"); l.energy = w; l.color = col; l.shape = "RECTANGLE"; l.size = sx; l.size_y = .15; q = link(bpy.data.objects.new("a", l)); q.location = (x, y, z - .03); return l
def grass_tile(n=700, s=.6, h=.11, mat=None, seed=1):
    r = random.Random(seed); vs, fs = [], []
    for i in range(n):
        x, y = r.uniform(-s / 2, s / 2), r.uniform(-s / 2, s / 2); a = r.uniform(0, 6.3); H = h * r.uniform(.5, 1.25); w = r.uniform(.0022, .0042); b = r.uniform(.1, .75) * H; dx, dy = math.cos(a), math.sin(a); k = len(vs)
        for j, (z, bb, ww) in enumerate(((0, 0, 1), (.45, .18, .9), (.8, .6, .6), (1, 1, .06))): c = Vector((x - dy * b * bb, y + dx * b * bb, H * z * (1 - .12 * bb))); vs += [c - Vector((dx, dy, 0)) * w * ww, c + Vector((dx, dy, 0)) * w * ww]
        fs += [(k + 2 * j, k + 2 * j + 1, k + 2 * j + 3, k + 2 * j + 2) for j in range(3)]
    me = bpy.data.meshes.new("grass"); me.from_pydata(vs, [], fs); me.materials.append(mat); me.shade_smooth(); return me
def grass_m():
    m, t, s = nt("blade"); L = t.links.new; oi = N(t, "ShaderNodeObjectInfo"); g = N(t, "ShaderNodeNewGeometry"); n = N(t, "ShaderNodeTexNoise", Scale=.9, Detail=5.); L(g.outputs["Position"], n.inputs["Vector"]); c = ramp(t, n.outputs[0], [(.3, (.045, .10, .015)), (.5, (.085, .165, .025)), (.72, (.24, .24, .06))]); L(mix(t, .4, c, ramp(t, g.outputs["Random Per Island"], [(0, (.45, .5, .35)), (1, (1.0, 1.0, .9))]), "MULTIPLY"), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .55; s.inputs["Subsurface Weight"].default_value = .0; s.inputs["Transmission Weight"].default_value = 0.; return m
def meadow(xr, yr, skip=None, s=.6, h=.11, n=700, z=0.):
    gm = grass_m(); T = [grass_tile(n, s * 1.15, h, gm, k) for k in range(4)]; out = []; r = random.Random(9)
    for i in range(int((xr[1] - xr[0]) / s)):
        for j in range(int((yr[1] - yr[0]) / s)):
            x, y = xr[0] + (i + .5) * s, yr[0] + (j + .5) * s
            if skip and skip(x, y): continue
            o = obj("g", T[r.randrange(4)], (x, y, z - .004), r.choice([0, 1.57, 3.14, 4.71])); o.scale = (1, 1, r.uniform(.8, 1.2)); out.append(o)
    return out
def sky(el=17, az=-60, sun=3.6, k=.16): rk.sun_sky(el, az, energy=sun, sky=k, haze=1.8)
def camera(P, a, b):
    """P: list of (t, eye, target, lens). smooth path through all of them (monotone in time)"""
    c = bpy.data.cameras.new("cam"); c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.clip_start = .02; c.clip_end = 5000; o = link(bpy.data.objects.new("cam", c)); bpy.context.scene.camera = o; from scipy.interpolate import PchipInterpolator as I
    T = [p[0] for p in P]; A = np.array([[*p[1], *p[2], math.log(p[3])] for p in P]); fn = I(T, A, axis=0)
    for f in range(a, b + 1):
        t = min(max(f / FPS, T[0]), T[-1]); g = np.array([fn(min(max(t + d, T[0]), T[-1])) for d in np.linspace(-.16, .16, 9)]).mean(0); sh = Vector((noise.noise(Vector((t * .8, 1, 0))), noise.noise(Vector((t * .8, 5, 0))), noise.noise(Vector((t * .8, 9, 0))))) * .012; look(o, Vector(g[:3]) + sh, Vector(g[3:6]), f); c.lens = math.exp(g[6]); c.keyframe_insert("lens", frame=f)
    return o
def tracks(pts, a, b, out):
    from bpy_extras.object_utils import world_to_camera_view as wc; s = bpy.context.scene; r = {}
    s.render.resolution_x, s.render.resolution_y = 1080, 1920
    for f in range(a, b + 1):
        s.frame_set(f); r[f] = {k: [round(v, 4) for v in wc(s, s.camera, Vector(p))] for k, p in pts.items()}
    json.dump(r, open(out, "w"))
def terrain(pit, name="terrain", col=None):
    """ground with a finer grid in the middle; pit(x, y) -> depth function for the shape keys"""
    n = 230; g = np.linspace(-1, 1, n); g = np.sign(g) * (np.abs(g) * 17 + np.abs(g) ** 6 * 900); me = bpy.data.meshes.new(name); H = lambda x, y: (noise.noise(Vector((x / 90, y / 90, 0))) * 14 + 4 + noise.noise(Vector((x / 30, y / 30, 4))) * 2.2) * ease((math.hypot(x, y - 4) - 85) / 160); vs = [(x, y + 4, H(x, y + 4)) for x in g for y in g]
    me.from_pydata(vs, [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); me.materials.append(col); me.shade_smooth(); o = obj(name, me); o.shape_key_add(name="flat"); ks = []
    for q in pit:
        k = o.shape_key_add(name="pit"); co = np.array(vs, "f4")
        for i, (x, y, z) in enumerate(vs):
            d = q(x, y)
            if d: co[i, 2] = z - d
        k.data.foreach_set("co", co.ravel()); k.slider_max = 1.; ks.append(k)
    return o, ks
TL = json.load(open("timeline.json"))
def W(line, word, n=1):
    k = 0; c = lambda s: "".join(q for q in s.lower() if q.isalnum())
    for d in TL["words"]:
        if d["line"] == line and c(d["w"]).startswith(c(word)):
            k += 1
            if k == n: return d["t"]
    raise KeyError((line, word, n))
def gravel_m():
    m, t, s = nt("gravelbed"); L = t.links.new; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; v = N(t, "ShaderNodeTexVoronoi", Scale=15.); d = N(t, "ShaderNodeTexVoronoi", Scale=15.); d.feature = "DISTANCE_TO_EDGE"; n = N(t, "ShaderNodeTexNoise", Scale=60., Detail=5.)
    for q in (v, d, n): L(g, q.inputs["Vector"])
    sx = N(t, "ShaderNodeSeparateColor"); L(v.outputs["Color"], sx.inputs[0]); c = ramp(t, sx.outputs[0], [(0, (.13, .125, .12)), (.5, (.30, .285, .265)), (1, (.50, .47, .43))]); c = mix(t, 1., c, ramp(t, d.outputs[0], [(.0, (.12, .11, .10)), (.22, (1, 1, 1))]), "MULTIPLY"); c = mix(t, .4, c, ramp(t, n.outputs[0], [(.35, (.6, .6, .6)), (.6, (1, 1, 1))]), "MULTIPLY"); L(c, s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .9; e = N(t, "ShaderNodeMath", operation="MINIMUM"); e.inputs[1].default_value = .3; L(d.outputs[0], e.inputs[0]); b = N(t, "ShaderNodeBump", Strength=1., Distance=.10); L(e.outputs[0], b.inputs["Height"]); L(b.outputs[0], s.inputs["Normal"]); return m
def cuts(S, a, b):
    """S: list of (t0, [(t, eye, target, lens), ...]). a new entry is a hard cut; inside it the camera flies smoothly"""
    from scipy.interpolate import PchipInterpolator as I
    c = bpy.data.cameras.new("cam"); c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.clip_start = .02; c.clip_end = 6000; o = link(bpy.data.objects.new("cam", c)); bpy.context.scene.camera = o; F = []
    for i, (t0, P) in enumerate(S): F.append((t0, P[0][0], P[-1][0], I([p[0] for p in P], np.array([[*p[1], *p[2], math.log(p[3])] for p in P]), axis=0)))
    for f in range(a, b + 1):
        t = f / FPS; q = [x for x in F if t >= x[0] - 1e-4] or F[:1]; _, lo, hi, fn = q[-1]; cl = lambda x: min(max(x, lo), hi); g = np.array([fn(cl(t + d)) for d in np.linspace(-.16, .16, 9)]).mean(0) if lo + .2 < t < hi - .2 else fn(cl(t)); sh = Vector((noise.noise(Vector((t * .7, 1, 0))), noise.noise(Vector((t * .7, 5, 0))), noise.noise(Vector((t * .7, 9, 0))))) * .016; look(o, Vector(g[:3]) + sh, Vector(g[3:6]), f); c.lens = math.exp(g[6]); c.keyframe_insert("lens", frame=f)
    return o
