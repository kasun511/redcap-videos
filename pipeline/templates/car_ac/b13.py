# water from the air: drops on the cold fins, a tray, a hose, a puddle under the car
from ac import *
from tl import S, E_
A, B = E_("b13"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    wm = waterm(); n = 15; R = random.Random(11)
    for i in range(n): x = -14 + 28 * i / (n - 1); bx("fin", (x - .07, x + .07, -3.4, 8, -9, 14), T.alu, .03)
    for i in range(n - 1):
        x = -13 + 28 * i / (n - 1)
        for k in range(7):
            z0 = R.uniform(-5, 11); t0 = S(106) + R.uniform(-.8, 2.0); r = R.uniform(.35, .72); tf = t0 + R.uniform(.7, 1.3); o = obj("dr", bead(1., (0, 0, 0), wm, 3))
            for f in frames(A, B): t = f / FPS; u = ease((t - t0) / (tf - t0)); q = max(0, t - tf); z = z0 - 16 * q * q - 1.2 * q; key(o, f, loc=(x - .9 + .0, -3.3, z), sc=(r * u, r * u * .9, r * u * (1.15 + min(.6, q))), hide=z < -9.6 or u <= 0)
    bx("tray", [(-16, 16, -6, 9, -12.5, -11.9), (-16, 16, -6.4, -6, -12.5, -9.4), (-16, -15.6, -6, 9, -12.5, -9.4), (15.6, 16, -6, 9, -12.5, -9.4)], T.x, .15); bx("wl", (-15.5, 15.5, -5.9, 8.9, -11.9, -11.2), xray('wt', (.35, .75, 1.), .45, .02, 2.6), .2); hz = [(0, 0, -12.2), (0, 0, -16), (1, 0, -20), (1, 0, -25)]; tube(hz, 1.1, T.x); flow(hz, 16, lit("wl", (.30, .65, 1.), 1.2), .7, .34, .5, 3)
    X = 200.; asp = gravel_m(); asp2 = plast("road", (.030, .030, .033), .55); bx("road", (X - 90, X + 90, -90, 120, -1, 0), metal("roadm", (.055, .052, .05), .34, 0, 2.2, .12), 0); pud = bpy.data.meshes.new("pd"); P = [((9 + 1.6 * math.sin(3 * w + 1) + 1.1 * math.sin(5 * w)) * math.cos(w) * 1.25, (9 + 1.6 * math.sin(3 * w + 1) + 1.1 * math.sin(5 * w)) * math.sin(w)) for w in np.linspace(0, 2 * math.pi, 90, False)]; pd_ = sheet("pud", [P], .22, metal("pudm", (.16, .18, .20), .03, 0, .4, .0), .10, (X, 0, .02))
    for f in frames(A, B): key(pd_, f, sc=.72 + .28 * ease((f / FPS - S(110)) / S(4)))
    rod("hose", (X, 0, 30), (X, 0, 22), 1.2, T.rub, None, 40, .15); wire("bar", [(X - 60, 14, 30), (X + 60, 14, 30)], 3., T.dark, None, False, False); bx("ub", (X - 90, X + 90, -40, 90, 34, 36), T.dark, .4); ty = empty("ty"); ty.location = (X - 34, 30, 15); rod("tyre", (-5, 0, 0), (5, 0, 0), 15, T.rub, ty, 72, 1.6); rod("rim", (-5.3, 0, 0), (5.3, 0, 0), 9, T.alu, ty, 60, .5)
    for k in range(9):
        t0 = S(110) - .1 + .2727 * k; fall = .24; o = obj("dp", bead(.62, (0, 0, 0), wm, 3))
        for f in frames(A, B): u = (f / FPS - t0) / fall; key(o, f, loc=(X, 0, 21.6 - 21.4 * u * u), hide=not 0 < u < 1)
        for j in range(2):
            rg = wire("rp", [(math.cos(w), math.sin(w), 0) for w in np.linspace(0, 2 * math.pi, 48, False)], .035, lit(f"rp{k}{j}", (.75, .88, 1.), 1.), None, True); m = E(rg.data.materials[0]); ti = t0 + fall + .09 * j; keyv(m, [(A, 0), (ti, 0), (ti + .02, 1.6), (ti + .55, 0), (B, 0)])
            for f in frames(A, B): u = (f / FPS - ti) / .55; key(rg, f, loc=(X, 0, .16), sc=(.3 + 7 * max(0, u), .3 + 7 * max(0, u), 1), hide=not 0 < u < 1)
    key3((0, 0, 2), 40, 1.1); alight((0, 20, 8), (0, 0, 2), 9, 3.4, (1., .6, .25)); key3((X, 0, 4), 50, 2.); alight((X - 24, -40, 30), (X, 0, 10), 14, 4., (.62, .84, 1.), 5); alight((X + 30, 40, 12), (X, 0, 2), 16, 4., (1., .5, .18), 6); bokeh(0, 70, 4, 40, 50, 40, (1., 3.), 21, 2.3); bokeh(X, 110, 14, 80, 12, 50, (1., 3.), 22, 2.6)
    c1 = S(110); cuts([(A, [(A, (-10, -22, 7), (-1, -2, 3.5), 46), (S(108.4), (-4, -24, 1), (0, -2, -2), 44), (c1, (1, -32, -9), (0, 0, -10.5), 40)]), (c1, [(c1 + .01, (X - 16, -46, 9), (X, 0, 11), 38), (B, (X - 5, -34, 7.5), (X, 0, 5.5), 40)])], a, b); focus([(A, (-1, -3.4, 4)), (S(108.4), (0, -3.4, -2)), (c1 - .02, (0, -5, -11)), (c1, (X, 0, 10)), (B, (X, 0, 3))], 2.2); linear()
