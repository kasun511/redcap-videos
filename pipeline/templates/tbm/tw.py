# tw.py : the tunnel world. Textures, materials, the giant, rings, earth, street
from world import *
import world, texs, g3, cairo, cv2
from texs import blot, out, surf, wrap, stroke, mix, N as TN
PI = math.pi
g3S = lambda *a: np.diag([*(a if len(a) == 3 else (a[0],) * 3), 1.0])
# ------------------------------------------------------------------ painted textures
def pebbles(im, n, rr, cols, seed, ink=(.24, .14, .10), squash=.72):
    R = random.Random(seed); s = cairo.ImageSurface(cairo.FORMAT_RGB24, TN, TN); b = np.ndarray((TN, TN, 4), "u1", s.get_data()); b[:, :, 2::-1] = im; s.mark_dirty(); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); P = []
    for _ in range(400):
        if len(P) >= n: break
        x, y, r = R.uniform(0, TN), R.uniform(0, TN), rr[0] + (rr[1] - rr[0]) * R.random() ** 2.2
        if any(((x - a + TN / 2) % TN - TN / 2) ** 2 + ((y - b_ + TN / 2) % TN - TN / 2) ** 2 < (r + q) ** 2 * 1.25 for a, b_, q, *_ in P): continue
        P.append((x, y, r, R.uniform(0, 3.14), R.choice(cols), [R.uniform(.80, 1.12) for _ in range(9)]))
    def f(c):
        for x, y, r, an, col, k in P:
            c.save(); c.translate(x, y); c.rotate(an); c.scale(1, squash); pts = [(r * k[i] * math.cos(i * 6.283 / 9), r * k[i] * math.sin(i * 6.283 / 9)) for i in range(9)]; m = lambda a, b_: ((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2); c.move_to(*m(pts[-1], pts[0]))
            for i in range(9): q = m(pts[i], pts[(i + 1) % 9]); c.curve_to(*pts[i], *pts[i], *q)
            c.close_path(); c.restore(); c.set_source_rgb(*col); c.fill_preserve(); c.set_line_width(4.5); c.set_source_rgba(*ink, .85); c.stroke()
            stroke(c, [(x - r * .35, y - r * .30), (x + r * .15, y - r * .38)], max(2.5, r * .13), mix(col, (1, 1, 1), .5), .8)
    wrap(c, f); return out(s)
def cracks(im, n, seed, col, w=5):
    R = random.Random(seed); s = cairo.ImageSurface(cairo.FORMAT_RGB24, TN, TN); b = np.ndarray((TN, TN, 4), "u1", s.get_data()); b[:, :, 2::-1] = im; s.mark_dirty(); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); L = []
    for _ in range(n):
        x, y, a = R.uniform(0, TN), R.uniform(0, TN), R.uniform(0, 6.28); p = [(x, y)]
        for _ in range(R.randint(3, 6)): a += R.uniform(-.8, .8); q = R.uniform(40, 120); x += q * math.cos(a); y += q * math.sin(a); p.append((x, y))
        L.append((p, w * R.uniform(.5, 1.2)))
    def f(c):
        for p, w_ in L: stroke(c, [(a + 4, b_ + 6) for a, b_ in p], w_, mix(col, (1, 1, 1), .75), .35); stroke(c, p, w_, col, .8)
    wrap(c, f); return out(s)
def tex2():
    soil = pebbles(blot((.74, .49, .30), [(.68, .43, .25), (.80, .55, .35), (.64, .40, .24)], 120, (30, 130), 21, .5, 900, 0, 70), 26, (10, 44), [(.72, .62, .52), (.60, .52, .47), (.83, .72, .58), (.55, .42, .36)], 5)
    top = pebbles(blot((.40, .26, .19), [(.34, .21, .15), (.46, .31, .23), (.30, .19, .14)], 120, (24, 90), 22, .55, 1200, 0, 60), 22, (7, 24), [(.60, .52, .46), (.50, .40, .34), (.68, .58, .48)], 6)
    rock = cracks(blot((.56, .59, .67), [(.50, .53, .62), (.63, .66, .73), (.46, .49, .58)], 110, (40, 170), 23, .5, 1600, 0, 90), 26, 7, (.27, .28, .36))
    conc = blot((.86, .86, .85), [(.80, .80, .79), (.92, .92, .91), (.77, .78, .78)], 110, (20, 110), 24, .4, 3200, 0, 40)
    mud = blot((.44, .28, .19), [(.38, .23, .15), (.51, .34, .23), (.34, .21, .14)], 90, (30, 140), 25, .55, 300, 0, 170)
    return dict(soil=soil, top=top, rockw=rock, conc=conc, mudt=mud)
