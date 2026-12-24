# ------------------------------------------------------------------ scenes: WHERE OIL AND GAS COME FROM
_w = lambda i, w, n, d: WORD(i, w, n, d)
SC = [("pump", 0.0), ("litre", T0(1) - 0.12), ("back", T0(2) - 0.12), ("bloom", _w(2, "plankton", 1, 4.1) - 0.30), ("snow", T0(3) - 0.12), ("floor", _w(3, "down", 1, 2.9) - 0.16),
      ("bury", T0(4) - 0.12), ("cook", T0(5) - 0.12), ("creep", T0(6) - 0.12), ("caprock", _w(6, "until", 1, 2.9) - 0.10), ("lake", T0(7) - 0.12), ("drill", T0(8) - 0.12), ("tree", T1(8) + 0.42),
      ("tower", T0(9) - 0.12), ("road", _w(9, "goes", 1, 8.2) - 0.12), ("drive", T0(10) - 0.12), ("pipe", T0(11) - 0.12), ("stink", _w(11, "it", 1, 3.9) - 0.14), ("swamp", T0(12) - 0.12),
      ("grid", _w(12, "gas", 1, 3.9) - 0.12), ("phone", _w(12, "so", 1, 7.0) - 0.12), ("wait", T0(13) - 0.12), ("burn", _w(13, "your", 1, 3.6) - 0.12), ("sunlight", T0(14) - 0.12)]
S0 = {n: s for n, s in SC}
def L(name, i, w, n=1, d=0.0): return WORD(i, w, n, d) - S0[name]                    # a word's time, measured inside its scene
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


def cam(c, x, y, zoom, rot=0.0):
    c.translate(W / 2, H / 2); c.rotate(rot); SS(c, zoom); c.translate(-x, -y)


def keys(lt, ks):
    """Camera path: [(time, x, y, zoom, rot)...], eased between keys."""
    if lt <= ks[0][0]: return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if lt <= b[0]: u = eio((lt - a[0]) / (b[0] - a[0])); return tuple(lerp(p, q, u) for p, q in zip(a[1:], b[1:]))
    return ks[-1][1:]


def shake(t, k): return (math.sin(t * 61) * 9 * k + math.sin(t * 37) * 5 * k, math.cos(t * 53) * 9 * k)


def prop(c, name, w, h, fn, x, y, s=1.0, a=1.0, ss=1.0):
    """Blit a cached prop with its foot (bottom centre) at x, y."""
    c.save(); c.translate(x, y); SS(c, s); blit(c, layer(name, w, h, fn, ss), -w / 2, -h, a); c.restore()


def P_fern(c, x, y, s, seed=1, col=FERN, a=1.0): prop(c, f"fern{seed}{col}", 560, 330, lambda q: fern(q, 280, 322, 1.25, col, seed), x, y, s, a, 1.7)
def P_cycad(c, x, y, s, seed=1, col=(0.26, 0.50, 0.28), a=1.0): prop(c, f"cyc{seed}{col}", 640, 640, lambda q: cycad(q, 320, 630, 1.0, col, seed, 0.25 * (-1) ** seed), x, y, s, a)
def P_con(c, x, y, s, seed=1, col=(0.18, 0.38, 0.30), snow=0.0, a=1.0): prop(c, f"con{seed}{col}{snow}", 380, 640, lambda q: conifer(q, 190, 636, 1.0, col, snow, seed), x, y, s, a)
def P_tree(c, x, y, s, seed=1, col=(0.30, 0.56, 0.30), a=1.0): prop(c, f"bl{seed}{col}", 560, 640, lambda q: broadleaf(q, 280, 636, 1.0, col, seed), x, y, s, a)


def fore(c, t, col, dx=0.0, n=7, s=1.5, y=H + 70, a=1.0, seed=1):
    """Two rows of foreground leaves in SCREEN space, so the bottom of a tall frame is never bare."""
    if a <= 0: return
    for row, (cc, sc, yy) in enumerate(((mix(col, WHITE, 0.10), 0.86, -120), (mix(col, INK, 0.28), 1.12, 0))):
        for k in range(n):
            x = (k * (W + 420) / n + 90 * row + dx * (0.7 + 0.5 * row)) % (W + 420) - 210; c.save(); c.translate(x, y + yy + (1 - back(a)) * 420); c.rotate(0.035 * math.sin(t * 1.5 + k * 1.3 + row)); P_fern(c, 0, 0, s * sc, 1 + (k + seed) % 3, cc); c.restore()


def cretsky(c, t, top=(0.10, 0.46, 0.80), mid=(0.46, 0.80, 0.92), bot=(1.0, 0.92, 0.66)):
    sky3(c, top, mid, bot, 1500); glow(c, 800, 560, 560, (1.0, 0.92, 0.62), 0.75); ell(c, 800, 560, 92, 92, (1.0, 0.96, 0.80), 0.95)
    for k in range(4): cloudp(c, (k * 420 + t * (9 + 3 * k)) % 1700 - 300, 470 + 130 * (k % 3), 0.8 + 0.25 * (k % 2), WHITE, 0.62, k + 2)


def oneface(c, ang, x, y, s, a=1.0): pass


def dgrad(c, y0, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgb(p, *k) for p, k in stops]; c.set_source(g)


def beams(c, t, n=6, a=0.10, col=(1.0, 1.0, 0.82), y1=1900, spread=190, x0=60, sway=26):
    for k in range(n): x = x0 + k * spread + sway * math.sin(t * 0.5 + k * 1.3); poly(c, [(x, -60), (x + 90, -60), (x - 60 + 40 * math.sin(k), y1), (x - 300 + 40 * math.sin(k), y1)], col, a * (0.7 + 0.3 * math.sin(t * 0.9 + k * 2)))


def yard(c, t, warm=0.0):
    """Petrol station: sky, sun, canopy, far town."""
    sky3(c, mix((0.05, 0.44, 0.72), (0.34, 0.22, 0.52), warm), mix((0.42, 0.80, 0.86), (0.96, 0.52, 0.42), warm), mix((1.0, 0.88, 0.60), (1.0, 0.78, 0.44), warm), 1500); glow(c, 860, 800, 620, (1.0, 0.92, 0.62), 0.62)
    for k in range(4): cloudp(c, (k * 430 + t * 14) % 1700 - 300, 420 + 120 * (k % 3), 0.95, WHITE, 0.66, k + 1)


