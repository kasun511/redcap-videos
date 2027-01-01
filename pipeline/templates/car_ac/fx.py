# fx.py: shared sets for the second part of the bank card film
from at import *
def bang(L, e, a=0.): pass
def lkey(o, L):
    for t, v in L: o.data.energy = v; o.data.keyframe_insert("energy", frame=t * FPS)
def fade(objs, L):
    for l in objs:
        w = l.data.energy
        for t, q in L: l.data.energy = w * q; l.data.keyframe_insert("energy", frame=t * FPS)
def E_(m): return m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
def cone_cup(par, x, mat=None):
    """a rubber suction cup with folds, mouth towards +y"""
    e = empty("cup"); e.parent = par; e.location = (x, 0, 0); mat = mat or T.rub
    for i, (y0, y1, r0, r1) in enumerate(((-.10, 0., .72, .86), (-.34, -.10, .50, .74), (-.44, -.34, .74, .50), (-.68, -.44, .50, .74), (-.78, -.68, .72, .50), (-1.1, -.78, .42, .50))): rod("c", (0, y0, 0), (0, y1, 0), r0, mat, e, 40, .02, r1)
    rod("t", (0, -2.6, 0), (0, -1.05, 0), .26, T.steel, e, 24, .03); return e
# the way of a note inside the machine (y, z): out of the box, up through the rollers, past the sensor
UP = Path_([(0, 0), (0, 2.2), (-.25, 4.4), (-1.3, 7.4), (-1.9, 10.5), (-2.0, 14), (-2.0, 20), (-2.0, 27), (-2.0, 40)])
def on(path, s0, side=0., cup=0.):
    """fn for flex: the lower edge of the bill is at s0(t) cm along the way"""
    def fn(t, u, v):
        a = s0(t) + v * NH; p = path.p(a); n = path.n(a); d = side(t, v) if callable(side) else side; p = p + n * d; return ((u - .5) * NW, p[0], p[1] + 0.)
    return fn
def rollers(y, z, gap=.0, mat=None, xs=(-4.4, 0, 4.4), r=.95, tag=1.):
    """a pair of rubber rollers with the note between them. returns the two turning parts"""
    R = []
    for s in (-1, 1):
        e = empty("rl"); e.location = (0, y + s * (r + gap / 2), z); rod("ax", (-9.2, 0, 0), (9.2, 0, 0), .24, T.steel, e, 24, .03)
        for x in xs: rod("w", (x - .8, 0, 0), (x + .8, 0, 0), r, mat or T.rub, e, 48, .06); rod("h", (x - .83, 0, 0), (x + .83, 0, 0), r * .5, T.or_, e, 28, .03); [bx("sp", (x - .84, x + .84, -.05, .05, -r * .44, r * .44), T.steel, .01, e)]
        R.append((e, s))
    return R
def spin(R, fn, r=.95):
    for e, s in R:
        for f in range(F0[0], F1[0] + 1, 1): key(e, f, rot=(s * fn(f / FPS) / r, 0, 0))
def frame_box(z0=-2, z1=34, back=True):
    """side plates and rods: the inside of the note machine"""
    for s in (-1, 1): bx("side", (s * 9.6 - .15, s * 9.6 + .15, -7, 12, z0, z1), T.x, .05); [rod("st", (s * 9.4, y, z0), (s * 9.4, y, z1), .22, T.steel) for y in (-6.4, 11)]
def cassette():
    bx("cas", [(-8.9, 8.9, -.2, 13, -1.0, -.15)], T.dark, .1); [bx("casw", (s * 8.6 - .2, s * 8.6 + .2, -.2, 13, -.2, 7.6), T.x, .06) for s in (-1, 1)]; bx("lip", [(-8.9, -6.6, -.6, -.2, -1.0, .8), (6.6, 8.9, -.6, -.2, -1.0, .8)], T.or_, .08); bx("push", (-7.6, 7.6, 11.4, 11.9, 0, 6.4), T.steel, .1)
def dark_room(c=(0, 40, 10), w=34, h=34, n=40, seed=9, r=(.7, 2.2), k=2.4): bokeh(c[0], c[1], c[2], w, h, n, r, seed, k)
def key3(p, d=26., k=1., cool=1.):
    """warm key, orange rim, cool edge around a point"""
    x, y, z = p; return [alight((x - d * .55, y - d * .6, z + d * .65), p, d * .34, 7. * k, (1., .76, .50), d * .18, False), alight((x + d * .7, y + d * .15, z + d * .3), p, d * .18, 8. * k, (1., .45, .16), d * .6), alight((x - d * .6, y + d * .5, z + d * .25), p, d * .22, 5. * k * cool, (.38, .74, .88), d * .5), alight((x + d * .1, y - d * .8, z + d * .1), p, d * .3, 2.4 * k, (1., .82, .62), None, False)]
HEX = "7F3A91C4"
def tiles(mat_on, mat_g, n=8, w=1.5, gap=.22, par=None):
    """a row of glass tiles for the secret code"""
    T_ = []; tot = n * w + (n - 1) * gap
    for i in range(n): e = empty("tile"); e.location = (-tot / 2 + w / 2 + i * (w + gap), 0, 0); s = sheet("tl", [rr(w, w * 1.25, .16)], .26, T.x, .05, (0, 0, 0), e); s2 = sheet("tb", [rr(w * .98, w * 1.22, .15)], .05, mat_g, .01, (0, 0, -.12), e); e.parent = par; T_.append(e)
    return T_
