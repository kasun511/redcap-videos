# ms.py: the modern bunker cut open: battery cabinet, air unit, screens, antenna, two wells with pumps, ground water
from mod import *
import shel
W_ = 1.75; WX_ = 2.34
def gw(level, a=.42, name="gw"):
    """ground water in the cut soil. level(x, t) -> z. only for the soil at the sides and below the room"""
    m = clear(name, (.022, .15, .30), a, .12, .55); X = np.linspace(-5, 5, 161); vs = []; [vs.extend([(x, -.10, level(x, F0[0] / FPS)), (x, -.10, -9.0)]) for x in X]; me = bpy.data.meshes.new(name); me.from_pydata(vs, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(160)]); me.materials.append(m); o = obj(name, me); o.shape_key_add(name="b"); T = np.linspace(F0[0], F1[0], 25)
    for q in range(1, 25):
        k = o.shape_key_add(name=f"k{q}"); t = T[q] / FPS; co = []; [co.extend([x, -.10, level(x, t), x, -.10, -9.0]) for x in X]; k.data.foreach_set("co", np.array(co, "f4"))
        for f, v in ((T[q - 1], 0.), (T[q], 1.)) + (((T[q + 1], 0.),) if q < 24 else ()): k.value = v; k.keyframe_insert("value", frame=f)
    return o
def well(x, t_on=None, deep=-5.6, par=None):
    """steel pipe with slots at the bottom, a pump inside and a hose on the lawn"""
    add(lambda b: [cyl(b, (x, -.06, -4.55), (x, -.06, .42), .075, 32), cyl(b, (x, -.06, .42), (x, -.06, .47), .10, 32)], "well", M.pipe, .002, par=par); add(lambda b: [cyl(b, (x, -.06, deep + .11 * i), (x, -.06, deep + .11 * i + .075), .075, 32) for i in range(10)], "slots", M.pipe, 0, par=par); add(lambda b: cyl(b, (x, -.06, deep), (x, -.06, -4.5), .052, 24), "pumpb", M.yel, 0, par=par)
    g = glow(f"wl{int(x * 10)}", (.10, 1., .30), 0.); add(lambda b: cyl(b, (x, -.145, .30), (x, -.125, .30), .022, 20), "wled", g, 0, par=par); s = 1 if x > 0 else -1; add(lambda b: tube(b, [(x, -.06, .47), (x, -.06, .62), (x + s * .06, -.05, .70), (x + s * .20, .0, .70), (x + s * .5, .3, .50), (x + s * 1.2, .7, .12)], .035, n=16), "whose", paint("hoseb", (.05, .14, .34), .5, 0, .2) if not bpy.data.materials.get("hoseb") else bpy.data.materials["hoseb"], 0, par=par); return g
