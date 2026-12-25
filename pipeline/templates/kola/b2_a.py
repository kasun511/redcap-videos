# ================================================================== 0  THE HOLE IS AS WIDE AS A PLATE
GY = 1030; PR = 156                                                                         # ground line, and the radius of both the plate and the hole


def lights(c, t, y=640, a=1.0):
    """northern lights in narrow columns that meet exactly, drawn small and scaled up, so no thin lines show"""
    sm = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 300); q_ = cairo.Context(sm)
    for b, (col, yy, amp, h) in enumerate((((0.20, 0.95, 0.62), y, 90, 420), ((0.25, 0.75, 0.95), y - 150, 70, 360), ((0.72, 0.35, 0.95), y - 260, 60, 300))):
        for i in range(0, 1080, 8):
            f = i * 0.006 + b * 2; top = yy + math.sin(f + t * 0.5) * amp + math.sin(f * 2.7 - t * 0.7) * amp * 0.4; q = 0.40 + 0.35 * math.sin(f * 3.1 + t * 1.3 + b); y0, y1 = int((top - h) / 4), int(top / 4) + 1; g = cairo.LinearGradient(0, (top - h) / 4, 0, top / 4)
            g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(0.72, *col, 0.34 * q * a); g.add_color_stop_rgba(1, *mix(col, WHITE, 0.3), 0); q_.rectangle(i // 4, y0, 2, y1 - y0); q_.set_source(g); q_.fill()
    c.save(); c.scale(4, 4); p = cairo.SurfacePattern(sm); p.set_filter(cairo.FILTER_BILINEAR); p.set_extend(cairo.EXTEND_PAD); c.set_source(p); c.rectangle(0, 0, 270, 300); c.fill(); c.restore()


def arctic(c, t, a=1.0):
    sky3(c, (0.03, 0.06, 0.20), (0.08, 0.20, 0.42), (0.30, 0.56, 0.70), 1100); starfield(c, t, 0.9, 70, 6); lights(c, t, 640, a)


def hookground(q):
    q.set_operator(cairo.OPERATOR_SOURCE); rect(q, 0, 0, 1500, 2600, (0, 0, 0), 0.0); q.set_operator(cairo.OPERATOR_OVER); strata(q, 1500, GY + 30, 2600, 2); spath(q, [(-60, GY + 8), (380, GY - 6), (760, GY), (1120, GY - 8), (1560, GY + 10), (1560, GY + 86), (1120, GY + 70), (760, GY + 92), (380, GY + 72), (-60, GY + 94)]); q.set_source(lgrad(q, 0, GY - 10, 0, GY + 90, SNOW, SNOWD)); q.fill()


def s_plate(c, t, lt, d, back_=False):
    DN = WORD(0, "dinner", 1, 2.9) - 0.16 if not back_ else 99; FALL = d - 0.62 if not back_ else 99; u = lt / d; fk = back(clamp((lt - DN) / 0.24)); fl = clamp((lt - FALL) / 0.26); land = clamp((lt - FALL - 0.26) / 0.2)
    c.save(); arctic(c, t); x_, y_, z_, r_ = keys(lt, [(0, 540, 960, 1.0, 0.0), (FALL if not back_ else 9, 540, 975, 1.07, 0.0), (d if not back_ else 10, 540, 990, 1.13, 0.0)]); sx, sy = shake(t, 0.6 * (1 - land)) if fl >= 1 else (0, 0); cam(c, x_ + sx, y_ + sy, z_, r_)
    blit(c, layer("hkfar", 1500, 1200, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1500, 1200, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), hills(q, GY - 90, (0.20, 0.34, 0.54), 5, 70, -100, 1600, 1200, 110), hills(q, GY - 36, (0.40, 0.58, 0.76), 8, 36, -100, 1600, 1200, 90), drilltower(q, 1130, GY - 16, 0.36, True))), -210, 0); blit(c, layer("hkg", 1500, 2600, hookground), -210, 0); deepwall(c, 540, 2 * PR, GY - 4, 2500, 2, 0.35)
    ry = 40; ell(c, 540, GY + 2, PR + 9, ry + 5, (0.30, 0.22, 0.20)); ell(c, 540, GY + 2, PR, ry, (0.10, 0.09, 0.14)); poly(c, [(540 - PR, GY + 2), (540 + PR, GY + 2), (540 + PR, GY + 60), (540 - PR, GY + 60)], (0.10, 0.09, 0.14))
    [line(c, [(540 + sd * (PR + 34), y), (540 + sd * (PR + 34 + (46 if k % 5 == 0 else 24)), y)], 6 if k % 5 == 0 else 4, WHITE, 0.7) for sd in (-1, 1) for k, y in enumerate(range(GY + 150, 2400, 64))]
    PY = lerp(700, GY - 6, fl * fl); sq = lerp(1.0, 0.27, fl); da = 1 - clamp((lt - FALL) / 0.12)
    if da > 0:
        ds = (t * 90) % 40; [line(c, [(540 + sd * PR, y), (540 + sd * PR, min(y + 22, GY - 22))], 7, GOLD, da) for sd in (-1, 1) for y in [716 + ds + 40 * k for k in range(int((GY - 30 - 716 - ds) / 40) + 1)]]
        aa = clamp((lt - 0.25) / 0.2) * da if not back_ else 0; yy = GY - 76; arrow(c, 540, yy, 540 - PR + 8, yy, GOLD, 13, aa); arrow(c, 540, yy, 540 + PR - 8, yy, GOLD, 13, aa); lab(c, 540, yy, "23 CM", INK, aa, 50, GOLD)
    sw = 0.035 * math.sin(t * 2.6) * (1 - fl); dish(c, 540, PY, PR, t, sq, rot=sw)
    if fk > 0 and da > 0: fork(c, lerp(200, 336, fk), 690, 1.12, -0.06, ); knife(c, lerp(900, 750, fk), 690, 1.12, 0.06)
    if land > 0 and land < 1: [ell(c, 540 + sd * (PR + 60 * land + 30 * k), GY - 10 - 40 * land, 30 * (1 - land) + 8, 22 * (1 - land) + 6, SNOW, 1 - land) for sd in (-1, 1) for k in range(3)]
    guy(c, 196, GY + 8, 1.22, t, mood="happy" if lt < FALL else "scared", armF=1.30 if da > 0 else 0.9, elbF=0.30 + 0.05 * math.sin(t * 5), armB=0.75, elbB=0.9, lean=0.05); snowfall(c, t, 60, 0.8); c.restore()