# ================================================================== 0  STUFFING A DINOSAUR IN THE TANK   (setup A)
def canopy(c, y=560):
    for px in (820, 1720): rect(c, px, y + 90, 46, 900, (0.80, 0.83, 0.88)); rect(c, px + 30, y + 90, 16, 900, (0.60, 0.64, 0.72))
    rect(c, 470, y, 1900, 104, WHITE); [poly(c, [(470 + k * 120, y), (530 + k * 120, y), (490 + k * 120, y + 104), (430 + k * 120, y + 104)], (0.88, 0.22, 0.20)) for k in range(17)]; rect(c, 440, y + 104, 1930, 18, (0.52, 0.56, 0.64)); [ell(c, 640 + k * 300, y + 124, 60, 9, (1.0, 0.97, 0.80)) for k in range(6)]


def s_pump(c, t, lt, d):
    POP = L("pump", 0, "not", 1, 0.8) + 0.06; GY = 1500; pop = clamp((lt - POP) / 0.78); shove = max(0.0, math.sin(lt * 11.5)) if lt < POP else 0.0; kick = math.exp(-(lt - POP) * 6) if lt > POP else 0.0; land = lt - POP - 0.78
    yard(c, t); c.save(); cam(c, *keys(lt, [(0, 590, 1170, 1.24, -0.025), (POP, 610, 1170, 1.36, 0.0), (POP + 0.42, 690, 1010, 0.80, 0.03), (POP + 0.95, 930, 1150, 1.08, 0.0), (d, 965, 1150, 1.26, -0.015)]))
    if kick > 0.04: c.translate(*shake(t, 1.3 * kick))
    if 0 < land < 0.4: c.translate(*shake(t, 1.0 * math.exp(-land * 9)))
    hills(c, 1330, (0.44, 0.70, 0.60), 71, 50, -900, 3000); [blit(c, layer(f"yt{k}", 170, 460, lambda q, k=k: tower(q, 170, 460, [(0.52, 0.66, 0.76), (0.62, 0.62, 0.74), (0.48, 0.60, 0.70)][k % 3], 80 + k, 0.4)), -700 + k * 330, 1400 - 300 - 60 * (k % 3)) for k in range(9)]
    rect(c, -1600, 1392, 5200, 1700, (0.56, 0.60, 0.68)); rect(c, -1600, 1392, 5200, 22, (0.78, 0.80, 0.86)); canopy(c, 470); rr(c, 960, 1392, 900, 60, 18, (0.86, 0.87, 0.90)); pump(c, 1130, 1420, 0.98, t); pump(c, 1600, 1420, 0.98, t + 3, (0.16, 0.50, 0.44), "DIESEL")
    for k in range(16): rect(c, -1500 + k * 330, 1650 + 170 * (k % 2), 200, 14, (0.98, 0.84, 0.36), 0.9)
    scurve(c, [(1230, 1330), (1290, 1560), (1120, 1760), (760, 1810), (420, 1770), (120, 1840), (-200, 1800)], 34, (0.14, 0.14, 0.18)); scurve(c, [(1226, 1330), (1284, 1556), (1116, 1752), (760, 1802), (420, 1762), (120, 1832), (-200, 1792)], 7, (0.40, 0.42, 0.50)); [ell(c, 620 + k * 10, 1690 + k * 3, 150 - k * 26, 34 - k * 6, cc, 0.55) for k, cc in enumerate(((0.30, 0.32, 0.42), (0.62, 0.36, 0.66), (0.30, 0.58, 0.78), (0.96, 0.78, 0.40), (0.34, 0.36, 0.46)))]
    cx_, cs = -120, 1.36; fx, fy = cx_ + 392 * cs - 8, GY - 150 * cs
    car(c, cx_ + 10 * kick * math.sin(t * 50), GY, cs, t, face=-1, driver=False, squash=0.35 * shove - 0.5 * kick, col=(0.96, 0.74, 0.20)); ell(c, fx - 2, fy - 4, 40, 74, (0.16, 0.12, 0.12)); ell(c, fx + 6, fy - 4, 26, 58, (0.05, 0.04, 0.05))
    if pop <= 0:                                                                          # tail first, head out, and not pleased about it
        c.save(); spath(c, [(fx - 2, fy - 58), (fx + 34, fy - 74), (fx + 78, fy - 150), (fx + 130, fy - 330), (fx + 210, fy - 760), (fx + 1500, fy - 900), (fx + 1500, fy + 900), (fx - 40, fy + 900), (fx - 20, fy + 420), (fx + 22, fy + 210), (fx + 40, fy + 110), (fx + 26, fy + 64), (fx - 2, fy + 50)]); c.clip(); tyranno(c, fx + 26 - 40 * shove + 26 * (1 - clamp(lt / 0.2)), fy + 290, 0.90, t, walk=1.5, jaw=0.30 + 0.45 * shove, head=-0.08 + 0.10 * math.sin(t * 9), look=(-0.1, 0.35), ph=0.5); c.restore(); [scurve(c, [(fx + 8 + j * 26, fy - 62 - 22 * j * j * 0.5), (fx + 20 + j * 24, fy), (fx + 8 + j * 26, fy + 54 + 16 * j * j * 0.5)], 7, (0.27, 0.16, 0.13), 0.55) for j in range(3)]
        guy(c, 900 - 16 * shove, 1610, 1.06, t, face=-1, armF=1.62, armB=1.50, lean=0.26 + 0.05 * shove, walk=0.7, mood="scared"); [line(c, [(1010 + k * 26, 1640 - k * 10), (1070 + k * 30, 1640 - k * 14)], 9, WHITE, 0.7 * shove) for k in range(3)]
    else:
        for k in range(15): an = -1.5 + k * 0.215; r_ = 60 + 420 * ease((lt - POP) / 0.4); (line(c, [(fx + math.cos(an) * r_, fy + math.sin(an) * r_), (fx + math.cos(an) * (r_ + 90), fy + math.sin(an) * (r_ + 90))], 14, (1.0, 0.95, 0.62), 1 - clamp((lt - POP) / 0.4)) if lt < POP + 0.4 else None)
        q = pop; tx, ty = lerp(fx + 60, 660, q), lerp(fy + 290, GY + 140, q) - 620 * math.sin(math.pi * q)
        guy(c, 1270 + 50 * ease(q) + 30 * clamp(land / 0.5), 1600, 1.0, t, face=-1, armF=2.5 - 1.1 * clamp(land / 0.5), armB=2.3 - 1.0 * clamp(land / 0.5), lean=-0.32 * (1 - clamp(land / 0.4)), walk=1 - clamp(land / 0.3), mood="scared" if land < 0.6 else "worried")
        c.save(); c.translate(tx, ty - 300); c.rotate(TAU * eio(q)); c.translate(0, 300); ld = clamp(land / 0.25); sq = math.exp(-max(0, land) * 9) if land > 0 else 0; c.scale(1 + 0.16 * sq, 1 - 0.20 * sq); tyranno(c, 0, 0, 0.92, t, walk=0.0 if land > 0 else 2.2, jaw=0.25 + 0.75 * clamp((land - 0.02) / 0.25) * (0.82 + 0.18 * math.sin(t * 22)), head=-0.16 * ld + 0.03 * math.sin(t * 20), look=(0.0, 0.1)); c.restore()
        dust(c, fx + 40, fy, 170, clamp((lt - POP) / 0.5), (0.90, 0.92, 0.95), 12, 2); dust(c, 680, GY + 150, 330, clamp(land / 0.6), (0.92, 0.88, 0.80), 16, 5)
    c.restore(); vignette(c, 0.18)


