

# ================================================================== 5  FOSSILS SIX KILOMETRES DOWN
def rockface(q, w, h, seed=3, base=(0.56, 0.50, 0.54)):
    rect(q, 0, 0, w, h, base); R = random.Random(seed)
    for k in range(int(w * h / 5200)): x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(10, 34); cc = [(0.72, 0.62, 0.62), (0.40, 0.36, 0.42), (0.82, 0.74, 0.70), (0.34, 0.30, 0.34), (0.66, 0.50, 0.48)][R.randrange(5)]; poly(q, [(x + r * math.cos(a_ * TAU / 6 + k) * R.uniform(0.7, 1.1), y + r * 0.8 * math.sin(a_ * TAU / 6 + k)) for a_ in range(6)], cc, 0.55)


def fossilprint(c, kind, x, y, s, t, rot, k):
    if k <= 0: return
    ell(c, x + 5, y + 8, 98 * s, 88 * s, (0.26, 0.22, 0.25), 0.55 * k); ell(c, x, y, 94 * s, 84 * s, (0.44, 0.39, 0.42), k); plank(c, kind, x, y, 0.74 * s, 0.0, dead=1.0, rot=rot, a=k)


def s_fossil(c, t, lt, d):
    FO = L("fossil", 5, "fossils", 1, 2.1) - 0.10; u = eio((lt - 0.15) / (FO - 0.1)); c.save(); cam(c, 540, 960, lerp(1.0, 1.07, eio(lt / d))); g = cairo.RadialGradient(560, 820, 60, 560, 820, 1300); g.add_color_stop_rgb(0, 0.34, 0.52, 0.62); g.add_color_stop_rgb(1, 0.07, 0.12, 0.22); c.set_source(g); c.rectangle(-300, -300, 1800, 2700); c.fill(); rect(c, -300, 1500, 1800, 900, (0.36, 0.24, 0.18)); rect(c, -300, 1500, 1800, 26, (0.56, 0.38, 0.26))
    # the core: a cylinder of rock as thick as a plate is wide
    c.save(); c.translate(540, 900); c.rotate(-0.20); [rr(c, q, 190, 90, 300, 14, (0.30, 0.34, 0.42)) for q in (-420, 330)]; c.save(); c.rectangle(-900, -210, 1800, 420); c.clip(); blit(c, layer("core", 1900, 440, lambda q: rockface(q, 1900, 440)), -950 + 60 * u, -220); cg = cairo.LinearGradient(0, -210, 0, 210); [cg.add_color_stop_rgba(p, *k_, a_) for p, k_, a_ in ((0, (0.05, 0.03, 0.08), 0.62), (0.26, WHITE, 0.26), (0.5, WHITE, 0.0), (1, (0.05, 0.03, 0.08), 0.78))]; c.set_source(cg); c.paint(); c.restore(); c.restore()
    X, Y = lerp(1220, 560, u) + 8 * math.sin(t * 2), lerp(1180, 850, u) + 8 * math.cos(t * 1.7)
    def inner(q):
        blit(q, layer("corez", 800, 800, lambda w_: rockface(w_, 800, 800, 9, (0.62, 0.55, 0.58))), -400, -400); [fossilprint(q, kd, x, y, s, t, r_, clamp((lt - FO + 0.05 - 0.07 * k) / 0.15)) for k, (kd, x, y, s, r_) in enumerate(((0, -10, -20, 1.18, 0.2), (2, -190, 120, 0.92, 0.5), (1, 190, -130, 0.90, -0.5), (4, 180, 150, 0.84, 0.3), (3, -150, -190, 0.70, -0.4)))]
    lens(c, X, Y, 340, 0.86, inner, hand=False); guy(c, 220, 2060, 1.75, t, mood="calm" if lt < FO else "scared", armF=1.9, elbF=0.4, armB=0.9, elbB=1.0, lean=0.10); c.restore(); chip(c, "6.7 KM DOWN", (0.16, 0.42, 0.60), CHY - 70, clamp((lt - L("fossil", 5, "down", 1, 1.5)) / 0.2), 60)


