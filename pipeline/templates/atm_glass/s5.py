# eight gold springs land on the eight gold fields, then the power comes
from at import *
A, B = 8.18, 11.24; EXP = .15; PTS = dict(c=(SX, 9, SZ)); LAND, ZAP = 9.38, 10.62; CUT = 9.72
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world(); gm, RR_, EE, PC = wave_gold(); R = reader(); e, L, p, E = card(gm); l, r = seat(cy(PY)); e.location = l; e.rotation_euler = r; top = SZ + .040 + .012 + .008
    for f in frames(A, B): t = f / FPS; u = eo((t - (LAND - .50)) / .50); key(R["carr"], f, loc=(SX + CHY, PY, top - .0205 + 1.25 * (1 - u)))
    PC.default_value = (SX + CHY, PY, top); keyv(RR_, [(A, -5), (ZAP - .01, -5), (ZAP, 0), (ZAP + .30, 1.5), (ZAP + .31, -5), (ZAP + .34, 0), (ZAP + .62, 1.5)]); keyv(EE, [(A, 0), (ZAP - .01, 0), (ZAP + .06, .7), (ZAP + .2, .05), (ZAP + .36, .5), (B, .12)])
    z = lit("zapm", (1., .72, .34), 0.); ze = z.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; rnd = random.Random(6); keyv(ze, [(A, 0), (ZAP - .001, 0)] + [(ZAP + .03 * i, rnd.choice((0, 34, 60, 12)) if i < 14 else 0) for i in range(16)])
    for i, (x, y) in enumerate(R["tips"]):   # small sparks at every landing place
        for k in range(2): P = [(x, y, top + .01)]; [P.append((P[-1][0] + rnd.uniform(-.09, .09), P[-1][1] + rnd.uniform(-.09, .09), P[-1][2] + rnd.uniform(-.01, .09))) for _ in range(4)]; o = wire("spark", P, .0028, z, None, False, False); key(o, a, hide=True); [key(o, int((ZAP + .03 * q) * FPS), hide=(q + i + k) % 3 != 0 or q > 13) for q in range(16)]
    pl = bpy.data.lights.new("pl", "POINT"); pl.color = (1., .62, .24); pl.shadow_soft_size = .3; lo = link(bpy.data.objects.new("pl", pl)); lo.location = (SX + CHY, PY, SZ + .75)
    for t, v in ((A, 0), (ZAP - .01, 0), (ZAP + .04, 40), (ZAP + .16, 4), (ZAP + .36, 26), (ZAP + .5, 5), (B, 5)): pl.energy = v; pl.keyframe_insert("energy", frame=t * FPS)
    bokeh(SX, 40, SZ + 8, 16, 14, 40, (.4, 1.2), 9, 2.4); alight((SX - 7, 3, SZ + 8), (SX, 9, SZ), 5, 11., (1., .76, .48), 2.5, False); alight((SX + 8, 12, SZ + 4), (SX, 9, SZ), 3, 8., (1., .45, .16), 7); alight((SX - 4, 17, SZ + 4), (SX, 9, SZ), 4, 5., (.40, .74, .86)); alight((SX + 1, 1, SZ + 3), (SX, 8, SZ), 3, 3., (1., .85, .65))
    alight((SX - 9, 8, SZ + 1.8), (SX, 9, SZ + .8), 3, 6., (1., .72, .44), 1.5); alight((SX + 2, 3, SZ + 4), (SX, 9, SZ + .4), 4, 4., (1., .8, .6), 1.2)
    X = SX + CHY; cuts([(A, [(8.18, (X - 7.2, PY + 1.6, SZ + 3.3), (X, PY, SZ + .95), 58), (9.0, (X - 6.2, PY + .6, SZ + 2.3), (X, PY, SZ + .55), 60), (9.72, (X - 5.6, PY - .1, SZ + 1.7), (X, PY, SZ + .30), 66)]), (CUT, [(9.73, (X + .95, PY - 2.15, SZ + 1.12), (X + .05, PY - .08, SZ + .15), 52), (10.5, (X + .70, PY - 2.35, SZ + 1.12), (X + .02, PY - .06, SZ + .12), 52), (11.24, (X + .40, PY - 2.6, SZ + 1.15), (X, PY - .04, SZ + .10), 53)])], a, b)
    focus([(A, (X - .5, PY, SZ + .3)), (CUT - .02, (X - .5, PY, SZ + .08)), (CUT, (X + .1, PY - .4, SZ + .07)), (B, (X, PY - .4, SZ + .07))], 8.); linear()
