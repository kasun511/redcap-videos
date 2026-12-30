# zr: 97.3 to 104.25. a sunny garden. the hatch opens, hearts, a trip to Mexico, two chairs
from props import *
from yard import yard
from zq import lawn
A, B = 97.30, 104.25; EXP = .5
def build(f0, f1):
    begin(f0, f1, False); lawn(); exit_shaft(None, 98.75); q = 8.38; meadow((-15.6, 12.6), (-4, 17), skip=lambda x, y: (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8) or (abs(x) < 1.5 and abs(y - q) < 1.5), h=.10, n=300); meadow((-1.5, 1.5), (q - 1.5, q + 1.5), s=.2, skip=lambda x, y: abs(x) < .42 and abs(y - q) < .46, h=.055, n=85); yard(0.); sky(38, -62, 4.6, .17); z0 = .03
    # suitcase with stickers
    br = paint("leather", (.24, .10, .035), .45, 0, .35, 14.); sc = add(lambda b: box(b, -.36, .36, -.11, .11, 0, .46), "case", br, .035, (.80, 7.72, z0), seg=4); add(lambda b: [box(b, x - .022, x + .022, -.115, .115, -.003, .465) for x in (-.21, .21)] + [tube(b, [(-.09, 0, .455), (-.08, 0, .52), (.08, 0, .52), (.09, 0, .455)], .013)], "straps", paint("strap", (.10, .04, .015), .5, 0, .3), .004, par=sc); add(lambda b: [box(b, x - .018, x + .018, -.121, -.108, .30, .35) for x in (-.21, .21)], "bck", paint("brassb", (.70, .48, .18), .3, 1., .2), .002, par=sc)
    g, w, r_ = paint("mxg", (.01, .22, .06), .5, 0, .06), paint("mxw", (.80, .80, .76), .5, 0, .05), paint("mxr", (.55, .02, .02), .5, 0, .06)
    [add(lambda b: box(b, x, x + .085, -.1125, -.110, .15, .30), "stk", m, 0, par=sc) for x, m in ((-.1275, g), (-.0425, w), (.0425, r_))]; t_ = text("MEXICO", .058, plain("ink", (.02, .02, .02), .5), (0, -.1132, .115), sc, .0006, 0); add(lambda b: box(b, -.1275, .1275, -.1120, -.1105, .085, .150), "stw", w, 0, par=sc)
    # sombrero
    straw = paint("straw", (.72, .50, .20), .75, 0, .25, 26.); n = 72; pr = [(.0, .23), (.045, .225), (.075, .19), (.092, .10), (.105, .02), (.15, .0), (.22, .008), (.285, .045), (.31, .085)]
    def hat(b):
        V = [[b.verts.new((a * math.cos(k / n * 6.28319), a * math.sin(k / n * 6.28319), z)) for k in range(n)] for a, z in pr[1:]]; [b.faces.new((P[k], P[(k + 1) % n], R[(k + 1) % n], R[k])) for P, R in zip(V, V[1:]) for k in range(n)]; b.faces.new(V[0])
    h = add(hat, "sombrero", straw, 0, (.80, 7.72, z0 + .500)); s_ = h.modifiers.new("s", "SOLIDIFY"); s_.thickness = .006; h.modifiers.new("ss", "SUBSURF").render_levels = 1; add(lambda b: [tube(b, ring(.104, (0, 0, .045), "z"), .010, True), tube(b, ring(.312, (0, 0, .086), "z", 72), .008, True)], "hb", r_, 0, par=h)
    fall(sc, 100.05, 1.1, 0, .02); fall(h, 100.55, 1.0, 0, .015)
    # two garden chairs, side by side
    for i, (x, m) in enumerate(((-1.12, M.red), (-.56, paint("tq", (.05, .30, .32), .45, 0, .2)))):
        c = add(lambda b: [box(b, -.22, .22, -.20 + .085 * k, -.20 + .085 * k + .07, .40, .42) for k in range(5)] + [box(b, -.22, .22, .235 + .03 * k, .255 + .03 * k, .50 + .10 * k, .57 + .10 * k) for k in range(4)] + [tube(b, [(s * .235, -.22, 0), (s * .235, -.22, .62), (s * .235, .20, .62)], .013) for s in (-1, 1)] + [tube(b, [(s * .235, .16, 0), (s * .235, .22, .41), (s * .235, .34, .90)], .013) for s in (-1, 1)], "chair", m, .003, (x, 7.95, .0)); c.rotation_euler = (0, 0, .14 - .28 * i); fall(c, 101.55 + .30 * i, .9, 0, .015)
    # hearts that come out of the hatch
    r = random.Random(8)
    for i in range(16):
        s = r.uniform(.06, .12); o = add(lambda b: heart(b, s, .012), "hrt", M.red if i % 3 else M.white, .002, (0, 0, 0)); t0 = 99.0 + i * .13; x0, y0 = r.uniform(-.2, .2), q + r.uniform(-.2, .2); p = r.uniform(0, 6); key(o, F0[0], hide=True); key(o, int(t0 * FPS), hide=False)
        for f in frames(t0, f1 / FPS): u = f / FPS - t0; key(o, f, loc=(x0 + .16 * u * math.sin(p) + .06 * math.sin(u * 2 + p), y0 + .10 * u, -.35 + .75 * u), rot=(0, .25 * math.sin(u * 2.5 + p), math.pi / 2 + .5 * math.sin(u * 1.3 + p)))
    cuts([(97.3, [(97.3, (.60, 5.0, .95), (-.02, 8.5, .35), 25), (99.4, (.62, 5.25, 1.0), (.10, 8.2, .52), 24), (101.1, (.52, 5.35, 1.0), (.34, 8.0, .52), 24), (102.4, (-.05, 4.85, 1.02), (-.10, 8.1, .55), 22), (104.25, (-.10, 4.95, 1.00), (-.12, 8.1, .55), 22)])], f0, f1); linear()
PTS = dict(a=(-.84, 7.95, 1.02), c=(.80, 7.72, .95))