def s_ancient(c, t, lt, d):
    TW = L("ancient", 5, "two", 1, 1.7) - 0.06; k = eio((lt - TW) / 0.95); yl = lerp(-160, 2100, k); c.save(); cam(c, 540, 960, lerp(1.10, 1.0, eio(lt / d))); P = [(0, 540, 900, 1.42, 0.0), (1, 250, 640, 0.92, 1.0), (2, 830, 640, 1.02, 2.0), (3, 300, 1220, 0.92, 3.0), (4, 800, 1250, 1.10, 4.0), (0, 170, 960, 0.62, 5.0), (2, 940, 960, 0.60, 6.0), (4, 540, 1500, 0.70, 7.0), (1, 540, 560, 0.62, 8.0), (3, 860, 1560, 0.60, 9.0), (0, 210, 1560, 0.64, 2.2)]
    c.save(); c.rectangle(-300, yl, 1800, 3000); c.clip(); sky3(c, (0.34, 0.80, 0.78), (0.10, 0.54, 0.62), (0.03, 0.20, 0.34), 1920); beams(c, t, 6, 0.16, (0.92, 1.0, 0.86)); [bubble(c, 80 + 120 * j + 20 * math.sin(t * 2 + j), 1900 - (t * 120 + j * 230) % 1900, 12 + 8 * (j % 3), 0.7) for j in range(9)]; [plank(c, kd, x + 26 * math.sin(t * 1.1 + ph), y + 22 * math.cos(t * 1.3 + ph), s, t, ph=ph, mood=1) for kd, x, y, s, ph in P]; c.restore()
    if k > 0:
        c.save(); c.rectangle(-300, -300, 1800, yl + 300); c.clip(); blit(c, layer("ancr", 1300, 2100, lambda q: rockface(q, 1300, 2100, 12)), -110, -90); [fossilprint(c, kd, x, y, s * 1.06, t, 0.3 * math.sin(ph), 1.0) for kd, x, y, s, ph in P]; c.restore()
        if k < 1: glow(c, 540, yl, 700, (1.0, 0.86, 0.50), 0.30); rect(c, -300, yl - 9, 1800, 18, (1.0, 0.92, 0.66), 0.95); [ell(c, 90 * j + 20 * math.sin(j * 3), yl + 16 * math.sin(j * 2 + t * 30), 13, 11, (0.80, 0.70, 0.62), 0.9) for j in range(13)]
    c.restore(); chip(c, "24 KINDS OF THEM", (0.46, 0.30, 0.22), CHY - 70 + 10, clamp((lt - TW - 0.85) / 0.2), 56)


# ================================================================== 6  WATER WHERE IT COULD NOT BE
def cavewall(q):
    strata(q, 1300, -100, 2400, 6, [(0.36, 0.32, 0.38), (0.44, 0.38, 0.40), (0.32, 0.29, 0.36), (0.48, 0.38, 0.36)]); R = random.Random(3)
    for k in range(60): x, y, r = R.uniform(0, 1300), R.uniform(0, 1700), R.uniform(40, 110); poly(q, [(x + r * math.cos(a_ * TAU / 6 + k) * R.uniform(0.7, 1.1), y + r * 0.72 * math.sin(a_ * TAU / 6 + k)) for a_ in range(6)], mix((0.40, 0.35, 0.40), WHITE if R.random() > 0.5 else INK, R.uniform(0.02, 0.14)), 0.7)


def duck(c, x, y, s, t):
    c.save(); c.translate(x, y + 6 * math.sin(t * 5)); c.rotate(0.08 * math.sin(t * 4)); SS(c, s); blob(c, [(-90, -10), (-110, -56), (-60, -44), (10, -50), (76, -30), (66, 18), (0, 34), (-70, 24)], (1.0, 0.84, 0.18)); ell(c, 54, -82, 46, 44, (1.0, 0.84, 0.18)); blob(c, [(88, -90), (134, -82), (128, -66), (88, -68)], (0.98, 0.52, 0.12)); ell(c, 66, -92, 8, 10, INK); ell(c, 63, -96, 3, 3, WHITE); blob(c, [(-50, -22), (10, -26), (30, -6), (-10, 10), (-44, 4)], (0.94, 0.70, 0.10)); c.restore()


