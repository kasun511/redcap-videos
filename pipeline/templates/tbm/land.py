# land.py : earth, street and the things in them
from tw import *
import tw, g3
def tplate(name, L, fn, **k):
    """a painted square of side L, painted around the middle of the thing it is used on"""
    s, c = surf(k.pop("bg", (1, 1, 1))); wrap(c, lambda c: (c.save(), c.scale(TN / L, TN / L), fn(c), c.restore())); mat(name, (1, 1, 1), tex=tex("t_" + name, out(s)), tscale=1.0 / L, **k)
def words_(c, s, x, y, size, col, face="Montserrat Black", bold=False):
    c.set_font_face(cairo.ToyFontFace(face)); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.x_advance / 2, y + size * .36); c.set_source_rgb(*col); c.show_text(s)
def land_boot(Wd):
    def rip(c):
        words_(c, "R.I.P.", .03, -.35, .46, (.27, .28, .33)); c.set_line_width(.05); c.set_source_rgb(.45, .46, .50); c.move_to(-.55, .12); c.line_to(.55, .12); c.stroke()
    tplate("ripm", 3.0, rip, bg=(.80, .81, .84), line=2); tplate("wcm", 3.2, lambda c: words_(c, "WC", 0, -.0, .72, (1, 1, 1)), bg=(.16, .44, .80), line=2)
    upload_mats(); U = up; L = Wd.L = {}
    # ---- street pieces
    def house(brick, door, seed):
        q = random.Random(seed); g = box(4.6, 5.4, 5).t(0, 2.7, -2.5).mt(brick) + hull([(-2.45, 5.3, .25), (2.45, 5.3, .25), (-2.45, 5.3, -5.2), (2.45, 5.3, -5.2), (-2.45, 7.3, -2.4), (2.45, 7.3, -2.4)]).mt("b_dark") + box(4.7, .16, .22).t(0, 5.3, .06).mt("b_white") + box(4.7, .10, .12).t(0, 2.86, .04).mt("b_white")
        def win(x, y, w, h): return box(w + .24, h + .24, .12).t(x, y, .03).mt("b_white") + box(w, h, .06).t(x, y, .09).mt("b_glass") + box(.07, h, .05).t(x, y, .12).mt("b_white") + box(w, .07, .05).t(x, y, .12).mt("b_white") + box(w + .5, .12, .26).t(x, y - h / 2 - .14, .10).mt("b_white")
        g = g + win(-1.05, 4.2, 1.05, 1.35) + win(1.15, 4.2, 1.05, 1.35) + win(-1.0, 1.55, 1.35, 1.45) + box(1.25, 2.35, .14).t(1.25, 1.17, .02).mt("b_white") + box(.98, 2.1, .10).t(1.25, 1.05, .08).mt(door) + ball(.05, 8, 5).t(1.58, 1.05, .16).mt("b_yel") + box(1.4, .16, .5).t(1.25, .02, .3).mt("b_grey") + box(.8, 1.5, .8).t(-1.7, 7.2, -2.4).mt(brick) + sum([cyl(.13, .4, .02, 10).t(-1.9 + .4 * i, 7.95, -2.4).mt("b_org") for i in range(2)], 0); return U(g, 30)
    L["house"] = [house("b_brick", "b_blue", 1), house("b_cream", "b_red", 2), house("b_brick", "b_yel", 3), house("b_wall", "b_teal", 4)]
    bus = box(8.2, 3.7, 2.3, .22, 3).t(0, 2.35, 0).mt("bus") + box(7.5, .95, 2.36, .10, 2).t(-.1, 3.45, 0).mt("winl") + box(5.6, .95, 2.36, .10, 2).t(-1.0, 1.75, 0).mt("winl") + box(8.24, .16, 2.36).t(0, 2.62, 0).mt("cream") + sum([box(.10, .97, 2.38).t(x, 3.45, 0).mt("bus") for x in (-2.7, -1.35, 0, 1.35, 2.7)], 0) + sum([box(.10, .97, 2.38).t(x, 1.75, 0).mt("bus") for x in (-2.7, -1.35, 0)], 0) + box(.9, 1.9, 2.37, .05, 1).t(2.9, 1.55, 0).mt("winl") + box(.12, .9, 1.7).t(4.08, 1.7, 0).mt("winl") + box(.12, .8, 1.8).t(4.08, 3.4, 0).mt("winl") + box(.10, .28, 1.3).t(4.12, 2.62, 0).mt("black")
    for z in (-.8, .8): bus = bus + cyl(.14, .06, n=12).rz(-PI / 2).t(4.10, .95, z).mt("lampy")
    L["bus"] = U(bus, 30); L["bwheel"] = U(tyre(.52, .42, "chrome", "tyre"))
    cab = box(4.4, 1.0, 2.0, .20, 3).t(0, .85, 0).mt("black") + hull([(x, y, z * w) for x, y, w in [(-1.6, 1.3, .92), (1.0, 1.3, .92), (-1.35, 2.15, .80), (.55, 2.15, .80)] for z in (-1, 1)]).mt("black") + hull([(x, y, z * w) for x, y, w in [(-1.42, 1.38, .95), (.86, 1.38, .95), (-1.22, 2.02, .84), (.48, 2.02, .84)] for z in (-1, 1)]).mt("winl") + box(.5, .22, .5, .04, 1).t(-.4, 2.28, 0).mt("lampy") + sum([cyl(.14, .06, n=12).rz(-PI / 2).t(2.17, .95, z).mt("lampy") for z in (-.65, .65)], 0); L["cab"] = U(cab, 30)
    lamp = cyl(.10, 3.6, .02, 10).mt("b_dark") + cyl(.22, .4, .05, 12).mt("b_dark") + box(.9, .08, .08).t(0, 3.3, 0).mt("b_dark") + hull([(x * a, y, z * a) for y, a in ((3.6, .16), (4.15, .28), (4.3, .08)) for x in (-1, 1) for z in (-1, 1)]).mt("b_lamp") + box(.62, .07, .62).t(0, 4.18, 0).mt("b_dark") + box(.4, .07, .4).t(0, 3.6, 0).mt("b_dark"); L["lamp"] = U(lamp, 30)
    tw_ = box(3.0, 15, 3.0).t(0, 7.5, 0).mt("b_cream") + sum([box(.24, 15, .24).t(x * 1.5, 7.5, z * 1.5).mt("b_wall") for x in (-1, 1) for z in (-1, 1)], 0) + sum([box(3.12, .16, 3.12).t(0, y, 0).mt("b_wall") for y in (3, 6, 9, 11.6)], 0) + box(3.5, 3.4, 3.5).t(0, 13.6, 0).mt("b_cream") + box(3.7, .24, 3.7).t(0, 15.3, 0).mt("b_yel") + cyl(1.35, .12, n=40).rx(PI / 2).t(0, 13.6, 1.72).mt("b_white") + torus(1.38, .09, 40, 8).rx(PI / 2).t(0, 13.6, 1.80).mt("b_yel") + hull([(x * 1.75, 15.4, z * 1.75) for x in (-1, 1) for z in (-1, 1)] + [(x * .9, 17.4, z * .9) for x in (-1, 1) for z in (-1, 1)]).mt("b_dark") + hull([(x * .9, 17.4, z * .9) for x in (-1, 1) for z in (-1, 1)] + [(0, 21.5, 0)]).mt("b_dark")
    tw_ = tw_ + box(.10, 1.0, .06).t(0, .42, 0).rz(-.5).t(0, 13.6, 1.90).mt("b_dark") + box(.13, .72, .06).t(0, .28, 0).rz(-2.0).t(0, 13.6, 1.90).mt("b_dark"); L["clock"] = U(tw_, 30)
    L["tree"] = []
    for k in range(3):
        q = random.Random(k); g = sweep([(0, -.4, 0), (.05, 1.4, 0), (-.05, 3, 0)], [.42, .30, .26], 10).mt("bark"); l = 0
        for i in range(9): an = i * 2.4; rr = 0 if i == 0 else 1.0; l = ico(2).sc(q.uniform(1.0, 1.5) * (1.35 if i == 0 else .95)).t(rr * math.cos(an) * 1.1, 4.2 + q.uniform(-.7, 1.2), rr * math.sin(an) * 1.1).mt("leaf" if i % 2 else "leaf2") + l
        L["tree"].append(U(g + l))
    q = random.Random(2); g = 0
    for i in range(7): g = ico(2).sc(q.uniform(1.6, 3.2)).t((i - 3) * 2.2, q.uniform(-.4, 1.2), 0).mt("cloud") + g
    L["cloud"] = U(g.sc(1, .62, .6))
    L["tuft"] = U(sum([hull([(-.05, 0, 0), (.05, 0, 0), (0, 0, .05), (.08 * math.sin(i * 2.1), .32 + .1 * (i % 3), .05 * math.cos(i))]).t(.10 * (i - 2.5), 0, .03 * (i % 2)) for i in range(6)], 0).mt("leaf2"), 30)
    gs = extrude([(-.80, 0), (.80, 0), (.80, 1.35)] + [(.80 * math.cos(a), 1.35 + .80 * math.sin(a)) for a in np.linspace(.2, PI - .2, 12)] + [(-.80, 1.35)], .42, .05); g_ = G(gs.v - (0, 1.15, 0), gs.f).mt("ripm"); L["grave"] = U(g_, 30); L["gbase"] = U(box(2.1, .28, .85, .06, 1).t(0, .12, 0).mt("stone")); 
    fl = 0
    for i, (c, x) in enumerate((("red", -.16), ("yellow", .05), ("pinkm", .24))):
        h = .62 + .10 * (i % 2); fl = fl + sweep([(x * .3, 0, 0), (x * .8, h * .5, .02), (x, h, .04)], .022, 6).mt("leaf") + sum([ball(.085, 10, 6).t(x + .11 * math.cos(z), h + .11 * math.sin(z), .06).mt(c) for z in np.linspace(0, TAU, 6)[:-1]], 0) + ball(.07, 10, 6).t(x, h, .10).mt("yellow" if c != "yellow" else "orange")
    L["flowers"] = U(fl, 50)
    # ---- small world under the street
    q = random.Random(12); L["stones"] = [(q.uniform(-44, 44), y, q.uniform(.25, .75), i % 6, q.uniform(0, 6)) for i, y in enumerate([q.choice([q.uniform(5.7, 6.9), q.uniform(-12.5, -5.8)]) for _ in range(54)])]
    L["bone"] = U((sweep([(-.6, 0, 0), (.6, 0, 0)], .11, 10) + sum([ball(.17, 10, 7).t(x * .68, y * .13, 0) for x in (-1, 1) for y in (-1, 1)], 0)).mt("ivory"), 50); sk = ball(.55, 24, 14).sc(1, .92, .8).mt("ivory") + box(.62, .42, .55, .10, 2).t(0, -.50, .10).mt("ivory") + sum([ball(.17, 14, 9).t(x * .22, -.06, .36).mt("eye") for x in (-1, 1)], 0) + sum([box(.035, .20, .03).t(x, -.62, .38).mt("eye") for x in (-.14, 0, .14)], 0) + ball(.06, 8, 6).t(0, -.27, .43).mt("eye"); L["skull"] = U(sk, 45)
    ch = box(1.5, .7, .9, .04, 1).mt("ply") + lathe([(0, -.76), (.46, -.76), (.46, .76), (0, .76)], 20, 0, PI, loop=False).rz(PI / 2).mt("ply").t(0, .35, 0) if False else box(1.5, .7, .9, .04, 1).mt("ply") + box(1.54, .30, .94, .10, 2).t(0, .46, 0).mt("ply") + sum([box(.12, 1.0, .97).t(x, .14, 0).mt("gold") for x in (-.55, .55)], 0) + box(.22, .26, .08).t(0, .28, .48).mt("gold"); L["chest"] = U(ch)
    L["pipe"] = U(cyl(.42, 90, n=22).rz(PI / 2).t(45, 0, 0).mt("b_teal") if False else tube(.30, .42, .25, 20).rx(PI / 2).mt("b_teal"))
    # ---- mole
    m = ball(.62, 26, 16, 1.15).mt("mole"); L["moleb"] = U(m, 60); mh = ball(.46, 24, 14).mt("mole") + lathe([(0, 0), (.26, 0), (.12, .42), (0, .46)], 16).rx(PI / 2).t(0, -.06, .26).mt("mole") + ball(.12, 14, 9).t(0, -.03, .76).mt("pinkm") + sum([torus(.13, .025, 20, 6).rx(PI / 2).t(x * .17, .15, .42).mt("black") + ball(.045, 8, 5).t(x * .17, .14, .44).mt("eye") for x in (-1, 1)], 0) + box(.08, .03, .03).t(0, .16, .47).mt("black"); L["moleh"] = U(mh, 60)
    hn = ball(.20, 14, 9).sc(1, .5, 1.1).mt("pinkm") + sum([lathe([(0, 0), (.05, 0), (0, .20)], 8).rx(PI / 2).t(.10 * (i - 1.5), 0, .16).mt("ivory") for i in range(4)], 0); L["moleha"] = U(hn, 60); hh = lathe([(0, .02), (.50, .02), (.50, .06), (.40, .10), (.34, .30), (.18, .42), (0, .45)], 28).mt("yellow") + box(.10, .10, .62, .03, 1).t(0, .40, 0).mt("yellow"); L["hard"] = U(hh, 45)
