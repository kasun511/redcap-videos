# in it goes: the rollers take the card
from at import *
A, B = 6.80, 8.26; EXP = .15; PTS = dict(c=(SX, 5, SZ))
def cardy(t): return -9.4 + (cy(PY) + 9.4) * ease((t - 6.72) / 1.36)
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world(); R = reader(); e, L, p, E = card(); bx("hous", [(SX - 4.2, SX + 4.2, .8, 14.4, SZ - 1.9, SZ - 1.6)], T.x, .1); bx("rib", [(SX + 4.0, SX + 4.2, .8, 14.4, SZ - 1.9, SZ + 3.9)], T.x, .06); bx("fac", [(SX + 3.6, SX + 12, -.6, .8, SZ - 12, SZ + 12), (SX - 12, SX + 3.6, -.6, .8, SZ + 1.2, SZ + 12), (SX - 12, SX + 3.6, -.6, .8, SZ - 12, SZ - 1.2)], T.dark, .12); g = sheet("ring", [rr(6.9, 2.1, .6, 8), rr(6.4, 1.6, .4, 8)], .4, T.warm, .06, (SX, -.9, SZ)); g.rotation_euler = (math.pi / 2, 0, 0)
    for f in frames(A, B):
        t = f / FPS; y = cardy(t); l, r = seat(y); key(e, f, loc=l, rot=r); lead = y + 4.28
        for q, (o, s) in enumerate(R["rol"]): yy = o.location.y; key(o, f, rot=(-s * max(0, lead - yy) / .5 * 1.0, 0, 0))
        key(R["carr"], f, loc=(SX + CHY, PY, SZ + 1.5))
    bokeh(SX + 20, 16, SZ, 16, 14, 1); bokeh(SX + 26, 6, SZ + 1, 20, 18, 26, (.4, 1.3), 4, 3.)
    bx("bg", (SX + 34, SX + 35, -40, 50, SZ - 50, SZ + 50), plast("bgm", (.05, .03, .02), .8), 0)
    alight((SX - 12, 4, SZ + 15), (SX, 5, SZ), 8, 17., (1., .74, .46), 4, False); alight((SX + 11, 14, SZ + 8), (SX, 5, SZ), 5, 16., (1., .45, .16), 10); alight((SX - 6, 18, SZ + 4), (SX, 8, SZ), 6, 11., (.40, .74, .86)); alight((SX - 8, -14, SZ + 3), (SX, 0, SZ), 6, 3., (1., .8, .55)); alight((SX, 5, SZ - 9), (SX, 6, SZ), 6, 2., (1., .5, .2))
    alight((SX - 3, -.2, SZ + 9), (SX, 5, SZ), 7, 7., (1., .78, .52), 1.4)
    cuts([(A, [(6.80, (SX - 12.5, 14.5, SZ + 9.4), (SX - .2, 2.0, SZ + .1), 46), (7.5, (SX - 11.2, 14.2, SZ + 7.4), (SX, 4.6, SZ + .2), 46), (8.26, (SX - 8.2, 14.4, SZ + 5.8), (SX, 7.4, SZ + .6), 47)])], a, b); focus([(A, (SX - .6, 1.0, SZ)), (B, (SX, 8.2, SZ + .2))], 1.8); linear()