EI = (.30, .17, .12)      # brown ink for earth
def setup2(w=1080, h=1920, ss=2, sm=2048):
    if MI: return
    world.setup(w, h, ss, sm); X = {k: tex(k, v) for k, v in tex2().items()}; W1 = (1, 1, 1); G0 = g3._tx
    mat("soil", W1, tex=X["soil"], tscale=.085, line=1, lcol=EI, wob=.05); mat("soilin", (.80, .76, .74), tex=X["soil"], tscale=.085, line=1, lcol=EI, wob=.05); mat("top", W1, tex=X["top"], tscale=.12, line=1, lcol=EI); mat("rockw", W1, tex=X["rockw"], tscale=.085, line=1, lcol=(.20, .20, .28), wob=.05); mat("rockin", (.80, .80, .84), tex=X["rockw"], tscale=.085, line=1, lcol=(.20, .20, .28)); mat("deep", (.80, .74, .74), tex=X["soil"], tscale=.07, line=1, lcol=EI)
    mat("mud", W1, tex=X["mudt"], tscale=.20, spec=.93, line=2, lcol=(.24, .12, .08), wob=.05); mat("mudl", (1.12, 1.08, 1.04), tex=X["mudt"], tscale=.20, spec=.93, line=2, lcol=(.24, .12, .08)); mat("mudb", W1, tex=X["mudt"], tscale=.12, line=1, lcol=EI, spec=.94); mat("rock", W1, tex=X["rockw"], tscale=.22, line=2, lcol=(.16, .15, .22), wob=.05); mat("clod", W1, tex=X["soil"], tscale=.16, line=2, lcol=EI)
    mat("conc", W1, tex=X["conc"], tscale=.22, line=2, wob=.04); mat("conc2", (.80, .81, .84), tex=X["conc"], tscale=.22, line=2); mat("concb", (.94, .94, .95), tex=X["conc"], tscale=.14, line=1, lcol=(.30, .30, .36)); mat("wetc", (.70, .71, .74), tex=X["conc"], tscale=.20, spec=.93, line=2, lcol=(.25, .25, .31)); mat("pocket", (.36, .37, .42), line=1)
    mat("wh1", (.13, .43, .86), tex=G0["metal"], tscale=.30, spec=.955, rim=.25); mat("wh2", (.95, .95, .93), tex=G0["metal"], tscale=.30, spec=.955); mat("whd", (.13, .19, .34), spec=.94); mat("skinw", (.95, .95, .92), tex=G0["metal"], tscale=.22, spec=.96, rim=.15); mat("skinb", (.14, .46, .88), tex=G0["metal"], tscale=.22, spec=.96, rim=.2); mat("skini", (.62, .67, .76), tex=G0["metal"], tscale=.22, spec=.95); mat("cutm", (.97, .42, .18), tex=G0["metal"], tscale=.5, line=2)
    mat("tooth_y", (.99, .76, .16), tex=G0["metal"], tscale=.6, spec=.95); mat("motor", (.98, .56, .14), spec=.95, rim=.15); mat("fin", (.84, .42, .08), spec=.95); mat("gray", (.52, .55, .62), tex=G0["metal"], tscale=.4, spec=.95); mat("deck", (.44, .47, .54), tex=G0["metal"], tscale=.4); mat("rail", (.99, .78, .18)); mat("belt", (.20, .20, .25), line=2); mat("lampw", (1, .97, .82), kind=2, line=2); mat("lampr2", (1, .28, .20), kind=2, line=2); mat("laser", (.35, 1.0, .45), kind=2, line=0, cast=0); mat("laserg", (.45, 1.0, .55), kind=2, line=0, alpha=.28, cast=0)
    mat("riverw", (.33, .70, .93), kind=2, line=1, lcol=(.08, .25, .50)); mat("riverf", (.36, .72, .94), kind=2, alpha=.62, line=1, lcol=(.08, .25, .50), cast=0); mat("bed", (.86, .76, .52), tex=X["soil"], tscale=.12, line=1, lcol=EI)
    mat("bus", (.86, .14, .13), spec=.955, rim=.2); mat("pinkm", (.96, .62, .62), spec=.95); mat("eleph", (.60, .64, .72), tex=G0["cast"], tscale=.25, shade=1.05); mat("eleph2", (.93, .62, .62)); mat("ivory", (.98, .95, .86)); mat("snail1", (.93, .80, .50)); mat("snail2", (.86, .46, .26), spec=.95); mat("mole", (.36, .31, .36), shade=1.1); mat("stone", (.70, .71, .74), tex=X["conc"], tscale=.3); mat("worm", (.98, .82, .72), spec=.95, shade=1.05); mat("shell", (.93, .88, .76), spec=.95); mat("ship", W1, tex=G0["wood"], tscale=.18, line=2); mat("cream", (.98, .93, .80)); mat("ply", (.88, .66, .40), tex=G0["wood"], tscale=.3)
    mat("metrob", (.93, .94, .96), spec=.96, rim=.2); mat("metror", (.86, .18, .22), spec=.95); mat("carw", (.80, .83, .87), spec=.96); mat("winl", (.80, .93, 1.0), kind=2, line=2, rim=.15); mat("warm", (1.0, .90, .62), kind=2, line=2); mat("black", (.10, .10, .13), line=2); mat("dirtp", (.62, .43, .29), line=2, lcol=EI, cast=0, recv=0); mat("dustp", (.82, .70, .56), line=2, lcol=(.45, .32, .24), cast=0, recv=0); mat("arrowd", (.55, .30, .14), kind=2, line=2, rim=.2, lcol=(.24, .12, .05), cast=0); mat("dustg", (.72, .74, .80), line=2, lcol=(.32, .33, .42), cast=0, recv=0); mat("arrowg2", (.38, .88, .46), kind=2, line=2, rim=.2, lcol=(.05, .28, .12), cast=0); mat("sky2", (.55, .80, .95), kind=2, line=0); mat("nightc", (.10, .13, .28), kind=2, line=0); mat("sunm", (1, .85, .25), kind=2, line=2, lcol=(.80, .45, .05)); mat("moonm", (.93, .94, .86), kind=2, line=2, lcol=(.45, .48, .60)); mat("screen", (.10, .24, .22), kind=2, line=2); mat("screeng", (.40, 1.0, .55), kind=2, line=0)
    upload_mats()
