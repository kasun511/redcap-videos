# dset.py : the pyramid set. +Z is towards us, desert floor y = 0. Everything of our own design.
from g3 import *; import g3; import world, texs, cairo, cv2, random
from texs import surf, out, wrap, N as TN; from redcap import RedCap, sweep, round_path, ik
PI = math.pi; L = {}
g3S = lambda *a: np.diag([*(a if len(a) == 3 else (a[0],) * 3), 1.0])
def tplate(name, Ls, fn, bg=(1, 1, 1), **k):
    s, c = surf(bg); wrap(c, lambda c: (c.save(), c.scale(TN / Ls, TN / Ls), fn(c), c.restore())); mat(name, (1, 1, 1), tex=tex("t_" + name, out(s)), tscale=1.0 / Ls, **k)
def words_(c, s, x, y, size, col, face="Montserrat Black"):
    c.set_font_face(cairo.ToyFontFace(face)); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.x_advance / 2, y + size * .36); c.set_source_rgb(*col); c.show_text(s)
def quad(a, b, c, d, m): return G([a, b, c, d], [(0, 1, 2), (0, 2, 3)]).mt(m)
def blocks(base, dark, seed, rows=4, cols=5, var=.07):
    R = random.Random(seed); s, c = surf(dark); h = TN / rows
    for j in range(rows):
        xs = sorted([(i + R.uniform(-.22, .22)) * TN / cols for i in range(cols)]); xs.append(xs[0] + TN)
        for i in range(cols):
            q = R.uniform(-var, var); col = [min(1, max(0, b + q)) for b in base]; x0, x1 = xs[i], xs[i + 1]
            for dx in (-TN, 0, TN):
                c.rectangle(x0 + dx + 4, j * h + 4, x1 - x0 - 8, h - 8); c.set_source_rgb(*col); c.fill(); c.rectangle(x0 + dx + 4, j * h + 4, x1 - x0 - 8, h * .10); c.set_source_rgba(1, .98, .88, .35); c.fill()
                RR = random.Random(seed * 77 + i + j * 9)
                for _ in range(7): a, b = x0 + dx + RR.uniform(20, max(30, x1 - x0 - 50)), j * h + RR.uniform(30, h - 24); c.move_to(a, b); c.line_to(a + RR.uniform(10, 44), b + RR.uniform(-6, 6)); c.set_line_width(4); c.set_source_rgba(*dark, .55); c.stroke()
    return out(s)
def pyr(base, h, n, m, top=0.0, k0=0, k1=None, flat=0.0):  # a stepped pyramid out of n courses, from course k0 to k1
    g = 0; k1 = n if k1 is None else k1; dh = h / n
    for i in range(k0, k1): w_ = base * (1 - (i + .15) / n) + top; g = box(w_, dh, w_).t(0, dh * (i + .5), 0) + g
    return g.mt(m)
def smooth(base, h, m, y0=0.0, b2=0.0): return hull([(x * base / 2, y0, z * base / 2) for x in (-1, 1) for z in (-1, 1)] + ([(0, y0 + h, 0)] if b2 <= 0 else [(x * b2 / 2, y0 + h, z * b2 / 2) for x in (-1, 1) for z in (-1, 1)])).mt(m)
def chick(c, x, y, s):  # a small bird, our own simple brush drawing
    c.move_to(x - .10 * s, y - .42 * s); c.curve_to(x + .10 * s, y - .60 * s, x + .20 * s, y - .30 * s, x + .02 * s, y - .22 * s); c.curve_to(x - .30 * s, y, x - .22 * s, y + .30 * s, x + .10 * s, y + .26 * s); c.curve_to(x + .30 * s, y + .2 * s, x + .40 * s, y - .02 * s, x + .44 * s, y - .16 * s); c.stroke(); c.move_to(x - .10 * s, y - .42 * s); c.line_to(x - .24 * s, y - .34 * s); c.stroke()
    for q in (.0, .14): c.move_to(x + q * s, y + .26 * s); c.line_to(x + (q - .02) * s, y + .50 * s); c.line_to(x + (q - .14) * s, y + .52 * s); c.stroke()