# ================================================================== 1  ONE LITRE, ONE LORRY LOAD   (setup B: true scale, 286 units to the metre)
HEAPW, HEAPH = 1200, 860


def heaplayer(q):
    pts = [(1300 + (k - 15) * 82, 1000 - HEAPH * math.exp(-((k - 15) / 7.4) ** 2 * 1.0) + 26 * math.sin(k * 1.9)) for k in range(31)]; blob(q, pts + [(2560, 1080), (40, 1080)], PLK2); blob(q, [(x + 10, y + 30) for x, y in pts] + [(2560, 1100), (40, 1100)], PLK); R = random.Random(12)
    q.save(); spath(q, [(x + 6, y + 16) for x, y in pts] + [(2560, 1100), (40, 1100)]); q.clip()
    for k in range(900): x, y = R.uniform(60, 2540), R.uniform(140, 1080); r = R.uniform(5, 22); ell(q, x, y, r, r * R.uniform(0.6, 0.9), mix([(0.52, 0.84, 0.42), (0.30, 0.64, 0.34), (0.70, 0.88, 0.50), (0.22, 0.52, 0.34)][k % 4], INK, R.uniform(0, 0.14)), 0.85)
    blob(q, [(900, 1100), (1240, 170), (1330, 150), (1180, 620), (1000, 1100)], WHITE, 0.10); blob(q, [(1500, 1100), (1390, 260), (1700, 760), (2200, 1100)], INK, 0.12); q.restore()


def lens(c, x, y, r, t, fn, rim=(0.20, 0.22, 0.28), handle=0.7):
    line(c, [(x + math.cos(handle) * r, y + math.sin(handle) * r), (x + math.cos(handle) * (r * 2.05), y + math.sin(handle) * (r * 2.05))], r * 0.24, (0.52, 0.30, 0.18)); c.save(); c.new_path(); c.arc(x, y, r, 0, TAU); c.clip(); fn(c); c.restore()
    c.new_path(); c.arc(x, y, r, 0, TAU); c.set_line_width(r * 0.13); c.set_source_rgb(*rim); c.stroke(); c.new_path(); c.arc(x, y, r * 0.86, 3.5, 4.5); c.set_line_width(r * 0.06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.75); c.stroke()


def deadsoup(c, x, y, r, t, dead=1.0):
    rect(c, x - r, y - r, 2 * r, 2 * r, (0.80, 0.90, 0.62)); s = r / 330.0
    for k, (dx, dy, kd, q) in enumerate(((-150, -120, 0, 1.15), (120, -150, 1, 0.95), (170, 60, 2, 1.0), (-190, 110, 4, 1.05), (10, 40, 0, 0.9), (30, 220, 3, 0.8), (-60, -260, 4, 0.7), (250, -220, 0, 0.7), (-290, -20, 2, 0.6))): plank(c, kd, x + dx * s, y + dy * s, q * s, t, ph=k, dead=dead, rot=0.5 * math.sin(k * 2.2))


