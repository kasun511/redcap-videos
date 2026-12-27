# props.py : small things for the scenes
from kit import *; from land import *; import land
K = .586                                                   # size of Red Cap next to the giant
L = {}
def rc(S, x, y, z, yaw=0.0, k=K, **q): return Wd.R.draw(S, M=T(x, y, z) @ RY(yaw) @ g3S(k), **q)
def hp(i=0): return Wd.R.hp[i]
def add(S, n, M, **q): return S.add(L[n], M, **q)
def woodh(): return np.ascontiguousarray(np.rot90(texs.planks((.80, .56, .33), 4, 5, var=.10)))
class Goat:
    def __init__(s):
        U = up; s.body = U(ball(.62, 30, 18).sc(.82, .88, 1.38).mt("goat"), 60); s.leg = U(sweep([(0, 0, 0), (0, -.45, .03), (0, -.86, 0)], [.15, .11, .085], 11).mt("goat") + cyl(.10, .16, .02, 12, .085).t(0, -1.02, 0).mt("goat2"), 60); s.neck = U(sweep([(0, 0, 0), (0, .55, .30)], [.32, .24], 14).mt("goat"), 60)
        s.head = U(hull([(x * .20, y, z) for x in (-1, 1) for y, z in ((.20, -.16), (-.20, -.14), (.17, .12), (-.22, .10))] + [(x * .13, y, .52) for x in (-1, 1) for y in (-.02, -.22)]).mt("goat"), 24); s.horn = U(sweep([(0, 0, 0), (.05, .28, -.06), (.12, .46, -.24), (.18, .46, -.46)], [.085, .075, .055, .02], 10).mt("goat2"), 60); s.ear = U(ball(.17, 12, 8).sc(1.3, .35, .6).mt("goat"), 60); s.beard = U(lathe([(0, -.36), (.10, 0), (0, .02)], 10).mt("goat2"), 60)
        s.eye = U(ball(.085, 14, 9).mt("yellow"), 60); s.pup = U(box(.09, .028, .02).mt("eye")); s.brow = U(box(.20, .05, .06, .02, 1).mt("goat2")); s.tail = U(sweep([(0, 0, 0), (0, .20, -.14)], [.09, .03], 8).mt("goat"), 60); s.nos = U(ball(.03, 8, 5).mt("eye"), 60)
    def draw(s, S, M, t, legs=(0, 0, 0, 0), look=0.0, nod=0.0, angry=1.0, o=6000):
        A = lambda m, Q, k=0: S.add(m, M @ Q, obj=o + k); A(s.body, T(0, 1.36, 0)); i = 0
        for z in (.52, -.55):
            for x in (.27, -.27): A(s.leg, T(x, 1.05, z) @ RX(legs[i]), 1 + i); i += 1
        A(s.neck, T(0, 1.62, .55), 0); H_ = T(0, 2.28, .92) @ RY(look) @ RX(nod); A(s.head, H_, 7); A(s.tail, T(0, 1.65, -.80) @ RX(.4 * math.sin(t * 15)), 8); A(s.beard, H_ @ T(0, -.22, .34), 9)
        for x in (1, -1): A(s.horn, H_ @ T(x * .11, .18, -.02) @ g3S(x, 1, 1), 10); A(s.ear, H_ @ T(x * .30, .08, -.08) @ RZ(-x * .35), 11); A(s.eye, H_ @ T(x * .185, .06, .16), 12); A(s.pup, H_ @ T(x * .262, .06, .19) @ RY(x * 1.2), 13); A(s.brow, H_ @ T(x * .19, .155, .20) @ RY(x * 1.1) @ RZ(x * -.42 * angry), 14); A(s.nos, H_ @ T(x * .06, -.08, .53), 15)
def mole(S, M, t=0.0, hat=True, wave=0.0, look=(0, 0), o=6100, dig=0.0, hands=None):
    Q = Wd.L; S.add(Q["moleb"], M @ T(0, .62, 0), obj=o); H_ = M @ T(0, 1.28, .10) @ RY(look[0]) @ RX(look[1]); S.add(Q["moleh"], H_, obj=o + 1); hat and S.add(Q["hard"], H_ @ T(0, .20, -.02) @ RX(-.12), obj=o + 2)
    for i, x in enumerate((1, -1)): h = hands[i] if hands else (x * .66, .80 + (wave * (.55 + .16 * math.sin(t * 16)) if x > 0 else 0), .34); S.add(Q["moleha"], M @ T(*h) @ RX(-.5 - wave * (x > 0)), obj=o + 3 + i)