def s_water(c, t, lt, d):
    WA = L("water", 6, "water", 1, 0.9) - 0.08; on = clamp((lt - WA) / 0.12); lev = lerp(2100, 1470, eio((lt - WA) / (d - WA))); sx, sy = shake(t, 0.7 * max(0, 1 - (lt - WA) / 0.6)) if lt > WA else (0, 0); c.save(); cam(c, 540 + sx, 975 + sy, lerp(1.08, 1.0, eio(lt / d))); blit(c, layer("cave", 1300, 2400, cavewall), -110, -140); glow(c, 540, 900, 700, (1.0, 0.80, 0.50), 0.26); rect(c, -300, 1700, 1800, 700, (0.20, 0.17, 0.20))
    fall = clamp((lt - WA - 0.12) / 0.55); c.save(); c.translate(300 - 40 * fall, 640 + 900 * fall ** 2); c.rotate(-0.04 - 1.1 * fall); sign(c, 0, 0, 390, 122, "NO WATER", (0.70, 0.46, 0.20), 66); [ell(c, q, 0, 9, 9, (0.4, 0.4, 0.46)) for q in (-172, 172)]; c.restore()
    if on > 0:
        for k, (x, y, sd, w_) in enumerate(((1040, 700, -1, 60), (60, 860, 1, 46), (1050, 1120, -1, 40))):
            ln = 760 * min(1, (lt - WA) / 0.35); P = [(x + sd * ln * q, y + 20 * math.sin(q * 5 + t * 14) * q + 520 * (q * ln / 760) ** 2) for q in [j / 9 for j in range(10)]]; scurve(c, P, w_ * (1.0 + 0.08 * math.sin(t * 30 + k)), (0.36, 0.74, 0.96), 0.95); scurve(c, [(a_, b_ - w_ * 0.16) for a_, b_ in P], w_ * 0.36, (0.86, 0.97, 1.0), 0.9); poly(c, [(x + 40 * math.cos(j * TAU / 9), y + 46 * math.sin(j * TAU / 9)) for j in range(9)], (0.10, 0.08, 0.12)); [ell(c, x + sd * (60 + 700 * v), y - 90 * math.sin(j * 2.0) * v + 520 * v * v, 10, 13, (0.70, 0.90, 1.0), 0.9 * (1 - v)) for j in range(9) for v in [(t * 1.6 + j * 0.13 + k * 0.3) % 1]]
    mo = "calm" if lt < WA else "scared" if lt < WA + 0.9 else "happy"; um = back(clamp((lt - WA - 0.75) / 0.25)); guy(c, 520, 1716 + 6 * math.sin(t * 4) * on, 1.62, t, mood=mo, armF=2.20 if um > 0 else (1.2 if lt < WA else 2.3), elbF=0.10 if um > 0 else 0.6, armB=-0.6 if lt < WA else -2.0, elbB=-0.4, holdF=(lambda q, hx, hy: umbrella(q, hx - 44, hy - 158, 0.88 * um, rot=-0.27 + 0.05 * math.sin(t * 7))) if um > 0 else None); hardhat_on(c, 520, 1716, 1.62)
    if lev < 2050: c.set_source_rgba(0.16, 0.56, 0.86, 0.74); c.new_path(); c.move_to(-300, 2600); c.line_to(-300, lev); [c.line_to(-300 + 90 * j, lev + 14 * math.sin(t * 5 + j)) for j in range(21)]; c.line_to(1500, 2600); c.close_path(); c.fill(); [scurve(c, [(-60 + 260 * j, lev + 30 + 40 * (j % 2)), (40 + 260 * j, lev + 18 + 40 * (j % 2)), (140 + 260 * j, lev + 32 + 40 * (j % 2))], 8, WHITE, 0.6) for j in range(5)]; duck(c, 850 - 26 * lt, lev - 4, 1.15, t)
    c.restore(); chip(c, "ABOUT 7 KM DOWN", (0.06, 0.40, 0.66), 452, clamp((lt - WA - 0.5) / 0.2), 58)


def hardhat_on(c, x, y, s, face=1):
    hx, hy = headxy(x, y, s, face); hatfor(c, "hard", hx, hy, s)


# ================================================================== 7  A HUNDRED AND EIGHTY DEGREES
def cakelet(c, x, y, s, t, rise=1.0):
    c.save(); c.translate(x, y); SS(c, s); poly(c, [(-150, 0), (150, 0), (128, 96), (-128, 96)], (0.70, 0.74, 0.82)); poly(c, [(-150, 0), (-100, 0), (-88, 96), (-128, 96)], (0.88, 0.91, 0.96)); h = 120 * rise; blob(c, [(-152, 6), (-150, -h * 0.55), (-80, -h), (0, -h * 1.12), (80, -h), (150, -h * 0.55), (152, 6)], (0.86, 0.56, 0.26)); blob(c, [(-140, -h * 0.40), (-76, -h * 0.94), (0, -h * 1.06), (76, -h * 0.94), (140, -h * 0.40), (0, -h * 0.55)], (0.96, 0.72, 0.38)); [ell(c, q, -h * 0.74 + abs(q) * 0.20, 9, 7, (0.52, 0.28, 0.12)) for q in (-90, -40, 14, 62, 104)]; c.restore()