BASE, HT, NC = 100.0, 63.7, 30
MU = BASE / 230.0                                                                    # metres to units in the cut picture
def boot_set(Wd):
    m = mat; W1 = (1, 1, 1); LS = (.50, .36, .22); U = up; X = g3._tx
    m("sand", (.98, .84, .58), tex=X["floor"], tscale=.05, line=1, lcol=(.66, .48, .28)); m("dune", (.96, .78, .50), tex=X["floor"], tscale=.03, line=1, lcol=(.72, .52, .32)); m("sandw", (.70, .53, .34), tex=X["floor"], tscale=.08, line=1, lcol=(.40, .28, .18))
    m("rampm", (.86, .58, .34), tex=X["floor"], tscale=.05, line=1, lcol=(.42, .27, .15))
    m("sandp", (.92, .79, .58), line=1, lcol=(.66, .48, .28), cast=0)
    t1 = tex("blk1", blocks((.90, .75, .50), (.58, .42, .26), 3)); t2 = tex("blk2", blocks((.97, .93, .84), (.74, .66, .54), 5, 4, 4, .03)); t3 = tex("blk3", blocks((.70, .47, .42), (.36, .22, .22), 8, 3, 3, .05)); t4 = tex("blk4", blocks((.84, .66, .44), (.52, .37, .24), 12, 5, 6)); t5 = tex("blk5", blocks((.68, .50, .34), (.44, .31, .22), 21, 8, 7))
    dh = HT / NC; m("stone", W1, tex=t1, tscale=1 / (4 * dh), line=1, lcol=LS); m("white_", (.90, .87, .80), tex=t2, tscale=.10, line=1, lcol=(.62, .54, .44)); m("granite", W1, tex=t3, tscale=.11, line=2, lcol=(.24, .13, .14)); m("cutf", (.74, .62, .54), tex=t4, tscale=.085, line=1, lcol=LS); m("mudb", (.98, .92, .84), tex=t5, tscale=.12, line=1, lcol=(.34, .23, .16)); m("lime", W1, tex=t1, tscale=.10, line=2, lcol=(.42, .30, .20)); m("block", (.95, .82, .58), tex=X["cast"], tscale=.25, line=2, lcol=(.40, .27, .17), wob=.06); m("blockw", (.98, .95, .87), tex=X["cast"], tscale=.25, line=2, lcol=(.45, .38, .30), wob=.06); m("blockg", (.80, .52, .46), tex=X["cast"], tscale=.25, line=2, lcol=(.32, .17, .16), wob=.06)
    m("void", (.16, .11, .10), kind=2, line=1, lcol=(.08, .05, .05), cast=0, recv=0); m("room_", (1.0, .80, .40), kind=2, line=2, lcol=(.45, .22, .06), cast=0, recv=0); m("tun", (1.0, .95, .74), kind=2, line=2, lcol=(.45, .26, .10), cast=0, recv=0); m("big", (.30, .92, 1.0), kind=2, line=2, lcol=(.02, .30, .45), cast=0, recv=0); m("bigg", (.35, .92, 1.0), kind=2, alpha=.25, line=0, cast=0)
    m("nile", (.24, .60, .78), kind=2, line=1, lcol=(.10, .34, .48), cast=0); m("nile2", (.52, .82, .92), kind=2, line=0, cast=0); m("reed", (.45, .62, .26), line=1, lcol=(.20, .30, .12)); m("trunk", (.62, .46, .32), line=1, lcol=(.32, .22, .16)); m("palm", (.34, .60, .30), line=1, lcol=(.14, .30, .14))
    m("skinE", (.80, .56, .38), shade=1.16); m("skinE2", (.68, .45, .30), shade=1.16); m("linen", (.97, .94, .86), shade=1.05); m("linen2", (.82, .76, .64)); m("hairE", (.13, .10, .12)); m("nemb", (.16, .34, .68), spec=.95); m("coat", (.97, .98, .99), shade=1.05); m("kh", (.80, .66, .42), shade=1.06); m("kh2", (.60, .47, .30), shade=1.06); m("greyh", (.86, .86, .88)); m("band", (.93, .88, .74), shade=1.06); m("band2", (.72, .64, .48))
    m("ali", (.68, .48, .94), spec=.95, rim=.35, shade=1.28); m("ali2", (.80, .66, .98), spec=.95, rim=.3, shade=1.1); m("asuit", (.80, .84, .90), kind=1, spec=.95, gloss=.5); m("aeye", (.07, .06, .12), spec=.90, rim=.35); m("aglow", (.60, 1.0, .45), kind=2, line=1, lcol=(.14, .40, .10)); m("saur", (.74, .78, .86), kind=1, spec=.94, gloss=.6); m("saur2", (.38, .42, .56), kind=1, spec=.94, gloss=.5); m("lightU", (.62, 1.0, .50), kind=2, line=1, lcol=(.10, .40, .10)); m("beamU", (.66, 1.0, .55), kind=2, alpha=.20, line=0, cast=0); m("gldome", (.75, .95, 1.0), kind=2, alpha=.32, line=1, cast=0)
    m("rope", (.86, .70, .44), line=2, lcol=(.36, .24, .14)); m("cu", (.93, .55, .32), kind=1, spec=.93, gloss=.6); m("bread", (.90, .62, .30), spec=.0, line=2, shade=1.1); m("bread2", (.99, .85, .58)); m("pot", (.80, .44, .28), line=2); m("papy", (.95, .86, .62)); m("ink", (.15, .11, .10), line=0); m("redp", (.78, .16, .10), line=0); m("waterb", (.34, .70, .96), kind=2, rim=.3, lcol=(.08, .28, .5)); m("cake", (.98, .72, .76)); m("cakew", (1, .97, .92)); m("blade", (.86, .89, .94), kind=1, spec=.93, gloss=.8); m("card_", (.76, .58, .38), tex=X["wall"], tscale=.2); m("cloth", (.80, .14, .18), spec=.96); m("nightg", (.30, .30, .46)); m("muon", (.45, .95, 1.0), kind=2, line=0, cast=0); m("tealc", (.20, .66, .66)); m("wallt", (.86, .70, .46), tex=X["wall"], tscale=.10, line=1, lcol=(.52, .38, .24))
    # ---- printed things
    def cartouche(c):
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.76, .15, .09); c.set_line_width(.075)
        r = .42; x0, x1, y0 = -1.05, 1.15, .0; c.new_sub_path(); c.arc(x0 + r, y0, r, PI / 2, PI * 1.5); c.arc(x1 - r, y0, r, -PI / 2, PI / 2); c.close_path(); c.stroke(); c.move_to(x1 + .06, -.40); c.line_to(x1 + .06, .40); c.stroke()
        c.set_line_width(.055); c.arc(-.72, 0, .17, 0, 6.283); c.stroke(); [(c.move_to(-.84, q), c.line_to(-.60, q), c.stroke()) for q in (-.07, .0, .07)]; chick(c, -.28, .0, .46)
        c.move_to(.02, .10); c.curve_to(.12, -.06, .20, .16, .30, .04); c.line_to(.42, .06); c.stroke(); c.move_to(.03, .10); c.line_to(-.02, .0); c.stroke(); chick(c, .72, .0, .46)
        c.set_line_width(.06); [(c.move_to(-1.75 + .16 * i, -.34), c.line_to(-1.77 + .16 * i, .0), c.stroke()) for i in range(3)]; c.arc(-1.58, .22, .10, 0, 6.283); c.stroke(); c.move_to(1.48, .30); c.line_to(1.62, -.34); c.line_to(1.80, .30); c.stroke()
    tplate("pbt", 4.4, cartouche, bg=(.90, .76, .54), line=1, lcol=(.45, .30, .20))
    def diary(c):
        R = random.Random(3); c.set_source_rgb(.18, .12, .10)
        for j in range(7):
            x = -.80
            while x < .78: w_ = R.uniform(.04, .16); y = -1.0 + .30 * j; c.set_line_width(.028); c.move_to(x, y + R.uniform(-.05, .05)); c.curve_to(x + w_ * .3, y - .10, x + w_ * .6, y + .12, x + w_, y + R.uniform(-.05, .05)); c.stroke(); x += w_ + .05
        c.set_source_rgb(.75, .16, .10); c.set_line_width(.03); [(c.rectangle(-.86 + .245 * i, -1.42, .20, .20), c.stroke()) for i in range(7)]
    tplate("diam", 3.4, diary, bg=(.95, .86, .62), line=1)
    def bookc(c): c.set_source_rgb(.99, .80, .22); c.arc(0, -.35, .42, 0, 6.283); c.fill(); c.set_source_rgb(.10, .08, .16); c.move_to(-.8, .55); c.line_to(0, -.45); c.line_to(.8, .55); c.fill(); c.set_source_rgb(.62, 1, .5); c.save(); c.translate(.25, -.95); c.scale(1, .32); c.arc(0, 0, .36, 0, 6.283); c.restore(); c.fill(); c.arc(.25, -1.02, .16, PI, 0); c.fill(); words_(c, "1968", 0, .98, .52, (1, .86, .25))
    tplate("bookm", 3.4, bookc, bg=(.62, .16, .20), line=2)
    def pat(c): words_(c, "PATENT", 0, -.95, .34, (.16, .14, .22)); c.set_source_rgb(.16, .14, .22); c.set_line_width(.04); c.move_to(-.45, .25); c.line_to(0, -.50); c.line_to(.45, .25); c.close_path(); c.stroke(); c.rectangle(-.18, .02, .36, .12); c.stroke(); [(c.rectangle(-.6, .50 + .16 * i, 1.2 - .3 * (i % 2), .05), c.fill()) for i in range(3)]; c.set_source_rgb(.85, .15, .14); c.arc(.55, 1.02, .20, 0, 6.283); c.fill()
    tplate("patm", 3.6, pat, bg=(.98, .96, .88), line=2)
    def calf(c): c.set_source_rgb(.85, .16, .16); c.rectangle(-1, -1.05, 2, .62); c.fill(); words_(c, "FEB", 0, -.74, .44, (1, 1, 1)); words_(c, "?", 0, .28, 1.15, (.14, .12, .18))
    tplate("calm", 3.0, calf, bg=(.99, .98, .95), line=2)
    def hire(c): words_(c, "NEED", 0, -.42, .46, (.14, .12, .18)); words_(c, "A JOB", 0, .14, .50, (.85, .16, .14))
    tplate("hirem", 3.4, hire, bg=(.86, .70, .48), line=2)
    def sho(c): words_(c, "I DID IT", 0, .0, .40, (.14, .12, .18))
    tplate("didm", 3.4, sho, bg=(.99, .97, .90), line=2)
    # ---- the big ones
    L["pyr"] = U(pyr(BASE, HT, NC, "stone"), 30); L["pyrs"] = [U(pyr(BASE, HT, NC, "stone", k0=0, k1=k), 30) for k in (6, 10, 14, 18, 22, 26)]; L["pyrw"] = U(smooth(BASE, HT, "white_") + smooth(9, 9 * .637, "gold", HT * .912), 30)
    L["course"] = [U(pyr(BASE, HT, NC, "stone", k0=k, k1=k + 1), 30) for k in range(NC)]
    # Meidum: a tower that stands in its own rubble ; Bent ; Red
    L["meid"] = U(box(26, 30, 26).t(0, 15, 0).mt("stone") + box(20, 13, 20).t(0, 35, 0).mt("stone") + box(14, 6, 14).t(0, 44, 0).mt("stone") + smooth(74, 25, "dune", 0, 24) + sum([box(3, 2.4, 3).ry(i).rx(i * .7).t(33 * math.cos(i * 2.4) * (1 + .1 * (i % 3)), 2.5 + (i % 4), 33 * math.sin(i * 2.4)).mt("block") for i in range(16)], 0), 30)
    L["meid0"] = U(smooth(66, 56, "white_"), 30); L["shell"] = [U(hull([(x * 33 * (1 - y / 56), y, 33 * (1 - y / 56)) for x in (-1, 1) for y in (0, 28)] + [(x * 31 * (1 - y / 56), y, 30 * (1 - y / 56)) for x in (-1, 1) for y in (0, 28)]).mt("white_"), 30), U(hull([(x * 33 * (1 - y / 56), y, 33 * (1 - y / 56)) for x in (-1, 1) for y in (28.5, 55)] + [(x * 31 * (1 - y / 56), y, 30 * (1 - y / 56)) for x in (-1, 1) for y in (28.5, 55)]).mt("white_"), 30)]
    L["bentl"] = U(smooth(74, 27, "white_", 0, 42), 30); L["bentt"] = U(smooth(42, 20, "white_", 27), 30); L["bents"] = U(smooth(42, 29, "bigg", 27.2), 30, False); L["redp"] = U(smooth(84, 40, "white_"), 30)
    # ---- the pyramid cut in half : the back half, the cut face at z = 0 looks to us
    g = 0
    for i in range(NC): w_ = BASE * (1 - (i + .15) / NC); g = box(w_, HT / NC, w_ / 2).t(0, HT / NC * (i + .5), -w_ / 4) + g
    L["half"] = U(g.mt("stone") , 30); poly = [(-BASE / 2, 0), (BASE / 2, 0), (0, HT)]; L["face"] = U(extrude(poly, .5).t(0, 0, .15).mt("cutf"), 30); L["earth"] = U(box(BASE * 3, 90, .5).t(0, -45, .1).mt("sandw"), 30); L["earthb"] = U(box(BASE * 3, 90, 60).t(0, -45.02, -30.2).mt("sandw"), 30)
    P = lambda x, y: (x * MU, y * MU); a26 = math.radians(26.3); ca, sa = math.cos(a26), math.sin(a26)
    # north (the way in) is left. metres from the middle
    def strip(a, b, w0, w1=None, mm="tun", z=.62, d=.5):
        a, b = np.array(P(*a)), np.array(P(*b)); u_ = (b - a) / np.linalg.norm(b - a); n = np.array([-u_[1], u_[0]]); w1 = w0 if w1 is None else w1; return extrude([tuple(a - n * w0 / 2), tuple(b - n * w1 / 2), tuple(b + n * w1 / 2), tuple(a + n * w0 / 2)], d).t(0, 0, z).mt(mm)
    ent = (-101.0, 17.0); dj = 28.0; J = (ent[0] + dj * ca, ent[1] - dj * sa); K1 = (J[0] + 39 * ca, J[1] + 39 * sa); GT = (K1[0] + 46.7 * ca, K1[1] + 46.7 * sa); bot = (ent[0] + 105 * ca, ent[1] - 105 * sa)
    Wd.PT = dict(ent=P(*ent), J=P(*J), K1=P(*K1), GT=P(*GT), bot=P(*bot)); L["ways"] = {}
    L["ways"]["down"] = U(strip(ent, bot, .85) + strip(bot, (bot[0] + 9, bot[1]), .85) + box(14 * MU, 5 * MU, .5).t((bot[0] + 16) * MU, (bot[1] + .6) * MU, .62).mt("room_"), 30); L["ways"]["up"] = U(strip(J, K1, .85), 30)
    L["ways"]["gal"] = U(extrude([P(*K1), P(*GT), P(GT[0], GT[1] + 9.6), P(K1[0], K1[1] + 9.6)], .5).t(0, 0, .64).mt("room_"), 30); q = (0.0, K1[1] + .6); L["ways"]["queen"] = U(strip((K1[0], K1[1] + .5), q, .85) + extrude([P(q[0], q[1] - .8), P(q[0] + 5.8, q[1] - .8), P(q[0] + 5.8, q[1] + 4.0), P(q[0] + 2.9, q[1] + 6.2), P(q[0], q[1] + 4.0)], .5).t(0, 0, .66).mt("room_"), 30)
    kx, ky = GT[0] + 6, GT[1] + 1.0; L["ways"]["king"] = U(strip((GT[0] - .5, GT[1] + .8), (kx + 1, ky), .85) + box(10.5 * MU, 5.8 * MU, .5).t((kx + 5.2) * MU, (ky + 2.3) * MU, .66).mt("room_"), 30); L["ways"]["five"] = U(sum([box(10.5 * MU, 1.5 * MU, .5).t((kx + 5.2) * MU, (ky + 7.6 + 3.0 * i) * MU, .66).mt("tun") for i in range(5)], 0) + extrude([P(kx, ky + 21.8), P(kx + 10.5, ky + 21.8), P(kx + 5.2, ky + 25.5)], .5).t(0, 0, .66).mt("tun"), 30)
    Wd.PT.update(king=((kx + 5.2) * MU, (ky + 2.3) * MU), five=((kx + 5.2) * MU, (ky + 19.6) * MU), queen=(2.9 * MU, (q[1] + 2) * MU)); mid = ((K1[0] + GT[0]) / 2 + 2, (K1[1] + GT[1]) / 2 + 27); L["bigv"] = U(strip((mid[0] - 15 * ca, mid[1] - 15 * sa), (mid[0] + 15 * ca, mid[1] + 15 * sa), 3.0, mm="big", z=.68), 30); L["bigvg"] = U(strip((mid[0] - 18 * ca, mid[1] - 18 * sa), (mid[0] + 18 * ca, mid[1] + 18 * sa), 6.0, mm="bigg", z=1.0), 30, False); Wd.PT["void"] = P(*mid)
    # ---- desert
    L["ground"] = U(box(1600, .2, 1600).t(0, -.1, 0).mt("sand")); R = random.Random(4); g = 0
    for i in range(5): g = ico(2).sc(R.uniform(30, 60), R.uniform(5, 11), R.uniform(16, 26)).t((i - 2) * 48, -1.5, R.uniform(-9, 9)).mt("dune") + g
    L["dunes"] = U(g); L["nile"] = U(box(1600, .2, 70).mt("nile")); L["rip"] = U(sweep([(-1.6, 0, 0), (-.8, 0, .10), (0, 0, 0), (.8, 0, .10), (1.6, 0, 0)], .07, 5).sc(1, .4, 1).mt("nile2"), 60); L["ripl"] = U(box(60, .5, 9).mt("sandw"))
    tr = sweep([(0, 0, 0), (.25, 2.5, 0), (.30, 5.0, 0), (.12, 7.4, 0)], [.42, .32, .28, .30], 10).mt("trunk")
    for i in range(9):
        a = i * TAU / 9; Pq = [(.12 + r * math.cos(a), 7.4 + 1.5 * math.sin(r * .95) - .09 * r * r, r * math.sin(a)) for r in np.linspace(.1, 3.7, 8)]; wd = [.10, .42, .55, .55, .46, .34, .20, .03]; n = np.array([-math.sin(a), 0, math.cos(a)]); V = []; F = []
        for p, w_ in zip(Pq, wd): p = np.array(p); V += [p - n * w_ - (0, .22 * w_, 0), p + (0, .10, 0), p + n * w_ - (0, .22 * w_, 0), p - (0, .06, 0)]
        for k in range(7):
            o = 4 * k
            for j in range(4): j2 = (j + 1) % 4; F += [(o + j, o + 4 + j, o + 4 + j2), (o + j, o + 4 + j2, o + j2)]
        F += [(0, 1, 2), (0, 2, 3), (28, 30, 29), (28, 31, 30)]; tr = tr + fixw(G(V, F)).mt("palm")
    L["palm"] = U(tr + ball(.42, 12, 8).t(.12, 7.3, 0).mt("trunk"), 40); g = 0
    for i in range(14): a = i * 2.4; g = cyl(.05, R.uniform(1.6, 3.0), n=5, r2=.01).rx(R.uniform(-.25, .25)).rz(R.uniform(-.25, .25)).t(.7 * math.cos(a) * (i / 14), 0, .7 * math.sin(a) * (i / 14)).mt("reed") + g
    L["reed"] = U(g); q = random.Random(2); g = 0
    for i in range(7): g = ico(2).sc(q.uniform(1.6, 3.2)).t((i - 3) * 2.2, q.uniform(-.4, 1.2), 0).mt("cloud") + g
    L["cloud"] = U(g.sc(1, .62, .6)); L["sun"] = U(ball(1, 30, 18).mt("lampy"), 60); L["moon"] = U(ball(1, 30, 18).mt("cakew"), 60)
    # ---- work
    L["block"] = U(box(3.4, 2.2, 2.6, .10, 1).mt("block"), 34); L["blockw"] = U(box(3.4, 2.2, 2.6, .10, 1).mt("blockw"), 34); L["blockg"] = U(box(5.2, 2.4, 3.0, .10, 1).mt("blockg"), 34)
    L["sledge"] = U(sum([(box(5.4, .34, .40, .06, 1).t(0, .24, z) + sweep([(2.6, .24, z), (3.2, .38, z), (3.6, .85, z)], .18, 8)).mt("wood") for z in (-.95, .95)], 0) + sum([box(.34, .26, 2.5, .05, 1).t(x, .52, 0).mt("woodd") for x in (-2.0, -.6, .8, 2.2)], 0) + cyl(.10, 2.2, n=8).rx(PI / 2).t(2.9, .55, -1.1).mt("woodd"), 34)
    L["saw"] = U(box(6.4, 1.0, .10, .02, 1).mt("cu") + cyl(.14, 1.9, .03, 10).t(-3.2, -.5, 0).mt("wood") + cyl(.14, 1.9, .03, 10).t(3.2, -.5, 0).mt("wood"), 34)
    L["jar"] = U(lathe([(0, 0), (.22, .02), (.44, .35), (.50, .70), (.40, 1.05), (.24, 1.22), (.30, 1.36), (.24, 1.36), (.18, 1.22), (0, 1.0)], 26).mt("pot"), 45)
    hl = []
    for x in np.linspace(-9, 9, 13): k = abs(x) / 9; w_ = 2.6 * (1 - k ** 2.6) + .10; y = .25 + 2.6 * k ** 3; hl.append((x, w_, y))
    V = []; F = []
    for x, w_, y in hl: V += [(x, y + 1.5, -w_), (x, y + .35, -w_ * .8), (x, y - .15, 0), (x, y + .35, w_ * .8), (x, y + 1.5, w_), (x, y + 1.15, w_ * .82), (x, y + .75, 0), (x, y + 1.15, -w_ * .82)]
    for k in range(12):
        for j in range(8): j2 = (j + 1) % 8; o = 8 * k; F += [(o + j, o + 8 + j, o + 8 + j2), (o + j, o + 8 + j2, o + j2)]
    L["boat"] = U(fixw(G(V, F)).mt("wood") + cyl(.13, 9.5, .02, 10).t(-1.2, 1.0, 0).mt("woodd") + sweep([(-5.2, 8.6, .15), (-3, 9.0, .15), (-1.2, 9.2, .15), (1.0, 9.3, .15), (3.0, 9.6, .15)], [.10, .34, .40, .34, .10], 12).mt("linen"), 38); L["oar"] = U(cyl(.07, 5, n=8).mt("woodd") + box(.5, 1.5, .08, .03, 1).t(0, -.4, 0).mt("woodd"), 40)
    L["hut"] = U(box(8, 5, 7).t(0, 2.5, 0).mt("mudb") + box(8.6, .5, 7.6).t(0, 5.1, 0).mt("mudb") + box(1.8, 3.2, .3).t(-1.2, 1.6, 3.45).mt("void") + box(1.1, .9, .3).t(2.2, 3.4, 3.45).mt("void") + sum([cyl(.13, 1.0, n=8).rx(PI / 2).t(x, 4.5, 3.3).mt("woodd") for x in (-3, -1.5, 0, 1.5, 3)], 0), 30)
    L["oven"] = U(lathe([(0, 0), (1.7, 0), (1.65, .9), (1.3, 1.9), (.75, 2.6), (.5, 2.7), (.5, 2.4), (0, 2.4)], 30).mt("mudb") + box(1.0, .9, .5).t(0, .5, 1.45).mt("void"), 40); L["ovfire"] = U(box(.8, .6, .3).mt("spark"), 40)
    L["loaf"] = U(lathe([(0, 0), (.50, .02), (.56, .20), (.40, .62), (.18, .95), (0, 1.02)], 24).mt("bread"), 50); L["loafs"] = U(ball(.5, 22, 12).sc(1.25, .55, .85).t(0, .25, 0).mt("bread") + sum([box(.09, .05, .7, .02, 1).ry(.5).t(x, .52 - abs(x) * .12, 0).mt("bread2") for x in (-.3, 0, .3)], 0), 50); L["table"] = U(box(6.4, .26, 2.4, .05, 1).t(0, 2.0, 0).mt("wood") + sum([box(.26, 1.9, .26).t(x, .95, z).mt("woodd") for x in (-2.8, 2.8) for z in (-.9, .9)], 0), 34)
    L["ttomb"] = U(box(5, 2.4, 4).t(0, 1.2, 0).mt("mudb") + lathe([(0, 1.7), (.6, 1.6), (1.2, 1.2), (1.6, .6), (1.7, 0), (0, 0)][::-1], 26).t(0, 2.4, 0).mt("mudb") + box(1.2, 1.8, .3).t(0, .9, 1.95).mt("void"), 34)
    # ramps : straight, zigzag on one face, round the outside. height of the work = 14 courses
    k_ = 14; hh = dh * k_; bw = BASE * (1 - k_ / NC); L["rampS"] = U(hull([(-5, 0, 50), (5, 0, 50), (-5, 0, 118), (5, 0, 118), (-4, hh, bw / 2), (4, hh, bw / 2), (-4, 0, bw / 2), (4, 0, bw / 2)]).mt("rampm"), 30); face = lambda y: BASE / 2 * (1 - y / HT)
    def leg(p, q, w_=5.0, side=(0, 0, 1)): p, q, s_ = np.array(p, float), np.array(q, float), np.array(side, float) * w_; return hull([tuple(p), tuple(q), tuple(p + s_), tuple(q + s_), tuple(p - (0, 3.2, 0)), tuple(q - (0, 3.2, 0)), tuple(p + s_ - (0, 3.2, 0)), tuple(q + s_ - (0, 3.2, 0))]).mt("rampm")
    g = 0; ys = [0, 7.5, 15, 22.5, hh]; sx = 1
    for a, b in zip(ys, ys[1:]): z = face((a + b) / 2) - 1.2; w_ = min(face(b) - 4, 26); g = leg((-sx * w_, a, z), (sx * w_, b, z), 5.6) + g; sx = -sx
    L["rampZ"] = U(g, 30); g = 0; y = 0.0; cs = [(1, 1), (1, -1), (-1, -1), (-1, 1)]
    for i in range(6):
        y2 = min(hh, y + hh / 6); a, b = cs[i % 4], cs[(i + 1) % 4]; r0, r1 = face(y) + 1.5, face(y2) + 1.5; p = (a[0] * r0, y, a[1] * r0); q_ = (b[0] * r1, y2, b[1] * r1); sd = ((1, 0, 0), (0, 0, -1), (-1, 0, 0), (0, 0, 1))[i % 4]; g = leg(p, q_, 5.4, sd) + box(7, 3.2, 7).t(q_[0] + sd[0] * 1.5, y2 - 1.6, q_[2] + sd[2] * 1.5).mt("rampm") + g; y = y2
    L["rampR"] = U(g, 30)
    # ---- inside
    L["tunnel"] = U(box(4.4, .5, 60).t(0, -.25, 0).mt("lime") + box(4.4, .5, 60).t(0, 3.95, 0).mt("lime") + box(.5, 4.4, 60).t(-2.2, 1.85, 0).mt("lime") + box(.5, 4.4, 60).t(2.2, 1.85, 0).mt("lime"), 30); g = box(8, .6, 90).t(0, -.3, 0).mt("lime")
    for s in (-1, 1):
        g = g + box(1.4, 1.6, 90).t(s * 3.3, .8, 0).mt("lime"); x = 4.0; y = 1.6
        for i in range(8): h_ = 5.0 if i == 0 else 2.35; g = g + box(2, h_, 90).t(s * (x + 1), y + h_ / 2, 0).mt("lime"); y += h_; x -= .40
        g = g + box(.16, .16, 90).t(s * 2.7, 2.9, 0).mt("woodd") + sum([box(.14, 1.4, .14).t(s * 2.7, 2.3, z).mt("woodd") for z in range(-42, 45, 7)], 0)
    g = g + box(3.6, .8, 90).t(0, y + .4, 0).mt("lime") + sum([box(5.0, .10, .24).t(0, .04, z).mt("woodd") for z in np.arange(-44, 45, 1.6)], 0) + sum([cyl(.16, .5, .05, 12).t(s * 3.3, 1.6, z).mt("dark") + ball(.26, 14, 9).t(s * 3.3, 2.2, z).mt("lampy") for s in (-1, 1) for z in range(-40, 42, 10)], 0); L["gallery"] = U(g, 30)
    L["kroom"] = U(box(26, .6, 16).t(0, -.3, 0).mt("granite") + box(26, 14, .6).t(0, 7, -8).mt("granite") + box(.6, 14, 16).t(-13, 7, 0).mt("granite") + box(.6, 14, 16).t(13, 7, 0).mt("granite") + sum([box(2.7, .8, 16, .05, 1).t(-11.6 + 2.9 * i, 14.2, 0).mt("granite") for i in range(9)], 0) + box(2.4, 2.6, .8).t(8.6, 1.3, -7.9).mt("void"), 30)
    a = lambda *q: box(*q, .06, 1).mt("blockg"); L["sark"] = U(a(6.4, .5, 3.0).t(0, .25, 0) + a(6.4, 2.6, .42).t(0, 1.4, 1.3) + a(6.4, 2.6, .42).t(0, 1.4, -1.3) + a(.42, 2.6, 2.4).t(-3.0, 1.4, 0) + a(.42, 2.6, 2.4).t(3.0, 1.4, 0), 34)
    L["rroom"] = U(box(26, .6, 9).t(0, -.3, 0).mt("granite") + box(26, 7.6, .6).t(0, 3.8, -3).mt("lime") + box(.6, 7.6, 9).t(-13, 3.8, 0).mt("lime") + box(.6, 7.6, 9).t(13, 3.8, 0).mt("lime") + sum([box(2.7, .8, 9, .05, 1).t(-11.6 + 2.9 * i, 7.8, 0).mt("granite") for i in range(9)], 0), 30); L["paint"] = U(box(4.2, 1.7, .04).mt("pbt"), 34)
    # ---- ufo
    L["ufo"] = U(lathe([(0, -.9), (1.6, -.85), (2.4, -.6), (4.8, -.15), (5.2, .05), (4.8, .25), (2.6, .75), (2.0, 1.0), (0, 1.0)], 64).mt("saur") + torus(5.0, .16, 64, 8).t(0, .05, 0).mt("saur2") + torus(2.15, .16, 48, 8).t(0, .95, 0).mt("saur2") + lathe([(0, -1.15), (1.1, -1.1), (1.5, -.85), (0, -.8)], 40).mt("lightU"), 40); L["ulamp"] = U(ball(.27, 16, 10).mt("lightU"), 60); L["udome"] = U(dome(1.95, 40, 12, 1.05).t(0, 1.0, 0).mt("gldome"), 60, False); L["udome2"] = U(dome(1.95, 40, 12, 1.05).t(0, 1.0, 0).mt("tealc"), 60)
    # ---- small things
    L["book"] = U(box(2.3, 3.1, .5, .05, 1).mt("bookm") + box(2.2, 2.95, .40).t(.09, 0, 0).mt("cakew"), 34); L["papyr"] = U(box(2.1, 3.1, .06, .01, 1).mt("diam") + cyl(.17, 2.3, .02, 16).rz(PI / 2).t(1.15, 1.55, 0).mt("papy") + cyl(.17, 2.3, .02, 16).rz(PI / 2).t(1.15, -1.55, 0).mt("papy"), 40); L["patent"] = U(box(2.3, 3.2, .05, .01, 1).mt("patm"), 34); L["calp"] = U(box(2.0, 2.2, .20, .05, 1).mt("calm"), 34); L["hire"] = U(box(2.6, 1.8, .12, .03, 1).mt("hirem") + cyl(.09, 2.6, .02, 10).t(0, -3.2, -.05).mt("wood"), 36); L["did"] = U(box(2.6, 1.1, .12, .03, 1).mt("didm") + cyl(.08, 2.0, .02, 10).t(0, -2.4, -.05).mt("wood"), 36)
    L["brush"] = U(cyl(.05, .9, n=8, r2=.03).mt("woodd") + cyl(.05, .2, n=8, r2=.01).rx(PI).mt("redp"), 40); L["blade"] = U(extrude([(-1.1, -.55), (1.1, -.55), (1.1, -.35), (.95, -.35), (.95, .35), (1.1, .35), (1.1, .55), (-1.1, .55), (-1.1, .35), (-.95, .35), (-.95, -.35), (-1.1, -.35)], .05).mt("blade") + box(1.3, .14, .07).mt("void"), 30)
    L["cpyr"] = U(smooth(3.4, 2.4, "card_"), 30); L["cpyro"] = U(sum([sweep([(x * 1.7, 0, z * 1.7), (0, 2.4, 0)], .06, 6).mt("woodd") for x in (-1, 1) for z in (-1, 1)] + [sweep([(-1.7, 0, z * 1.7), (1.7, 0, z * 1.7)], .06, 6).mt("woodd") for z in (-1, 1)] + [sweep([(x * 1.7, 0, -1.7), (x * 1.7, 0, 1.7)], .06, 6).mt("woodd") for x in (-1, 1)], 0), 45)
    L["plug"] = U(box(.7, .8, .5, .12, 2).mt("white") + sum([cyl(.07, .5, .02, 10).t(x, .38, 0).mt("steel") for x in (-.17, .17)], 0), 40); L["lampg"] = U(ball(.62, 26, 16).t(0, 1.0, 0).mt("gldome"), 60, False); L["lampb"] = U(cyl(.28, .5, .04, 18).mt("steel") + sweep([(-.14, .5, 0), (-.18, 1.0, 0), (0, .85, 0), (.18, 1.0, 0), (.14, .5, 0)], .03, 6).mt("orange"), 45); L["lampn"] = U(cyl(1.2, .3, .08, 30).mt("dark") + cyl(.12, 1.4, n=10).t(0, .2, 0).mt("dark"), 40)
    L["cake"] = U(cyl(1.5, .8, .12, 40).mt("cake") + cyl(1.0, .7, .12, 36).t(0, .8, 0).mt("cakew") + torus(1.45, .11, 40, 8).t(0, .8, 0).mt("cakew") + torus(.98, .09, 36, 8).t(0, 1.5, 0).mt("cake"), 45); L["n70"] = None
    seg = {7: "abc", 0: "abcdef"}; sp = dict(a=((-.3, 1), (.3, 1)), b=((.3, 1), (.3, .5)), c=((.3, .5), (.3, 0)), d=((-.3, 0), (.3, 0)), e=((-.3, 0), (-.3, .5)), f=((-.3, .5), (-.3, 1)))
    L["n70"] = U(sum([sweep([(p[0] + dx, p[1], 0), (q[0] + dx, q[1], 0)], .11, 8).mt("red") for n_, dx in ((7, -.5), (0, .5)) for s_ in seg[n_] for p, q in (sp[s_],)], 0), 50)
    L["glassm"] = U(torus(.55, .09, 34, 10).rx(PI / 2).mt("gold") + cyl(.53, .04, n=30).rx(PI / 2).mt("gldome") + cyl(.09, 1.1, .02, 12).t(0, -1.68, 0).mt("woodd"), 45); L["torch"] = U(cyl(.10, 1.5, .02, 10, r2=.15).mt("woodd") + cyl(.2, .3, .03, 12).t(0, 1.4, 0).mt("dark"), 40); L["flash"] = U(cyl(.16, .8, .03, 16).rx(PI / 2).mt("red") + cyl(.24, .3, .04, 18).rx(PI / 2).t(0, 0, .75).mt("steel") + cyl(.20, .33, .02, 18).rx(PI / 2).t(0, 0, .75).mt("lampy"), 40); L["sack"] = U(lathe([(0, 0), (.8, .05), (1.05, .6), (.85, 1.3), (.35, 1.75), (.5, 2.1), (0, 2.05)], 24).mt("linen2"), 45)
    L["mug"] = U(cyl(.24, .5, .04, 18).mt("pot") + torus(.15, .05, 14, 6).rx(PI / 2).t(.28, .25, 0).mt("pot"), 45); L["det"] = U(box(5, 3.4, 2.6, .15, 2).mt("steel") + box(4.4, 2.7, .1).t(0, 0, 1.32).mt("big") + sum([box(.5, .7, 2.4).t(x, -2, 0).mt("dark") for x in (-1.8, 1.8)], 0), 36); L["muon"] = U(sweep([(0, 0, 0), (0, 1, 0)], .16, 6).mt("muon"), 60)
    L["clothc"] = U(box(8.2, 6.8, 5.2, .9, 4).t(0, 3.4, 0).mt("cloth") + sum([sweep([(x, 6.2, 2.7), (x + .15, 3, 2.75), (x - .1, .1, 2.95)], .22, 8).mt("cloth") for x in np.linspace(-3.6, 3.6, 7)], 0), 45); L["tdoor"] = U(box(7, 11, 1.2).t(0, 5.5, -.7).mt("lime") + box(4.6, 9.2, .3).t(0, 4.6, 0).mt("void") + box(1.2, 11, 2.0).t(-3.4, 5.5, 0).mt("lime") + box(1.2, 11, 2.0).t(3.4, 5.5, 0).mt("lime") + box(9.4, 1.7, 2.4).t(0, 11.6, 0).mt("lime") + cyl(.7, .3, .05, 30).rx(PI / 2).t(0, 11.6, 1.2).mt("gold"), 32); L["slab"] = U(box(4.8, 9.4, .8, .1, 1).t(0, 4.7, 0).mt("block"), 32)
    L["q"] = U(sweep(round_path([(-.62, .75, 0), (-.62, 1.35, 0), (.62, 1.35, 0), (.62, .55, 0), (0, .20, 0), (0, -.35, 0)], .5, 6), .20, 12).mt("yellow") + ball(.26, 18, 12).t(0, -.95, 0).mt("yellow"), 55); L["tick"] = U(sweep([(-.42, .02, 0), (-.12, -.32, 0), (.48, .42, 0)], .12, 10).mt("green"), 50); L["wclock"] = U(cyl(1.0, .24, .08, 44).rx(PI / 2).mt("woodd") + cyl(.88, .28, .02, 40).rx(PI / 2).mt("cakew") + sum([box(.06, .16, .03).t(0, .74, 0).rz(i * PI / 6).t(0, 0, .29).mt("ink") for i in range(12)], 0), 40); L["whand"] = U(box(.08, .72, .04, .01, 1).t(0, .30, .32).mt("red") + cyl(.10, .05, n=14).rx(PI / 2).t(0, 0, .30).mt("ink"), 40); L["whandh"] = U(box(.10, .48, .04, .01, 1).t(0, .18, .30).mt("ink"), 40); L["hardh"] = U(dome(.98, 34, 10, .78).mt("yellow") + torus(1.0, .07, 34, 8).mt("yellow") + box(.22, .1, 1.7, .04, 1).t(0, .74, 0).mt("yellow"), 45); L["trophy"] = U(lathe([(0, 0), (.42, 0), (.40, .16), (.12, .28), (.10, .55), (.45, .85), (.56, 1.35), (.48, 1.35), (0, .75)], 28).mt("gold") + torus(.26, .06, 18, 6).rx(PI / 2).t(-.55, 1.1, 0).mt("gold") + torus(.26, .06, 18, 6).rx(PI / 2).t(.55, 1.1, 0).mt("gold"), 45); L["trophb"] = [U(g_, 45) for g_ in (lathe([(0, 0), (.42, 0), (.40, .16), (.12, .28), (.10, .55), (0, .55)], 24).mt("gold"), lathe([(0, .55), (.10, .55), (.45, .85), (.56, 1.35), (.48, 1.35), (0, .75)], 24).mt("gold"))]; L["scroll"] = U(cyl(.16, 1.5, .02, 14).rz(PI / 2).t(.75, 0, 0).mt("papy") + torus(.17, .04, 14, 6).rz(PI / 2).mt("red"), 45)
    g3.upload_mats(); Wd.L = L; Wd.goat = mkgoat(); Wd.A = Alien(); Wd.E = [Folk(1, dict()), Folk(2, dict(skin="skinE2", pants="skinE2", glove="skinE2", boot="skinE2")), Folk(3, dict(), "bald"), Folk(4, dict(suit="linen2"), "wrap")]; Wd.K = Folk(5, dict(suit="linen"), "king"); Wd.DOC = Folk(6, dict(skin="skin", glove="skin", pants="pants", boot="boot", suit="coat", scarf="tealc"), "doc"); Wd.EXP = Folk(7, dict(skin="skin", glove="skin", pants="kh2", boot="boot", suit="kh", scarf="red"), "old"); Wd.MAN = Folk(10, dict(skin="skin", glove="skin", pants="pants", boot="boot", suit="tealc", scarf="linen2"), "man"); Wd.MUM = Folk(11, dict(skin="band", glove="band", pants="band", boot="band", suit="band", scarf="band2", suit2="band2", cheek="band"), "mummy"); Wd.HAT = Folk(12, dict(skin="skinE", glove="skinE", pants="kh2", boot="boot", suit="kh", scarf="linen2"), "hat")