def props_boot():
    if L: return
    mat("woodh", (1, 1, 1), tex=tex("woodh", woodh()), tscale=.10, line=1, lcol=(.36, .20, .13)); mat("woodhin", (.62, .52, .46), tex=g3._tx["woodh"], tscale=.10, line=1, lcol=(.30, .17, .11)); mat("woodp", (1, 1, 1), tex=g3._tx["woodh"], tscale=.30, line=2)
    lever = lambda c: None
    def panel(c):
        def ar(x, d, col): c.move_to(x - .30 * d, -.17); c.line_to(x + .02 * d, -.17); c.line_to(x + .02 * d, -.36); c.line_to(x + .40 * d, 0); c.line_to(x + .02 * d, .36); c.line_to(x + .02 * d, .17); c.line_to(x - .30 * d, .17); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_line_width(.05); c.set_source_rgb(.05, .06, .10); c.stroke()
        ar(1.25, 1, (.35, .85, .45)); ar(-1.25, -1, (.88, .30, .24)); c.set_line_width(.13); c.set_source_rgb(.95, .93, .88); c.move_to(-1.75, .5); c.line_to(-.75, -.5); c.stroke()
    tplate("panelm", 5.0, panel, bg=(.20, .24, .34), line=2, spec=.95); mat("sailm", (1.0, .97, .86), shade=1.35, line=2); upload_mats(); U = up; q = random.Random(8)
    L["shovel"] = U(cyl(.075, 2.7, n=10).mt("wood").t(0, .75, 0) + torus(.20, .065, 18, 8, 0, PI).rx(PI / 2).mt("red").t(0, 3.42, 0) + cyl(.06, .42, n=8).rz(PI / 2).t(.21, 3.44, 0).mt("red") + G(hull([(-.36, .86, 0), (.36, .86, 0), (-.34, .30, .05), (.34, .30, .05), (0, 0, 0), (-.36, .86, .07), (.36, .86, .07), (-.34, .30, .11), (.34, .30, .11), (0, 0, .05)]).v, hull([(-.36, .86, 0), (.36, .86, 0), (-.34, .30, .05), (.34, .30, .05), (0, 0, 0), (-.36, .86, .07), (.36, .86, .07), (-.34, .30, .11), (.34, .30, .11), (0, 0, .05)]).f).mt("steel") + cyl(.10, .5, .02, 10).t(0, .62, .03).mt("steel"), 34)
    L["lantern"] = U(cyl(.24, .10, .03, 18).mt("red") + lathe([(.20, .10), (.25, .30), (.20, .52)], 18).mt("lampw") + cyl(.22, .14, .03, 18).t(0, .52, 0).mt("red") + torus(.17, .025, 18, 6).rx(PI / 2).t(0, .80, 0).mt("dark"), 45)
    t_ = tube(1.64, 1.80, 4.6, 34, *HALF); L["tubeH"] = U(cut(t_, "skinb", "cutm") + cut(tube(1.80, 1.90, .35, 34, *HALF).t(0, 4.25, 0), "tooth_y", "cutm") + cut(tube(1.80, 1.86, .22, 34, *HALF).t(0, .4, 0), "tooth_y", "cutm"), 34)
    L["hose"] = U(cyl(.17, .7, .04, 14).mt("rubber") + cyl(.22, .18, .03, 14).t(0, .62, 0).mt("tooth_y"), 40)
    # metro train nose, looks to +Z
    nose = box(5.0, 5.2, 9, .55, 4).t(0, 0, -4.6).mt("metrob") + box(5.06, .80, 8.2, .10, 2).t(0, -1.55, -4.6).mt("metror") + box(3.9, 1.75, .5, .25, 3).t(0, .75, -.18).mt("winl") + box(.16, 1.8, .54).t(0, .75, -.16).mt("metrob") + box(2.4, .46, .4, .12, 2).t(0, 2.05, -.10).mt("black") + box(4.4, .9, .4, .15, 2).t(0, -2.1, -.08).mt("dark")
    for x in (-1.75, 1.75): nose = nose + cyl(.34, .16, .03, 20).rx(PI / 2).t(x, -1.05, -.05).mt("lampy") + cyl(.42, .10, .02, 20).rx(PI / 2).t(x, -1.05, -.06).mt("dark")
    for i in range(3): nose = nose + box(5.08, 1.5, 1.7, .15, 2).t(0, .75, -2.2 - 2.5 * i).mt("winl")
    L["metro"] = U(nose, 34); L["ring_float"] = U(torus(.72, .27, 32, 14).mt("white") + sum([torus(.72, .285, 6, 14, a, a + .45).mt("red") for a in np.arange(4) * PI / 2], 0), 50)
    # lever and panel
    L["panel"] = U(box(4.6, 2.6, .5, .12, 2).mt("panelm") + box(4.9, .3, .9, .08, 1).t(0, -1.4, .1).mt("rail") + box(1.9, .20, .52).t(0, 0.0, .02).mt("black"), 34); L["lever"] = U(cyl(.095, 1.9, n=12).mt("chrome") + ball(.27, 18, 11).t(0, 2.05, 0).mt("red"), 50); L["stub"] = U(cyl(.095, .35, n=12).mt("chrome"), 50); L["boot_"] = U(lathe([(0, 0), (.42, 0), (.36, .10), (.24, .14), (.20, .28), (.12, .32), (0, .32)], 20).mt("rubber"), 45)
    for i, (n, c) in enumerate((("btr", "red"), ("btg", "green"), ("bty", "yellow"))): L[n] = U(cyl(.16, .14, .03, 16).rx(PI / 2).mt(c), 45)
    L["dial"] = U(cyl(.42, .10, .02, 28).rx(PI / 2).mt("white") + torus(.44, .05, 28, 8).rx(PI / 2).t(0, 0, .10).mt("dark"), 45); L["needle"] = U(hull([(-.035, 0, 0), (.035, 0, 0), (0, .34, 0), (0, 0, .03)]).mt("red"), 30)
    # shipworm
    n = 0
    for sx in (-1, 1):  # two small shells with rows of ridges
        sh = lathe([(.0, .0), (.62, .05), (.86, .42), (.80, .82), (.52, 1.10), (0, 1.16)], 26, .12, PI - .12); n = n + G(sh.v, sh.f).mt("shell").ry(0 if sx > 0 else PI)
        for y, r in ((.30, .82), (.52, .885), (.74, .86), (.93, .71)): n = n + torus(r, .035, 16, 6, .25, PI - .25).t(0, y, 0).ry(0 if sx > 0 else PI).mt("goat2")
    L["wshell"] = U(n, 40); L["weye"] = U(ball(.24, 20, 12).mt("tooth") + ball(.12, 12, 8).t(0, 0, .15).mt("eye") + ball(.04, 8, 5).t(.05, .06, .25).mt("tooth"), 60)
    # wooden ship
    hs = []
    for i, (x, w_, d) in enumerate([(-5.2, 1.55, -.6), (-4.2, 1.95, -1.9), (-1.5, 2.15, -2.35), (1.5, 2.05, -2.3), (3.8, 1.35, -1.8), (5.9, .12, -.2)]): hs.append((x, w_, d))
    V = []; F = []; m = 11
    for x, w_, d in hs:
        top_ = 1.0 + .05 * x * x * (.9 if x > 0 else 1.1)
        for j in range(m): a = PI * j / (m - 1); V.append((x, top_ if j in (0, m - 1) else d * abs(math.sin(a)) ** .75 + top_ * (1 - abs(math.sin(a)) ** .75) * .9, w_ * math.cos(a) * (1.0 if j in (0, m - 1) else 1.02)))
    for i in range(len(hs) - 1):
        for j in range(m - 1): a, b = i * m + j, (i + 1) * m + j; F += [(a, a + 1, b + 1), (a, b + 1, b)]
    F += [(0, j, j + 1) for j in range(1, m - 1)]; F += [((len(hs) - 1) * m, (len(hs) - 1) * m + j + 1, (len(hs) - 1) * m + j) for j in range(1, m - 1)]
    for i in range(len(hs) - 1): a, b = i * m, (i + 1) * m; F += [(a, b, b + m - 1), (a, b + m - 1, a + m - 1)]
    sp = G(V, F).mt("woodp"); rl = sum([sweep([(x, 1.10 + .05 * x * x * (.9 if x > 0 else 1.1), s * w_) for x, w_, d in hs], .10, 8).mt("woodd") + sweep([(x * 1.01, .35 + .045 * x * x, s * w_ * 1.03) for x, w_, d in hs], .09, 8).mt("tooth_y") for s in (-1, 1)], 0); L["ship"] = U(sp + rl, 40, False)
    ms = cyl(.16, 8.4, n=12, r2=.10).mt("woodd").t(-.6, .9, 0) + cyl(.13, 6.2, n=12, r2=.08).mt("woodd").t(3.1, 1.4, 0) + sum([cyl(.08, w_, n=8).rx(PI / 2).t(x, y, -w_ / 2).mt("woodd") for x, y, w_ in ((-.6, 7.6, 3.0), (-.6, 4.0, 4.0), (3.1, 6.3, 2.4), (3.1, 3.5, 3.0))], 0) + sweep([(5.6, 2.2, 0), (8.0, 3.7, 0)], [.13, .06], 9).mt("woodd") + hull([(-.55, 9.3, 0), (-.55, 8.7, 0), (-2.0, 9.0, 0), (-.55, 9.3, .04), (-.55, 8.7, .04), (-2.0, 9.0, .04)]).mt("red"); L["mast"] = U(ms, 40)
    def sail(w0, w1, h, b): return G(*(lambda P, F: (P, F))(np.array([(b * math.sin(PI * v) * .9 + .2 * math.cos(PI * (u - .5)), h * (1 - v), (w0 + (w1 - w0) * v) * (u - .5)) for v in np.linspace(0, 1, 7) for u in np.linspace(0, 1, 9)]), [(i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1) for i in range(6) for j in range(8)] + [(i * 9 + j, (i + 1) * 9 + j + 1, (i + 1) * 9 + j) for i in range(6) for j in range(8)]))
    L["sail1"] = U(sail(2.7, 3.7, 3.5, .8).mt("sailm"), 60, False); L["sail2"] = U(sail(2.1, 2.8, 2.7, .65).mt("sailm"), 60, False); L["hole"] = U(cyl(.26, .08, n=18).mt("black") + torus(.27, .05, 18, 6).mt("woodd"), 45)
    # pizza
    pz = lathe([(0, 0), (1.55, 0), (1.72, .10), (1.72, .26), (1.55, .34), (1.42, .26), (0, .26)], 56).mt("rock") + cyl(1.44, .04, n=48).t(0, .24, 0).mt("yellow") + sum([cyl(.21, .05, .015, 18).t(r * math.sin(a), .27, r * math.cos(a)).mt("red") for r, a in [(.45, .3), (.95, 1.4), (1.05, 2.6), (.6, 3.6), (1.1, 4.4), (.95, 5.5), (.35, 5.0)]], 0) + sum([box(.16, .04, .07, .01, 1).ry(a * 2).t(r * math.sin(a), .29, r * math.cos(a)).mt("green") for r, a in [(.75, .9), (.7, 2.1), (.9, 3.4), (.55, 4.2), (1.15, 5.0), (1.2, .2)]], 0)
    L["pizza"] = U(pz, 40); sr = q; L["rockslab"] = U(hull([(1.9 * math.cos(a) * sr.uniform(.9, 1.05), y, 1.7 * math.sin(a) * sr.uniform(.9, 1.05)) for a in np.linspace(0, TAU, 13)[:-1] for y in (0, .75 + sr.uniform(-.03, .03))]).mt("rock"), 25)
    L["cutter"] = U(lathe([(0, -.03), (.62, -.008), (.62, .008), (0, .03)], 40).rx(PI / 2).mt("chrome") + cyl(.10, .14, .02, 12).rx(PI / 2).t(0, 0, -.07).mt("red"), 45); L["cuth"] = U(cyl(.13, 1.15, .05, 14).t(0, .75, 0).mt("red") + box(.10, .85, .05, .01, 1).t(0, .38, .08).mt("steel") + box(.10, .85, .05, .01, 1).t(0, .38, -.08).mt("steel"), 45)
    ch = lathe([(0, .0), (.62, 0), (.64, .55), (.60, .58), (0, .58)], 34).mt("white") + sum([ball(.36, 16, 10).t(.42 * math.cos(a), .80, .42 * math.sin(a)).mt("white") for a in np.linspace(0, TAU, 7)[:-1]], 0) + ball(.50, 18, 11).t(0, .92, 0).mt("white"); L["chef"] = U(ch, 50)
    # elephant, looks to +X
    b = ball(1.0, 36, 22).sc(1.42, .98, .98).t(0, 1.55, 0).mt("eleph") + ball(.72, 30, 18).t(1.55, 1.95, 0).mt("eleph") + sum([cyl(.34, 1.05, .06, 22).t(x, 0, z).mt("eleph") + sum([ball(.085, 8, 5).t(x + .27, .08, z + dz).mt("ivory") for dz in (-.17, 0, .17)], 0) for x in (-.80, .80) for z in (-.48, .48)], 0) + sweep([(-1.35, 1.75, 0), (-1.62, 1.45, 0), (-1.66, 1.05, 0)], [.07, .05, .08], 8).mt("eleph")
    for z in (-1, 1): b = b + ball(.085, 10, 6).t(2.10, 2.10, z * .37).mt("eye") + sweep([(2.0, 1.62, z * .30), (2.35, 1.40, z * .34), (2.62, 1.48, z * .36)], [.09, .07, .02], 9).mt("ivory")
    L["ele"] = U(b, 60); L["ear"] = U(ball(.62, 26, 14).sc(.95, 1.12, .16).mt("eleph") + ball(.48, 22, 12).sc(.95, 1.1, .12).t(.02, -.02, .06).mt("eleph2"), 60)
    # table
    L["tab"] = U(box(5.0, .22, 3.0, .05, 1).t(0, 0, 0).mt("wood") + sum([box(.28, 2.4, .28, .04, 1).t(x, -1.3, z).mt("woodd") for x in (-2.1, 2.1) for z in (-1.15, 1.15)], 0), 34)
    mx = box(7.4, .35, 1.7, .06, 1).t(.2, .95, 0).mt("dark") + box(1.9, 2.1, 2.1, .22, 3).t(-3.0, 1.95, 0).mt("motor") + box(.9, .85, 2.14, .08, 2).t(-3.35, 2.35, 0).mt("winl") + box(.10, .95, 1.8).t(-3.95, 2.3, 0).mt("winl") + box(1.94, .22, 2.13).t(-3.0, 1.35, 0).mt("white") + sum([cyl(.15, .06, n=12).rz(PI / 2).t(-3.95, 1.25, z).mt("lampy") for z in (-.7, .7)], 0) + box(.3, 1.9, 1.2, .04, 1).t(3.2, 1.9, 0).mt("dark") + box(.3, 1.5, 1.2, .04, 1).t(-1.6, 1.8, 0).mt("dark"); L["mixer"] = U(mx, 34)
    dp = [(0, -2.6), (.75, -2.6), (1.28, -1.5), (1.42, -.4), (1.30, .7), (.72, 2.5), (.62, 2.75), (.50, 2.75), (.44, 2.3), (0, 2.3)]; dr = lathe(dp, 40).mt("cream"); R_ = lambda y: float(np.interp(y, [p[1] for p in dp[1:6]], [p[0] for p in dp[1:6]])); sp_ = 0
    for k in range(3): sp_ = sweep([((R_(y) + .02) * math.sin(k * TAU / 3 + y * 1.5), y, (R_(y) + .02) * math.cos(k * TAU / 3 + y * 1.5)) for y in np.linspace(-2.3, 2.3, 34)], .13, 8).mt("red") + sp_
    L["drum"] = U(dr + sp_, 40)
    q = random.Random(3); L["chunk"] = [U(hull([V3(q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1) * .55) * q.uniform(.5, .8) for _ in range(12)]).mt("rock"), 25) for _ in range(7)]