def s_heat(c, t, lt, d):
    HT, EX, IT = L("heat", 7, "heat", 1, 0.9), L("heat", 7, "100", 1, 2.3), L("heat", 7, "180", 1, 3.8) - 0.10; v = keys(lt, [(0, 0.12), (HT, 0.20), (EX, 0.50), (IT - 0.25, 0.54), (IT + 0.28, 0.90), (d, 0.90)])[0]; hot = clamp((v - 0.15) / 0.75); im = clamp((lt - IT - 0.2) / 0.4); sx, sy = shake(t, 0.9 * (1 - im)) if lt > IT + 0.15 else (0, 0); c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 960, 1.06, 0.0), (IT, 540, 960, 1.0, 0.0), (IT + 0.6, 540, 985, 1.05, 0.0), (d, 540, 990, 1.07, 0.0)]); cam(c, x_ + sx, y_ + sy, z_, r_)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *mix((0.30, 0.20, 0.24), (0.62, 0.16, 0.10), hot)); g.add_color_stop_rgb(1, *mix((0.52, 0.28, 0.20), (1.0, 0.48, 0.12), hot)); c.set_source(g); c.rectangle(-300, -300, 1800, 2700); c.fill(); srays(c, 340, 1100, t, (1.0, 0.80, 0.40), 16, 0.05 + 0.10 * hot)
    for k in range(8): q = (t * 0.32 + k / 8) % 1; x0 = 60 + 140 * k; scurve(c, [(x0 + 26 * math.sin(j * 1.3 + t * 4 + k), 1900 - 1500 * q - 46 * j) for j in range(5)], 11, (1.0, 0.88, 0.56), 0.30 * hot * math.sin(math.pi * q))
    # a thermometer the size of the shaft
    TX, B0, B1 = 800, 1500, 560; H_ = B0 - B1; yv = lambda T_: B0 - H_ * T_ / 200.0; rr(c, TX - 92, B1 - 90, 184, H_ + 260, 92, (0.97, 0.98, 1.0)); rr(c, TX - 42, B1 - 50, 84, H_ + 130, 42, (0.84, 0.88, 0.94)); rr(c, TX - 32, B0 - H_ * v, 64, H_ * v + 40, 30, (0.92, 0.16, 0.08)); ell(c, TX, B0 + 70, 80, 80, (0.92, 0.16, 0.08)); ell(c, TX - 26, B0 + 44, 19, 16, WHITE, 0.65); [line(c, [(TX + 48, yv(20 * k)), (TX + (84 if k % 5 == 0 else 70), yv(20 * k))], 7, (0.38, 0.42, 0.52)) for k in range(1, 10)]
    sw = hot > 0.8; ck = back(clamp((lt - IT - 0.55) / 0.3)); BX, BY = 330, 1500; tricone(c, BX, BY, 1.0, t, 0.25); glow(c, BX, BY + 10, 330, (1.0, 0.30, 0.06), 0.55 * hot); c.save(); c.translate(BX, BY - 128); gface(c, t, "worry" if hot < 0.75 else "scream", (0.7, -0.5), 0.3, y=0, gap=36, r=21, cheeks=False); c.restore(); [ell(c, BX + sd * (150 + 24 * q), BY - 190 + 150 * q, 10, 15, (0.62, 0.88, 1.0), hot * (1 - q)) for sd, q in ((-1, (t * 1.5) % 1), (1, (t * 1.5 + 0.5) % 1))]
    e_ = clamp((lt - EX + 0.30) / 0.2); lab(c, 508, yv(100), "EXPECTED: 100 \u00b0C", INK, e_, 46); line(c, [(730, yv(100)), (TX + 60, yv(100))], 9, INK, e_) if e_ > 0 else None; r_ = clamp((lt - IT - 0.20) / 0.18); lab(c, 516, yv(180), "REAL: 180 \u00b0C", WHITE, r_, 62, (0.86, 0.14, 0.08))
    if ck > 0:
        guy(c, 250, 1960 + 300 * (1 - ck), 1.42, t, mood="happy", armF=1.45, elbF=0.35, armB=1.25, elbB=0.45); hx, hy = headxy(250, 1960 + 300 * (1 - ck), 1.42); hatfor(c, "chef", hx, hy - 6, 1.42); cakelet(c, 545, 1660 + 300 * (1 - ck), 1.12, t, lerp(0.3, 1.0, eio((lt - IT - 0.7) / 0.4))); [scurve(c, [(490 + 56 * k + 10 * math.sin(j + t * 5), 1500 + 300 * (1 - ck) - 30 * j) for j in range(4)], 8, WHITE, 0.6 * ck) for k in range(3)]
    c.restore()