# ================================================================== 1  THE RUSTY LID, AND THE FALL
def ruinland(q):
    q.set_operator(cairo.OPERATOR_SOURCE); rect(q, 0, 0, 1700, 2300, (0, 0, 0), 0.0); q.set_operator(cairo.OPERATOR_OVER); snowland(q, 1700, 1180, 4, (0.22, 0.36, 0.56)); drilltower(q, 620, 1200, 0.72, True); [line(q, [(1130 + 120 * k, 1206), (1130 + 120 * k + 16 * (-1) ** k, 1030)], 13, (0.44, 0.30, 0.24)) for k in range(4)]; line(q, [(1120, 1070), (1510, 1098)], 5, (0.44, 0.30, 0.24)); rr(q, 230, 1216, 150, 90, 12, (0.46, 0.30, 0.22)); ell(q, 300, 1218, 84, 22, SNOW)


def s_lid(c, t, lt, d):
    NO = L("lid", 1, "far", 1, 2.3); x_, y_, z_, r_ = keys(lt, [(0, 500, 1296, 1.44, 0.0), (0.55, 505, 1286, 1.38, 0.0), (1.55, 540, 1130, 1.02, 0.0), (d, 540, 1100, 1.0, 0.0)]); c.save(); arctic(c, t); cam(c, x_, y_, z_, r_); blit(c, layer("ruin", 1700, 2300, ruinland), -310, 0); sw = eio((lt - 0.10) / 0.7)
    rustlid(c, 540, 1440, 250, t, 0.44, 1 - sw); R = random.Random(int(t * 24))
    if 0 < sw < 1: [ell(c, 540 + 250 * math.cos(q) * (0.6 + 1.2 * sw), 1420 + 90 * math.sin(q) - 90 * sw, 34 * (1 - sw) + 6, 26 * (1 - sw) + 5, SNOW, 1 - sw) for q in (0.3, 0.9, 1.7, 2.6, 3.6, 4.6, 5.5)]
    guy(c, 236, 1520, 1.24, t, mood="calm", armF=1.0 + 0.5 * math.sin(t * 9) * (1 - sw), elbF=0.4, armB=0.6, elbB=0.7, lean=0.16, holdF=lambda q, hx, hy: (line(q, [(hx - 10, hy - 90), (hx + 40, hy + 60)], 13, (0.70, 0.48, 0.28)), rr(q, hx + 14, hy + 54, 66, 26, 8, (0.36, 0.26, 0.20)), [line(q, [(hx + 20 + 14 * k, hy + 78), (hx + 16 + 14 * k, hy + 108)], 7, (0.92, 0.80, 0.52)) for k in range(5)]) and None); snowfall(c, t, 80, 0.9); c.restore()
    g_ = back(clamp((lt - NO + 0.12) / 0.3))
    if g_ > 0:
        gx, gy, gr = 800, 640, 200 * g_; ell(c, gx, gy, gr + 14, gr + 14, WHITE); globe(c, gx, gy, gr, t, 31, 52); py = gy - gr * math.sin(math.radians(69.4 - 52)); px = gx; pu = back(clamp((lt - NO - 0.35) / 0.25))
        if pu > 0: k = 1.5 * pu; ell(c, px, py, 24 * k * (0.6 + 0.4 * math.sin(t * 6)), 24 * k * (0.6 + 0.4 * math.sin(t * 6)), RED, 0.35); poly(c, [(px, py), (px - 24 * k, py - 46 * k), (px + 24 * k, py - 46 * k)], RED); ell(c, px, py - 54 * k, 28 * k, 28 * k, RED); ell(c, px, py - 54 * k, 11 * k, 11 * k, WHITE); lab(c, gx, gy + gr + 30, "KOLA, RUSSIA", WHITE, clamp((lt - NO - 0.5) / 0.2), 42, (0.76, 0.16, 0.18))