def s_litre(c, t, lt, d):
    GY = 1500; P = L("litre", 1, "23", 1, 1.8) - 0.12; Z = L("litre", 1, "something", 1, 3.1); tip = eio((lt - P + 0.1) / 0.9); g_ = clamp((lt - P - 0.18) / 1.0); k_ = ease(g_) ** 0.6; up = clamp((lt - P - 1.10) / 0.4); mag = clamp((lt - Z + 0.05) / 0.4); X0 = 400
    yard(c, t, 1.0); c.save(); cam(c, *keys(lt, [(0, 628, 1512, 5.20, 0.0), (0.55, 622, 1500, 4.30, 0.0), (P - 0.1, 560, 1180, 1.10, 0.02), (P + 0.75, 640, 1010, 0.62, 0.0), (Z, 560, 930, 0.68, -0.01), (Z + 0.55, 610, 700, 1.05, 0.0), (d - 0.25, 690, 640, 3.0, 0.0), (d, 690, 640, 4.2, 0.0)]))
    if 0 < g_ < 1: c.translate(*shake(t, 0.7 * (1 - g_)))
    hills(c, 1330, (0.62, 0.36, 0.46), 74, 60, -1800, 3600); [blit(c, layer(f"yb{k}", 190, 560, lambda q, k=k: tower(q, 190, 560, [(0.58, 0.36, 0.48), (0.68, 0.42, 0.46), (0.50, 0.32, 0.48)][k % 3], 90 + k, 0.5)), -1500 + k * 340, 1410 - 330 - 80 * (k % 3)) for k in range(13)]
    rect(c, -2600, 1400, 7000, 1900, (0.74, 0.58, 0.52)); rect(c, -2600, 1400, 7000, 20, (0.90, 0.76, 0.64)); R = random.Random(3); [ell(c, R.uniform(-1500, 2600), R.uniform(1440, 2300), R.uniform(20, 90), R.uniform(5, 14), (0.60, 0.44, 0.44), 0.5) for _ in range(60)]
    dx = 900 * (1 - ease((lt - 0.55) / max(0.1, P - 0.75))); c.save(); c.translate(1640 + dx, GY); c.scale(-1, 1); tipper(c, 0, 0, 1.53, t, tip=tip, load=1 - 0.95 * g_, roll=-1.0 if dx > 4 else 0.0); c.restore()
    if g_ < 1 or up < 1: guy(c, X0, GY, 1.0, t, face=1, armF=0.4 + 1.9 * clamp((lt - P) / 0.3), armB=-0.2 + 2.2 * clamp((lt - P) / 0.3), mood="happy" if lt < P - 0.05 else "scared", lean=0.10 if lt < P - 0.1 else -0.12)
    if 0 < g_ < 1:
        for k in range(46): f = (g_ * 2.4 + k / 46.0) % 1.0; x = lerp(700, 430 + (k * 53) % 260 - 130, f); y = lerp(1190, GY - HEAPH * k_ * 0.8, f * f); ell(c, x, y, 22 + (k * 7) % 34, 18 + (k * 5) % 26, [PLK, PLK2, (0.56, 0.84, 0.44)][k % 3])
    top = GY + 30 - HEAPH * k_
    if up > 0: guy(c, X0 + 10, top + 330 + 330 * (1 - back(up)), 1.0, t, face=1, armF=2.05, elbF=0.35, armB=-0.4, mood="happy" if lt > Z + 0.1 else "scared", mouth=0.0)
    if g_ > 0: c.save(); c.translate(X0, GY + 60); c.scale(k_, k_); blit(c, layer("heap", 2600, 1100, heaplayer, 0.8), -1300, -1060); c.restore(); dust(c, X0, GY, 700, clamp((lt - P - 0.6) / 0.7), (0.72, 0.86, 0.56), 12, 6)
    bottle(c, 640, GY + 74, 0.28, t, 1.0, shine=0.55 if lt < P else 0.25)
    if mag > 0: lens(c, 690, 640 + 260 * (1 - back(mag)), 210 * back(mag) + 0.1, t, lambda q: deadsoup(q, 690, 640, 214, t), handle=2.35)
    c.restore(); chip(c, "ESTIMATE: J. DUKES, 2003", (0.30, 0.20, 0.36), CHY - 70, clamp((lt - P - 0.55) / 0.3) * (1 - clamp((lt - d + 0.75) / 0.2)), 46); vignette(c, 0.22)


# ================================================================== 2  THE WARM SEA   (setup C: the shore, then through the surface)
WL = 1250


def ptero(c, x, y, s, t, ph=0.0, col=(0.42, 0.30, 0.28), face=1):
    """Rhamphorhynchus: long narrow wings, needle teeth, and a tail with a kite on the end. Late Jurassic."""
    c.save(); c.translate(x, y + 16 * math.sin(t * 1.4 + ph)); c.scale(s * face, s); f = math.sin(t * 5.2 + ph); dk = mix(col, INK, 0.35); mem = (0.80, 0.56, 0.42)
    line(c, [(-30, 4), (-150, 16 + 6 * f)], 6, col); poly(c, [(-146, 16 + 6 * f), (-168, 0 + 6 * f), (-196, 18 + 6 * f), (-168, 36 + 6 * f)], (0.92, 0.42, 0.26))
    for k, (dx, cc, m) in enumerate(((16, dk, mix(mem, INK, 0.28)), (0, col, mem))): ex, ey, tx, ty = dx + 40, -52 - 58 * f, dx - 120 + 30 * f, -96 - 170 * f; blob(c, [(dx + 26, -4), (ex, ey), ((ex + tx) / 2 + 10, (ey + ty) / 2 - 6), (tx, ty), ((ex + tx) / 2 - 40, (ey + ty) / 2 + 44), (dx - 50, 6)], m); line(c, [(dx + 24, -4), (ex, ey), (tx, ty)], 9, cc)
    blob(c, [(-56, 0), (-10, -18), (40, -16), (62, 0), (30, 16), (-20, 14)], col); taper(c, 50, -6, 84, -22, 12, 10, col); blob(c, [(74, -36), (104, -38), (176, -18), (108, -10), (78, -12)], col); [line(c, [(118 + k * 14, -14), (122 + k * 14, -6)], 3, WHITE) for k in range(4)]; ell(c, 98, -28, 5, 5, (1.0, 0.86, 0.30)); c.restore()