# ================================================================== 8  THE WALLS CLOSE IN
def goowalls(c, t, gap, soft, kiss=0.0, y0=-200, y1=2200):
    """Two rock faces with the hole between them. gap(y) = half width; soft 0 stone .. 1 plastic."""
    base = mix((0.52, 0.45, 0.48), (0.93, 0.46, 0.30), soft)
    for sd in (-1, 1):
        ys = list(range(y0, y1 + 1, 40)); e = lambda y: 540 + sd * (gap(y) + (10 * math.sin(y * 0.05 + sd) + 6 * math.sin(y * 0.13)) * (1 - soft) + 12 * soft * math.sin(y * 0.012 + t * 3.0 + sd)); P = [(e(y), y) for y in ys]; c.new_path(); c.move_to(540 + sd * 900, y0); [c.line_to(*p) for p in P]; c.line_to(540 + sd * 900, y1); c.close_path(); c.set_source(lgrad(c, 540 + sd * 60, 0, 540 + sd * 620, 0, mix(base, WHITE, 0.12), mix(base, INK, 0.30))); c.fill_preserve(); c.save(); c.clip()
        if soft < 1: R = random.Random(4 + sd); [poly(c, [(x + r * math.cos(a_ * TAU / 6 + k), y + r * 0.7 * math.sin(a_ * TAU / 6 + k)) for a_ in range(6)], mix(base, WHITE if R.random() > 0.5 else INK, R.uniform(0.05, 0.18)), 0.8 * (1 - soft)) for k, (x, y, r) in enumerate((540 + sd * R.uniform(60, 640), R.uniform(0, 1920), R.uniform(30, 80)) for _ in range(46))]
        if soft > 0: [scurve(c, [(540 + sd * (gap(y) + 60), y - 60), (540 + sd * (gap(y) + 34), y), (540 + sd * (gap(y) + 60), y + 60)], 16, WHITE, 0.34 * soft) for y in (420, 760, 1500, 1800)]
        c.restore(); line(c, P, 13, mix(base, WHITE, 0.34)); 
    return base


def wallface(c, x, y, s, sd, t, mood, look, lid):
    c.save(); c.translate(x, y); SS(c, s); gface(c, t, mood, look, 0.5 + sd, y=0, gap=44, r=26, lid=lid); c.restore()


def s_soft(c, t, lt, d):
    SO = L("soft", 8, "soft", 1, 1.0) - 0.10; PL = L("soft", 8, "plastic", 1, 1.9) - 0.1; k = eio((lt - SO) / 0.45); b_ = back(clamp((lt - SO) / 0.5)) * 0.5 + 0.5 * eio((lt - PL) / 0.4); gap = lambda y: lerp(196, 196 - 74 * b_ * math.exp(-((y - 1080) / 420) ** 2) - 40 * b_, 1); c.save(); cam(c, 540, 975, lerp(1.0, 1.08, eio(lt / d))); rect(c, -300, -300, 1800, 2800, (0.12, 0.05, 0.05)); glow(c, 540, 1700, 620, (1.0, 0.42, 0.10), 0.55); pipeseg(c, 540, -300, 1010, 104); tricone(c, 540, 1330 + 6 * math.sin(t * 20) * (1 - k), 1.02, t, 1 - 0.85 * k); base = goowalls(c, t, gap, k)
    md = "calm_shut" if lt < SO else "smug"; [wallface(c, 540 + sd * (gap(860) + 176), 860, 1.72, sd, t, md, (-sd * 0.9, 0.2), mix(base, INK, 0.12)) for sd in (-1, 1)]
    c.save(); c.translate(540, 1206); gface(c, t, "worry" if lt < PL else "scream", (0.6 * math.sin(t * 6), 0), 0.2, y=0, gap=28, r=17, cheeks=False); c.restore()
    if k > 0: [ell(c, 540 + sd * (gap(y) - 6), y + 40 * ((t * 0.7 + j * 0.3) % 1), 15, 22, mix(base, WHITE, 0.2), k) for sd in (-1, 1) for j, y in enumerate((520, 1420, 1640))]
    c.restore()