def goat():
    if not hasattr(Wd, "goat"): Wd.goat = Goat()
    return Wd.goat
def trunk(S, M, a, k="tr0", o=6300):
    P = [(2.16, 1.72, 0), (2.52, 1.42, 0), (2.62, .95, 0), (2.62 + .28 * a, .55 + .35 * a, 0), (2.70 + .75 * a, .40 + .95 * a, 0)]; S.add(dyn(k, sweep(resamp(P, 14), np.linspace(.27, .13, 14), 13).mt("eleph"), 60), M, obj=o)
def elephant(S, M, t, k=0, up_=0.0, flap=0.0):
    o = 6300 + k * 6; S.add(L["ele"], M, obj=o); trunk(S, M, up_, "tr%d" % k, o)
    for z in (-1, 1): S.add(L["ear"], M @ T(1.30, 2.02, z * .62) @ RY(z * (-.55 - flap * .5 * math.sin(t * 9 + k))) @ g3S(1, 1, z), obj=o + 1 + (z > 0))
def field(S, t, y=0.0, trees=True, z0=60.0):
    S.add(up_box("field", 240, .2, 240, "b_grass"), T(0, y - .1, 0)); clouds(S, t, 0, y + 24, -60)
    if trees:
        for i in range(9): S.add(Wd.L["tree"][i % 3], T((i - 4) * 6.2 + 2.0 * math.sin(i * 2.3), y, -19 - 5 * math.sin(i * 1.9) ** 2) @ RY(i) @ g3S(1.35), obj=481, flags=1)
        for i in range(-7, 8): S.add(up_box("hedge%d" % (i % 2), 3.6, 1.7, 1.4, "leaf2" if i % 2 else "leaf"), T(i * 3.7, y + .7, -14), obj=483, flags=1)