def mkgoat():
    src = open("/home/claude/kb/tbm/props.py").read(); a = src.index("class Goat:"); b = src.index("def mole("); ns = dict(globals()); exec(src[a:b], ns); return ns["Goat"]()
def wide_hat(m, band):
    return lathe([(0, .62), (.42, .62), (.56, .52), (.66, .18), (.70, .12), (1.18, .02), (1.22, .06), (.72, .20), (0, .30)][::-1], 48).mt(m) + torus(.68, .06, 40, 8).t(0, .20, 0).mt(band)
class Folk(RedCap):
    """our own people: same body as Red Cap, other clothes, other heads"""
    def __init__(s, key, sw, head="cloth"):
        sw = {**dict(suit="linen", suit2="linen2", pants="skinE", scarf="linen", badge="linen", glove="skinE", hair="hairE", skin="skinE", boot="skinE", rubber="woodd"), **sw}; old = {k: MI[k] for k in sw}
        for k, v in sw.items(): MI[k] = MI[v] if v in old and v not in sw else old.get(v, MI[v])
        RedCap.__init__(s, 20 + key); s.sw = {k: MI[k] for k in ("suit", "suit2", "pants", "glove", "boot", "skin")}; U = up; s.kind = head; non = U(box(.01, .01, .01), 30); s.gog = non; s.ex = None; egy = head in ("cloth", "bald", "wrap", "king")
        if egy:                                                        # bare chest, a linen kilt, a wide collar
            t_ = lathe([(0, -.12), (.40, -.12), (.47, .10), (.47, .40), (.53, .74), (.52, 1.00), (.44, 1.18), (.30, 1.30), (0, 1.33)], 40).mt("skin"); kl = lathe([(.0, .34), (.50, .34), (.545, .30), (.55, .10), (.60, -.25), (.66, -.62), (.60, -.62), (.45, -.2), (0, -.1)], 40).mt("suit") + torus(.535, .055, 40, 8).t(0, .28, 0).mt("gold" if head == "king" else "rope") + hull([(-.13, .24, .50), (.13, .24, .50), (-.20, -.58, .66), (.20, -.58, .66), (0, .2, .60), (0, -.55, .74)]).mt("suit")
            cl_ = lathe([(.30, 1.32), (.36, 1.32), (.60, 1.12), (.58, 1.06), (.40, 1.20)], 40, loop=True); s.torso = U((t_ + kl + cl_.mt("gold" if head == "king" else ("tealc" if key == 2 else "linen2" if key == 3 else "nemb" if key == 1 else "cloth"))).sc(1, 1, .86), 42); s.scarf = non; s.sw["suit"] = MI["skin"]; s.sw["pants"] = MI["skin"]
        else:                                                          # a plain coat or shirt
            P_ = [(0, -.34 if head == "doc" else -.14), (.56, -.34 if head == "doc" else -.14), (.57, .0), (.54, .40), (.56, .80), (.52, 1.05), (.40, 1.24), (0, 1.32)]; s.torso = U((lathe(P_, 40).mt("suit") + sweep([(0, 1.18, .46), (0, .8, .575), (0, .3, .565), (0, -.1, .59)], .02, 6).mt("suit2") + sum([ball(.045, 10, 7).t(.10, y, .585).mt("dark") for y in (.2, .5, .8)], 0) + (torus(.54, .06, 40, 8).t(0, .12, 0).mt("boot") if head in ("old", "hat") else 0)).sc(1, 1, .86), 42)
            if head == "mummy": s.torso = U(sum([torus(r_, .115, 34, 8).rz(q_).t(0, y, 0).mt("suit" if i % 2 else "suit2") for i, (y, r_, q_) in enumerate(((-.05, .42, .06), (.12, .46, -.08), (.29, .46, .07), (.46, .46, -.05), (.63, .47, .08), (.80, .46, -.07), (.97, .42, .05), (1.13, .34, -.06)))], 0) + lathe([(0, -.1), (.42, -.1), (.46, .5), (.44, 1.0), (.3, 1.25), (0, 1.25)], 30).mt("suit2"), 45); s.scarf = non
        MI.update(old)
        hair = dome(.70, 34, 9).t(0, .02, 0).mt("hairE")
        if head == "cloth": s.cap = U(hair.t(0, -.03, 0) + torus(.70, .07, 40, 8).t(0, .16, 0).mt("linen") + hull([(-.14, .16, -.70), (.14, .16, -.70), (-.2, -.45, -.86), (.12, -.5, -.86), (0, -.4, -.72)]).mt("linen"), 45)
        elif head == "bald": s.cap = U(torus(.69, .05, 40, 8).t(0, .14, 0).mt("linen2"), 45)
        elif head == "wrap": s.cap = U(dome(.735, 40, 10, .92).t(0, .04, 0).mt("linen") + torus(.70, .09, 40, 8).t(0, .10, 0).mt("linen") + hull([(-.5, .1, -.52), (.5, .1, -.52), (-.55, -.75, -.62), (.55, -.75, -.62), (-.4, 0, -.74), (.4, 0, -.74)]).mt("linen"), 45)
        elif head == "king":
            g = 0
            for i in range(7): g = dome(.75 - .001 * i, 40, 10, .95).t(0, .04, 0).mt("gold") if i == 0 else g
            g = g + sum([torus(.735 * math.cos(q), .035, 40, 6).t(0, .04 + .72 * math.sin(q), 0).mt("nemb") for q in (.15, .45, .75, 1.05)], 0)
            for sx in (-1, 1): g = g + hull([(sx * .62, .15, .15), (sx * .74, .1, -.2), (sx * .92, -.85, .22), (sx * .52, -.9, .34), (sx * .95, -.5, -.1)]).mt("gold") + sum([box(.40, .05, .10).t(sx * .74, -.2 - .18 * j, .24 + .03 * j).mt("nemb") for j in range(4)], 0)
            s.cap = U(g + sweep([(0, .28, .70), (0, .52, .82), (0, .60, .70)], .06, 8).mt("gold"), 45); s.ex = U(cyl(.10, .5, .03, 14, r2=.07).rx(PI).t(0, -.60, .62).mt("nemb"), 45)
        elif head == "doc": s.cap = U(dome(.70, 34, 9).t(0, .02, 0).mt("hair") + torus(.705, .04, 40, 8).t(0, .22, 0).mt("dark") + cyl(.22, .06, .02, 24).rx(PI / 2).t(0, .42, .68).mt("chrome"), 45)
        elif head == "old": s.cap = U(wide_hat("kh", "kh2").t(0, .16, 0), 45); s.ex = U(sum([ball(r_, 14, 9).t(x, y, z).mt("greyh") for x, y, z, r_ in ((0, -.62, .42, .26), (-.26, -.52, .42, .22), (.26, -.52, .42, .22), (-.44, -.36, .36, .16), (.44, -.36, .36, .16), (0, -.80, .38, .18))], 0) + sum([sweep([(0, -.20, .66), (sx * .16, -.17, .66), (sx * .30, -.24, .60)], [.05, .07, .02], 8).mt("greyh") for sx in (-1, 1)], 0), 55)
        elif head == "man": s.cap = U(lathe([(.60, -.10), (.70, .0), (.69, .22), (.60, .30)], 36, math.radians(50), math.radians(310), loop=True).mt("hair"), 50); s.ex = U(sum([sweep([(0, -.19, .67), (sx * .15, -.15, .67), (sx * .32, -.22, .60), (sx * .38, -.16, .56)], [.05, .08, .05, .015], 8).mt("hair") for sx in (-1, 1)], 0) + sum([torus(.18, .03, 24, 6).rx(PI / 2).t(sx * .23, .02, .70).mt("dark") for sx in (-1, 1)], 0), 55)
        elif head == "mummy":
            q = random.Random(4); s.cap = U(sum([torus(.672 * math.cos(a) + .005, .035, 40, 6).rx(q.uniform(-.10, .10)).rz(q.uniform(-.2, .2)).t(0, .66 * math.sin(a), 0).mt("band2") for a in (.42, .72, 1.0, -.62, -.95)], 0) + sweep([(.5, .1, -.55), (.7, -.4, -.7), (.6, -.9, -.6)], .06, 6).mt("band"), 50)
        elif head == "hat": s.cap = U(wide_hat("kh2", "ink").t(0, .16, 0), 45)
    def draw(s, S, **k):
        old = {n: MI[n] for n in s.sw}; MI.update(s.sw); RedCap.draw(s, S, **k); MI.update(old); s.ex is not None and S.add(s.ex, s.H, obj=s.k + 26); return s