def s_closing(c, t, lt, d):
    PU, HO, CL = L("closing", 8, "pulled", 1, 0.7), L("closing", 8, "hole", 1, 1.8), L("closing", 8, "close", 1, 2.7) - 0.05; up = 1900 * eio((lt - PU) / (HO - PU + 0.2)); k = eio((lt - HO + 0.15) / (CL - HO + 0.30)); y0_ = lerp(1500, 1010, k); gap = lambda y: lerp(118, lerp(118, 5, clamp(1.0 - abs(y - 1010) / 1100) ** 0.6 if y < 1010 else 1.0), k); c.save(); cam(c, 540, lerp(975, 1000, k), lerp(1.02, 1.16, eio((lt - HO) / 1.0))); rect(c, -300, -300, 1800, 2800, (0.12, 0.05, 0.05)); glow(c, 540, 1900, 620, (1.0, 0.42, 0.10), 0.5 * (1 - k)); pipeseg(c, 540, -300, 1010 - up, 104) if 1010 - up > -290 else None; tricone(c, 540, 1330 - up, 1.02, t, 0.2) if up < 1700 else None; base = goowalls(c, t, gap, 1.0)
    if up < 1500: c.save(); c.translate(540, 1206 - up); gface(c, t, "whee", (0, -0.9), 0.2, y=0, gap=28, r=17, cheeks=False); c.restore(); [line(c, [(540 + q, 1420 - up), (540 + q, 1600 - up)], 8, WHITE, 0.5 * clamp((lt - PU) / 0.2)) for q in (-60, 0, 60)]
    puck = clamp((lt - CL + 0.35) / 0.2); md = "smug" if lt < HO + 0.2 else "asleep"
    for sd in (-1, 1):
        X = 540 + sd * (gap(960) + 190); wallface(c, X, 940, 1.86, sd, t, md, (-sd * 0.9, 0), mix(base, INK, 0.12))
        if puck > 0: bx = 540 + sd * (gap(1010) + 16); ell(c, bx + sd * 34, 1036, 52 * puck, 44 * puck, (0.86, 0.16, 0.24)); ell(c, bx + sd * 20, 1016, 44 * puck, 26 * puck, (0.98, 0.34, 0.42)); ell(c, bx + sd * 20, 1058, 44 * puck, 24 * puck, (0.94, 0.26, 0.34))
    hk = back(clamp((lt - CL) / 0.3)); heart(c, 540, 700 - 60 * clamp((lt - CL) / 0.8), 92 * hk, rot=0.08 * math.sin(t * 5)) if hk > 0 else None; [heart(c, 540 + sd * 120, 800 - 120 * clamp((lt - CL - 0.1) / 0.8), 36 * hk, a=0.9) for sd in (-1, 1)] if hk > 0 else None; c.restore()


# ================================================================== 9  TWENTY YEARS LATER
def beard_(c, x, y, s, k, face=1, col=(0.93, 0.94, 0.97)):
    if k <= 0: return
    hx, hy = headxy(x, y, s, face); c.save(); c.translate(hx, hy); c.scale(s * face, s); blob(c, [(-52, 20), (-46, 60 + 30 * k), (0, 70 + 130 * k), (52, 60 + 30 * k), (66, 20), (44, 34), (20, 30), (-16, 34)], col); [scurve(c, [(q, 56), (q * 0.9 + 2, 70 + 44 * k), (q * 0.6 + 4, 74 + 84 * k)], 4, (0.74, 0.78, 0.86)) for q in (-24, 6, 34)]; blob(c, [(-10, 34), (20, 26), (50, 34), (36, 46), (20, 40), (2, 46)], col); c.restore()