# ------------------------------------------------------------------ the giant.  local frame: +Y forward, wheel face at y=0, body to -Y
RS, RI, RR0, RR1, RH = 5.0, 4.82, 4.16, 4.62, 5.10; LR = 2.0; TAIL = -11.2
AX = RZ(-PI / 2)                                      # forward = +X ; local z = world z ; local x = down
AZ = RX(PI / 2)                                       # forward = +Z (towards the viewer) ; local z = down
HALF = (PI / 2, 1.5 * PI)
flat = lambda g: g.rx(-PI / 2)                        # shape in x,y -> lies in the wheel plane, thickness along Y
def arc(r, a0, a1, n): return [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(a0, a1, n)]
DISCS = []
def _discs():
    q = []
    for i in range(6):
        for k, r in enumerate((1.75, 2.55, 3.35, 4.10)): q.append((i * PI / 3, r + .13 * i))
    return q + [(PI / 6 + j * PI * 2 / 3, .62) for j in range(3)]
def helix(ro, ri, turns, pitch, th=.07, k=22):
    n = int(turns * k); A = np.arange(n + 1) * TAU / k; Y = A / TAU * pitch; V = []; F = []
    for a, y in zip(A, Y):
        s, c = math.sin(a), math.cos(a); V += [(ri * s, y - th, ri * c), (ro * s, y - th * .6, ro * c), (ro * s, y + th * .6, ro * c), (ri * s, y + th, ri * c)]
    for i in range(n):
        for j in range(3): a, b = i * 4 + j, (i + 1) * 4 + j; F += [(a, a + 1, b + 1), (a, b + 1, b)]
    return G(V, F)