def s_plunge(c, t, lt, d):
    KM = L("plunge", 1, "kilometres", 1, 1.8); END = min(d - 0.35, KM + 0.55); v = keys(lt, [(0, 0.0), (END, 1.0)])[0] if False else ease(clamp(lt / END)) ** 1.0; pos = 34 * v; hot = clamp((v - 0.55) / 0.45); rot = 0.35 * v; c.save(); sx, sy = shake(t, 0.5 * (lt < END) + 1.4 * max(0, 1 - (lt - END) / 0.3) * (lt > END)); cam(c, 540 + sx, 960 + sy, 1.0, 0.0); cx_, cy_ = 540, 1010; rect(c, -100, -100, 1300, 2200, (0.05, 0.03, 0.05)); CC = [(0.52, 0.46, 0.50), (0.62, 0.50, 0.46), (0.44, 0.40, 0.48), (0.68, 0.50, 0.40), (0.50, 0.40, 0.42)]
    rings = []
    for k in range(-1, 24):
        z = k - (pos % 1) + 0.02
        if z < 0.05: z = 0.05 if k > -1 else None
        if z is None: continue
        rings.append((z, k + int(pos)))
    for z, idx in sorted(rings, key=lambda q: q[0]):                                                 # near rings first, each hole is drawn darker inside
        r = 1900 / (z + 0.62); R = random.Random(idx * 31 + 5); n = 22; P = [(cx_ + r * R.uniform(0.91, 1.07) * math.cos(j * TAU / n + rot + idx * 0.13), cy_ + r * R.uniform(0.91, 1.07) * math.sin(j * TAU / n + rot + idx * 0.13)) for j in range(n)]; base = mix(CC[idx % 5], (0.92, 0.34, 0.10), 0.62 * hot); f = math.exp(-z * 0.17); col = mix((0.05, 0.03, 0.05), base, f * 0.98); poly(c, P, col); line(c, P + [P[0]], max(2, 34 / (z + 1)), mix(col, WHITE, 0.18), 0.8)
        for j in range(0, n, 2): an = j * TAU / n + rot + idx * 0.13 + 0.1; line(c, [(cx_ + r * 0.96 * math.cos(an), cy_ + r * 0.96 * math.sin(an)), (cx_ + r * 0.76 * math.cos(an + 0.02), cy_ + r * 0.76 * math.sin(an + 0.02))], max(1.5, 22 / (z + 1)), mix(col, INK, 0.45), 0.6)
    glow(c, cx_, cy_, 200 + 240 * hot, (1.0, 0.42, 0.12), 0.25 + 0.65 * hot); pr = lerp(250, 120, clamp(lt / END)) + 10 * math.sin(t * 9); dish(c, cx_ + 50 * math.sin(t * 3.1) * (lt < END), cy_ + 40 * math.cos(t * 2.7) * (lt < END), pr, t, 0.55 + 0.42 * math.cos(t * 7.0) if lt < END else 0.42, rot=0.6 * math.sin(t * 4)); R = random.Random(int(t * 30)); [line(c, [(cx_ + 420 * math.cos(q), cy_ + 420 * math.sin(q)), (cx_ + 1300 * math.cos(q), cy_ + 1300 * math.sin(q))], 7, WHITE, 0.16) for q in [R.uniform(0, TAU) for _ in range(12)] if lt < END]
    c.restore(); m = int(round(12262 * v)); led(c, f"{m:,} M", 540, 500, 104, (1.0, 0.40, 0.22) if lt >= END else (0.36, 1.0, 0.62), 640)


