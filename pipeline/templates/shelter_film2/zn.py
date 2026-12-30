# zn: 70.8 to 76.85. night. a vacuum cleaner sleeps in the middle bed and snores
from props import *
A, B = 70.80, 76.85; EXP = .75
def build(f0, f1):
    begin(f0, f1); beds(); dark(.06, (.02, .035, .08)); area((-1.0, 6.4, -1.4), (-3.2, 7.5, -2.4), 42, (.45, .62, 1.), .5); area((-1.3, 8.6, -2.9), (-3.2, 7.4, -2.2), 9, (1, .62, .35), .25); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name == "blanket.001"]
    e = link(bpy.data.objects.new("vac", None)); X, Y, Z0 = -XW + .36, 7.35, Z_FL + .98 + .10; add(lambda b: [cyl(b, (0, -.24, .15), (0, .20, .15), .145, 48), cyl(b, (0, .20, .15), (0, .27, .15), .145, 48, r2=.10), cyl(b, (0, -.31, .15), (0, -.24, .15), .09, 48, r2=.145)], "vbody", M.red, .012, par=e, seg=3); add(lambda b: [cyl(b, (0, -.12, .15), (0, -.09, .15), .149, 48), cyl(b, (0, .10, .15), (0, .13, .15), .149, 48), tube(b, [(0, -.06, .29), (0, -.05, .335), (0, .06, .335), (0, .07, .29)], .012)] + [cyl(b, (s * .10, y, .025), (s * .135, y, .025), .035, 24) for s in (-1, 1) for y in (-.17, .15)], "vtrim", M.blk, .003, par=e)
    P = [(0, .26, .15), (.0, .36, .17), (.05, .45, .24), (.12, .50, .20), (.16, .47, .10), (.18, .36, .06), (.20, .22, .05), (.21, .05, .05)]; from scipy.interpolate import splprep, splev
    tk, _ = splprep(np.array(P).T, s=0); C = np.array(splev(np.linspace(0, 1, 90), tk)).T; add(lambda b: tube(b, [tuple(p) for p in C], .021, n=14), "hose", M.dsteel, 0, par=e); add(lambda b: [tube(b, [tuple(C[i] - (C[i + 1] - C[i]) * .35), tuple(C[i] + (C[i + 1] - C[i]) * .35)], .0245, n=14) for i in range(2, 88, 2)], "ribs", M.blk, 0, par=e); add(lambda b: [cyl(b, (.21, .05, .05), (.21, -.10, .04), .022, 20), box(b, .13, .29, -.16, -.10, .012, .05)], "nozz", M.blk, .006, par=e)
    qb = bmesh.new(); bmesh.ops.create_grid(qb, x_segments=70, y_segments=80, size=1.)
    for v in qb.verts:
        x, y = v.co.x * .36, v.co.y * .27; r = abs(x + .02); h = math.sqrt(max(0, .162 ** 2 - min(r, .16) ** 2)) + .15 if r < .16 else .15 - (r - .16) * 1.4; h = max(.008, h); f_ = ease((.27 - abs(y)) / .08); v.co = Vector((x, y - .27, h + .012 * noise.noise(Vector((x * 9, y * 9, 0))) + .008 * noise.noise(Vector((x * 25, y * 25, 2)))))
    q = fin(qb, "duvet", M.blanket, 0); q.modifiers.new("s", "SOLIDIFY").thickness = .012; q.parent = e; q.location = (0, -.02, 0); nl = 13.5
    for f in range(f0, f1 + 1):
        t = f / FPS; b = .5 - .5 * math.cos(2 * math.pi * (t - 71.2) / 1.9); a = b ** 2; key(e, f, loc=(X + .0035 * a * math.sin(t * 95), Y + .003 * a * math.sin(t * 121 + 1), Z0 + .002 * a * abs(math.sin(t * 140))), rot=(.006 * a * math.sin(t * 88), .010 * a * math.sin(t * 101), 0)); key(q, f, sc=(1, 1, 1 + .055 * b))
    zz = glow("zz", (.75, .86, 1.), 1.6)
    for i in range(4):
        t0 = 71.9 + 1.15 * i; o = text("Z", .13, zz, (0, 0, 0), None, .006, math.pi / 2 - .5); key(o, F0[0], hide=True); key(o, int(t0 * FPS), hide=False); key(o, int((t0 + 1.7) * FPS), hide=True)
        for f in frames(t0, t0 + 1.7): u = (f / FPS - t0) / 1.7; key(o, f, loc=(X + .30 + .25 * u, Y + .42 + .10 * math.sin(u * 6 + i) + .15 * u, Z0 + .22 + .22 * u), sc=.35 + .9 * ease(u * 1.4) * (1 - ease((u - .75) / .25)) + .001)
    cuts([(70.8, [(70.8, (-1.05, 6.35, -1.85), (-3.0, 7.55, -2.25), 20), (73.2, (-1.45, 6.75, -1.92), (-3.1, 7.45, -2.15), 23), (76.85, (-1.75, 6.88, -1.93), (-3.1, 7.42, -2.14), 25)])], f0, f1); linear()
PTS = dict(a=(-XW + .40, 7.35, Z_FL + 1.55))
