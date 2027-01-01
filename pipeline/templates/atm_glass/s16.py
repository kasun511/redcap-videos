# too thick: two notes. they go to the reject box, and the machine tries again
from fx import *
A, B = 45.20, 49.50; EXP = .15; PTS = dict(c=(0, 0, 0)); C1, C2 = 46.80, 48.42
def build(a, b):
    reset(); mt(); T.note = billm(); F0[0], F1[0] = a, b; world((.010, .007, .007)); S, arm, nd, ok, red = sensor(); guide(); T0 = 45.42; T2 = 48.80; sp = 4.6
    base = lambda t: 6. - NH + 6 * 0 + (14 - 14) + (sp * (t - T0) if t < 46.75 else sp * (46.75 - T0) + sp * (t - 46.75) + 25 * (t - 46.75) ** 2)   # along REJ: the rollers are 6 cm after its start
    sB = lambda t: min(base(t), REJ.L - NH - 2.2)
    fx = []
    for k in (0, 1): fx.append(flex(T.note, (lambda k: lambda t, u, v: (lambda p: (p[0] + .30 * k, p[1], p[2]))(on(REJ, lambda q: sB(q) - .34 * k, .07 * k)(t, u, v)))(k), a, int(48.5 * FPS), 6, 30))
    n2 = lambda t: 6. - NH + 9 * (t - T2); U = Path_([(-2, -10), (-2, 14), (-2, 30), (-2, 60)]); flex(T.note, on(U, lambda t: 24 + n2(t)), int(48.3 * FPS), b, 6, 12)
    d = lambda t: 2 * ease((t - T0) / .10) * (1 - ease((base(t) - 6) / .5)) if t < 48.3 else ease((t - T2) / .08) * (1 - ease((n2(t) - 6) / .3))
    spin(S, lambda t: base(t) if t < 48.3 else base(48.3) + 9 * (t - 48.3))
    for f in frames(A, B): key(arm, f, loc=(0, -2.95 - .14 * d(f / FPS), 20))
    ring = lambda t, q: math.sin(max(0, t - q) * 26) * math.exp(-max(0, t - q) * 5) * (t > q)
    needle(nd, lambda t: -.72 + (.72 if d(t) < 1 else .72) * d(t) + .12 * ring(t, T0) + .10 * ring(t, T2) * (t > T2), a, b)
    keyv(E_(red), [(A, .3), (T0 + .05, .3)] + [(T0 + .10 + .1364 * k, (9., 1.5)[k % 2]) for k in range(10)] + [(46.9, 3.), (48.3, .3), (B, .3)]); keyv(E_(ok), [(A, .5), (T2 + .04, .5), (T2 + .1, 8.), (B, 3.)])
    al = alight((0, -14, 28), (0, -3, 22), 7, .1, (1., .04, .02)); lkey(al, [(A, 0), (T0 + .05, 0)] + [(T0 + .10 + .1364 * k, (3800, 500)[k % 2]) for k in range(10)] + [(46.9, 900), (48.3, 0), (B, 0)])
    # the switch flap and the reject box
    fl = empty("flap"); fl.location = (0, -1.2, 32.0); [bx("ff", (x - .9, x + .9, -.12, .12, 0, 4.6), T.or_, .05, fl) for x in (-5.6, 0, 5.6)]; rod("fa", (-9.2, 0, 0), (9.2, 0, 0), .26, T.steel, fl, 24, .03)
    for f in frames(A, B): t = f / FPS; key(fl, f, rot=(.92 * ease((t - 46.10) / .14) * (1 - ease((t - 48.4) / .14)), 0, 0))
    rl = lit("rbx", (1., .05, .02), 1.6); keyv(E_(rl), [(A, .8), (47.44, .8), (47.5, 7.), (47.9, 2.), (B, 1.)]); bx("rbf", (-9, 9, -17.4, -12.6, 11.6, 12.0), T.dark, .1); [bx("rbs", q, T.x, .06) for q in ((-9, -8.8, -17.4, -12.6, 12, 25), (8.8, 9, -17.4, -12.6, 12, 25), (-9, 9, -12.8, -12.6, 12, 25), (-9, 9, -17.4, -17.2, 12, 25))]; e = sheet("rbe", [rr(18.6, 5.4, .6, 5, 0, -15), rr(18.0, 4.8, .4, 5, 0, -15)], .4, rl, .06, (0, 0, 25))
    for x in (-7.2, 7.2):
        for q in ((-5.9, 34.9), (-9.2, 35.3)): rod("gr", (x - .8, *q), (x + .8, *q), .9, T.rub, None, 40, .06)
    bxs = [o for o in bpy.data.objects if o.name.startswith(("rb", "gr"))]
    for o in fx: o.hide_render = False; o.keyframe_insert("hide_render", frame=a); o.hide_render = True; o.keyframe_insert("hide_render", frame=int(C2 * FPS) + 1)
    for o in bxs: o.hide_render = True; o.keyframe_insert("hide_render", frame=a); o.hide_render = False; o.keyframe_insert("hide_render", frame=int(C1 * FPS) + 1); o.hide_render = True; o.keyframe_insert("hide_render", frame=int(C2 * FPS) + 1)
    alight((-26, -22, 44), (0, -9, 30), 12, 10., (1., .76, .5), 4); alight((16, -26, 20), (0, -12, 24), 8, 4., (1., .5, .2), 3)
    key3((0, -4, 22), 34, .85); alight((-14, -30, 30), (0, -13, 20), 9, 4., (1., .8, .55), 3); alight((0, 14, 26), (0, -2, 22), 8, 6., (1., .5, .18)); bokeh(0, 60, 22, 30, 40, 44, (.6, 2.), 27, 2.4)
    cuts([(A, [(45.20, (-3, -25, 26), (0, -3.6, 24.4), 44), (45.9, (-1, -21, 27), (0, -4, 25.2), 46), (46.80, (4, -21, 24), (0, -3.4, 23.2), 44)]), (C1, [(46.81, (-31, -35, 46), (0, -7, 29.6), 38), (47.5, (-27, -41, 42), (0, -9.5, 27), 38), (48.42, (-19, -45, 35), (0, -12.6, 20.5), 42)]), (C2, [(48.43, (9.5, -20, 18.5), (0, -2.6, 20.4), 42), (49.50, (4.5, -20.5, 25.5), (0, -3.8, 24.6), 44)])], a, b); focus([(A, (0, -4.4, 26)), (C1 - .02, (0, -4, 24)), (C1, (0, -5, 31)), (47.6, (0, -13, 24)), (C2 - .02, (0, -15, 20)), (C2, (0, -3, 20)), (B, (0, -4.4, 26))], 2.6); linear()