# ================================================================== 2  EVEREST GOES IN
def evground(q): q.set_operator(cairo.OPERATOR_SOURCE); rect(q, 0, 0, 1300, 2600, (0, 0, 0), 0.0); q.set_operator(cairo.OPERATOR_OVER); strata(q, 1300, 640, 2600, 5); spath(q, [(-60, 598), (300, 586), (650, 596), (1000, 584), (1360, 600), (1360, 676), (1000, 660), (650, 682), (300, 662), (-60, 684)]); q.set_source(lgrad(q, 0, 580, 0, 680, SNOW, SNOWD)); q.fill()


def s_everest(c, t, lt, d):
    # drawn to scale: 12,262 m of hole = 1,080 px, so 8,849 m of mountain = 779 px and the gap is 301 px
    EV, DW, TH = L("everest", 2, "everest", 1, 0.8), L("everest", 2, "there", 1, 1.7), L("everest", 2, "three", 1, 3.2); G0, G1 = 596, 1676; hM = 1080 * 8849 / 12262; f = clamp((lt - 0.62) / 0.78); yb = lerp(330, G1, f * f); im = clamp((lt - 1.40) / 0.45); sx, sy = shake(t, 2.0 * (1 - im)) if lt > 1.40 else (0, 0); c.save(); sky3(c, (0.10, 0.42, 0.78), (0.46, 0.78, 0.94), (0.90, 0.96, 1.0), 760); x_, y_, z_, r_ = keys(lt, [(0, 540, 762, 1.0, 0.0), (TH - 0.2, 540, 772, 1.0, 0.0), (TH + 0.5, 540, 708, 1.12, 0.0), (d, 540, 704, 1.15, 0.0)]); cam(c, x_ + sx, y_ + sy, z_, r_); [cloudp(c, 100 + 380 * k + 12 * t % 80, 430 + 60 * (k % 2), 0.9, WHITE, 0.85, k) for k in range(3)]
    blit(c, layer("evg", 1300, 2600, evground), -110, 0); deepwall(c, 540, 560, G0 - 4, G1 + 20, 5, 0.55); hot = 0.4 + 0.1 * math.sin(t * 4); glow(c, 540, G1, 330, (1.0, 0.42, 0.12), hot)
    c.save(); c.rectangle(-300, -400, 1700, G1 + 414); c.clip(); blit(c, layer("evm", 620, 800, lambda q: everest(q, 310, 796, 560, hM), 1.4), 540 - 310, yb - 796); c.restore()
    if lt > 1.40: [ell(c, 540 + sd * (90 + 70 * k + 90 * im), G1 - 20 - 50 * im * (k % 2 + 0.4), 60 * (0.4 + im), 44 * (0.4 + im), (0.80, 0.74, 0.72), 0.7 * (1 - im)) for sd in (-1, 1) for k in range(3)]
    flag = yb - hM; line(c, [(540, flag + 4), (540, flag - 66)], 7, WHITE); w = 7 * math.sin(t * 7); blob(c, [(540, flag - 66), (574, flag - 70 + w), (612, flag - 60 - w), (612, flag - 26 - w), (574, flag - 34 + w), (540, flag - 30)], RED)
    gp = clamp((lt - TH + 0.12) / 0.22); dimline(c, 752, G0 + 6, G1 - hM, GOLD, gp); lab(c, 752, (G0 + G1 - hM) / 2, "3,413 M", INK, gp, 50, GOLD)
    guy(c, 176, G0 + 4, 0.86, t, mood="scared" if lt > 1.35 else "happy", lean=0.24, armF=0.9, elbF=0.5, armB=-0.7); lab(c, 806, max(420, yb - 0.52 * hM) if lt > 0.4 else 420, "8,849 M", WHITE, clamp((lt - 1.10) / 0.15) * (1 - gp), 46, (0.20, 0.34, 0.60)); c.restore()


