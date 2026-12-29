# sA.py: eight men pull a stone on a sledge over wet sand, towards the pyramid.
from man import *
import sC
SKINS = [(.27, .125, .06), (.16, .072, .035), (.32, .155, .078)]; FPS = 30; V = .5
def tube(name, pts, rad, mat, h="AUTO"):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = rad; cu.bevel_resolution = 3; sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1)
    for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = h
    cu.materials.append(mat); return obj(name, cu)
def beam(sx, sy, sz, seed, mat): return rock(f"beam{seed}", sx, sy, sz, seed, mat, cuts=4, amp=.006, chip=.01, bev=.012)
def build(f0, f1):
    reset(); st = stone(); wo = wood(); ro = rope_m(); mov = bpy.data.objects.new("team", None); link(mov); P = []
    def on(o): o.parent = mov; return o
    for s_ in (-1, 1):
        o = on(obj("run", beam(2.5, .13, .17, 5 + s_, wo), (0, s_ * .42, 0)))
        for v in o.data.vertices:
            if v.co.x > .75: v.co.z += (v.co.x - .75) ** 2 * .85
    for i, x in enumerate((-.85, -.25, .35, .85)): on(obj("bar", beam(.12, 1.0, .09, 20 + i, wo), (x, 0, .17)))
    on(obj("blk", rock("big", 1.55, 1.05, .92, 77, st), (-.15, 0, .262)))
    for x in (-.6, .35): on(tube("tie", [(x, -.56, .25), (x, -.545, .7), (x, -.50, 1.185), (x, 0, 1.20), (x, .50, 1.185), (x, .545, .7), (x, .56, .25)], .02, ro, "VECTOR"))
    XS = [1.95, 3.0, 4.05, 5.1]; RY = .5; Hh = .98
    for s_ in (-1, 1): on(tube("rope", [(1.12, s_ * .42, .2), (1.45, s_ * .45, .55)] + [(x + d, s_ * RY, Hh) for x in XS for d in (-.12, .28)] + [(5.75, s_ * RY, .8), (5.95, s_ * (RY + .05), .45)], .021, ro))
    Man.load(SKINS); men = []; r = random.Random(8)
    for i, x in enumerate(XS):
        for s_ in (-1, 1): k = len(men); men.append((Man([0, 1, 2, 0, 2, 1, 0, 1][k], cap=k not in (1, 4)), x, s_, Gait(0, .36, r.random())))
    for f in range(f0, f1 + 1):
        X = V * f / FPS; mov.location = (X, 0, 0); mov.keyframe_insert("location", frame=f)
        for k, (m, x, s_, g) in enumerate(men):
            bx = X + x - .28; ft = g.feet(bx); wy = s_ * (RY + .30); u = bx / .36 * math.pi
            feet = [((a, wy + (.10 if i == 0 else -.10), m.ank + z), h) for i, (a, z, h) in enumerate(ft)]; far, near = (.28, -.12)
            hd = {0: None, 1: None}; inn = 0 if s_ < 0 else 1       # the hand next to the rope goes behind
            hd[inn] = (X + x - .10, s_ * (RY + .062), Hh + .062); hd[1 - inn] = (X + x + .22, s_ * (RY + .062), Hh + .062)
            m.pose(f, (bx, wy, 0), 0, (.16, 0, .835 + .013 * math.sin(2 * u)), .52, feet, [hd[0], hd[1]], head=-.22, twist=.10 * math.sin(u) - .18 * s_, curl=1.25, grip=-s_); m.log = (m.miss, m.hmiss)
    print("reach errors:", [tuple(round(q, 3) for q in m.log) for m, *_ in men])
    n = 200; me = bpy.data.meshes.new("gr"); vs = []; gx = np.linspace(-14, 26, 260); gy = np.linspace(-9, 9, n)     # near ground, runner grooves pressed in behind the sledge
    for x in gx:
        for y in gy: e = min(1, max(0, (abs(y) - 1.7) / 1.5)); vs.append((x, y, -.004 + e * (noise.noise(Vector((x * .5, y * .5, 0))) * .10 + noise.noise(Vector((x * 1.7, y * 1.7, 5))) * .04) + noise.noise(Vector((x * 5, y * 5, 2))) * .006 - .004))
    me.from_pydata(vs, [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(len(gx) - 1) for j in range(n - 1)]); me.materials.append(sand("near", track=1.45)); me.shade_smooth(); obj("near", me)
    d = desert(-.12); chips(90, (-4, 12), (-4, -1.9), 0, sz=(.02, .10), mat=st); chips(60, (-4, 14), (2, 7), 0, sz=(.03, .16), mat=st, seed=5)
    S = [rock(f"b{i}", C - .012, C - .012, H - .006, i, st, cuts=4) for i in range(5)]; cx, cy = -27, 47                       # the unfinished pyramid behind
    for q in range(34, 13, -1):
        for x, y in sC.slots(q):
            if (x > 0 or y < 0) and max(x, -y) > sC.edge(q) - 1.5 * C or q == 14: obj("s", S[r.randrange(5)], (x + cx, y + cy, (34 - q) * H - .1), r.choice([0, math.pi]))
    far_pyramid(-900, 620, -3, 215, 136, .4); sun_sky(31, -75); c = cam(36)
    for f in range(f0, f1 + 1): t = f / FPS; X = V * t; look(c, (X + 6.6 - .35 * t, -4.7 + .1 * t, 1.75 + .12 * t), (X + 2.2 - .12 * t, .1, 1.0), f)