def clods(S, t, src, n=10, v=4.0, dirv=(-.6, 1, .3), spread=.5, g=9.0, size=.22, seed=0, life=1.2, floor=None, meshes=None, mat_=-1):
    """a burst of pieces at time t after the start"""
    if t <= 0 or t > life: return
    q = random.Random(seed); ms = meshes or Wd.B.clods
    for i in range(n):
        d = unit(V3(*dirv) + rdir(q) * spread) * v * q.uniform(.5, 1.15); p = V3(*src) + d * t - V3(0, g * t * t / 2, 0); k = size * q.uniform(.5, 1.25) * min(1, (life - t) / .15); a = q.uniform(2, 8) * t
        if floor is not None and p[1] < floor + k * .4: p[1] = floor + k * .4; a = q.uniform(0, 3)
        S.add(ms[i % len(ms)], T(*p) @ RX(a + i) @ RZ(a * .7) @ g3S(max(k, .004)), mat=mat_, flags=1)
def section(S, X, a=0.0, jack=None, xr=None, rings=8, t=0.0, screw=True, grout=False, body=True, legs=True, bump=None, cx=None, st={}, land_=True, ecap=None, motors=True, bulk=True, spin=True, flow=0.0, hole=True, sky=True, **ek):
    """the usual cut picture: ground, street, the giant and the finished rings.  xr = front edge of the last ring"""
    B = Wd.B; W = T(X, 0, 0) @ AX; jack = (X - 7.19 - xr if xr is not None else .6) if jack is None else jack; xr = X - 7.19 - jack if xr is None else xr
    earth(S, X + (.40 if ecap is None else ecap), bump=bump, **ek)
    if land_: groundtop(S, bump=bump); street(S, t, cx=X - 3 if cx is None else cx, bump=bump, **st); sky and clouds(S, t, X)
    if spin: B.spin(S, W, a)
    if body: B.body(S, W, True, jack=jack, legs=legs, motors=motors, bulk=bulk)
    if screw: B.screw(S, T(X, 0, 0), flow)
    k0 = int(round(xr / LR))
    for k in range(rings): S.add(B.ringH[(k0 - k) % 2], T(xr - k * LR, 0, 0) @ AX, obj=500 + (k0 - k) % 60)
    if grout: xg = X + TAIL; S.add(edyn("grout", ghalf(xg - 40, xg)), obj=570)
    return W, xr
def ghalf(xa, xb, r0=RR1 + .02, r1=RH - .02, m="wetc"):
    A = np.linspace(PI / 2, 1.5 * PI, 27); V = []; F = []; n = 27
    for x in (xa, xb):
        for r in (r0, r1): V += [(x, r * math.sin(a), r * math.cos(a)) for a in A]
    for i in range(n - 1): F += [(i, i + 1, 2 * n + i + 1), (i, 2 * n + i + 1, 2 * n + i), (2 * n + i, 2 * n + i + 1, 3 * n + i + 1), (2 * n + i, 3 * n + i + 1, 3 * n + i)]
    for e in (0, n - 1): F += [(e, n + e, 3 * n + e), (e, 3 * n + e, 2 * n + e)]
    return G(V, F).mt(m)