# ================================================================== 3  1970, AND NOT FOR OIL
def retro(c, t, x=540, y=1000): g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgb(0, 0.16, 0.46, 0.52); g.add_color_stop_rgb(1, 0.98, 0.78, 0.46); c.set_source(g); c.rectangle(-400, -400, 1900, 2800); c.fill(); srays(c, x, y, t, (1.0, 0.90, 0.62), 18, 0.20, 2200)


def s_soviet(c, t, lt, d):
    Y70 = L("soviet", 3, "1970", 1, 1.6) - 0.12; u = eio(lt / d); up = back(clamp((lt - 0.05) / 0.55)); c.save(); cam(c, 540, lerp(1040, 1010, u), lerp(1.10, 1.0, u)); retro(c, t, 640, 1000); blit(c, layer("sv", 1500, 2300, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1500, 2300, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), snowland(q, 1500, 1400, 6, (0.36, 0.58, 0.68)))), -210, 0)
    c.save(); c.rectangle(-400, -600, 2000, 2030); c.clip(); blit(c, layer("svt", 1000, 1150, lambda q: drilltower(q, 470, 1120, 1.0), 1.0), 640 - 470, 1424 - 1120 + 1150 * (1 - up)); c.restore(); [ell(c, 640 + sd * (150 + 120 * k), 1424, 80, 26, SNOW) for sd in (-1, 1) for k in range(3)]; [ell(c, 610 + 26 * math.sin(k * 2 + t), 270 - 60 * k + 300, 30 + 14 * k, 26 + 12 * k, WHITE, 0.0) for k in range(3)]
    for k, (x, s, fc) in enumerate(((150, 1.18, 1), (930, 1.24, -1), (420, 0.92, 1))): wv = math.sin(t * 8 + k); sovman(c, k, x, 1640 - 60 * (k == 2), s, t, face=fc, mood="happy", armF=2.4 + 0.3 * wv, elbF=0.3, armB=-0.3)
    k = back(clamp((lt - Y70) / 0.25))
    if k > 0: c.save(); c.translate(262, 730); c.rotate(-0.07); SS(c, k); shadow_rr(c, -170, -190, 340, 380, 26, (0.98, 0.96, 0.90)); rr(c, -170, -190, 340, 106, 26, RED); rect(c, -170, -120, 340, 36, RED); txt(c, "MAY", 0, -132, 70, WHITE); txt(c, "1970", 0, 50, 140, INK); [ell(c, q, -192, 13, 20, (0.44, 0.48, 0.58)) for q in (-90, 90)]; c.restore()
    snowfall(c, t, 60, 0.85); c.restore()


def oildrum(c, x, y, s, t, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); rr(c, -86, -240, 172, 240, 20, (0.10, 0.10, 0.13)); rr(c, -78, -236, 40, 232, 16, (0.32, 0.32, 0.38)); [rect(c, -90, q, 180, 15, (0.24, 0.24, 0.30)) for q in (-170, -84)]; ell(c, 0, -240, 86, 20, (0.24, 0.24, 0.30)); ell(c, 0, -240, 70, 14, (0.06, 0.06, 0.08)); oildrop(c, 0, -116, 28, t, face=False); c.restore()