def spring_box(): pass
REJ = Path_([(-2, 14), (-2, 20), (-2, 30.5), (-2.7, 33.6), (-5.2, 36), (-9, 36.6), (-12.6, 35), (-14.6, 31), (-15.2, 24), (-15.2, 12)])
def sensor():
    """two rollers feel the note. the front one sits on an arm; the arm moves a needle over a light scale. returns (rollers, arm, needle, ok light, red light)"""
    z = 20.; r = .95; R = []; back = empty("bk"); back.location = (0, -2 + r, z); arm = empty("arm"); arm.location = (0, -2 - r, z)
    for e, s in ((back, 1), (arm, -1)):
        q = empty("rl"); q.parent = e; rod("ax", (-9.2, 0, 0), (9.2, 0, 0), .24, T.steel, q, 24, .03)
        for x in (-5.2, 0, 5.2): rod("w", (x - 1., 0, 0), (x + 1., 0, 0), r, T.or_ if s < 0 else T.rub, q, 48, .06); rod("h", (x - 1.03, 0, 0), (x + 1.03, 0, 0), r * .5, T.steel, q, 28, .03); bx("sp", (x - 1.06, x + 1.06, -.06, .06, -r * .44, r * .44), T.dark, .01, q)
        R.append((q, s))
    [bx("al", (s * 7.6 - .2, s * 7.6 + .2, -.5, .4, -.5, 4.2), T.steel, .1, arm) for s in (-1, 1)]; bx("ab", (-7.8, 7.8, -.4, .3, 3.6, 4.2), T.steel, .1, arm)
    ok = lit("ok", (.10, 1., .30), .6); red = lit("rd", (1., .02, .01), .3); am = lit("am", (1., .5, .1), 1.4); g = empty("gauge"); g.location = (0, -4.4, 26.6); g.rotation_euler = (math.pi / 2, 0, 0); sheet("face", [rr(11, 6.4, .8)], .3, plast("gf", (.022, .019, .017), .62), .06, (0, 1.2, -.2), g); sheet("rim", [rr(11.4, 6.8, .95), rr(11, 6.4, .8)], .5, T.steel, .06, (0, 1.2, -.15), g)
    def arc(a0, a1, m, r0=4.1, w=.22): wire("arc", [(r0 * math.sin(q), -1.2 + r0 * math.cos(q), .02) for q in np.linspace(a0, a1, 24)], w, m, g, False, False)
    arc(-.95, -.30, am); arc(-.24, .26, ok); arc(.32, .95, red); [bx("tk", (-.05, .05, 3.2, 3.6, 0, .06), T.white, .01, None) for _ in ()]
    nd = empty("nd"); nd.parent = g; nd.location = (0, -1.2, .22); bx("ne", (-.09, .09, -.5, 3.6, -.05, .05), T.white, .02, nd); rod("nh", (0, 0, -.2), (0, 0, .2), .42, T.steel, nd, 32, .05); return R, arm, nd, ok, red
def guide(z0=8, z1=19, y=-2.):
    for s in (-1, 1): bx("sd", (s * 9.6 - .15, s * 9.6 + .15, -7, 5, z0 - 4, 33), T.x, .05)
    for x in (-6.8, 6.8): bx("gd", (x - .5, x + .5, y + .5, y + .7, z0, z1), T.steel, .05)
def needle(nd, fn, a, b):
    for f in range(a, b + 1): key(nd, f, rot=(0, 0, -fn(f / FPS)))
def mouth():
    """the little door where the money comes out. y < 0 is outside. returns the shutter"""
    bx("front", [(-26, 26, 0, 1.2, 2.2, 16), (-26, 26, 0, 1.2, -13, -1.4), (-26, -9.4, 0, 1.2, -1.4, 2.2), (9.4, 26, 0, 1.2, -1.4, 2.2)], T.dark, .12); T.lp = lit("lip", (.10, 1., .32), 1.6)
    fr = sheet("lip", [rr(20.6, 5.4, 1.3, 8, 0, .4), rr(19.8, 4.6, 1., 8, 0, .4)], .3, T.lp, .06, (0, -.10, 0)); fr.rotation_euler = (math.pi / 2, 0, 0); f2 = sheet("bez", [rr(19.7, 4.5, 1., 8, 0, .4), rr(18.6, 3.4, .5, 8, 0, .4)], .8, T.steel, .12, (0, -.1, 0)); f2.rotation_euler = (math.pi / 2, 0, 0)
    bx("tr", (-9.2, 9.2, .6, 22, -1.35, -.95), T.steel, .05); sh = bx("shut", (-9.35, 9.35, .5, .9, -1.35, 2.15), T.steel, .08); [bx("rb", (-8.6, 8.6, .36, .5, z, z + .22), T.dark, .04, sh) for z in (-.7, .1, .9)]
    [rod("rl", (-9, y, 1.9), (9, y, 1.9), .8, T.rub, None, 36, .05) for y in (4, 9, 14)]; l = alight((0, 9, 2.0), (0, 0, 0), 6, .8, (1., .62, .3)); return sh