def s_back(c, t, lt, d):
    op = ease(lt / 0.55); dv = L("back", 2, "this", 1, 2.6) - 0.15; deadsoup(c, 540, 960, 1300, t)
    if op < 1: c.save(); c.new_path(); c.arc(540, 960, 40 + 1250 * op, 0, TAU); c.clip()
    K = keys(lt, [(0, 540, 900, 1.12, 0.03), (dv, 600, 960, 0.98, 0.0), (dv + 0.75, 560, 1700, 1.02, 0.0), (d, 540, 2250, 1.08, -0.01)])
    vgrad(c, 0, H, (0.05, 0.42, 0.74), (0.98, 0.84, 0.60)); c.save(); cam(c, *K)
    vg = cairo.LinearGradient(0, -200, 0, WL); vg.add_color_stop_rgb(0, 0.04, 0.38, 0.72); vg.add_color_stop_rgb(0.6, 0.40, 0.78, 0.88); vg.add_color_stop_rgb(1, 1.0, 0.90, 0.64); c.new_path(); c.rectangle(-1200, -700, 3600, WL + 760); c.set_source(vg); c.fill(); glow(c, 760, 700, 620, (1.0, 0.95, 0.66), 0.75); ell(c, 760, 700, 116, 116, (1.0, 0.97, 0.82))
    for k in range(5): cloudp(c, (k * 420 + t * 16) % 2000 - 500, 430 + 130 * (k % 3), 1.0, WHITE, 0.68, k + 2)
    hills(c, 1130, (0.44, 0.70, 0.66), 81, 70, -900, 1900, WL + 40)
    for k in range(5): P_con(c, -380 + k * 190, WL - 18, 0.62 + 0.10 * (k % 3), 1 + k % 3, (0.20, 0.46, 0.40))
    sauropod(c, 170, WL + 6, 0.46, t, walk=0.5, neck=0.9, chew=1.0); sauropod(c, -250, WL + 4, 0.34, t, walk=0.6, neck=0.7, ph=2.0, col=(0.52, 0.52, 0.44))
    blob(c, [(-1000, WL - 50), (-300, WL - 40), (120, WL - 20), (430, WL + 6), (560, WL + 50), (200, WL + 260), (-1000, WL + 300)], (0.96, 0.86, 0.62)); [P_cycad(c, -340 + k * 210, WL + 26 + 10 * (k % 2), 0.52, 1 + k % 2) for k in range(4)]
    for k in range(4): ptero(c, 380 + k * 210 + 70 * (lt - 1.2), 560 + 90 * math.sin(k * 2.3), (0.95, 0.70, 0.85, 0.60)[k], t, ph=k * 1.7)
    plesio(c, 960 - 40 * lt, WL + 56 + 8 * math.sin(t * 1.4), 0.62, t, face=-1)
    vg = cairo.LinearGradient(0, WL, 0, WL + 2000); [vg.add_color_stop_rgba(p, *k_, a_) for p, k_, a_ in ((0, (0.20, 0.80, 0.80), 0.72), (0.12, (0.10, 0.68, 0.76), 1), (0.55, (0.05, 0.50, 0.68), 1), (1, (0.02, 0.28, 0.52), 1))]
    n = 60; c.new_path(); c.move_to(-1300, WL + 3000); [c.line_to(-1300 + k * 65, WL + 14 * math.sin(k * 0.8 + t * 2.0) + 8 * math.sin(k * 1.7 - t * 1.3)) for k in range(n)]; c.line_to(2600, WL + 3000); c.close_path(); c.set_source(vg); c.fill()
    line(c, [(-1300 + k * 65, WL + 14 * math.sin(k * 0.8 + t * 2.0) + 8 * math.sin(k * 1.7 - t * 1.3)) for k in range(n)], 9, (0.92, 1.0, 0.98), 0.9); [line(c, [(430 + (k * 97) % 900, WL + 40 + k * 15), (500 + (k * 97) % 900 + 40 * math.sin(t * 2 + k), WL + 40 + k * 15)], 6, WHITE, 0.45) for k in range(9)]
    c.save(); c.translate(0, WL + 60); beams(c, t, 9, 0.12, (0.86, 1.0, 0.92), 3600, 230, -100); c.restore()
    plesio(c, 330 + 130 * (lt - dv), 1870, 0.66, t, face=1, ph=1.0); [fish(c, 200 + (k * 190 + t * 70) % 1100, 2040 + 60 * math.sin(k * 1.7), 0.5, t + k, col=(0.98, 0.66, 0.34)) for k in range(4)]
    R = random.Random(9)
    for k in range(150): x, y, r = R.uniform(-300, 1400), R.uniform(WL + 60, WL + 1900), R.uniform(3, 11); ell(c, x + 14 * math.sin(t + k), y + 10 * math.cos(t * 0.8 + k), r, r, [(0.66, 0.92, 0.42), (0.98, 0.82, 0.40), (0.62, 0.92, 0.96), (0.40, 0.84, 0.48)][k % 4], 0.92)
    for k in range(9): plank(c, k % 5, 90 + (k * 263) % 960, 2010 + (k * 177) % 620, 0.34 + 0.06 * (k % 3), t, ph=k)
    c.restore(); fl = clamp(1 - abs(lt - dv - 0.36) / 0.20)
    if fl > 0: rect(c, 0, 0, W, H, (0.86, 1.0, 1.0), 0.5 * fl); [bubble(c, 100 + (k * 173) % 900, 1700 - ((lt - dv) * 1900 + k * 160) % 1700, 16 + k % 4 * 9, fl) for k in range(16)]
    if op < 1: c.restore(); c.new_path(); c.arc(540, 960, 40 + 1250 * op, 0, TAU); c.set_line_width(60 * (1 - op) + 8); c.set_source_rgb(0.20, 0.22, 0.28); c.stroke()
    chip(c, "LATE JURASSIC", (0.10, 0.40, 0.50), CHY - 70, clamp((lt - 0.8) / 0.3) * (1 - clamp((lt - dv - 0.1) / 0.25))); vignette(c, 0.20)


# ================================================================== 3  LIVING ON SUNLIGHT   (setup D: extreme close-up)
BL = [(250, 640, 1.55, 0), (770, 560, 1.25, 1), (540, 1000, 2.10, 4), (930, 980, 1.35, 2), (150, 1130, 1.20, 1), (820, 1390, 1.75, 0), (300, 1500, 1.60, 2), (560, 1690, 1.20, 3), (90, 830, 0.80, 4), (1010, 700, 0.75, 0)]


def shades(c, x, y, s): [rr(c, x + sx * 20 * s - 17 * s, y - 13 * s, 34 * s, 24 * s, 10 * s, (0.08, 0.08, 0.10)) for sx in (-1, 1)]; line(c, [(x - 34 * s, y - 9 * s), (x + 34 * s, y - 9 * s)], 6 * s, (0.08, 0.08, 0.10)); line(c, [(x - 28 * s, y - 6 * s), (x - 18 * s, y - 10 * s)], 3 * s, WHITE, 0.8)