def s_curious(c, t, lt, d):
    OI, WA, KN = L("curious", 3, "oil", 1, 0.5), L("curious", 3, "wanted", 1, 1.5), L("curious", 3, "know", 1, 1.9); c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 1130, 1.12, 0.0), (OI + 0.35, 540, 1130, 1.08, 0.0), (KN, 540, 1190, 1.22, 0.0), (d, 540, 1200, 1.28, 0.0)]); cam(c, x_, y_, z_, r_); retro(c, t, 540, 1500); blit(c, layer("cu", 1500, 2300, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1500, 2300, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), snowland(q, 1500, 1390, 9, (0.36, 0.58, 0.68)))), -210, 0)
    ell(c, 540, 1520, 206, 70, (0.62, 0.70, 0.82)); ell(c, 540, 1514, 186, 58, (0.12, 0.10, 0.15)); lg = eio((lt - WA) / 0.3); lgx = cairo.LinearGradient(0, 700, 0, 1512); lgx.add_color_stop_rgba(0, 1.0, 0.94, 0.60, 0.0); lgx.add_color_stop_rgba(1, 1.0, 0.94, 0.60, 0.34 * lg); c.new_path(); c.move_to(400, 1512); c.line_to(680, 1512); c.line_to(840, 700); c.line_to(240, 700); c.close_path(); c.set_source(lgx); c.fill()
    ki = OI + 0.06; k_ = clamp((lt - ki) / 0.6); dx = 560 * k_; oildrum(c, 540 + (1 if lt > ki else 0) * dx * 1.5, 1530 - 420 * math.sin(math.pi * min(1, k_ * 1.1)) * (lt > ki), 1.0, t, rot=5.0 * k_) if lt < ki + 0.6 else None
    if lt < ki + 0.25: cross(c, 540, 1400, 130 * back(clamp((lt - OI + 0.05) / 0.14)), RED, 34, 1.0 if lt > OI - 0.05 else 0)
    ln = 0.42 * eio((lt - WA + 0.1) / 0.35); kick_ = math.sin(math.pi * clamp((lt - ki + 0.16) / 0.3)); fl_ = lambda q, hx, hy: (rr(q, hx - 14, hy - 12, 60, 26, 8, (0.86, 0.22, 0.20)), rr(q, hx + 40, hy - 18, 20, 38, 6, (0.80, 0.83, 0.90)), poly(q, [(hx + 58, hy - 14), (hx + 58, hy + 16), (hx + 330, hy + 240), (hx + 330, hy - 20)], (1.0, 0.95, 0.62), 0.42 * lg)) and None
    sovman(c, 1, 232, 1560, 1.34, t, face=1, mood="calm" if lt < KN else "scared", lean=ln - 0.16 * kick_, armF=1.35 if lg > 0 else 0.5, elbF=0.2, armB=0.3, holdF=fl_ if lg > 0 else None); sovman(c, 0, 872, 1566, 1.34, t, face=-1, mood="calm" if lt < KN else "scared", lean=ln, armF=0.8, elbF=1.2, armB=0.2)
    cat(c, 660, 1660, 1.05, t, face=-1); q_ = back(clamp((lt - KN + 0.12) / 0.3)); txt(c, "?", 540, 1130 + 10 * math.sin(t * 4), 330 * q_, GOLD, stroke=22) if q_ > 0 else None; snowfall(c, t, 50, 0.8); c.restore()


