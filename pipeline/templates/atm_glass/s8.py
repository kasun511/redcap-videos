# is your card a copy? a light goes over five cards: only the real one answers
from fx import *
A, B = 16.30, 19.12; EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world((.010, .008, .008)); red = plast("cp", (.10, .10, .105), .5); N_ = 5; real = 2; P = []
    for i in range(N_):
        if i == real: e, L, p, E = card()
        else:
            e = empty("copy"); sheet("cp", [rr(8.56, 5.4, .32)], .09, red, .01, (0, 0, 0), e); g = empty("m"); g.parent = e; g.location = (CHX, CHY, .05); chip(g, plast(f"fg{i}", (.20, .19, .17), .5)); glyph("0000 0000 0000 0000", .60, T.steel, .008, (0, -.98, .05), (0, 0, 0), e, FM)
        P.append(e)
    rl = [lit(f"x{i}", (1., .03, .015), 0.) for i in range(N_)]; gl = lit("ok", (1., .50, .10), 0.); t0 = lambda i: 16.95 + .2727 * i
    for i, e in enumerate(P):
        fr = sheet("frame", [rr(8.9, 5.74, .45), rr(8.62, 5.46, .34)], .10, gl if i == real else rl[i], .02, (0, 0, 0), e); s = E_(gl if i == real else rl[i]); k = 2.6 if i == real else 2.0; keyv(s, [(A, 0), (t0(i), 0), (t0(i) + .05, k * 1.6), (t0(i) + .25, k), (B, k)])
        for f in frames(A, B):
            t = f / FPS; u = ease((t - 18.0) / .55); z = 8.6 - 4.3 * i; y = .6 * i; q = 1 if i == real else 0; dx = 0; key(e, f, loc=((-1) ** i * 5 * u * (1 - q) * 2.4, y - 1.6 * u * q, (z * (1 - u) + 0 * u) if q else z - 3 * u * u), rot=(1.02, (-1) ** i * .5 * u * (1 - q), -.30 + .10 * (t - 17) + .18 * u * q), sc=1 + .16 * u * q)
    br_ = lit("scan", (.25, .95, .9), 2.4); s = bx("sc", (-6.4, 6.4, -.05, .05, -.05, .05), br_, .02)
    for f in frames(A, B): t = f / FPS; u = (t - 16.75) / 1.36; key(s, f, loc=(0, -1.6 + 2.4 * u, 11 - 21.0 * u), rot=(0, 0, -.25), hide=not 0 < u < 1)
    pl = bpy.data.lights.new("sl", "AREA"); pl.shape = "RECTANGLE"; pl.size = 12; pl.size_y = .3; pl.color = (.4, 1., .95); pl.energy = 5200; lo = link(bpy.data.objects.new("sl", pl)); lo.visible_camera = False
    for f in frames(A, B): t = f / FPS; u = (t - 16.75) / 1.36; look(lo, (0, -4.6 + 2.4 * u, 11 - 21.0 * u), (0, 0, 10.4 - 21.0 * u), f); key(lo, f, hide=not 0 < u < 1)
    key3((0, 0, 0), 30, .75); lf = alight((-6, -22, 14), (0, -1, 0), 9, 7., (1., .82, .6), 3); w = lf.data.energy; lkey(lf, [(A, w * .15), (18.0, w * .15), (18.5, w), (B, w)]); bokeh(0, 60, 0, 26, 40, 40, (.6, 2.), 4, 3.)
    cuts([(A, [(16.30, (3.4, -33, 7.5), (0, 0, .4), 52), (17.9, (-1.2, -33.5, 6.0), (0, 0, -.1), 52), (19.12, (-3.6, -21.5, 4.6), (0, -1.0, -.2), 52)])], a, b); focus([(A, (0, .6, 0)), (B, (0, -1, 0))], 2.); linear()