def s_bloom(c, t, lt, d):
    S = L("bloom", 2, "sunlight", 1, 2.4); hot = clamp((lt - S + 0.25) / 0.5); dgrad(c, 0, H, ((0, mix((0.36, 0.88, 0.80), (0.98, 0.96, 0.62), 0.55 * hot)), (0.5, (0.12, 0.70, 0.76)), (1, (0.04, 0.46, 0.64)))); c.paint(); beams(c, t, 7, 0.13 + 0.12 * hot, (1.0, 1.0, 0.80), 2000, 190, 0)
    R = random.Random(4); [ell(c, R.uniform(0, W) + 20 * math.sin(t * 0.4 + k), R.uniform(300, H), R.uniform(16, 70), 0, WHITE) or glow(c, R.uniform(0, W) + 20 * math.sin(t * 0.4 + k), R.uniform(300, H), R.uniform(30, 90), (0.80, 1.0, 0.70), 0.22) for k in range(24)]
    c.save(); cam(c, *keys(lt, [(0, 540, 1010, 1.34, 0.04), (S - 0.2, 530, 1010, 0.98, 0.0), (d, 540, 960, 1.12, -0.02)]))
    for k in range(70):                                                                   # packets of light, falling in
        q = (t * 0.55 + k * 0.137) % 1.0; tx, ty, ts, _ = BL[k % 8]; x0 = tx + 260 - (k * 61) % 340; x, y = lerp(x0, tx, eio(q)), lerp(-140, ty - 40, q); ell(c, x, y, 7, 11, (1.0, 0.95, 0.50), 0.95 * (1 - q ** 6)); glow(c, x, y, 26, (1.0, 0.92, 0.40), 0.35 * (1 - q ** 6))
    for k, (x, y, s, kd) in enumerate(BL):
        yy = y + 16 * math.sin(t * 1.1 + k * 1.7); xx = x + 12 * math.sin(t * 0.7 + k); (glow(c, xx, yy, 170 * s, (1.0, 0.95, 0.50), 0.55 * hot) if hot > 0 else None); plank(c, kd, xx, yy, s * (1 + 0.05 * hot * math.sin(t * 8 + k)), t, ph=k * 1.3, mood=1 if hot > 0.4 or k % 3 else 0, rot=0.12 * math.sin(k * 2.0))
        if k == 2: shades(c, xx, yy + 2, s)
    c.restore(); vignette(c, 0.16)


# ================================================================== 4  MARINE SNOW   (setup E: the camera sinks with them)
def s_snow(c, t, lt, d):
    D = L("snow", 3, "die", 1, 0.3); K = L("snow", 3, "sink", 1, 1.1) - 0.1; dead = clamp((lt - D) / 0.25); u = eio((lt - K) / max(0.1, d - K)); dep = 3400 * u ** 1.15
    A, B_ = (0.12, 0.70, 0.76), (0.04, 0.46, 0.64); dgrad(c, 0, H, ((0, mix(mix((0.40, 0.88, 0.80), A, 0.4), (0.03, 0.20, 0.46), u)), (0.55, mix(A, (0.03, 0.15, 0.40), u)), (1, mix(B_, (0.02, 0.08, 0.26), u)))); c.paint(); beams(c, t, 7, 0.14 * (1 - u) ** 1.5, (1.0, 1.0, 0.80), 2300, 190, 0)
    c.save(); cam(c, *keys(lt, [(0, 540, 960, 1.12, -0.02), (K, 540, 970, 1.16, 0.0), (d, 540, 960, 0.86, 0.03)]))
    R = random.Random(21)
    for k in range(170):                                                                  # the snow: they fall, we fall a little faster
        x, y0, r, z = R.uniform(-160, 1240), R.uniform(0, 2300), R.uniform(3, 13), R.uniform(0.35, 1.0); y = (y0 - dep * z * 0.55) % 2300 - 190; ell(c, x + 26 * math.sin(t * 0.9 + k), y, r, r * 0.85, mix([(0.62, 0.78, 0.52), (0.80, 0.80, 0.66), (0.56, 0.72, 0.70)][k % 3], WHITE, 0.35), (0.25 + 0.65 * u) * z)
    if u > 0.12: plesio(c, 1250 - 1100 * u, 2300 - 2500 * u, 0.86, t, face=-1, col=(0.08, 0.24, 0.44), belly=(0.16, 0.34, 0.52), a=0.85)
    for k, (x, y, s, kd) in enumerate(BL):
        fall = 90 * u * math.sin(k * 1.9) + 60 * u; plank(c, kd, x + (12 + 34 * u) * math.sin(t * 0.9 + k), y + 16 * math.sin(t * 1.1 + k * 1.7) * (1 - dead) + fall, s * (1 - 0.18 * u), t, ph=k * 1.3, dead=clamp(dead * 1.6 - 0.06 * k), mood=0, rot=0.12 * math.sin(k * 2.0) + (0.9 * u + 0.25 * dead) * (1 if k % 2 else -1))
        if k == 2 and dead < 1: shades(c, x + 12 * math.sin(t * 0.9 + k), y + 16 * math.sin(t * 1.1 + k * 1.7) + 2 - 0 * dead, s)
    c.restore(); vignette(c, 0.18 + 0.2 * u)


# ================================================================== 5  NO AIR DOWN HERE   (setup F: the sea floor)
def diver(c, x, y, s, t, face=1, mood="calm", armF=0.4, armB=-0.2, elbF=0.0, lean=0.0, walk=0.0):
    """Red Cap in a hard-hat diving suit."""
    BR, BRD = (0.90, 0.62, 0.26), (0.62, 0.38, 0.14); c.save(); c.translate(x, y); c.scale(s, s); scurve(c, [(-40 * face, -470), (-110 * face, -640), (-60 * face, -900), (-160 * face, -1300), (-120 * face, -2000)], 17, (0.86, 0.36, 0.24))
    guy(c, 0, 0, 1.0, t, face=face, armF=armF, armB=armB, elbF=elbF, lean=lean, walk=walk, mood=mood, jacket=(0.78, 0.66, 0.46), pants=(0.66, 0.54, 0.38), scarf=False); hx, hy = face * (6 + 270 * math.sin(lean)), -150 - 270 * math.cos(lean)
    ell(c, hx, hy, 128, 130, (0.62, 0.90, 1.0), 0.16); c.new_path(); c.arc(hx, hy, 124, 0, TAU); c.set_line_width(26); c.set_source_rgb(*BR); c.stroke(); c.new_path(); c.arc(hx, hy, 137, 0, TAU); c.set_line_width(5); c.set_source_rgb(*BRD); c.stroke(); [ell(c, hx + math.cos(k * TAU / 8) * 124, hy + math.sin(k * TAU / 8) * 124, 9, 9, BRD) for k in range(8)]; rr(c, hx - 104, hy + 106, 208, 44, 18, BR); rr(c, hx - 104, hy + 132, 208, 16, 8, BRD); c.new_path(); c.arc(hx, hy, 96, 3.5, 4.4); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.6); c.stroke(); rr(c, hx - 26, hy - 186, 52, 58, 12, BR); glow(c, hx + face * 60, hy - 158, 220, (1.0, 0.94, 0.66), 0.5); ell(c, hx + face * 30, hy - 160, 20, 20, (1.0, 0.97, 0.80)); c.restore()


