# dset.py : the Dubai road set. Road along X, cars drive to +X, +Z is their right side. The tower is built looking to +Z.
from g3 import *; import g3; from world import tyre; import world, texs, cairo, cv2, random
from texs import surf, out, wrap, N as TN; from redcap import RedCap, sweep, round_path, ik
PI = math.pi; L = {}
def tplate(name, Ls, fn, bg=(1, 1, 1), **k):
    s, c = surf(bg); wrap(c, lambda c: (c.save(), c.scale(TN / Ls, TN / Ls), fn(c), c.restore())); mat(name, (1, 1, 1), tex=tex("t_" + name, out(s)), tscale=1.0 / Ls, **k)
def tphoto(name, Ls, im, **k):  # RGB picture as a material, middle of the picture = middle of the thing
    a = cv2.resize(im, (TN, TN), interpolation=cv2.INTER_AREA); a = np.roll(a, (TN // 2, TN // 2), (0, 1)); mat(name, (1, 1, 1), tex=tex("t_" + name, a), tscale=1.0 / Ls, **k)
def words_(c, s, x, y, size, col, face="Montserrat Black"):
    c.set_font_face(cairo.ToyFontFace(face)); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.x_advance / 2, y + size * .36); c.set_source_rgb(*col); c.show_text(s)
def quad(a, b, c, d, m): return G([a, b, c, d], [(0, 1, 2), (0, 2, 3)]).mt(m)
def windows(base, win, seed, nx=6, ny=8, lit=.0):
    R = random.Random(seed); s, c = surf(base); w, h = TN / nx, TN / ny
    for i in range(nx):
        for j in range(ny): q = R.uniform(-.06, .06); c.rectangle(i * w + w * .16, j * h + h * .20, w * .68, h * .60); c.set_source_rgb(*[min(1, x + q) for x in win]); c.fill()
    return out(s)
class Goat:
    pass
def boot_set(Wd):
    m = mat; W1 = (1, 1, 1); BGL = (.42, .40, .48)
    m("sand", (.93, .82, .62), tex=g3._tx["floor"], tscale=.10, line=1, lcol=(.55, .42, .30)); m("kerb", (.93, .91, .86), line=1, lcol=BGL); m("kerby", (.98, .80, .22), line=1, lcol=BGL)
    for i, (a, b) in enumerate((((.72, .82, .90), (.45, .62, .78)), ((.90, .84, .74), (.55, .66, .74)), ((.60, .72, .80), (.36, .52, .68)), ((.84, .88, .92), (.52, .72, .84)))): m("bl%d" % i, W1, tex=tex("bl%d" % i, windows(a, b, i)), tscale=.11, line=1, lcol=BGL)
    m("sil", (.80, .83, .88), kind=1, spec=.95, gloss=.5); m("sil2", (.58, .62, .70), kind=1, spec=.95, gloss=.5); m("blk", (.13, .13, .17), spec=.92); m("lensk", (.10, .12, .20), spec=.90, rim=.5); m("eyew", (.97, .97, .98), spec=.97); m("iris", (.20, .55, .92), kind=2, line=1); m("irisr", (1.0, .30, .22), kind=2, line=1); m("irisp", (.80, .40, 1.0), kind=2, line=1)
    m("laser", (1.0, .25, .20), kind=2, line=1, lcol=(.5, .05, .05), cast=0); m("laserg", (1.0, .35, .25), kind=2, alpha=.28, line=0, cast=0); m("lasb", (.30, .90, 1.0), kind=2, line=1, lcol=(.02, .30, .42), cast=0); m("lasbg", (.35, .9, 1.0), kind=2, alpha=.28, line=0, cast=0)
    m("irc", (.80, .35, 1.0), kind=2, alpha=.20, line=0, cast=0); m("irc2", (.90, .55, 1.0), kind=2, alpha=.38, line=0, cast=0); m("irb", (.86, .45, 1.0), kind=2, line=1, lcol=(.35, .10, .5), cast=0)
    for i in range(11): m("gl%d" % i, (.13 + .05 * (10 - i), .15 + .06 * (10 - i), .20 + .06 * (10 - i)), kind=2, alpha=.22 + .076 * i if i < 10 else 1.0, line=1, cast=0)
    m("Lr", (1.0, .16, .12), kind=2, line=1); m("Ly", (1.0, .80, .18), kind=2, line=1); m("Lg", (.18, .95, .40), kind=2, line=1); m("Lro", (.36, .10, .10), line=1); m("Lyo", (.38, .30, .10), line=1); m("Lgo", (.08, .30, .16), line=1); m("Lrg", (1.0, .30, .22), kind=2, alpha=.25, line=0, cast=0); m("Lgg", (.25, 1.0, .45), kind=2, alpha=.25, line=0, cast=0)
    m("trk", (.30, 1.0, .55), kind=2, line=1, lcol=(.02, .30, .14), cast=0); m("trkr", (1.0, .28, .22), kind=2, line=1, lcol=(.4, .02, .02), cast=0); m("lineg", (1.0, .92, .25), kind=2, line=1, lcol=(.5, .35, 0), cast=0)
    m("beltm", (.24, .24, .30), spec=.95); m("beltg", (.30, 1.0, .55), kind=2, line=1, lcol=(.02, .30, .14)); m("seat", (.44, .32, .28)); m("inr", (.28, .27, .32), spec=.95); m("caro", (.96, .55, .20), spec=.955, rim=.3); m("carw", (.94, .94, .95), spec=.955, rim=.3); m("cary", (.98, .80, .25), spec=.955, rim=.3); m("carb", (.24, .42, .80), spec=.955, rim=.3); m("carg", (.62, .64, .70), spec=.955)
    m("phk", (.12, .12, .16), spec=.93); m("phs", (.55, .85, 1.0), kind=2, line=1); m("banana", (1.0, .85, .25), spec=.96); m("wallr", (.30, .36, .50), line=1, lcol=(.16, .18, .28)); m("wallr2", (.24, .29, .42), line=1, lcol=(.14, .16, .24)); m("floorr", (.36, .38, .48), line=1, lcol=(.16, .18, .28)); m("desk", (.86, .72, .54), line=2); m("offs", (.52, .50, .38), shade=1.08); m("offp", (.40, .38, .30), shade=1.08); m("offc", (.44, .42, .32), spec=.96, shade=1.1); m("offv", (.12, .12, .15), spec=.9); m("coin", (.16, .15, .20), spec=.93, rim=.2); m("cash", (.55, .78, .60), line=2); m("papw", (.98, .97, .93), kind=2, line=2); m("arrowg2", (.30, .92, .42), kind=2, line=2, rim=.2, lcol=(.04, .30, .10), cast=0); m("shirtb", (.19, .19, .25), spec=.96, shade=1.15); m("scg", (.30, 1.0, .55), kind=2, alpha=.16, line=0, cast=0); m("tick", (.25, .85, .40), kind=2, line=2); m("cross", (.95, .25, .20), kind=2, line=2); m("palm", (.34, .62, .30), line=1, lcol=(.16, .32, .14)); m("trunk", (.66, .50, .34), line=1, lcol=(.35, .24, .16))
    tplate("plat", 2.2, lambda c: (words_(c, "RED CAP", 0, .0, .34, (.10, .10, .14)),), bg=(.99, .99, .97), line=2)
    def msg(c):
        c.set_source_rgb(.16, .55, .95); c.rectangle(-1, -1.75, 2, .34); c.fill(); words_(c, "NEW MESSAGE", 0, -1.58, .17, (1, 1, 1)); c.set_source_rgb(1, 1, 1); c.rectangle(-.82, -1.15, 1.64, 1.5); c.fill(); words_(c, "TRAFFIC", 0, -.72, .30, (.85, .16, .14)); words_(c, "FINE", 0, -.28, .46, (.85, .16, .14)); c.set_source_rgb(.72, .74, .80); [(c.rectangle(-.62, .02 + .13 * i, 1.24 - .3 * i, .06), c.fill()) for i in range(2)]
    tplate("msgm", 4.2, msg, bg=(.80, .90, .98), line=1, kind=2, recv=0)
    def dial(c):
        c.set_line_width(.10); c.set_source_rgb(.2, .8, .4); c.arc(0, 0, .80, PI * .85, PI * 1.55); c.stroke(); c.set_source_rgb(.98, .78, .2); c.arc(0, 0, .80, PI * 1.55, PI * 1.85); c.stroke(); c.set_source_rgb(.95, .2, .16); c.arc(0, 0, .80, PI * 1.85, PI * 2.15); c.stroke(); c.set_source_rgb(.15, .15, .2); c.set_line_width(.04); [(c.move_to(.62 * math.cos(a), .62 * math.sin(a)), c.line_to(.70 * math.cos(a), .70 * math.sin(a)), c.stroke()) for a in np.linspace(PI * .85, PI * 2.15, 11)]
    tplate("dialm", 2.4, dial, bg=(.98, .98, .96), line=2)
    U = up; A = {}
    # ---- the tower
    b = box(2.3, 8.6, 1.9, .55, 3).t(0, 4.6, 0).mt("sil") + box(2.75, .7, 2.35, .25, 2).t(0, .35, 0).mt("sil2") + box(1.72, 7.4, .30, .14, 2).t(0, 4.7, .90).mt("blk") + box(2.45, .16, 2.05, .06, 1).t(0, 5.55, 0).mt("sil2") + cyl(.05, 1.3, n=8).t(.6, 8.8, -.3).mt("sil2") + ball(.12, 12, 8).t(.6, 10.15, -.3).mt("red"); L["tower"] = U(b, 34)
    L["teye"] = U(cyl(.62, .20, .06, 36).rx(PI / 2).mt("eyew") + torus(.64, .10, 36, 10).rx(PI / 2).t(0, 0, .14).mt("sil2"), 45)
    for n in ("iris", "irisr", "irisp"): L[n] = U(cyl(.34, .10, .02, 28).rx(PI / 2).mt(n) + cyl(.19, .13, .02, 22).rx(PI / 2).mt("eye") + cyl(.07, .15, n=12).rx(PI / 2).t(.10, .11, .0).mt("tooth"), 45)
    L["win3"] = U(box(1.2, .5, .16, .08, 2).mt("lensk") + sum([cyl(.15, .10, .02, 18).rx(PI / 2).t(x, 0, .06).mt("sil2") + cyl(.10, .13, .02, 16).rx(PI / 2).t(x, 0, .06).mt("irisr") for x in (-.34, 0, .34)], 0), 40)
    # ---- closed car
    def carbody(c):
        lo = box(8.1, 1.05, 3.5, .34, 3).t(0, 1.20, 0) + hull([(x, y, z * w_) for x, y, w_ in ((4.0, 1.5, 1.6), (3.95, 1.95, 1.45), (1.2, 1.5, 1.68), (1.2, 2.18, 1.58), (-3.5, 1.5, 1.66), (-3.5, 2.18, 1.55), (-4.0, 1.5, 1.55), (-4.0, 2.0, 1.42)) for z in (-1, 1)])
        lo = lo.mt(c) + box(3.0, .24, 2.5, .10, 2).t(-.98, 4.40, 0).mt(c); p = lambda a, b_, r=.10: sweep([a, b_], r, 8).mt(c)
        for z in (-1, 1): lo = lo + p((1.55, 2.12, z * 1.50), (.42, 4.36, z * 1.18), .115) + p((-1.05, 2.12, z * 1.54), (-1.05, 4.36, z * 1.20)) + p((-3.15, 2.12, z * 1.48), (-2.42, 4.36, z * 1.16), .14)
        lo = lo + box(.22, .34, 3.0, .08, 1).t(4.02, .98, 0).mt("chrome") + box(.22, .34, 3.0, .08, 1).t(-4.05, .98, 0).mt("chrome") + box(.10, .42, 1.7, .04, 1).t(4.05, 1.55, 0).mt("blk")
        for z in (-1, 1): lo = lo + cyl(.32, .16, .04, 24).rz(-PI / 2).t(3.92, 1.62, z * 1.24).mt("chrome") + cyl(.25, .20, .04, 22).rz(-PI / 2).t(3.92, 1.62, z * 1.24).mt("lampy") + box(.12, .34, .55, .05, 1).t(-4.02, 1.60, z * 1.22).mt("lampr") + box(.16, .30, .42, .08, 2).t(1.42, 2.42, z * 1.86).mt(c) + box(.5, .08, .06).t(-1.5, 1.98, z * 1.70).mt("chrome")
        return U(lo, 28)
    for n in ("car", "caro", "carw", "cary", "carb", "carg"): L["b_" + n] = carbody(n)
    L["plate"] = U(box(.06, .42, 1.72, .02, 1).mt("papw") + box(.02, .01, .01), 30); L["platef"] = U(box(1.66, .40, .05, .02, 1).mt("plat"), 30)
    L["inside"] = U(box(4.6, .10, 2.9).t(-.9, 2.16, 0).mt("inr") + box(.55, .40, 2.8, .14, 2).t(1.10, 2.32, 0).mt("inr") + sum([box(.42, 1.75, 1.05, .20, 3).rz(.16).t(-1.62, 2.75, z).mt("seat") + box(.32, .45, .62, .14, 2).rz(.16).t(-1.80, 3.72, z).mt("seat") for z in (-.72, .72)], 0) + box(.4, 1.0, 2.6, .18, 2).rz(.2).t(-2.95, 2.3, 0).mt("seat"), 36); L["swheel"] = U(torus(.42, .06, 28, 8).mt("blk") + box(.8, .06, .10).mt("sil2") + cyl(.12, .08, .02, 14).mt("sil2"), 45)
    ws = [(1.52, 2.16, 1.42), (1.52, 2.16, -1.42), (.44, 4.28, -1.12), (.44, 4.28, 1.12)]; rw = [(-3.12, 2.16, -1.38), (-3.12, 2.16, 1.38), (-2.42, 4.28, 1.08), (-2.42, 4.28, -1.08)]
    sg = lambda z: [quad((1.38, 2.16, z * 1.53), (-.98, 2.16, z * 1.55), (-.98, 4.28, z * 1.21), (.36, 4.28, z * 1.19), 0), quad((-1.12, 2.16, z * 1.55), (-3.02, 2.16, z * 1.50), (-2.44, 4.28, z * 1.17), (-1.12, 4.28, z * 1.21), 0)]
    L["ws"] = U(G(ws, [(0, 1, 2), (0, 2, 3)]), 30, False); q = quad(*rw, 0)
    for z in (-1, 1): q = q + sg(z)[0] + sg(z)[1]
    L["sides"] = U(q, 30, False); L["wheel"] = U(tyre(.86, .62, "chrome", "tyre")); L["cap_"] = U(cyl(.2, .06, .02, 18).mt("red"))
    # ---- traffic light, looks to +Z
    L["pole"] = U(cyl(.14, 8.2, .02, 14).mt("sil2") + cyl(.32, .5, .06, 16).mt("sil2") + box(5.4, .18, .18, .04, 1).t(-2.6, 7.9, 0).mt("sil2"), 40); L["tl"] = U(box(1.30, 3.4, .8, .22, 3).mt("blk") + sum([lathe([(.46, 0), (.52, 0), (.52, .55), (.46, .55)], 28, -PI / 2, PI / 2, loop=True).rx(PI / 2).t(0, y, .38).mt("blk") if False else torus(.45, .06, 28, 8).rx(PI / 2).t(0, y, .42).mt("sil2") for y in (1.05, 0, -1.05)], 0), 40); L["disc"] = U(cyl(.42, .10, .04, 28).rx(PI / 2), 40)
    # ---- ground
    L["ground"] = U(box(700, .1, 700).mt("sand")); L["road"] = U(box(700, .1, 15.4).mt("b_road")); L["roadx"] = U(box(15.4, .11, 700).mt("b_road")); L["dash"] = U(box(2.6, .05, .24).mt("line_w")); L["edge"] = U(box(700, .05, .18).mt("line_w")); L["stopl"] = U(box(.75, .05, 13.0).mt("line_w")); L["stopg"] = U(box(.80, .09, 13.1).mt("lineg")); L["zeb"] = U(box(2.6, .05, .75).mt("line_w"))
    L["kerb"] = U(sum([box(2.0, .32, .5, .06, 1).t(2 * i, .08, 0).mt("kerb" if i % 2 else "kerby") for i in range(-10, 10)], 0)); L["walk"] = U(box(700, .2, 6).mt("b_path"))
    # ---- city
    R = random.Random(11); L["bld"] = []
    for i in range(7):
        w_, d_, h = R.uniform(9, 14), R.uniform(9, 14), [34, 22, 46, 28, 40, 18, 52][i]; mm = "bl%d" % (i % 4); g = box(w_, h, d_).t(0, h / 2, 0).mt(mm)
        if i % 3 == 0: g = g + box(w_ * .7, h * .22, d_ * .7).t(0, h * 1.11, 0).mt(mm) + cyl(.3, h * .2, n=8).t(0, h * 1.2, 0).mt("sil2")
        elif i % 3 == 1: g = g + hull([(x * w_ / 2, h, z * d_ / 2) for x in (-1, 1) for z in (-1, 1)] + [(-w_ / 2, h * 1.22, z * d_ / 2) for z in (-1, 1)]).mt("b_grey")
        else: g = g + box(w_ * 1.06, 1.0, d_ * 1.06).t(0, h, 0).mt("b_white") + box(w_ * .4, 3, d_ * .4).t(0, h + 1.5, 0).mt("b_grey")
        L["bld"].append(U(g, 30))
    sp = 0
    for i, (r, y0, y1) in enumerate(((7.2, 0, 34), (6.0, 34, 58), (4.7, 58, 78), (3.4, 78, 96), (2.1, 96, 110), (1.0, 110, 122))): sp = cyl(r, y1 - y0, .0, 9).t(0, y0, 0).mt("bl0" if i % 2 else "bl3") + cyl(r * 1.04, .8, n=9).t(0, y1 - .8, 0).mt("b_white") + sp
    L["spire"] = U(sp + cyl(.35, 26, n=8, r2=.05).t(0, 122, 0).mt("sil2"), 30)
    tr = sweep([(0, 0, 0), (.25, 2.5, 0), (.30, 5.0, 0), (.12, 7.4, 0)], [.42, .32, .28, .30], 10).mt("trunk")
    for i in range(9):
        a = i * TAU / 9; P = [(.12 + r * math.cos(a), 7.4 + 1.5 * math.sin(r * .95) - .10 * r * r * .9, r * math.sin(a)) for r in np.linspace(.1, 3.7, 8)]; wd = [.10, .42, .55, .55, .46, .34, .20, .03]; n = np.array([-math.sin(a), 0, math.cos(a)]); V = []; F = []
        for k, (p, w_) in enumerate(zip(P, wd)): p = np.array(p); V += [p - n * w_ - (0, .22 * w_, 0), p + (0, .10, 0), p + n * w_ - (0, .22 * w_, 0), p - (0, .06, 0)]
        for k in range(7):
            o = 4 * k
            for j in range(4): j2 = (j + 1) % 4; F += [(o + j, o + 4 + j, o + 4 + j2), (o + j, o + 4 + j2, o + j2)]
        F += [(0, 1, 2), (0, 2, 3), (28, 30, 29), (28, 31, 30)]; tr = tr + fixw(G(V, F)).mt("palm")
    L["palm"] = U(tr + ball(.42, 12, 8).t(.12, 7.3, 0).mt("trunk"), 40)
    q = random.Random(2); g = 0
    for i in range(7): g = ico(2).sc(q.uniform(1.6, 3.2)).t((i - 3) * 2.2, q.uniform(-.4, 1.2), 0).mt("cloud") + g
    L["cloud"] = U(g.sc(1, .62, .6))
    # ---- small things
    L["phone"] = U(box(.46, .86, .08, .035, 2).mt("phk") + box(.39, .74, .03, .01, 1).t(0, 0, .035).mt("phs") + box(.18, .18, .03, .01, 1).t(-.08, .26, -.045).mt("sil2"), 40); L["phoneb"] = U(box(2.3, 4.4, .30, .16, 3).mt("phk") + box(2.02, 3.9, .06, .02, 1).t(0, 0, .15).mt("phs"), 40); L["msg"] = U(box(2.0, 3.8, .05, .02, 1).mt("msgm"), 34)
    L["banana"] = U(sweep([(-.42, .16, 0), (-.25, -.05, 0), (0, -.13, 0), (.25, -.05, 0), (.42, .18, 0)], [.06, .13, .15, .13, .05], 9).mt("banana"), 50)
    L["mag"] = U(torus(.55, .09, 34, 10).rx(PI / 2).mt("b_dark") + cyl(.53, .04, n=30).rx(PI / 2).mt("glass") + cyl(.09, 1.1, .02, 12).t(0, -1.68, 0).mt("red"), 45); L["ladder"] = U(sum([box(.12, 7.2, .12).t(x, 3.6, 0).mt("yellow") for x in (-.5, .5)], 0) + sum([box(1.0, .10, .12).t(0, .5 + .7 * i, 0).mt("yellow") for i in range(10)], 0), 34)
    L["watch"] = U(cyl(1.0, .28, .08, 40).rx(PI / 2).mt("chrome") + cyl(.86, .32, .02, 36).rx(PI / 2).mt("papw") + cyl(.12, .3, n=14).t(0, 1.0, .12).mt("red") + sum([box(.06, .16, .03).t(0, .72, 0).rz(i * PI / 6).t(0, 0, .33).mt("blk") for i in range(12)], 0), 40); L["hand_"] = U(box(.08, .74, .04, .01, 1).t(0, .30, .36).mt("red") + cyl(.10, .05, n=14).rx(PI / 2).t(0, 0, .34).mt("blk"), 40)
    L["dial"] = U(cyl(1.12, .24, .08, 44).rx(PI / 2).mt("blk") + cyl(1.0, .28, .02, 40).rx(PI / 2).mt("dialm"), 40); L["needle"] = U(box(.09, .74, .05, .02, 1).t(0, .30, .32).mt("red") + cyl(.13, .06, n=16).rx(PI / 2).t(0, 0, .30).mt("blk"), 40)
    L["bub"] = U(cyl(1.32, .16, .06, 44).rx(PI / 2).mt("tooth") + torus(1.32, .09, 44, 10).rx(PI / 2).t(0, 0, .08).mt("teal"), 45); L["blt"] = U(sweep([(-.8, .8, .2), (0, 0, .25), (.75, -.62, .2)], .13, 8).mt("beltm") + box(.62, .48, .22, .08, 2).rz(-.72).t(.62, -.52, .28).mt("red") + box(.42, .26, .24, .05, 1).rz(-.72).t(.30, -.22, .27).mt("chrome"), 40)
    L["pin"] = U(lathe([(0, -1.0), (.42, -.05), (.50, .25), (.36, .55), (0, .68)], 30).mt("red") + ball(.20, 16, 10).t(0, .22, .38).mt("tooth"), 45); L["folder"] = U(box(3.0, 3.7, .16, .06, 1).mt("yellow") + box(1.2, .3, .16, .05, 1).t(-.8, 1.95, 0).mt("yellow") + box(2.7, 3.3, .06, .02, 1).t(0, -.05, .10).mt("papw"), 36)
    L["tick"] = U(sweep([(-.42, .02, 0), (-.12, -.32, 0), (.48, .42, 0)], .12, 10).mt("tick"), 50); L["cross"] = U(sweep([(-.36, -.36, 0), (.36, .36, 0)], .12, 10).mt("cross") + sweep([(-.36, .36, 0), (.36, -.36, 0)], .12, 10).mt("cross"), 50)
    L["note"] = U(box(1.7, .85, .05, .01, 1).mt("cash") + cyl(.26, .07, n=24).rx(PI / 2).mt("papw") + box(1.5, .06, .06).t(0, .32, 0).mt("papw") + box(1.5, .06, .06).t(0, -.32, 0).mt("papw"), 34); L["bpt"] = U(ball(.42, 24, 14).mt("coin"), 60)
    L["hook"] = U(sweep([(0, 0, 0), (0, -.7, 0), (.25, -1.0, 0), (.62, -.85, 0), (.65, -.5, 0)], .13, 10).mt("yellow") + box(.7, .7, .5, .12, 2).t(0, .2, 0).mt("yellow"), 45); L["sling"] = U(box(.35, .16, 4.0, .04, 1).mt("orange"), 34)
    L["frame"] = U(box(4.6, 4.6, .16, .06, 1).mt("papw"), 34); L["mon"] = U(box(7.4, 7.2, .5, .22, 3).mt("sil2") + box(6.9, 6.7, .1, .05, 1).t(0, 0, .24).mt("blk"), 36); L["desk"] = U(box(12, .35, 4, .08, 2).mt("desk").t(0, 2.5, 0) + box(11.4, 2.4, .3).mt("desk").t(0, 1.2, 1.7), 34); L["chairb"] = U(box(1.9, 2.6, .4, .18, 3).mt("blk").t(0, 3.0, -.9), 36)
    L["room"] = U(box(60, 24, .4).t(0, 12, -7).mt("wallr") + box(60, .3, 30).t(0, -.15, 6).mt("floorr") + sum([box(.25, 24, .2).t(x, 12, -6.75).mt("wallr2") for x in range(-24, 25, 6)], 0), 34); L["btn"] = U(cyl(.62, .22, .05, 30).mt("sil2"), 40); L["btng"] = U(cyl(.46, .34, .10, 28).mt("tick"), 45); L["btnr"] = U(cyl(.46, .34, .10, 28).mt("cross"), 45)
    L["camb"] = U(box(1.1, .9, 1.5, .18, 3).mt("sil") + cyl(.36, .5, .05, 24).rx(PI / 2).t(0, 0, .60).mt("blk") + cyl(.24, .54, .03, 20).rx(PI / 2).t(0, 0, .60).mt("irisp"), 40); L["ruler"] = U(sum([box(1.0, .05, 1.1).t(i + .5, 0, 0).mt("yellow" if i % 2 else "blk") for i in range(14)], 0), 34); L["hq"] = U(box(16, 9, 9).t(0, 4.5, 0).mt("bl3") + box(17, .8, 10).t(0, 9.2, 0).mt("b_white") + box(4, 3.4, 1).t(0, 1.7, 4.8).mt("b_blue") + cyl(.12, 6, n=8).t(5, 9, 0).mt("sil2") + ball(.4, 14, 9).t(5, 15.2, 0).mt("red"), 30); L["bluel"] = U(lathe([(0, 0), (.6, 0), (.6, .5), (.4, .85), (0, .95)], 24).mt("iris"), 45)
    g3.upload_mats(); Wd.L = L; Wd.goat = mkgoat(); Wd.off = Officer(); sw = dict(suit='shirtb', suit2='blk', scarf='shirtb'); old = {k: MI[k] for k in sw}; [MI.__setitem__(k, MI[v]) for k, v in sw.items()]; Wd.RB = RedCap(8); MI.update(old)
def mkgoat():
    src = open("/home/claude/kb/tbm/props.py").read(); a = src.index("class Goat:"); b = src.index("def mole("); ns = dict(globals()); ns["g3S"] = lambda *a: np.diag([*(a if len(a) == 3 else (a[0],) * 3), 1.0]); exec(src[a:b], ns); return ns["Goat"]()
class Officer(RedCap):  # an officer of our own: olive shirt, black tie, plain peaked cap, moustache
    def __init__(s):
        sw = dict(suit="offs", suit2="offp", pants="offp", scarf="offs", badge="offs", glove="skin", hair="eye"); old = {k: MI[k] for k in sw}
        for k, v in sw.items(): MI[k] = MI[v]
        RedCap.__init__(s, 9); MI.update(old); cp = lathe([(0, .05), (.70, .05), (.72, .10), (.72, .30), (.70, .32), (.92, .56), (.88, .64), (.5, .74), (0, .76)], 60).mt("offc") + lathe([(.725, .06), (.745, .08), (.745, .24), (.725, .26)], 60, loop=True).mt("offv"); br = [(x_, z_) for x_, z_ in [(-.58, .36), (-.52, .66), (-.3, .88), (0, .95), (.3, .88), (.52, .66), (.58, .36)]]; bm = extrude(br, .06, .02).x(RX(PI / 2)); v = bm.v.copy(); v[:, 1] += .10 - .35 * (v[:, 2] - .4) * .5 - .16 * (v[:, 0] / .6) ** 2; s.cap = up(cp + G(v, bm.f).mt("offv") + ball(.09, 12, 8).t(0, .42, .76).mt("gold"), 45); s.gog = up(box(.01, .01, .01).mt("offc")); s.scarf = up(hull([(-.09, 1.18 - 1.28, .50), (.09, -.10, .50), (-.13, -.75, .56), (.13, -.75, .56), (0, -.90, .56), (0, -.4, .50)]).mt("offv") + torus(.33, .07, 30, 8).t(0, -.02, 0).mt("offs"), 40); s.mus = up(sweep([(-.24, -.05, -.02), (-.10, .03, .03), (0, .0, .05), (.10, .03, .03), (.24, -.05, -.02)], [.03, .065, .05, .065, .03], 8).mt("eye"), 60)
    def draw(s, S, **k): RedCap.draw(s, S, **k); S.add(s.mus, s.H @ T(0, -.215, .645), obj=s.k + 26); return s