def modern(lit=1.):
    """returns the parts that can be switched"""
    R = {}; section(); boxes("deep", [(-9, 9, .02, .3, -12., -6.42)], M.soil, 0); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split(".")[0] in ("tab", "rad", "dial", "tin", "lampbox", "lamp")]; 
    for o in list(bpy.data.objects):
        if o.type == "LIGHT": bpy.data.objects.remove(o)
    R["l1"] = lamp(-.55, 1.2, Z_CEIL - .05, 30, .6); R["l2"] = lamp(.0, 2.5, Z_CEIL - .05, 12, .3); R["lm"] = em(M.lamp)
    # battery cabinet, left in front of the bed
    c, ms = cabinet((-1.40, .16, Z_FL), 0, 5, w=.58, h=1.45, d=.46); R["bat"] = [em(m) for m in ms]
    # desk with two screens at the back wall
    boxes("tab", [(-.55, .75, 2.35, 2.88, Z_FL + .70, Z_FL + .74), (-.53, -.49, 2.38, 2.42, Z_FL, Z_FL + .7), (.69, .73, 2.38, 2.42, Z_FL, Z_FL + .7)], M.wood, .005); sc = glow("scrn", (.10, .45, .80), 2.2); R["scr"] = em(sc)
    for x in (-.24, .42): add(lambda b: [box(b, x - .27, x + .27, 2.72, 2.75, Z_FL + .84, Z_FL + 1.18), box(b, x - .03, x + .03, 2.75, 2.77, Z_FL + .74, Z_FL + 1.0), box(b, x - .11, x + .11, 2.66, 2.82, Z_FL + .74, Z_FL + .75)], "mon", M.blk, .006); add(lambda b: box(b, x - .25, x + .25, 2.715, 2.72, Z_FL + .86, Z_FL + 1.16), "monl", sc, 0)
    ln = glow("ln", (.4, 1., .6), 6.); R["ln"] = em(ln); add(lambda b: [cyl(b, (-.46 + .0225 * i, 2.710, Z_FL + 1.0 + .07 * math.sin(i * .9) * math.sin(i * .23)), (-.46 + .0225 * (i + 1), 2.710, Z_FL + 1.0 + .07 * math.sin((i + 1) * .9) * math.sin((i + 1) * .23)), .004, 6) for i in range(20)] + [box(b, .22 + .05 * i, .25 + .05 * i, 2.710, 2.713, Z_FL + .90, Z_FL + .93 + .03 * (i * 5 % 7)) for i in range(8)], "graph", ln, 0); add(lambda b: box(b, -.10, .30, 2.42, 2.56, Z_FL + .74, Z_FL + .76), "kbd", M.blk, .004); bm = bmesh.new(); cyl(bm, (.1, 1.95, Z_FL + .42), (.1, 1.95, Z_FL + .46), .17, 32); cyl(bm, (.1, 1.95, Z_FL + .05), (.1, 1.95, Z_FL + .42), .025, 16); cyl(bm, (.1, 1.95, Z_FL), (.1, 1.95, Z_FL + .05), .20, 32, r2=.04); fin(bm, "stl", M.dsteel, .004)
    # air: intake pipe from the lawn, filter box with a fan under the ceiling, duct along the room
    ax = .62; add(lambda b: [cyl(b, (ax, -.045, Z_CEIL - .02), (ax, -.045, .55), .075, 32), cyl(b, (ax, -.045, Z_CEIL - .30), (ax, -.045, Z_CEIL - .02), .075, 32)] + [cyl(b, (ax + .13 - .13 * math.cos(p), -.045, .55 + .13 * math.sin(p)), (ax + .13 - .13 * math.cos(q), -.045, .55 + .13 * math.sin(q)), .075, 28) for p, q in zip(np.linspace(0, math.pi, 10)[:-1], np.linspace(0, math.pi, 10)[1:])] + [cyl(b, (ax + .26, -.045, .55), (ax + .26, -.045, .40), .075, 28, r2=.13)], "intake", M.pipe, 0); fb = paint("fbox", (.55, .56, .57), .35, .3, .08); add(lambda b: [box(b, ax - .22, ax + .62, .05, .60, Z_CEIL - .52, Z_CEIL - .06)], "fbx", fb, .015); add(lambda b: cyl(b, (ax + .38, .03, Z_CEIL - .29), (ax + .38, .05, Z_CEIL - .29), .195, 48), "fring", M.dsteel, .004)
    fn = emp("fan", (ax + .38, .022, Z_CEIL - .29)); R["fan"] = fn; add(lambda b: [cyl(b, (0, -.012, 0), (0, .012, 0), .035, 20)] + [bmesh.ops.create_cube(b, size=1, matrix=Matrix.Rotation(k * 1.2566, 4, "Y") @ Matrix.Translation((.10, 0, 0)) @ Matrix.Rotation(.5, 4, "X") @ Matrix.Diagonal((.14, .004, .07, 1))) for k in range(5)], "bld", M.white, 0, par=fn); [add(lambda b: box(b, ax - .16 + .06 * i, ax - .115 + .06 * i, .035, .055, Z_CEIL - .46, Z_CEIL - .12), "flt", paint("fl%d" % i, c, .8, 0, .1), .002) for i, c in enumerate(((.62, .60, .52), (.10, .30, .42), (.05, .05, .055)))]
    duct = paint("duct", (.50, .51, .52), .3, .8, .12); add(lambda b: [cyl(b, (ax + .20, .60, Z_CEIL - .24), (ax + .20, 2.88, Z_CEIL - .24), .125, 40)] + [cyl(b, (ax + .20, .75 + .42 * i, Z_CEIL - .24), (ax + .20, .77 + .42 * i, Z_CEIL - .24), .133, 40) for i in range(6)], "duct", duct, 0)
    # antenna mast on the lawn, cable in a pipe through soil and roof, small transmitter on the ceiling
    cx = -.72; R["mast"] = emp("mst", (cx, .28, 0)); pr = R["mast"]; add(lambda b: [cyl(b, (0, 0, -.1), (0, 0, 2.3), .028, 20), cyl(b, (0, 0, 2.3), (0, 0, 3.0), .010, 12), cyl(b, (0, 0, 0), (0, 0, .03), .14, 32)] + [cyl(b, (-.30 + .1 * abs(i), 0, 2.0 + .13 * i + .2), (.30 - .1 * abs(i), 0, 2.0 + .13 * i + .2), .007, 10) for i in range(-2, 3)], "ms", M.steel, 0, par=pr)
    def dish(b):
        n, k = 40, 9; V = [[b.verts.new((rr * math.cos(a), -.10 + .55 * rr * rr / .3, rr * math.sin(a))) for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]] for rr in np.linspace(.02, .30, k)]; [b.faces.new((V[i][j], V[i][(j + 1) % n], V[i + 1][(j + 1) % n], V[i + 1][j])) for i in range(k - 1) for j in range(n)]; b.faces.new(V[0][::-1])
    dh = add(dish, "dish", M.white, 0, (.0, -.10, 1.45), par=pr); dh.rotation_euler = (math.radians(38), 0, math.radians(-28)); dh.modifiers.new("s", "SOLIDIFY").thickness = .008; add(lambda b: cyl(b, (0, -.10, 0), (0, -.36, 0), .008, 10), "lnb", M.steel, 0, par=dh); add(lambda b: box(b, -.025, .025, -.40, -.34, -.025, .025), "lnbb", M.blk, .006, par=dh)
    R["pipe"] = add(lambda b: [cyl(b, (cx, -.04, Z_CEIL - .02), (cx, -.04, .10), .035, 24), cyl(b, (cx, -.04, .10), (cx, -.04, .13), .05, 24)], "cpipe", M.pipe, 0); wf = add(lambda b: [box(b, cx - .11, cx + .11, .02, .18, Z_CEIL - .10, Z_CEIL - .03)] + [cyl(b, (cx + s * .08, .10, Z_CEIL - .10), (cx + s * .08, .10, Z_CEIL - .24), .008, 12) for s in (-1, 1)], "wifi", M.white, .008); wg = glow("wfl", (.10, 1., .30), 6.); R["wf"] = em(wg); add(lambda b: [box(b, cx - .06 + .035 * i, cx - .045 + .035 * i, .014, .021, Z_CEIL - .072, Z_CEIL - .058) for i in range(4)], "wfl", wg, 0); R["cx"] = cx; R["ax"] = ax
    # hatch
    add(lambda b: [box(b, 1.02, 1.72, .30, .98, -.02, .11), box(b, 1.05, 1.69, .33, .95, .11, .145)], "hat", M.door, .012); add(lambda b: tube(b, ring(.11, (1.37, .64, .19), "z"), .010, True), "hw", M.steel, 0)
    R["wells"] = [em(well(-WX_)), em(well(WX_))]; return R
def spin(o, w, ax=1):
    """w(t) turns per second"""
    a = 0
    for f in range(F0[0], F1[0] + 1): a += w(f / FPS) / FPS * 2 * math.pi; key(o, f, rot=(0, a, 0))
def cone(z0, z1, s=.55): return lambda x: z0 + (z1 - z0) * math.exp(-min(abs(x - WX_), abs(x + WX_)) / s)