def s_floor(c, t, lt, d):
    N = L("floor", 3, "oxygen", 1, 1.6); B = L("floor", 3, "barely", 1, 2.3); FL = 1470; dgrad(c, 0, H, ((0, (0.03, 0.16, 0.42)), (0.6, (0.05, 0.28, 0.50)), (1, (0.05, 0.20, 0.36)))); c.paint()
    c.save(); cam(c, *keys(lt, [(0, 520, 640, 1.12, 0.05), (0.75, 590, 1130, 1.20, 0.0), (B - 0.1, 610, 1150, 1.26, -0.01), (d, 760, 1220, 1.62, -0.02)]))
    hills(c, 1330, (0.06, 0.26, 0.46), 91, 90, -900, 2000); hills(c, 1400, (0.05, 0.20, 0.38), 92, 60, -900, 2000); c.save(); c.translate(0, 0); poly(c, [(330, 960), (380, 930), (1500, 1260), (1500, 1800), (900, 1800)], (1.0, 0.95, 0.68), 0.13); c.restore()
    slab(c, lambda x: FL + 14 * math.sin(x * 0.008), (0.16, 0.15, 0.20)); slab(c, lambda x: FL + 60 + 12 * math.sin(x * 0.011 + 1), (0.11, 0.09, 0.13)); slab(c, lambda x: FL + 190 + 14 * math.sin(x * 0.007 + 2), (0.17, 0.12, 0.16)); slab(c, lambda x: FL + 330 + 14 * math.sin(x * 0.009), (0.10, 0.08, 0.12))
    R = random.Random(31); [plank(c, k % 5, R.uniform(-60, 1240), FL + 34 + R.uniform(-6, 300), R.uniform(0.26, 0.50), 0.0, ph=k, dead=1.0, face=k % 2 == 0, rot=R.uniform(-1.5, 1.5)) for k in range(46)]
    for k, (yy, r) in enumerate(((FL - 60, 112), (FL - 232, 84), (FL - 366, 62))):       # a snowman, of sorts
        ell(c, 810, yy, r, r * 0.95, (0.46, 0.56, 0.42)); [ell(c, 810 + math.cos(j * 2.4) * r * 0.72 * math.sqrt((j % 9 + 1) / 9), yy + math.sin(j * 2.4) * r * 0.70 * math.sqrt((j % 9 + 1) / 9), 15, 13, mix([(0.62, 0.72, 0.52), (0.50, 0.62, 0.48), (0.72, 0.76, 0.60)][j % 3], INK, 0.05)) for j in range(18)]
    cross(c, 790, FL - 376, 9, INK, 6); cross(c, 832, FL - 376, 9, INK, 6); poly(c, [(812, FL - 362), (884, FL - 346), (812, FL - 340)], (0.98, 0.56, 0.20)); line(c, [(730, FL - 240), (610, FL - 330)], 11, (0.66, 0.60, 0.50)); line(c, [(888, FL - 240), (1000, FL - 310)], 11, (0.66, 0.60, 0.50)); redhat(c, 806, FL - 412, 0.74)
    look = clamp((lt - N + 0.4) / 0.3); diver(c, 350, FL + 40, 0.94, t, face=1, armF=1.35 + 0.35 * math.sin(t * 5) * (1 - look), elbF=0.5, armB=-0.3, mood="worried" if look > 0.5 else "happy")
    fi = clamp((lt - 0.55) / 0.9); fo = clamp((lt - N - 0.35) / 0.55); fx, fy = lerp(1330, 930, eio(fi)) + 700 * fo * fo, 1010 + 18 * math.sin(t * 4) - 900 * fo * fo; blue = clamp((lt - N + 0.55) / 0.5)
    fish(c, fx, fy, 1.15 * (1 + 0.10 * blue * (1 - fo)), t * (1 + 2 * fo), col=mix((1.0, 0.62, 0.24), (0.52, 0.56, 0.98), blue), face=-1 if fo <= 0 else 1)
    if 0.3 < blue and fo < 0.4: [bubble(c, fx - 70 - 14 * k, fy - 50 - 60 * ((lt * 2 + k * 0.33) % 1), 9 + 5 * k, 0.8) for k in range(3)]; cross(c, fx, fy - 150, 34, (1.0, 0.36, 0.30), 15, clamp((lt - N) / 0.2) * (1 - fo))
    for k in range(120): x, y0, r = R.uniform(-200, 1350), R.uniform(0, 1500), R.uniform(3, 10); y = (y0 + lt * 90) % 1520 - 40; ell(c, x + 18 * math.sin(t * 0.8 + k), y, r, r * 0.85, (0.80, 0.90, 0.80), 0.75)
    c.restore(); vignette(c, 0.30)


# ================================================================== 6  BURIED   (setup G: the cut-away ground)
BURY = [(0.10, 120, 1), (0.52, 130, 2), (0.92, 112, 0), (1.30, 140, 3), (1.66, 118, 4), (2.00, 134, 6), (2.32, 122, 2), (2.62, 140, 5), (2.90, 126, 0), (3.16, 130, 3)]