def halfpipe(r, xa, xb, m, n=26, z0=0.0):
    A = np.linspace(PI / 2, 1.5 * PI, n + 1); V = np.r_[[(xa, r * math.sin(a), r * math.cos(a) + z0) for a in A], [(xb, r * math.sin(a), r * math.cos(a) + z0) for a in A]]; F = []
    for i in range(n): F += [(i, i + 1, n + 2 + i), (i, n + 2 + i, n + 1 + i)]
    return G(V, F).mt(m)
def halfdisc(r, x, m, n=26):
    A = np.linspace(PI / 2, 1.5 * PI, n + 1); V = np.r_[[(x, 0, 0)], [(x, r * math.sin(a), r * math.cos(a)) for a in A]]; return G(V, [(0, i + 1, i + 2) for i in range(n)]).mt(m)
_e = {}
def edyn(k, g):
    if k not in _e: _e[k] = Dyn(40, False)
    return _e[k].set(g)
def earth(S, X, xa=-46.0, xb=46.0, m="soil", mi="soilin", bump=None, wall=True, hole=RH, cap=True, deep=-24.0, stones=True, top=True, xh=None, ys=YS, zr=0.0, tm="top"):
    """the ground cut open at z = 0, with a round tunnel dug up to X (axis = x).  xh = where the tunnel starts"""
    from kit import Wd
    b = bump or (lambda x: 0 * x); xh = xa if xh is None else xh; g = np.arange(math.floor(xa), xb + 1, .25 if bump else 1.0)
    def seg(a, c): q = g[(g > a) & (g < c)]; return np.r_[a, q, c]
    lt = lambda x: ys + b(x); lb = lambda x: ys - 1.15 + wavy(x, 0, .13, .8, 1) + b(x) * .85; ld = lambda x: wavy(x, -9.2, .35, .33, 2); P = []
    x = seg(xa, xb); 
    if top: P.append(strip(x, lt(x), lb(x), 0, tm))
    up_ = (lambda x: lb(x)) if top else (lambda x: 0 * x + ys)
    if hole:
        xl = seg(xh, X); P.append(strip(xl, up_(xl), 0 * xl + hole, 0, m)); P.append(strip(xl, 0 * xl - hole, ld(xl), 0, m))
        if xh > xa: xl = seg(xa, xh); P.append(strip(xl, up_(xl), ld(xl), 0, m))
        xr = seg(X, xb); P.append(strip(xr, up_(xr), ld(xr), zr, m))
    else: P.append(strip(x, up_(x), ld(x), 0, m))
    P.append(strip(x, ld(x), 0 * x + deep, 0, "deep")); S.add(edyn("earth", sum(P, 0)), flags=1, obj=400)
    if hole:
        q = halfpipe(hole, xh, X, mi)
        if cap: q = q + halfdisc(hole, X, m)
        if xh > xa: q = q + halfdisc(hole, xh, m)
        S.add(edyn("hole", q), flags=1, obj=401)
    if stones:
        for x, y, r, k, a in Wd.L["stones"]:
            if xa < x < xb: S.add(Wd.B.rocks[k], T(x, y + (b(x) * (.5 if y > 0 else 0)), -r * .25) @ RZ(a) @ g3S(r, r * .72, r * .5), obj=402, flags=1)