def s_giveup(c, t, lt, d):
    YR, GU = L("giveup", 9, "years", 1, 1.3), L("giveup", 9, "gave", 1, 2.0) + 0.04; bk = eio((lt - 0.15) / (YR - 0.05)); off = clamp((lt - GU) / 0.12); c.save(); u = eio(lt / d); cam(c, 540, lerp(1010, 1050, u), lerp(1.0, 1.09, u)); sky3(c, mix((0.16, 0.36, 0.56), (0.04, 0.07, 0.20), off), mix((0.52, 0.66, 0.78), (0.12, 0.20, 0.38), off), mix((0.92, 0.84, 0.76), (0.30, 0.42, 0.58), off), 1400); blit(c, layer("gv", 1500, 2300, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1500, 2300, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), snowland(q, 1500, 1400, 6), drilltower(q, 750, 1424, 1.0))), -210, 0)
    if off > 0: c.save(); c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgba(0.34, 0.42, 0.72, off); c.paint(); c.restore()
    if off < 1: [rr(c, 540 + px, 1264, 44, 54, 5, (1.0, 0.92, 0.60), 1 - off) or glow(c, 562 + px, 1290, 70, (1.0, 0.86, 0.46), 0.40 * (1 - off)) for px in (-392, -326, -260, -196, 170, 240, 310, 380)]; glow(c, 540, 350, 100, (1.0, 0.3, 0.2), (0.5 + 0.5 * math.sin(t * 8)) * (1 - off))
    R = random.Random(3)
    if lt < YR + 0.5:
        for k in range(16): v = lt * 1.05 - 0.07 * k; (c.save(), c.translate(lerp(-140, 1240, clamp(v)), 620 + 260 * math.sin(k * 1.9) + 90 * math.sin(v * 8 + k)), c.rotate(v * 5 + k), rr(c, -44, -52, 88, 104, 8, WHITE), rect(c, -44, -52, 88, 28, RED), [rect(c, -30 + 22 * j, -10 + 20 * i, 13, 11, (0.70, 0.74, 0.82)) for i in range(2) for j in range(3)], c.restore()) if 0 < v < 1 else None
    for k, (x, s, fc) in enumerate(((210, 1.52, 1), (880, 1.52, -1))): sovman(c, k, x, 1780, s, t, face=fc, mood="happy" if lt < 0.3 else ("calm" if lt < GU else "worried"), armF=0.9 if lt < GU else 0.15, elbF=0.9 if lt < GU else 0.0, armB=-0.2); beard_(c, x, 1780, s, bk, fc)
    if lt > GU - 0.05: k = clamp((lt - GU + 0.05) / 0.16); rustlid(c, 540, lerp(1200, 1660, k * k), 170, t, 0.42)
    snowfall(c, t, 80, 0.85); c.restore()


def s_third(c, t, lt, d):
    TH, CR = L("third", 9, "third", 1, 0.9) - 0.08, L("third", 9, "crust", 1, 2.0) - 0.1; c.save(); cam(c, 540, 975, lerp(1.10, 1.0, eio(lt / 1.2)) + 0.03 * lt / d); sky3(c, (0.05, 0.10, 0.28), (0.16, 0.34, 0.56), (0.46, 0.68, 0.82), 700); starfield(c, t, 0.7, 40, 4); A, B = 560, 1520
    blit(c, layer("thd", 1300, 2600, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1300, 2600, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), strata(q, 1300, A + 20, B, 8, band=160), spath(q, [(-60, A + 2), (300, A - 10), (650, A), (1000, A - 12), (1360, A + 4), (1360, A + 66), (1000, A + 50), (650, A + 72), (300, A + 52), (-60, A + 74)]), q.set_source(lgrad(q, 0, A - 10, 0, A + 70, SNOW, SNOWD)), q.fill(), drilltower(q, 650, A + 6, 0.30))), -110, 0)
    c.save(); c.rectangle(-300, B, 1800, 900); c.clip(); mt = layer("mtile", 1200, 1200, lambda q: mantletile(q, 1200, 1200)); blit(c, mt, -60, B - 100); g = cairo.LinearGradient(0, B, 0, 2000); g.add_color_stop_rgba(0, 1.0, 0.50, 0.12, 0.55); g.add_color_stop_rgba(1, 1.0, 0.36, 0.04, 0.75); c.set_source(g); c.paint(); c.restore(); line(c, [(-300, B), (1500, B)], 14, (1.0, 0.76, 0.34))
    D3 = (B - A) / 3; g_ = eio((lt - 0.15) / (TH - 0.05)); deepwall(c, 540, 46, A - 4, A + D3 * g_, 3, 0.4); [line(c, [(120 if k in (0, 3) else 150, A + D3 * k), (960 if k in (0, 3) else 930, A + D3 * k)], 7, WHITE, 0.9 * clamp((lt - TH) / 0.2)) for k in range(4)]
    for k in range(3): a_ = back(clamp((lt - TH - 0.10 * k) / 0.2)); X, Y = 250, A + D3 * (k + 0.5); (ell(c, X, Y + 6, 74 * a_, 74 * a_, (0, 0, 0), 0.25), ell(c, X, Y, 72 * a_, 72 * a_, GREEN if k == 0 else (0.34, 0.32, 0.40)), txt(c, str(k + 1), X, Y, 92 * a_, WHITE)) if a_ > 0 else None
    a_ = clamp((lt - CR) / 0.2); lab(c, 800, A + D3 * 1.5, "CRUST", INK, a_, 66); lab(c, 800, B + 150, "MANTLE", WHITE, clamp((lt - CR - 0.15) / 0.2), 66, (0.80, 0.20, 0.06)); c.restore()