def ammonite(c, x, y, r, col=(0.94, 0.86, 0.68)):
    ell(c, x, y, r, r * 0.94, mix(col, INK, 0.25)); ell(c, x, y, r * 0.90, r * 0.84, col); pts = [(x + math.cos(a_ * 0.5) * r * 0.80 * (1 - a_ / 26), y + math.sin(a_ * 0.5) * r * 0.76 * (1 - a_ / 26)) for a_ in range(25)]; line(c, pts, max(3, r * 0.10), mix(col, INK, 0.45)); [line(c, [(x + math.cos(k * TAU / 14) * r * 0.62, y + math.sin(k * TAU / 14) * r * 0.58), (x + math.cos(k * TAU / 14 + 0.12) * r * 0.86, y + math.sin(k * TAU / 14 + 0.12) * r * 0.80)], max(2, r * 0.05), mix(col, INK, 0.35)) for k in range(14)]


def era(c, k, x, y, t, u):
    """What stands on top while the ground piles up. Order is real: Jurassic sea, sauropods, T. rex, the asteroid, mammoths, us."""
    b = back(u)
    if b <= 0.01: return
    if k == 1: sauropod(c, x, y + 4, 0.40 * b, t, walk=0.7, neck=0.3)
    elif k == 3: tyranno(c, x - 60, y + 4, 0.40 * b, t, walk=0.8, jaw=0.5)
    elif k == 5: asteroid(c, x + 120, y - 250 + 60 * u, 66, t, 1.0, an=2.3, spin=t)
    elif k == 7: mammal(c, x, y + 4, 1.55 * b, t, walk=0.8, big=1.0)
    elif k >= 9: [blit(c, layer(f"et{j}", 150, 460, lambda q, j=j: tower(q, 150, 460, [(0.42, 0.46, 0.62), (0.60, 0.44, 0.50), (0.36, 0.52, 0.60)][j % 3], 30 + j, 0.6)), x - 560 + j * 160, y - (300 + 70 * (j * 2 % 3)) * b) for j in range(7)]


def s_bury(c, t, lt, d):
    TOP = 800; ks = [clamp((lt - b) / 0.12) for b, _, _ in BURY]; off = sum(h_ * ease(k) for (b, h_, _), k in zip(BURY, ks)); hit = max([math.exp(-(lt - b - 0.09) * 11) if lt > b + 0.16 else 0 for b, _, _ in BURY]); YB = TOP + off; deep = off / 1270.0
    dgrad(c, 0, H, ((0, (0.06, 0.42, 0.70)), (0.42, (0.52, 0.82, 0.88)), (1, (0.60, 0.46, 0.36)))); c.paint(); c.save(); z_ = lerp(1.10, 0.625, eio(deep * 1.05)); cam(c, 540, TOP + 300 / z_, z_, 0.012 * math.sin(lt * 1.1)); c.translate(*shake(t, 0.65 * hit))
    n = sum(1 for k in ks if k >= 1); sea = clamp(1 - (lt - 0.35) / 0.4)
    [cloudp(c, (k * 460 + t * 60) % 1900 - 400, 330 + 90 * (k % 3), 0.9, WHITE, 0.65, k + 3) for k in range(4)]
    if n >= 5 and n < 7: glow(c, 640, 500, 760, (1.0, 0.50, 0.16), 0.75 * (0.6 + 0.4 * math.sin(t * 20)))
    era(c, n, 520, TOP, t, clamp((lt - BURY[max(0, n - 1)][0] - 0.12) / 0.12))
    if n % 2 == 0 and 0 < n < 9: era(c, n - 1, 520, TOP, t, 1.0)
    y = TOP
    for (b, h_, ci), k in list(zip(BURY, ks))[::-1]:
        if k <= 0: continue
        hh = h_; yy = y - (1 - ease(k)) * 300 if k < 1 else y; col = STR[ci]; wv = lambda x, yy=yy, b=b: yy + 9 * math.sin(x * 0.009 + b * 5)
        slab(c, wv, col, base=yy + hh + 40); slab(c, lambda x: wv(x) + 0, mix(col, WHITE, 0.22), base=yy + 14); speck(c, -500, yy + 26, 1600, yy + hh - 6, 34, int(b * 100), col, (4, 12), 0.5); ammonite(c, 160 + (int(b * 370) % 800), yy + hh * 0.52, 34) if ci in (1, 3, 4) else line(c, [(300 + (int(b * 530) % 600) + j * 24, yy + hh * 0.5 + 8 * math.sin(j)) for j in range(6)], 9, (0.95, 0.90, 0.78)); y += hh * ease(k)
    thick = lerp(230, 130, deep); slab(c, lambda x: YB + 9 * math.sin(x * 0.009), (0.12, 0.09, 0.10), base=YB + thick + 60); R = random.Random(41)
    c.save(); c.translate(0, YB + 20); c.scale(1, lerp(1.0, 0.52, deep)); [plank(c, k % 5, -140 + k * 74, 46 + 62 * (k % 3), R.uniform(0.50, 0.72), 0.0, ph=k, dead=1.0, rot=R.uniform(-1, 1)) for k in range(18)]; c.restore()
    slab(c, lambda x: YB + thick + 8 * math.sin(x * 0.01), (0.46, 0.36, 0.33)); slab(c, lambda x: YB + thick + 210 + 10 * math.sin(x * 0.008), (0.38, 0.29, 0.29)); slab(c, lambda x: YB + thick + 400 + 12 * math.sin(x * 0.007), (0.46, 0.34, 0.31)); slab(c, lambda x: YB + thick + 560 + 9 * math.sin(x * 0.01), (0.33, 0.26, 0.28)); slab(c, lambda x: YB + thick + 760, (0.41, 0.31, 0.30)); speck(c, -500, YB + thick + 30, 1600, YB + thick + 1000, 130, 77, (0.42, 0.33, 0.31), (4, 14), 0.55); [ammonite(c, px, YB + thick + py, pr, (0.80, 0.70, 0.58)) for px, py, pr in ((150, 110, 44), (820, 300, 54), (420, 470, 40), (980, 660, 46), (90, 700, 38))]; [line(c, [(px + j * 26, YB + thick + py + 8 * math.sin(j)) for j in range(6)], 10, (0.78, 0.70, 0.60)) for px, py in ((560, 120), (200, 310), (700, 640))]
    c.restore(); chip(c, "A FEW KILOMETRES DOWN", (0.36, 0.24, 0.20), CHY - 70, clamp((lt - 2.95) / 0.3), 48); vignette(c, 0.22)
