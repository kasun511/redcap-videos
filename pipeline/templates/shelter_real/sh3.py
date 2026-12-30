# sh3.py: 13.0 to 30.2 s. the lid opens, then one flying camera through all the rooms and out of the secret exit
from shel import *
import sh2
A, B = 13.0, 30.2; T_IN = 25.98
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); r = random.Random(5); T = {}
    hole = lambda x, y: 3.95 if (-4.0 < x < 4.0 and -.42 < y < 9.2) or (-1.1 < x < 5.15 and -1.9 < y < -.2) else 0
    ter, ks = terrain([hole, lambda x, y: 1.5 if abs(x) < .36 and abs(y - 8.38) < .36 else 0], col=ground_m()); ks[0].value = 1.; G = structure(); lamps(); wash(); boxes("under", [(-4.2, 5.2, -2.0, 9.4, -4.2, Z_FB - .01)], M.grav, 0)
    T["door"] = 18.35; door(18.35); lamp(-.1, -1.38, Z_CEIL - .15, 30, .4); T["water"] = water(19.35, .045); T["food"] = food(20.95, .032); crank(1.1); T["beds"] = beds(24.52); T["radio"] = radio(25.12); T["sand"] = 26.45; T["lid"] = 27.75; exit_shaft(26.45, 27.75)
    # the lid: soil, grass and roof, cut in two. up, then apart. it closes again before the exit
    X = XW + .25; halves = {}
    for s in (-1, 1):
        e = bpy.data.objects.new("half", None); link(e); x0, x1 = sorted((0, s * X)); n = 90; m_ = 60; bm = bmesh.new(); q = 8.38; h = .30
        for bx in ([(x0, x1, -.3, q - h, -.91, -.012), (x0, x1, q + h, YE + .25, -.91, -.012)] + [(s * h if s > 0 else x0, x1 if s > 0 else s * h, q - h, q + h, -.91, -.012)]): box(bm, *bx)
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=14, use_grid_fill=True)
        for v in bm.verts:
            if v.co.z < -.03 and abs(abs(v.co.x) - 0) < .01 or abs(v.co.x) > X - .01: v.co.x += (noise.noise(v.co * 3) * .05 + noise.noise(v.co * 9) * .02) * (0 if abs(v.co.x) < .01 and False else 1)
        so = fin(bm, "lidsoil", [soil("ls%d" % s), ], 0, smooth=False); so.parent = e; L = [so]; bm = bmesh.new(); [box(bm, *bx) for bx in ([(x0, x1, -.3, q - .29, Z_CEIL, Z_ROOF), (x0, x1, q + .29, YE + .25, Z_CEIL, Z_ROOF), (s * .29 if s > 0 else x0, x1 if s > 0 else s * .29, q - .29, q + .29, Z_CEIL, Z_ROOF)])]; ro = fin(bm, "lidroof", M.con, .006); ro.parent = e
        tp = boxes("turf", [(x0, x1, -.3, q - .36, -.012, -.002), (x0, x1, q + .36, YE + .25, -.012, -.002), (s * .32 if s > 0 else x0, x1 if s > 0 else s * .32, q - .361, q + .361, -.012, -.002)], bpy.data.materials["turf"], 0); tp.parent = e
        for o in meadow((-3.6, 0) if s < 0 else (0, 3.6), (-.3, 9.0), skip=lambda x, y: (abs(x) < .42 and abs(y - q) < .5), h=.12, n=260): o.parent = e
        halves[s] = e
    for o in G["roof"]: bpy.data.objects.remove(o)
    for f in range(f0, f1 + 1):
        t = f / FPS
        for s, e in halves.items():
            up = ease((t - 13.05) / .55); ap = ease((t - 13.45) / 1.15); key(e, f, loc=(s * 8.6 * ap, 0, 1.45 * up) if t < T_IN else (0, 0, 0))
    ins = lambda x, y: hole(x, y) > 0; meadow((-14, 14), (-10, 21), skip=lambda x, y: ins(x, y) or ins(x + .25, y) or ins(x - .25, y) or ins(x, y + .25) or ins(x, y - .25) or (abs(x) < .42 and abs(y - 8.38) < .5), h=.13, n=260)
    a, b = ROW[1]
    # rays: they fly straight down the stairs, hit the wall and stop there
    ray = glow("ray", (.45, 1., .12), 14.)
    for i in range(26):
        t0 = 15.75 + i * .085; y = -.9 + (i * 7 % 5 - 2) * .17; dz = (i * 3 % 4) * .16; p0 = Vector((4.9, y, .95 + dz - .1)); p1 = Vector((-.64, y, Z_FL + .85 + dz)); d = p1 - p0; bm = bmesh.new(); cyl(bm, (0, 0, -.22), (0, 0, .22), .013, 10); o = fin(bm, "ray", ray, 0, p0); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); key(o, f0, hide=True); key(o, int(t0 * FPS), hide=False)
        for f in frames(t0, t0 + .55): u = min(1, (f / FPS - t0) / .5); key(o, f, loc=p0 + d * (u * .965), sc=(1, 1, 1 if u < .96 else .3))
        key(o, int((t0 + .52) * FPS), hide=True)
    # after the camera has gone into the shaft the ground above is whole again
    TX = 28.25; fx = int(TX * FPS)
    for f, v in ((f0, 0), (fx - 1, 0), (fx, 1), (f1, 1)):
        for q_, w_ in zip(ks, (1 - v, v)): q_.value = w_; q_.keyframe_insert("value", frame=f)
    for e in halves.values():
        for o in e.children: key(o, f0, hide=False); key(o, fx, hide=True)
    n_ = set(bpy.data.objects); q = 8.38; boxes("ring", [(-.75, -.315, q - .75, q + .75, -.03, -.003), (.315, .75, q - .75, q + .75, -.03, -.003), (-.315, .315, q - .75, q - .315, -.03, -.003), (-.315, .315, q + .315, q + .75, -.03, -.003)], bpy.data.materials["turf"], 0)
    meadow((-4.2, 4.2), (-.6, 9.6), skip=lambda x, y: abs(x) < .75 and abs(y - q) < .75, h=.13, n=300); meadow((-.9, .9), (q - .9, q + .9), s=.2, skip=lambda x, y: abs(x) < .41 and abs(y - q) < .41, h=.12, n=70)
    for o in set(bpy.data.objects) - n_: key(o, f0, hide=True); key(o, fx, hide=False)
    json.dump(T, open("times3.json", "w")); sky(40, -58, 3.5, .16)
    zi = Z_FL + 1.45
    P = [(13.0, (-2.4, -7.6, 5.6), (.25, 3.1, -.9), 25), (14.2, (-1.2, -5.4, 7.6), (.1, 3.4, -2.0), 25), (15.15, (-.2, -2.9, 8.0), (.15, 3.6, -2.6), 27), (15.9, (1.9, -3.2, 5.0), (1.3, -.8, -2.2), 24), (16.8, (1.7, -2.3, 3.0), (.8, -.85, -2.4), 22), (17.7, (1.15, -1.45, .2), (.0, -.6, -2.5), 20), (18.35, (1.0, -1.22, -1.15), (-.04, -.30, -2.35), 19), (18.75, (1.0, -1.15, -.9), (.1, -.2, -2.3), 19),
         (19.1, (.6, -.55, .75), (2.0, 1.0, -2.3), 20), (19.45, (.35, .7, -.35), (3.2, 1.4, -2.4), 21), (19.85, (.55, 1.3, -1.45), (3.55, 1.42, -2.42), 22), (20.75, (1.2, 1.36, -1.85), (3.6, 1.42, -2.40), 23),
         (21.15, (.4, 3.2, -.35), (-2.4, 4.2, -2.2), 21), (21.65, (-.25, 4.3, -1.35), (-3.5, 4.4, -2.35), 22), (22.45, (-1.25, 4.4, -1.90), (-3.6, 4.42, -2.30), 23),
         (22.95, (-.3, 4.1, -.45), (2.4, 4.5, -2.1), 21), (23.4, (.75, 3.75, -1.45), (3.1, 4.6, -2.30), 22), (24.0, (1.55, 3.62, -1.85), (3.05, 4.62, -2.25), 23),
         (24.4, (.2, 5.4, -.45), (-2.2, 7.4, -2.3), 21), (24.78, (-1.0, 6.75, -1.25), (-3.1, 7.7, -2.45), 20), (25.02, (-1.12, 6.8, -1.35), (-3.0, 7.75, -2.45), 20), (25.36, (.2, 7.15, -.80), (2.7, 7.4, -2.4), 21), (25.75, (1.45, 7.0, -1.80), (3.4, 7.45, -2.42), 22), (25.95, (1.5, 7.0, -1.85), (3.3, 7.5, -2.42), 22),
         (26.4, (.1, 6.45, -2.2), (.0, 8.5, -2.3), 20), (27.4, (0, 6.75, -2.45), (0, 8.4, -1.95), 19), (27.95, (0, 7.75, -2.45), (0, 8.36, -.6), 19), (28.4, (0, 8.24, -1.75), (0, 8.36, .8), 20), (28.95, (0, 8.27, -.35), (0, 8.9, 2.0), 21), (29.35, (0, 7.4, 1.0), (0, 11.5, .4), 23), (30.3, (-.3, 4.0, 2.3), (0, 11.5, .3), 25)]
    camera(P, f0, f1); linear()
a_, b_ = ROW[1]
PTS = dict(w0=(XW - .5, .15, Z_FL + 1.85), wc=(XW - .5, 1.4, Z_FL + 1.93), fc=(-XW + .5, 4.4, Z_FL + 2.0), ac=(XW - .62, 4.4, Z_FL + 1.75), st=(-.2, -.9, -1.3), dr=(.0, -.4, -1.2), bd=(-XW + .4, 7.4, Z_FL + 2.0), rd=(XW - .3, 7.4, Z_FL + 1.45), x0=(-.29, 8.1, Z_CEIL - .02), x1=(.29, 8.1, Z_CEIL - .02))