# ================================================================== 4  A PIPE TOO LONG TO SPIN
def s_noodle(c, t, lt, d):
    LO = L("noodle", 4, "long", 1, 2.7); u = lt / d; tw_ = 7.5 * eio((lt - 0.3) / (d - 0.9)); c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 820, 1.12, 0.0), (1.2, 540, 884, 1.0, 0.0), (d, 540, 892, 1.0, 0.0)]); cam(c, x_, y_, z_, r_); sky3(c, (0.12, 0.40, 0.62), (0.52, 0.78, 0.88), (0.94, 0.96, 0.98), 760); blit(c, layer("ndg", 1300, 2600, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1300, 2600, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), strata(q, 1300, 800, 2600, 3), spath(q, [(-60, 768), (300, 756), (650, 766), (1000, 754), (1360, 770), (1360, 846), (1000, 830), (650, 852), (300, 832), (-60, 854)]), q.set_source(lgrad(q, 0, 750, 0, 850, SNOW, SNOWD)), q.fill())), -110, 0); deepwall(c, 540, 190, 762, 1760, 3, 0.3)
    # the string winds up at the top while the bottom end does not move at all
    ys = [560 + 20 * k for k in range(57)]; f = lambda y: clamp((1690 - y) / 1130) ** 2.4; bow = lambda y: 30 * math.sin((y - 760) * 0.018 + 0.5) * clamp((tw_ - 2.5) / 4) * clamp((y - 780) / 120) * clamp((1660 - y) / 300); W_ = 74
    c.new_path(); c.move_to(540 - W_ / 2 + bow(ys[0]), ys[0]); [c.line_to(540 - W_ / 2 + bow(y), y) for y in ys]; [c.line_to(540 + W_ / 2 + bow(y), y) for y in ys[::-1]]; c.close_path(); c.set_source(lgrad(c, 500, 0, 580, 0, (1.0, 0.90, 0.56), (0.80, 0.52, 0.18))); c.fill_preserve(); c.save(); c.clip()
    for y in range(540, 1720, 6):
        an = tw_ * TAU * 0.5 * f(y) * 3.2 + y * 0.012 * f(y) * tw_
        for q in (0, math.pi): z = math.cos(an + q); X = 540 + bow(y) + math.sin(an + q) * W_ / 2; ell(c, X, y, 8, 5, (0.72, 0.30, 0.10), 0.85) if z > 0 else None
    c.restore(); hd = 540 + bow(560); rr(c, hd - 130, 500, 260, 66, 22, (0.86, 0.22, 0.20)); rr(c, hd - 116, 508, 232, 20, 10, (1.0, 0.52, 0.46)); sp = t * 7; [ell(c, hd + 118 * math.cos(sp + q), 533, 26, 22, (0.24, 0.24, 0.31)) for q in (0, math.pi)]
    st = 1 if lt < d - 0.5 else 0; guy(c, 250, 772, 0.96, t, mood="cold" if lt > 0.8 else "happy", armF=2.0 + 0.5 * math.sin(t * 7), elbF=0.4, armB=1.8 - 0.5 * math.sin(t * 7), elbB=0.4, lean=0.10 * math.sin(t * 7), shiver=0.5 * clamp(tw_ / 6)); sovman(c, 0, 850, 772, 0.96, t, face=-1, mood="calm", armF=2.0 - 0.5 * math.sin(t * 7), elbF=0.4, armB=1.8 + 0.5 * math.sin(t * 7), elbB=0.4)
    tricone(c, 540, 1690, 0.42, t, 0.0); c.save(); c.translate(540, 1604); c.scale(0.78, 0.78); gface(c, t, "asleep", (0, 0), 0.3, y=0, gap=24, r=15, cheeks=False); c.restore(); zzz(c, 600, 1590, 1.0, t, WHITE); a_ = clamp((lt - LO + 0.1) / 0.2); dimline(c, 806, 780, 1690, GOLD, a_); lab(c, 806, 1240, "12 KM", INK, a_, 54, GOLD); [arrowline(c, 540 + sd * 170, 604, 540 + sd * 60, 596, WHITE, 10, 0.0) for sd in (-1, 1)]; c.restore()