# ================================================================== 10  AN APPLE
def s_apple(c, t, lt, d):
    AP, SK = L("apple", 10, "apple", 1, 1.0) - 0.12, L("apple", 10, "even", 1, 2.4) - 0.20; k = back(clamp((lt - AP) / 0.28)); zz = eio((lt - SK) / 0.75); g = cairo.RadialGradient(540, 960, 60, 540, 960, 1250); g.add_color_stop_rgb(0, 0.74, 0.90, 0.56); g.add_color_stop_rgb(1, 0.12, 0.42, 0.34); c.set_source(g); c.paint(); srays(c, 540, 960, t, WHITE, 16, 0.12); c.save()
    if zz < 1:
        z = math.exp(zz * math.log(9.0)); c.save(); fx, fy = 540, lerp(960, 560, eio(zz * 1.3)); c.translate(540, lerp(960, 900, zz)); SS(c, z); c.translate(-fx, -fy); r = 372
        if k <= 0: globe(c, 540, 960, r, t, 31, 40)
        else: apple(c, 540, 975, r * lerp(0.9, 1.0, k), t); drilltower_small(c, 540 + 60, 975 - r * 0.90, 0.10)
        c.restore()
    if zz > 0.55:
        a_ = clamp((zz - 0.55) / 0.35); c.push_group(); sky3(c, (0.46, 0.76, 0.58), (0.72, 0.90, 0.62), (0.90, 0.97, 0.74), 900); blob(c, [(-100, 860), (300, 806), (560, 796), (860, 812), (1200, 872), (1200, 2300), (-100, 2300)], (0.46, 0.02, 0.06)); blob(c, [(-100, 876), (300, 822), (560, 812), (860, 828), (1200, 888), (1200, 2300), (-100, 2300)], (0.90, 0.14, 0.14)); blob(c, [(-100, 1240), (300, 1186), (560, 1176), (860, 1192), (1200, 1252), (1200, 2300), (-100, 2300)], (1.0, 0.95, 0.78)); R = random.Random(6); [ell(c, R.uniform(0, 1080), R.uniform(1300, 1900), R.uniform(8, 20), R.uniform(6, 12), (0.94, 0.86, 0.60), 0.6) for _ in range(50)]; [ell(c, R.uniform(0, 1080), R.uniform(930, 1150), 9, 7, (1.0, 0.70, 0.50), 0.8) for _ in range(34)]
        gr = eio((lt - SK - 0.5) / 0.4); deepwall(c, 540, 40, 806, 806 + 124 * gr, 3, 0.0); drilltower_small(c, 540, 812, 0.42); lab(c, 836, 1040, "SKIN", INK, clamp((lt - SK - 0.55) / 0.2), 66)
        w = 10 * math.sin(t * 5); up = back(clamp((lt - SK - 0.75) / 0.35))
        if up > 0: ell(c, 330, 1560, 128, 60, (0.70, 0.52, 0.28)); c.save(); c.rectangle(0, 900, 700, 660); c.clip(); scurve(c, [(330, 1640), (326 + w, 1560 - 60 * up), (344 - w, 1500 - 110 * up), (330 + w, 1450 - 130 * up)], 104, (0.36, 0.66, 0.24)); scurve(c, [(330, 1640), (326 + w, 1560 - 60 * up), (344 - w, 1500 - 110 * up), (330 + w, 1450 - 130 * up)], 84, (0.58, 0.86, 0.36)); c.restore(); c.save(); c.translate(330 + w, 1450 - 130 * up); ell(c, 0, 0, 74, 70, (0.36, 0.66, 0.24)); ell(c, 0, 0, 65, 61, (0.58, 0.86, 0.36)); gface(c, t, "grin", (0.7, -0.8), 0.4, y=-12, gap=27, r=18, lid=(0.58, 0.86, 0.36)); c.restore()
        guy(c, 800, 826, 0.62, t, face=-1, mood="worried", armF=0.9, elbF=1.2, armB=-0.4); c.pop_group_to_source(); c.paint_with_alpha(a_)
    c.restore()


def drilltower_small(c, x, y, s): blit(c, layer(f"dts{s}", int(960 * s) + 20, int(1120 * s) + 20, lambda q: drilltower(q, 440 * s + 10, 1100 * s + 10, s), 1.6), x - 440 * s - 10, y - 1100 * s - 10)