class Alien:
    """our own little visitor: violet, wide mushroom head, two feelers, silver overall. 3.4 high"""
    k = 7600
    def __init__(s):
        U = up; s.d = [Dyn(60) for _ in range(6)]
        s.body = U(lathe([(0, -.10), (.34, -.10), (.60, .12), (.66, .45), (.52, .85), (.34, 1.10), (.26, 1.22), (0, 1.24)], 40).mt("asuit") + torus(.34, .10, 30, 10).t(0, 1.12, 0).mt("saur2") + cyl(.17, .06, .02, 22).rx(PI / 2).t(0, .62, .60).mt("aglow") + torus(.62, .05, 40, 8).t(0, .28, 0).mt("saur2"), 50)
        s.head = U(lathe([(0, -.52), (.30, -.50), (.56, -.34), (.74, -.10), (.98, .10), (1.06, .30), (.98, .54), (.74, .76), (.40, .90), (0, .95)], 56).mt("ali"), 60); s.spot = U(ball(1, 14, 8).mt("ali2"), 60); s.eye = U(ball(1, 26, 16).mt("aeye"), 60); s.shine = U(ball(1, 12, 8).mt("tooth"), 60); s.lid = U(dome(1, 26, 9).mt("ali2"), 60); s.tip = U(ball(.15, 18, 12).mt("aglow"), 60); s.cheek = U(ball(1, 16, 8).mt("cheek"), 60)
        s.hand = U(ball(.17, 16, 10).mt("ali") + sum([sweep([(0, 0, 0), (.17 * math.sin(a), .20 * math.cos(a), .03), (.24 * math.sin(a), .30 * math.cos(a), .04)], [.07, .06, .055], 8).mt("ali") for a in (-.75, 0, .75)], 0), 60); s.foot = U(ball(.25, 18, 10, .7).sc(1, 1, 1.3).t(0, .14, .10).mt("saur2"), 60)
        ar = lambda r, a0, a1, w=.030: sweep([(r * math.cos(q), r * math.sin(q), 0) for q in np.linspace(a0, a1, 13)], w, 7).mt("eye"); s.smile = U(ar(.24, PI * 1.15, PI * 1.85).t(0, .17, 0), 60); s.smirk = U(sweep([(-.18, -.03, 0), (0, -.06, .02), (.16, .02, .01), (.24, .11, -.02)], .030, 7).mt("eye"), 60); s.sad = U(ar(.17, PI * .2, PI * .8).t(0, -.16, 0), 60); s.mo = U(ball(1, 22, 12).mt("mouth"), 60); s.tong = U(ball(1, 16, 9).mt("tongue"), 60); s.half = U(lathe([(0, -1), (.6, -.8), (.92, -.4), (1, 0), (0, 0)], 26).mt("mouth"), 60); s.brow = U(sweep([(-.17, -.02, 0), (0, .03, .01), (.17, -.02, 0)], .036, 7).mt("eye"), 60); s.drop = U(lathe([(.0, -.10), (.06, -.085), (.095, -.03), (.09, .03), (.05, .10), (.0, .20)], 12).mt("sweat"), 60)
    def draw(s, S, M, t, mood="happy", hands=None, feet=None, look=(0, 0), tilt=0.0, lean=0.0, crouch=0.0, mouth=0.0, sweat=0.0, hat=False, blink=None, droop=0.0, roll=0.0, legs=True, sq=1.0):
        A = lambda m, Q, k, **q: S.add(m, Q, obj=s.k + k, **q); br = math.sin(t * 2.8) * .02; C = M @ T(0, .92 - crouch, 0) @ RX(lean) @ RZ(roll) @ g3S(1 / math.sqrt(sq), sq, 1 / math.sqrt(sq)); Mi = np.linalg.inv(M); A(s.body, C @ g3S(1 + br * .5, 1 + br, 1 + br * .5), 0); s.hp = []
        for i, sx in enumerate((1, -1)):
            if legs: f = feet[i] if feet and feet[i] is not None else (sx * .28, 0, .05); hp = pt(Mi @ C, (sx * .24, .05, 0)); an = np.array([f[0], f[1] + .20, f[2]]); kn = ik(hp, an, .44, .42, (sx * .3, 0, 1)); s.d[i].set(sweep(round_path([hp, kn, an], .15, 5), .115, 10).mt("asuit")); A(s.d[i].id, M, 1); A(s.foot, M @ T(*f) @ RY(sx * .22), 2)
            sh = pt(Mi @ C, (sx * .36, .92, 0)); h = np.asarray(hands[i] if hands and hands[i] is not None else (sx * .82, .95 - crouch + br, .22), float); e = ik(sh, h, .62, .60, (sx * .9, -.6, -.4)); s.d[2 + i].set(sweep(round_path([sh, e, h - unit(h - e) * .1], .18, 5), [.10] * 30 if False else .095, 10).mt("asuit")); A(s.d[2 + i].id, M, 3 + i); up_ = unit(h - e); A(s.hand, M @ frame_to(h - up_ * .02, h + up_), 5 + i); s.hp.append(pt(M, h))
        H_ = C @ T(0, 1.62 + br, .04) @ RY(look[0]) @ RX(look[1]) @ RZ(tilt); s.H = H_; A(s.head, H_, 7); [A(s.spot, H_ @ T(x, y, z) @ g3S(r, r, .05), 7, flags=1) for x, y, z, r in ((.52, .66, .46, .12), (-.60, .56, .50, .16), (-.36, .78, .36, .07))]
        for i, sx in enumerate((1, -1)):
            w_ = .10 * math.sin(t * 5 + i * 1.7); top = (sx * (.62 + .25 * droop) + w_, 1.62 - .75 * droop, .10 + .3 * droop); s.d[4 + i].set(sweep(resamp3([(sx * .30, .80, 0), (sx * .38, 1.25, 0), top], 9), [.075, .07, .065, .06, .055, .05, .05, .05, .05], 9).mt("ali")); not (hat) and (A(s.d[4 + i].id, H_, 8 + i), A(s.tip, H_ @ T(*top), 10 + i))
        bl = ((t + .7) % 3.1 < .12) if blink is None else blink; big = dict(wow=1.14, scared=1.14).get(mood, 1.0); ld = dict(smug=.42, sad=.30, tired=.5).get(mood, 0)
        for sx in (1, -1):
            E = H_ @ T(sx * .40, .16, .735) @ RY(sx * .42) @ RZ(sx * (.34 if mood in ('sad', 'worried', 'scared') else -.16)); A(s.eye, E @ g3S(.235 * big, .305 * big * (.10 if bl else 1), .16), 12)
            if not bl: A(s.shine, E @ T(.07, .13 * big, .15) @ g3S(.060, .075, .03), 13, flags=1); A(s.shine, E @ T(-.06, -.10, .15) @ g3S(.028, .032, .02), 13, flags=1); ld > 0 and A(s.lid, E @ T(0, .31 - .62 * ld, .0) @ g3S(.262, .62 * ld * .55, .19), 14)
            q = dict(scared=(.62, -.35), worried=(.58, -.40), sad=(.52, -.45), wow=(.66, 0), smug=(.50, .16), angry=(.46, .40)).get(mood, (.58, -.05)); A(s.brow, H_ @ T(sx * .40, q[0], .80) @ RY(sx * .42) @ RZ(sx * q[1]), 15); A(s.cheek, H_ @ T(sx * .60, -.12, .60) @ RY(sx * .75) @ g3S(.11, .07, .03), 7, flags=1)
        m = H_ @ T(0, -.20, .68) @ RX(.42)
        if mouth > .06: A(s.mo, m @ g3S(.15 + .04 * mouth, .05 + .15 * mouth, .05), 16); A(s.tong, m @ T(0, -.05 - .07 * mouth, .02) @ g3S(.09, .03 + .04 * mouth, .035), 17)
        elif mood in ("joy", "happy"): A(s.half, m @ T(0, .06, -.01) @ g3S(.25, .21, .075), 16); A(s.tong, m @ T(0, -.08, .02) @ g3S(.13, .045, .045), 17)
        elif mood in ("wow", "scared"): A(s.mo, m @ g3S(.10, .13, .05), 16)
        elif mood in ("sad", "worried"): A(s.sad, m @ T(0, .04, .02), 16)
        elif mood == "smug": A(s.smirk, m @ T(0, .02, .02), 16)
        else: A(s.smile, m @ T(0, 0, .02), 16)
        hat and A(L["hardh"], H_ @ T(0, .50, 0) @ RX(-.10), 18)
        if sweat > 0:
            for i in range(3): f = (t * 1.6 + i * .37) % 1; an = (i - 1) * 1.2 + .4; A(s.drop, H_ @ T((.95 + .5 * f) * math.sin(an), .75 + .55 * f - 1.1 * f * f, .3 + .2 * f) @ g3S(sweat * (1 - f * .5)), 19)
        return s
def resamp3(P, n):  # a smooth curve through three points
    a, b, c = [np.array(p, float) for p in P]; k = 2 * b - (a + c) / 2; return [tuple((1 - u) ** 2 * a + 2 * u * (1 - u) * k + u * u * c) for u in np.linspace(0, 1, n)]