def s_turbine(c, t, lt, d):
    TI, MU, DN = L("turbine", 4, "tip", 1, 2.3), L("turbine", 4, "mud", 1, 4.2), L("turbine", 4, "pumped", 1, 4.8); on = clamp((lt - TI + 0.15) / 0.4); fl = 0.35 + 0.65 * clamp((lt - 0.5) / 0.8); c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 620, 1.05, 0.0), (1.1, 540, 700, 1.0, 0.0), (TI, 540, 1180, 1.06, 0.0), (MU, 540, 1190, 1.12, 0.0), (d, 540, 1100, 0.96, 0.0)]); cam(c, x_, y_, z_, r_)
    blit(c, layer("tbg", 1300, 2700, lambda q: strata(q, 1300, -200, 2700, 4)), -110, -300); deepwall(c, 540, 640, -400, 1800, 7, 0.45); P0, P1 = 372, 708; MUD, MUL = (0.60, 0.40, 0.22), (0.82, 0.60, 0.36)
    # mud coming back up outside the pipe, with the chips
    for k in range(34): v = (t * 0.34 * fl + k * 0.0911) % 1; sd = 1 if k % 2 else -1; ell(c, 540 + sd * (242 + 34 * math.sin(k * 1.7 + v * 7)), lerp(1700, -200, v), 17 + 8 * (k % 3), 14 + 6 * (k % 3), [MUD, (0.46, 0.42, 0.46), MUL][k % 3], 0.8 * on)
    rect(c, P0 - 44, -400, P1 - P0 + 88, 1760, (0.42, 0.47, 0.57)); c.set_source(lgrad(c, P0 - 44, 0, P0, 0, (0.88, 0.91, 0.96), (0.50, 0.55, 0.65))); c.rectangle(P0 - 44, -400, 44, 1760); c.fill(); c.set_source(lgrad(c, P1, 0, P1 + 44, 0, (0.66, 0.71, 0.80), (0.34, 0.38, 0.48))); c.rectangle(P1, -400, 44, 1760); c.fill(); rect(c, P0, -400, P1 - P0, 1760, (0.30, 0.19, 0.11)); c.save(); c.rectangle(P0, -400, P1 - P0, 1760); c.clip(); g = cairo.LinearGradient(P0, 0, P1, 0); g.add_color_stop_rgb(0, *MUD); g.add_color_stop_rgb(0.5, *MUL); g.add_color_stop_rgb(1, *MUD); c.set_source(g); hd = lerp(-420, 1360, clamp((lt + 0.25) / 1.35)); c.rectangle(P0, -400, P1 - P0, max(0, hd + 400)); c.fill()
    [scurve(c, [(P0 + 40 + (k * 53) % 260, y), (P0 + 56 + (k * 53) % 260, y + 70), (P0 + 40 + (k * 53) % 260, y + 140)], 12, mix(MUL, WHITE, 0.35), 0.55) for k in range(26) for y in [-560 + ((k * 137 + t * 900 * fl) % 1960)] if y < hd - 130]
    [ell(c, P0 + 30 + (k * 71) % 280, -420 + ((k * 91 + t * 820 * fl) % 1800), 12, 12, (0.40, 0.25, 0.14), 0.5) for k in range(20) if -420 + ((k * 91 + t * 820 * fl) % 1800) < hd - 20]; c.restore()
    # the still pipe is asleep; the turbine is not
    yf = max(610, y_ + (512 - 960) / z_); c.save(); c.translate(540, yf); ell(c, 0, 20, 128, 104, (0.62, 0.67, 0.76)); ell(c, 0, 16, 118, 94, (0.80, 0.84, 0.90)); SS(c, 1.7); gface(c, t, "asleep", (0, 0), 0.3, y=0, gap=30, r=17); c.restore(); zzz(c, 660, yf - 20, 1.6, t, WHITE)
    a = t * 9 * on
    for j in range(5):
        yy = 1010 + 74 * j; rr(c, P0 + 6, yy - 8, P1 - P0 - 12, 16, 8, (0.36, 0.40, 0.50))
        for k in range(9): th = k * TAU / 9 + a + j * 0.35; X = 540 + (P1 - P0) * 0.42 * math.sin(th); z = math.cos(th); poly(c, [(X - 22 * abs(z) - 5, yy - 26), (X + 18 * abs(z) + 5, yy - 20), (X + 30 * abs(z), yy + 30), (X - 12 * abs(z), yy + 26)], mix((0.98, 0.70, 0.18), INK, 0.10 if z > 0 else 0.52), 1.0) if z > -0.2 else None
    rr(c, 516, 960, 48, 440, 14, (0.78, 0.82, 0.89)); rr(c, 522, 964, 13, 430, 6, WHITE, 0.7); rr(c, 440, 1352, 200, 60, 12, (0.52, 0.57, 0.67)); tricone(c, 540, 1690, 1.08, t, on); [glow(c, 540 + 90 * q, 1770, 120, (1.0, 0.70, 0.30), 0.35 * on) for q in (-1, 0, 1)]; [ell(c, 540 + 230 * math.cos(q) * v, 1740 - 120 * abs(math.sin(q)) * v, 13, 11, (0.60, 0.52, 0.52), on * (1 - v)) for q in (0.2, 0.7, 2.4, 2.9) for v in [(t * 2 + q) % 1]]
    if on > 0: [c.new_path() or c.arc(540, 1560, 270, s0, s0 + 0.95) or c.set_line_width(20) or c.set_source_rgba(1, 1, 1, 0.0) or c.stroke() for s0 in (0.3, 3.4)]
    aa = clamp((lt - DN + 0.15) / 0.2); arrow(c, 540, yf + 134 + 20 * ((t * 2) % 1), 540, min(yf + 300, 948) + 20 * ((t * 2) % 1), WHITE, 34, aa) if aa > 0 else None; [arrow(c, 540 + sd * 250, 1220 - 40 * ((t * 2) % 1), 540 + sd * 250, 1060 - 40 * ((t * 2) % 1), WHITE, 26, aa) for sd in (-1, 1)] if aa > 0 else None; c.restore()