def groundtop(S, x0=-46, x1=46, bump=None, zf=0.0, pave=True, grassy=False, ys=YS):
    b = bump or (lambda x: 0 * x); x = np.arange(x0, x1 + .1, .25 if bump else 1.0); y = ys + b(x); P = []
    if grassy: P = [floorstrip(x, y, -60, zf, "b_grass")]
    else: P = [floorstrip(x, y, -1.7, zf, "b_path"), strip(x, y, y - .16, -1.7, "b_grey"), floorstrip(x, y - .15, -7.1, -1.7, "b_road"), strip(x, y - .02, y - .16, -7.1, "b_grey"), floorstrip(x, y - .01, -9.6, -7.1, "b_path"), floorstrip(x, y - .02, -70, -9.6, "b_grass")]
    S.add(edyn("gtop", sum(P, 0)), flags=0, obj=410)
    if not grassy:
        for i in range(int(x0 // 3), int(x1 // 3) + 1):
            X = i * 3.0; q = float(b(np.array([X]))[0]); s = float((b(np.array([X + .3])) - b(np.array([X - .3])))[0] / .6); S.add(up_line(), T(X, ys - .13 + q, -4.4) @ RZ(math.atan(s)), flags=1, obj=411)
_l = {}
def up_line():
    if "l" not in _l: _l["l"] = up(box(1.3, .03, .16).mt("line_w"))
    return _l["l"]
def street(S, t, cx=0.0, bump=None, half=20.0, clock=None, bus=None, cab=None, lamps=True, houses=True, tilt=1.0, ys=YS, sc=1.0, trees=True, skipx=()):
    from kit import Wd
    L = Wd.L; b = bump or (lambda x: 0 * x); B = lambda x: float(b(np.array([x]))[0]); D = lambda x: math.atan(float((b(np.array([x + 1.2])) - b(np.array([x - 1.2])))[0] / 2.4)) * tilt
    if houses:
        for i in range(int((cx - half) // 4.62), int((cx + half) // 4.62) + 1): x = i * 4.62; S.add(L["house"][i % 4], T(x, ys + B(x), -9.4) @ RZ(D(x)), obj=430 + i % 40, flags=1)
    if lamps:
        for i in range(int((cx - half) // 9.24), int((cx + half) // 9.24) + 1): x = i * 9.24 + 2.31; S.add(L["lamp"], T(x, ys + B(x), -7.7) @ RZ(D(x)), obj=471 + i % 8, flags=1)
    if clock is not None: S.add(L["clock"], T(clock, ys, -26), obj=480, flags=1)
    if trees:
        for i in range(int((cx - half * 1.6) // 7), int((cx + half * 1.6) // 7) + 1): S.add(L["tree"][i % 3], T(i * 7 + 2 * math.sin(i * 3.1), ys - .3, -17 - 3 * math.sin(i * 1.7) ** 2) @ g3S(1.25), obj=481, flags=1)
    for k, (v, xx) in enumerate((("bus", bus), ("cab", cab))):
        if xx is None: continue
        M = T(xx, ys - .13 + B(xx), -3.1 if v == "bus" else -5.7) @ RZ(D(xx)) @ (np.eye(4) if v == "bus" else RY(PI)); S.add(L[v], M, obj=485 + k)
        for x in ((-2.6, 2.75) if v == "bus" else (-1.3, 1.35)):
            for z in (-.95, .95): S.add(L["bwheel"], M @ T(x, .52, z) @ RZ(-xx / .52) @ RX(PI / 2) @ g3S(1 if v == "bus" else .85), obj=487 + k)
def clouds(S, t, cx=0.0, y=26, z=-60, n=6):
    from kit import Wd
    for i in range(n): S.add(Wd.L["cloud"], T(cx + (i - n / 2) * 22 + t * .9 + 5 * math.sin(i * 2.7), y + 5 * math.sin(i * 1.9), z) @ g3S(1.5 + .4 * math.sin(i)), flags=1)
def front(S, r=RH, w_=26.0, dn=-22.0, m="soil", tomb=None, top=True, ys=YS, inside=9.0, mi="soilin", hx=0.0, bump=None):
    """the ground seen from the front (cut at z = 0), with a round hole that looks at the viewer"""
    n = 64; h = 7.0 if tomb is None else tomb; A = np.linspace(0, TAU, n, endpoint=False) + TAU / n / 2; sq = lambda a: (lambda c, s: (c / max(abs(c), abs(s)), s / max(abs(c), abs(s))))(math.cos(a), math.sin(a)); P = []; V = [(hx + r * math.cos(a), r * math.sin(a), 0) for a in A] + [(hx + h * sq(a)[0], h * sq(a)[1], 0) for a in A]
    for q in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4): i = int(np.argmin(np.abs(A - q))); V[n + i] = (hx + math.copysign(h, math.cos(q)), math.copysign(h, math.sin(q)), 0)
    F = sum([[(i, (i + 1) % n, n + (i + 1) % n), (i, n + (i + 1) % n, n + i)] for i in range(n)], []); P.append(G(V, F).mt("concb" if tomb else m)); lb = lambda x: ys - 1.15 + wavy(x, 0, .13, .8, 1)
    R = lambda a, b, y0, y1, m_: G([(a, y0, 0), (b, y0, 0), (b, y1, 0), (a, y1, 0)], [(0, 1, 2), (0, 2, 3)]).mt(m_); x = np.arange(-w_, w_ + .1, 1.0); bb = (bump(x) if bump else 0 * x)
    P += [R(-w_, hx - h, -h, h, m), R(hx + h, w_, -h, h, m), strip(x, lb(x) + bb * .85, 0 * x + h, 0, m), strip(x, 0 * x - h, wavy(x, -9.2, .35, .33, 2), 0, m), strip(x, wavy(x, -9.2, .35, .33, 2), 0 * x + dn, 0, "deep")]
    if top: P.append(strip(x, 0 * x + ys + bb, lb(x) + bb * .85, 0, "top"))
    S.add(edyn("front", sum(P, 0)), flags=1, obj=400); V = [(hx + r * math.cos(a), r * math.sin(a), z) for z in (0, -inside) for a in A]; F = sum([[(i, (i + 1) % n, n + (i + 1) % n), (i, n + (i + 1) % n, n + i)] for i in range(n)], []); S.add(edyn("frontin", G(V, F).mt("concb" if tomb else mi)), flags=1, obj=401)
