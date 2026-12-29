# dkit.py : the pieces put together for the scenes
from kit import *; import kit, dset; from dset import L, PI, MU, BASE, HT, NC
t0 = lambda k: SC[k]; SC = {}; I4 = np.eye(4)
DAY = dict(s0=(.24, .58, .90), s1=(1.0, .92, .74), fogc=(1.0, .90, .70), fog=(150, 620), Lc=(1.10, 1.02, .86), L=(-.55, .72, .60), gnd=(.62, .50, .36))
EVE = dict(s0=(.30, .28, .56), s1=(1.0, .66, .40), fogc=(1.0, .70, .46), fog=(120, 560), Lc=(1.15, .90, .66), L=(-.75, .42, .52), gnd=(.55, .40, .36))
NIGHT = dict(s0=(.05, .07, .20), s1=(.20, .24, .46), fogc=(.20, .24, .44), fog=(120, 560), Lc=(.62, .70, 1.0), L=(.5, .75, .5), sky=(.36, .42, .72), gnd=(.24, .24, .36))
INS = dict(s0=(.10, .07, .08), s1=(.16, .11, .10), Lc=(1.0, .88, .68), sky=(.50, .42, .40), gnd=(.42, .30, .24), L=(-.35, .8, .6), sh=16, sc=(0, 4, 0))
def R_(e, a, f, fx=None, base=DAY, **kw): return dict(e=e, a=a, f=f, fx=fx or {}, kw={**dict(sh=18, sc=(0, 3, 0)), **base, **kw})
def desert(S, t, far=True, clouds=True, k=1.0):
    S.add(L["ground"], flags=1, obj=600)
    if far: [S.add(L["dunes"], T(330 * math.sin(a), 0, -330 * math.cos(a)) @ RY(-a) @ g3S(1.3 * k), flags=1, obj=610 + i) for i, a in enumerate(np.linspace(0, TAU, 9)[:-1])]
    if clouds: [S.add(L["cloud"], T(300 * math.cos(i * .7 + .3) + t * .9, 105 + 26 * math.sin(i * 2.1), 300 * math.sin(i * .7 + .3)) @ RY(-(i * .7 + .3) + PI / 2) @ g3S(4.2 + math.sin(i)), flags=1, obj=790 + i) for i in range(9)]
def giza(S, x=0, z=-95, k=1.0, m="pyr", ry=.0, more=True, o=620):
    S.add(L[m], T(x, 0, z) @ RY(ry) @ g3S(k), flags=1, obj=o)
    if more: S.add(L[m], T(x + 105 * k, 0, z - 85 * k) @ g3S(.90 * k), flags=1, obj=o + 1); S.add(L[m], T(x + 185 * k, 0, z - 150 * k) @ g3S(.50 * k), flags=1, obj=o + 2)
def palms(S, P, o=640):
    for i, (x, z) in enumerate(P): S.add(L["palm"], T(x, -.1, z) @ RY(i * 1.7) @ g3S(1.0 + .12 * (i % 3)), obj=o + i)
def rc(S, x, z, yaw=0.0, k=1.0, y=0.0, **q): return Wd.R.draw(S, M=T(x, y, z) @ RY(yaw) @ g3S(k), **q)
def fk(S, c, x, z, yaw=0.0, k=1.0, y=0.0, **q): return c.draw(S, M=T(x, y, z) @ RY(yaw) @ g3S(k), **q)
def al(S, x, z, t, yaw=0.0, k=1.0, y=0.0, **q): return Wd.A.draw(S, T(x, y, z) @ RY(yaw) @ g3S(k), t, **q)
def goat(S, x, z, t, yaw=0.0, k=1.0, y=0.0, walk=0.0, **q): a = .5 * math.sin(t * 9) * walk; return Wd.goat.draw(S, T(x, y + .06 * abs(math.sin(t * 9)) * walk, z) @ RY(yaw) @ g3S(k), t, legs=(a, -a, -a, a), **{**dict(angry=0), **q})
def ufo(S, M, t, beam=0.0, dome=True, o=2100, pilot=None):
    S.add(L["ufo"], M @ RY(t * .5), obj=o)
    for i in range(12): a = i * TAU / 12 + t * .5; S.add(L["ulamp"], M @ T(4.2 * math.cos(a), .36, 4.2 * math.sin(a)) @ g3S(1.0 + .28 * math.sin(t * 9 + i * 2.1)), obj=o + 1, flags=1)
    if pilot is not None: Wd.A.draw(S, M @ T(0, .55, 0) @ g3S(.72), t, legs=False, **pilot)
    dome and S.add(L["udome"], M, obj=o + 2, flags=3)
    if beam > 0: S.add(dyn("ub%d" % o, sweep([(0, -1.0, 0), (0, -1.0 - beam * .5, 0), (0, -1.0 - beam, 0)], [1.2, 2.2, 3.2], 26, capr=False).mt("beamU"), 60), M, obj=o + 3, flags=3)
def rope(S, key, P, r=.07, o=2200): S.add(dyn(key, sweep(resamp(np.array(P, float), 22), r, 7).mt("rope"), 60), obj=o)
def prop(S, n, p, R=I4, k=1.0, o=6950, **q): S.add(L[n] if isinstance(n, str) else n, T(*p) @ R @ g3S(k), obj=o, **q)
def tribe(S, P, t, o=0, **q):  # P = [(x, z, yaw, who)]  walking people; only four bodies exist, so at most four a picture + king etc.
    for i, (x, z, yw, c) in enumerate(P): fk(S, Wd.E[c], x, z, yw, t=t + i * .4, **q)
class Small:
    """many small people far away: one frozen mesh, drawn often"""
def lab(s, p, size=120, col=(1, .84, .16), a=1.0): return (s, p, size, col, a)
def cut(S, t, ways=("down", "up", "gal", "queen", "king", "five"), void=0.0, earth=True, M=I4):
    S.add(L["half"], M, flags=1, obj=700); S.add(L["face"], M, flags=1, obj=701); earth and (S.add(L["earth"], M, flags=1, obj=702), S.add(L["earthb"], M, flags=1, obj=702))
    for i, w_ in enumerate(ways): S.add(L["ways"][w_], M, flags=1, obj=703 + i)
    if void > 0: c = V3(*Wd.PT["void"], .7); Q = M @ T(*c) @ g3S(void) @ T(*-c); S.add(L["bigv"], Q, flags=1, obj=715); S.add(L["bigvg"], Q @ T(0, 0, 0), flags=3, obj=716)
def photo_boot(): pass