class Giant:
    def __init__(s):
        U = up; s.obj = 700
        # ---- wheel
        pan = {0: 0, 1: 0}; sl = .52
        for i in range(6):
            ph = i * PI / 3; do, di = math.asin(sl / 4.62), math.asin(min(.98, sl / 1.25)); p = arc(4.62, ph - PI / 6 + do, ph + PI / 6 - do, 12) + arc(1.25, ph + PI / 6 - di, ph - PI / 6 + di, 4); pan[i % 2] = extrude(p, .60, .06) + pan[i % 2]
        w = (flat(pan[0]).t(0, -.30, 0).mt("wh1") + flat(pan[1]).t(0, -.30, 0).mt("wh2")).ry(PI / 6); w = w + tube(4.55, 5.06, 1.10, 96, b=.05).t(0, -1.08, 0).mt("wh1") + tube(4.70, 5.075, .16, 96).t(0, -.30, 0).mt("tooth_y")
        w = w + lathe([(0, .16), (.34, .14), (.50, 0), (1.32, 0), (1.38, -.07), (1.38, -.7), (0, -.7)], 48).mt("whd") + lathe([(0, .30), (.22, .27), (.33, .12), (.0, .10)], 28).mt("red")
        for i in range(6): a = i * PI / 3 + PI / 6; w = w + box(.55, .60, 3.5, .05, 1).t(0, -1.35, 2.9).ry(a - PI / 6 + PI / 6).mt("whd")
        s.wheel = U(w, 34)
        sc = 0
        for i in range(6):  # scrapers along the slots
            a = i * PI / 3 + PI / 6
            for sd in (-1, 1):
                for k in range(6): r = 1.75 + k * .53; sc = hull([(sd * (.52 - .20), -.02, r - .20), (sd * (.52 - .20), -.02, r + .20), (sd * (.52 + .24), .02, r - .22), (sd * (.52 + .24), .02, r + .22), (sd * (.52 - .16), .24, r - .19), (sd * (.52 - .16), .24, r + .19), (sd * (.52 + .20), .07, r - .20), (sd * (.52 + .20), .07, r + .20)]).ry(a).mt("tooth_y") + sc
        for i in range(12): a = i * PI / 6 + PI / 12; sc = box(.62, .30, .30, .05, 1).t(0, .05, 4.82).ry(a).mt("tooth_y") + sc
        s.teeth = U(sc, 30)
        hs = 0
        for a, r in _discs(): hs = (box(.62, .10, .62, .03, 1).mt("whd") + box(.10, .22, .60, .03, 1).t(-.36, .05, 0).mt("gray") + box(.10, .22, .60, .03, 1).t(.36, .05, 0).mt("gray")).ry(PI / 2).t(0, .0, r).ry(a) + hs
        s.house = U(hs, 30)
        d = lathe([(0, -.11), (.25, -.11), (.29, -.05), (.42, -.018), (.42, .018), (.29, .05), (.25, .11), (0, .11)], 26).mt("steel")
        for j in range(4): q = j * PI / 2; d = d + cyl(.045, .02, n=8).t(.16 * math.cos(q), .105, .16 * math.sin(q)).mt("dark") + cyl(.045, .02, n=8).rx(PI).t(.16 * math.cos(q), -.105, .16 * math.sin(q)).mt("dark")
        s.disc = U(d, 40)
        # ---- shield, full and cut open
        def shell(a0, a1, n, cutf):
            g = 0
            for y0, y1, m in ((-1.12, -2.9, "skinw"), (-2.9, -4.1, "skinb"), (-4.1, -4.5, "skinw"), (-4.5, -4.9, "tooth_y"), (-4.9, TAIL, "skinw")): t_ = tube(RI, RS, y0 - y1, n, a0, a1).t(0, y1, 0); g = (cut(t_, m, "cutm") if cutf else t_.mt(m)) + g
            return g
        s.shF = U(shell(0, TAU, 96, 0), 34); s.shH = U(shell(*HALF, 48, 1), 34); s.shQ = U(shell(PI / 2, TAU, 72, 1), 34)      # Q: only the upper front quarter is open (X axis view)
        # ---- bulkhead, bearing, motors
        bh = lambda a0, a1, n, c: (cut(tube(0.001, RI, .28, n, a0, a1).t(0, -2.75, 0), "skini", "cutm") if c else cyl(RI, .28, .04, 64).t(0, -2.75, 0).mt("skini"))
        be = lambda a0, a1, n, c: (cut(tube(2.3, 3.0, .85, n, a0, a1, .06).t(0, -2.5, 0), "gray", "cutm") if c else tube(2.3, 3.0, .85, n, b=.06).t(0, -2.5, 0).mt("gray"))
        s.bhF = U(bh(0, TAU, 64, 0) + be(0, TAU, 48, 0)); s.bhH = U(bh(*HALF, 32, 1) + be(*HALF, 24, 1))
        mo = cyl(.44, 1.5, .06, 22).mt("motor") + sum([tube(.44, .50, .07, 22).t(0, .28 + .2 * i, 0).mt("fin") for i in range(6)], 0) + cyl(.30, .30, .04, 16).t(0, 1.5, 0).mt("whd"); mo = mo.rx(PI).t(0, -2.75, 0); s.motor = U(mo, 36); s.motA = [i * TAU / 10 + .31 for i in range(10)]
        # ---- thrust ring and legs
        fl = lambda a0, a1, n, c: (cut(tube(3.95, RI, .40, n, a0, a1, .05).t(0, -4.95, 0), "whd", "cutm") if c else tube(3.95, RI, .40, n, b=.05).t(0, -4.95, 0).mt("whd")); s.flF = U(fl(0, TAU, 72, 0)); s.flH = U(fl(*HALF, 36, 1))
        s.jA = [(i + .5) * TAU / 14 for i in range(14)]; s.jcyl = U((cyl(.27, 2.0, .05, 20).mt("skinb") + tube(.27, .33, .22, 20).mt("tooth_y") + tube(.27, .33, .16, 20).t(0, 1.75, 0).mt("tooth_y")).rx(PI).t(0, -4.95, 4.38), 36); s.jrod = U(cyl(.165, 1.0, .0, 16).rx(PI).mt("chrome"), 36); s.jpad = U((box(1.15, .24, .44, .06, 2).t(0, -.12, 0).mt("rubber") + cyl(.25, .16, .03, 16).mt("gray")), 34)
        # ---- robot arm
        e = tube(2.35, 2.75, .55, 56, b=.05).t(0, -8.0, 0).mt("motor") + sum([box(.5, .5, 2.4, .06, 1).t(0, -7.72, 1.2).ry(q).mt("whd") for q in (0, PI)], 0) + cyl(.55, 2.6, .05, 28).t(0, -8.2, 0).mt("gray"); s.erF = U(e); s.erA = U(box(.62, .46, 1.0, .06, 1).t(0, 0, .5).mt("motor") + box(.40, .32, .6, .04, 1).t(0, 0, 1.2).mt("chrome"), 34)
        vp = tube(3.86, 4.10, 1.3, 14, -.42, .42).t(0, -.65, 0).mt("whd") + sum([cyl(.20, .10, .02, 16).rx(PI / 2).t(0, 0, 4.06).ry(q).t(0, y, 0).mt("red") for q in (-.28, 0, .28) for y in (-.34, .34)], 0); s.erP = U(vp, 34)
        # ---- rings of concrete: 6 pieces + 1 wedge
        s.segA = []; a = 0.0
        for k in range(7): da = math.radians(56 if k < 6 else 24); s.segA.append((a, a + da)); a += da
        def seg(a0, a1, half=False, c="cutm"):
            g = math.radians(.35); t_ = cut(tube(RR0, RR1, LR - .05, max(3, int((a1 - a0) / .10)), a0 + g, a1 - g, .03).t(0, -LR + .025, 0), "conc", "conc2"); m = (a0 + a1) / 2; n = 4 if a1 - a0 > .8 else 2 if a1 - a0 > .3 else 0
            for j in range(n):
                q = a0 + (a1 - a0) * (.16 + .68 * j / max(1, n - 1))
                for y in (-.36, -LR + .36): t_ = t_ + box(.26, .34, .10, .03, 1).t(0, y, RR0 + .005).ry(q).mt("pocket")
            return t_
        s.seg = [U(seg(*q), 34) for q in s.segA]; s.ringF = [U(sum([seg(*q) for q in s.segA], 0).ry(r), 34) for r in (.0, .49)]
        def halfring(rot, lo=HALF[0], hi=HALF[1]):
            g = 0
            for a0, a1 in s.segA:
                for o in (-TAU, 0, TAU):
                    b0, b1 = max(lo, a0 + rot + o), min(hi, a1 + rot + o)
                    if b1 - b0 > .04: g = seg(b0, b1) + g
            return g
        s.ringH = [U(halfring(r), 34) for r in (.0, .49)]; s.segH = [[U(seg(max(HALF[0], a0 + r + o), min(HALF[1], a1 + r + o)), 34) for a0, a1 in s.segA for o in (-TAU, 0, TAU) if min(HALF[1], a1 + r + o) - max(HALF[0], a0 + r + o) > .04] for r in (.0, .49)]
        # ---- long screw, belt
        s.sA, s.sB = V3_(-2.2, -3.55, -1.15), V3_(-12.6, 1.05, -1.15); L = np.linalg.norm(s.sB - s.sA); s.sL = L; s.auger = U(helix(.72, .12, int(L / 1.25), 1.25) .mt("tooth_y") + cyl(.15, L, n=14).mt("steel"), 50); s.scH = U(cut(tube(.78, .92, L - .6, 26, *HALF).t(0, .6, 0), "gray", "cutm") + cut(tube(.92, 1.06, .3, 26, *HALF).t(0, L * .35, 0), "whd", "cutm") + cut(tube(.92, 1.06, .3, 26, *HALF).t(0, L * .72, 0), "whd", "cutm"), 36); s.scF = U((tube(.78, .92, L - .6, 26).t(0, .6, 0)).mt("gray") + tube(.92, 1.06, .3, 26).t(0, L * .35, 0).mt("whd") + tube(.92, 1.06, .3, 26).t(0, L * .72, 0).mt("whd"), 36); s.scM = frame_to(s.sA, s.sB, (0, 0, 1))
        q = random.Random(4); s.lump = [up(G(ico(1).v * np.array([[q.uniform(.75, 1.15)] for _ in range(42)]), ico(1).f).mt("mud"), 60) for _ in range(5)]; s.rocks = [up(hull([unit((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))) * q.uniform(.75, 1.0) for _ in range(11)]).mt("rock"), 25) for _ in range(6)]; s.clods = [up(hull([unit((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))) * q.uniform(.8, 1.0) for _ in range(16)]).mt("clod"), 38) for _ in range(5)]
        s.D = _discs()
    def spin(s, S, W, a=0.0, obj=700, tint=(1, 1, 1), discs=True, teeth=True, roll=None):
        """the wheel. W = machine matrix, a = angle"""
        M = W @ RY(a); S.add(s.wheel, M, obj=obj, tint=tint)
        if teeth: S.add(s.teeth, M, obj=obj, tint=tint)
        if discs:
            S.add(s.house, M, obj=obj, tint=tint)
            for i, (q, r) in enumerate(s.D): S.add(s.disc, M @ RY(q) @ T(0, .06, r) @ RX(PI / 2) @ RY((a if roll is None else roll) * r / .42), obj=obj + 1, tint=tint)
    def body(s, S, W, half=True, jack=.35, motors=True, bulk=True, legs=True, shell=True, obj=720, tint=(1, 1, 1), qv=False):
        A = lambda m, M, o=0: S.add(m, W @ M, obj=obj + o, tint=tint); E = np.eye(4)
        if shell: A(s.shQ if qv else s.shH if half else s.shF, E)
        if bulk: A(s.bhH if half else s.bhF, E, 1)
        if motors:
            for a in s.motA:
                if not half or math.cos(a) < -.12: A(s.motor, T(1.75 * math.sin(a), 0, 1.75 * math.cos(a)), 2)
        if legs:
            A(s.flH if half else s.flF, E, 3)
            for i, a in enumerate(s.jA):
                if half and math.cos(a) > -.05: continue
                j = jack[i] if isinstance(jack, (list, tuple)) else jack; A(s.jcyl, RY(a), 4); A(s.jrod, RY(a) @ T(0, -6.8, 4.38) @ g3S(1, max(.05, j + .12), 1), 5); A(s.jpad, RY(a) @ T(0, -6.95 - j, 4.38), 6)
    def screw(s, S, W2, a=0.0, half=True, flow=0.0, n=9, obj=760, mud=True):
        """W2 = world matrix for section coordinates (x forward, y up)"""
        M = W2 @ s.scM; S.add(s.scH if half else s.scF, M, obj=obj); S.add(s.auger, M @ RY(-a), obj=obj + 1)
        if mud:
            for i in range(int(s.sL / 1.25)):
                y = (i + .5 + (a / TAU) % 1) * 1.25
                if y < s.sL - .1: S.add(s.lump[i % 5], M @ T(-.10, y, -.18) @ RY(i * 1.7) @ g3S(.52, .40, .50), obj=obj + 2, mat="mudl", flags=1)
    def erector(s, S, W, phi, reach=0.0, seg=None, obj=780, y=-8.6):
        """phi = angle of the arm, reach 0..1 out to the ring, seg = index of the piece it holds"""
        S.add(s.erF, W @ T(0, y + 7.72, 0) @ RY(phi), obj=obj); d = -1.55 * (1 - reach); S.add(s.erA, W @ T(0, y, 0) @ RY(phi) @ T(0, 0, 2.55 + d * .55), obj=obj + 1); S.add(s.erP, W @ T(0, y, 0) @ RY(phi) @ T(0, 0, d), obj=obj + 2)
        if seg is not None: a0, a1 = s.segA[seg]; S.add(s.seg[seg], W @ T(0, y + LR / 2, 0) @ RY(phi) @ T(0, 0, d) @ RY(-(a0 + a1) / 2), obj=obj + 3)
def V3_(*a): return np.array(a, float)
# ------------------------------------------------------------------ earth
def wavy(x, y0, amp, k, ph): return y0 + amp * np.sin(x * k + ph) + amp * .5 * np.sin(x * k * 2.3 + ph * 1.7)
def strip(xs, yt, yb, z=0.0, m="soil"):  # a vertical face between two lines
    n = len(xs); V = np.r_[np.c_[xs, yt, np.full(n, z)], np.c_[xs, yb, np.full(n, z)]]; F = []
    for i in range(n - 1): F += [(i, n + i, n + i + 1), (i, n + i + 1, i + 1)]
    return G(V, F).mt(m)
def floorstrip(xs, ys, z0, z1, m): n = len(xs); V = np.r_[np.c_[xs, ys, np.full(n, z0)], np.c_[xs, ys, np.full(n, z1)]]; F = sum([[(i, i + 1, n + i + 1), (i, n + i + 1, n + i)] for i in range(n - 1)], []); return G(V, F).mt(m)
YS = 8.6                                             # street level
