

# ================================================================== 7  THE LIFT ARRIVES
CRK = [(560, 2100), (520, 1860), (610, 1700), (540, 1560), (640, 1420), (560, 1260), (650, 1080), (570, 900), (640, 720), (560, 520), (620, 330), (560, 120), (600, -120)]


def crackpath(k, w):
    n = k * (len(CRK) - 1); P = [CRK[j] for j in range(int(n) + 1)]; j = min(len(CRK) - 2, int(n)); f = n - j; P.append((lerp(CRK[j][0], CRK[j + 1][0], f), lerp(CRK[j][1], CRK[j + 1][1], f))); m = len(P)
    return [(x - w * (1 - i / m) ** 0.6, y) for i, (x, y) in enumerate(P)] + [(x + w * (1 - i / m) ** 0.6, y) for i, (x, y) in list(enumerate(P))[::-1]]


def s_fizz(c, t, lt, d):
    CR, OP, FI, SH, GR = L("fizz", 7, "crack", 1, 0.7), L("fizz", 7, "opens", 1, 1.1), L("fizz", 7, "fizzy", 1, 2.4), L("fizz", 7, "shoots", 1, 3.4) - 0.04, L("fizz", 7, "grabs", 1, 4.3)
    if lt < SH:
        k = eio((lt - CR + 0.10) / 0.42); w = 10 * k + 46 * back((lt - OP + 0.06) / 0.30); rz = eio((lt - FI + 0.45) / (SH - FI + 0.45)); sx, sy = shake(t, 0.30 * (k > 0) + 0.7 * rz); c.save(); u = eio(lt / SH); cam(c, 540 + sx, lerp(1050, 1120, u) + sy, lerp(1.16, 1.04, u)); deeprock(c, t, hot=0.70); waitroom(c, t, (1, 0), t * 6)
        if k > 0: Pk = crackpath(k, w + 12); poly(c, Pk, (0.14, 0.05, 0.04)); poly(c, crackpath(k, max(1, w - 8)), MG2); poly(c, crackpath(k, max(0.5, w * 0.45)), (1.0, 0.86, 0.40)); [glow(c, x, y, 170, (1.0, 0.50, 0.14), 0.30 * k) for x, y in CRK[1:9]]
        md = "asleep" if lt < CR - 0.05 else "shock"; waitgem(c, t, md, (0.9, 0.7), 1.0, 0.0, False, dy=-90 * abs(math.sin((lt - CR) * 7)) * clamp((lt - CR) / 0.1) * (1 - rz)); waitwebs(c, t, 1 - clamp((lt - CR) / 0.15))
        if rz > 0: magmacol(c, 540, 1240, lerp(1990, 1500, rz), 2200, t, 500, 3, foam=1.5)
        c.restore(); return
    v = lt - SH; V_ = 2300; off = V_ * v; c.save(); sx, sy = shake(t, 0.40); cam(c, 540 + sx, 960 + sy, lerp(1.10, 1.0, eio(v / 0.5))); mt = layer("mtile", 1200, 1200, lambda q: mantletile(q, 1200, 1200)); [blit(c, mt, -60, (off % 1200) + 1200 * (m - 2)) for m in range(4)]; heatglow(c, t, 0.55)
    R = random.Random(int(t * 30)); [line(c, [(x, y), (x, y + 260)], 7, WHITE, 0.22) for x, y in ((R.choice((R.uniform(0, 240), R.uniform(840, 1080))), R.uniform(0, H)) for _ in range(14))]
    head = lerp(1700, 900, ease(v / 0.45)) + 26 * math.sin(t * 6); e_ = lambda y, sd: 540 + sd * (258 + 22 * math.sin((y - off) * 0.011 + sd * 1.3) + 12 * math.sin((y - off) * 0.027)); ys = [-100 + 70 * k for k in range(32)]; c.new_path(); c.move_to(e_(ys[0], -1), ys[0]); [c.line_to(e_(y, -1), y) for y in ys]; [c.line_to(e_(y, 1), y) for y in ys[::-1]]; c.close_path(); c.set_source_rgb(0.13, 0.05, 0.05); c.fill()
    glow(c, 540, head - 120, 460, (1.0, 0.52, 0.16), 0.55)
    for k, (t0_, sd) in enumerate(((GR - SH + 0.02, -1), (GR - SH + 0.52, 1), (GR - SH + 1.05, -1))):                   # diamonds in the wall, picked up as the head goes by
        gq = v - t0_; gy = head - 60 + V_ * gq if gq < 0 else None
        if gq < 0 and gy > -200: gem(c, 540 + sd * 290, gy, 0.78, t, mood="shock", look=(-sd, 0.9), ph=k)
    magmacol(c, 540, 552, head, 2100, t, 1500, 4, foam=1.35)
    for k, (x, y, s, bd, t0_, sd) in enumerate(((540, -150, 1.16, 1.0, -9, 0), (376, -84, 0.86, 0, GR - SH + 0.02, -1), (716, -92, 0.86, 0, GR - SH + 0.52, 1), (460, -30, 0.70, 0, GR - SH + 1.05, -1))):
        q = clamp((v - t0_) / 0.22)
        if q <= 0: continue
        X = lerp(540 + sd * 290, x, eio(q)); Y = lerp(head - 60, head + y, eio(q)) - 90 * math.sin(math.pi * q) + 20 * math.sin(t * 8 + k * 2); wv = 0.3 * math.sin(t * 13 + k); gem(c, X, Y, s * lerp(0.9, 1, q), t, mood="grin", look=(0, -0.8), beard=bd, arms=(-2.4 + wv, -2.9 + wv, 2.4 + wv, 2.9 + wv), rot=0.10 * math.sin(t * 5 + k), ph=k * 1.4)
    c.restore()


# ================================================================== 8  AS FAST AS A CAR IN TOWN
def s_race(c, t, lt, d):
    V_ = 1150; off = V_ * lt; C_ = L("race", 8, "car", 1, 1.4); c.save(); cam(c, 540, 960, lerp(1.0, 1.05, eio(lt / d))); mt = layer("mtile", 1200, 1200, lambda q: mantletile(q, 1200, 1200)); c.save(); c.rectangle(-60, -100, 588, 2200); c.clip(); [blit(c, mt, -60, (off % 1200) + 1200 * (m - 2)) for m in range(4)]; rect(c, -60, -100, 600, 2200, (0.55, 0.22, 0.06), 0.30)
    e_ = lambda y, sd: 262 + sd * (176 + 16 * math.sin((y - off) * 0.012 + sd)); ys = [-100 + 70 * k for k in range(32)]; c.new_path(); c.move_to(e_(ys[0], -1), ys[0]); [c.line_to(e_(y, -1), y) for y in ys]; [c.line_to(e_(y, 1), y) for y in ys[::-1]]; c.close_path(); c.set_source_rgb(0.13, 0.05, 0.05); c.fill(); hd = 900 + 60 * math.sin(lt * 2.6); magmacol(c, 262, 344, hd, 2100, t, 1300, 5, foam=1.1)
    [gem(c, x, hd + y + 14 * math.sin(t * 8 + k), s, t, mood="grin", look=(0.9, -0.3), beard=b_, arms=(-2.4, -2.9 + 0.3 * math.sin(t * 12 + k), 2.4, 2.9 + 0.3 * math.sin(t * 12 + k)), ph=k) for k, (x, y, s, b_) in enumerate(((262, -130, 0.92, 1.0), (150, -70, 0.62, 0), (378, -74, 0.62, 0)))]; c.restore()
    # the town, tipped on its side so that the car climbs too
    c.save(); c.rectangle(540, -100, 640, 2200); c.clip(); c.translate(960, 1100); c.rotate(-math.pi / 2); g = cairo.LinearGradient(0, -520, 0, 0); g.add_color_stop_rgb(0, 0.20, 0.60, 0.92); g.add_color_stop_rgb(1, 0.90, 0.95, 0.86); c.set_source(g); c.rectangle(-1300, -520, 2800, 520); c.fill()
    for m in range(9):
        x = 1500 - ((off * 0.75 + m * 310) % 2790); cc = [(0.94, 0.62, 0.36), (0.98, 0.84, 0.52), (0.60, 0.78, 0.86), (0.92, 0.52, 0.50), (0.76, 0.84, 0.58)][m % 5]; h = 190 + 46 * ((m * 5) % 4); rect(c, x, -h, 230, h, cc); poly(c, [(x - 16, -h), (x + 115, -h - 74), (x + 246, -h)], mix(cc, (0.40, 0.14, 0.12), 0.62)); [rect(c, x + 30 + 100 * i, -h + 34 + 84 * j, 62, 52, (1.0, 0.96, 0.78)) or rect(c, x + 59 + 100 * i, -h + 34 + 84 * j, 5, 52, mix(cc, INK, 0.3)) for i in range(2) for j in range(max(1, int((h - 60) / 90)))]; rect(c, x + 92, -66, 46, 66, mix(cc, INK, 0.45))
    rect(c, -1300, -8, 2800, 300, (0.30, 0.32, 0.38)); rect(c, -1300, -8, 2800, 16, (0.78, 0.80, 0.84)); [rect(c, 1500 - ((off + m * 220) % 2860), 70, 120, 14, WHITE, 0.9) for m in range(13)]; [rect(c, x, -210, 11, 210, (0.24, 0.26, 0.32)) or rr(c, x - 30, -222, 70, 16, 8, (0.24, 0.26, 0.32)) for x in (1500 - ((off + m * 700) % 2860) for m in range(4))]
    car(c, 150 - 50 * math.sin(lt * 2.6 + 0.5), 26, 0.86, t, face=1, roll=2.0, mood="happy"); [ell(c, -210 - 60 * k, -20 + 8 * math.sin(t * 9 + k), 20 + 10 * k, 16 + 8 * k, WHITE, 0.55 - 0.12 * k) for k in range(4)]; c.restore()
    rect(c, 530, -100, 20, 2200, WHITE); c.restore(); chip(c, "13 TO 64 KM/H", (0.86, 0.26, 0.08), CHY - 70, clamp((lt - C_ + 0.15) / 0.2), 64)


def s_slow(c, t, lt, d):
    TU = L("slow", 8, "turn", 1, 1.0) - 0.10; PE = L("slow", 8, "pencil", 1, 1.3); g_ = clamp((lt - 0.55) / (PE - 0.55)); ch = lt > PE; off = 60 * lt; u = eio(lt / d); c.save(); cam(c, 540, 1000, lerp(1.02, 1.12, u)); mt = layer("mtile", 1200, 1200, lambda q: mantletile(q, 1200, 1200)); [blit(c, mt, -60, (off % 1200) + 1200 * (m - 2)) for m in range(4)]; rect(c, -100, -100, 1300, 2200, (0.10, 0.12, 0.24), 0.52)
    e_ = lambda y, sd: 540 + sd * (330 + 22 * math.sin(y * 0.010 + sd) + 12 * math.sin(y * 0.026)); ys = [-100 + 70 * k for k in range(32)]; c.new_path(); c.move_to(e_(ys[0], -1), ys[0]); [c.line_to(e_(y, -1), y) for y in ys]; [c.line_to(e_(y, 1), y) for y in ys[::-1]]; c.close_path(); c.set_source_rgb(0.13, 0.06, 0.08); c.fill(); glow(c, 540, 1300, 520, (1.0, 0.44, 0.12), 0.40 * (1 - 0.6 * g_)); hd = 1330 - 20 * lt; magmacol(c, 540, 640, hd, 2150, t, 60, 6, foam=1.2); dkg = cairo.LinearGradient(0, hd - 40, 0, hd + 420); dkg.add_color_stop_rgba(0, 0.10, 0.08, 0.16, 0.0); dkg.add_color_stop_rgba(1, 0.10, 0.08, 0.16, 0.62 * g_); c.set_source(dkg); c.rectangle(-200, hd - 40, 1500, 1400); c.fill()
    snail(c, 250 + 26 * lt, hd - 30, 1.0, t)
    if not ch:
        jt = 5 * math.sin(t * 40) * g_; X, Y = 580 + jt, hd - 270; gem(c, X, Y, 1.95, t, mood="shock" if g_ > 0.1 else "worry", look=(0, 0.9), arms=(-1.6, -2.7, 1.6, 2.7)); c.save(); yl = Y + 300 - 610 * g_; c.rectangle(X - 400, yl, 800, 900); c.clip(); gem(c, X, Y, 1.95, t, mood="shock" if g_ > 0.1 else "worry", look=(0, 0.9), arms=(-1.6, -2.7, 1.6, 2.7), grey=1.0, shine=0.35); c.restore()
    else:
        k = back((lt - PE) / 0.26); pencilman(c, 580, hd + 10, 1.42 * k, t, mood="sad", look=(0, 0.6), arms=(-0.5, 0.2, 0.5, -0.2), L_=340, rot=0.05 * math.sin(t * 4)); cloudpuff(c, 580, hd - 260, 260, (0.62, 0.64, 0.72), 0.7 * (1 - clamp((lt - PE) / 0.5)), 16, 3, clamp((lt - PE) / 0.5))
    c.restore()


# ================================================================== 9  NOBODY SAW IT. ALMOST NOBODY
def cretland(c, t, dx=0.0):
    sky3(c, (0.18, 0.20, 0.44), (0.86, 0.44, 0.42), (1.0, 0.78, 0.48), 1350); glow(c, 260, 900, 560, (1.0, 0.80, 0.46), 0.6)
    def far(q): hills(q, 1130, (0.52, 0.34, 0.44), 5, 80, -200, 1700, 2400, 90); hills(q, 1230, (0.40, 0.30, 0.38), 8, 60, -200, 1700, 2400, 80); [conifer(q, x, 1250 + 10 * (k % 3), 0.42 + 0.10 * (k % 3), (0.24, 0.26, 0.30), 0.0, k) for k, x in enumerate(range(20, 1500, 96)) if abs(x - 800) > 170]; q.set_source(lgrad(q, 0, 1260, 0, 2000, (0.52, 0.46, 0.28), (0.24, 0.22, 0.16))); spath(q, [(-100, 1320), (300, 1270), (800, 1300), (1200, 1262), (1700, 1310), (1700, 2400), (-100, 2400)]); q.fill(); [fern(q, 60 + 118 * k, 1430 + 60 * (k % 3), 0.5 + 0.14 * (k % 3), (0.30, 0.42, 0.22), k) for k in range(13)]
    blit(c, layer("cretl", 1600, 2100, far), -220 + dx, 0)


def s_boom(c, t, lt, d):
    BL = L("boom", 9, "blows", 1, 0.5); im = clamp((lt - BL) / 0.8); sx, sy = shake(t, 0.5 * clamp(lt / BL) if lt < BL else 2.2 * (1 - 0.7 * im)); c.save(); cam(c, 560 + sx, lerp(1080, 960, eio((lt - BL) / 0.5)) + sy, lerp(1.22, 1.0, eio((lt - BL) / 0.4))); cretland(c, t); X, Y = 580, 1316; bg = eio(lt / BL) * (lt < BL)
    if lt < BL: blob(c, [(X - 330, Y + 14), (X - 150, Y - 70 * bg), (X, Y - 130 * bg), (X + 150, Y - 70 * bg), (X + 330, Y + 14), (X, Y + 60)], (0.52, 0.46, 0.28)); [line(c, [(X + 30 * q, Y - 110 * bg + 20 * abs(q)), (X + 62 * q, Y - 60 * bg + 26 * abs(q)), (X + 84 * q, Y)], 9, MG1, bg) for q in (-2, -1, 0, 1, 2)]
    else: eruptfx(c, X, Y, lt - BL, t, 1.0); blob(c, [(X - 330, Y + 30), (X - 210, Y - 74), (X - 120, Y - 40), (X, Y + 4), (X + 120, Y - 40), (X + 210, Y - 74), (X + 330, Y + 30), (X, Y + 80)], (0.36, 0.28, 0.24)); ell(c, X, Y - 12, 130, 32, MG1)
    c.restore(); fl = 1 - clamp((lt - BL) / 0.16) if lt > BL else 0
    if fl > 0: c.set_source_rgba(1, 0.96, 0.84, 0.9 * fl); c.paint()


def s_seats(c, t, lt, d):
    HU = L("seats", 9, "human", 1, 1.4) - 0.15; c.save(); x_, y_, z_, r_ = keys(lt, [(0, 600, 1000, 1.06, 0.0), (HU, 580, 1040, 1.0, 0.0), (HU + 0.45, 562, 1180, 1.10, 0.0), (d, 564, 1190, 1.16, 0.0)]); sx, sy = shake(t, 0.25); cam(c, x_ + sx, y_ + sy, z_, r_); cretland(c, t, -40); eruptfx(c, 700, 1290, lt + 1.6, t, 0.92); blob(c, [(410, 1310), (540, 1226), (610, 1256), (700, 1292), (790, 1256), (860, 1226), (990, 1310), (700, 1360)], (0.36, 0.28, 0.24)); ell(c, 700, 1284, 110, 26, MG1)
    rect(c, -300, 1640, 1800, 700, (0.20, 0.18, 0.15)); spath(c, [(-300, 1660), (100, 1616), (540, 1640), (980, 1612), (1400, 1660), (1400, 2300), (-300, 2300)]); c.set_source_rgb(0.24, 0.22, 0.16); c.fill()
    chair(c, 572, 1770, 0.98, (0.78, 0.48, 0.28)); sg = back(clamp((lt - HU + 0.15) / 0.22)); c.save(); c.translate(560, 1216); SS(c, max(0.001, sg)); sign(c, 0, 0, 316, 108, "HUMANS", (0.70, 0.18, 0.20), 64); c.restore(); cobweb(c, 436, 1300, 0.8, 0.9); cobweb(c, 436, 1470, 0.9, 0.85)
    tricera(c, -46, 1780, 0.94, t, 1, 0.0, ph=0.4); popcorn(c, 330, 1736, 0.86, t); raptor(c, 1130, 1790, 1.16, t, -1, 0.0, jaw=0.35 + 0.25 * math.sin(t * 9), look=(-0.1, -0.5)); popcorn(c, 846, 1744, 0.86, t + 0.4)
    for k in range(5): v = (t * 1.2 + k / 5) % 1; ell(c, lerp(846, 900, v), lerp(1660, 1500, v) + 60 * v * v, 11, 10, (1.0, 0.95, 0.74), 1 - v)
    c.restore()


# ================================================================== 10  A CARROT OF BLUE ROCK
def carrotshape(x, y0, y1, w): return [(x - w, y0), (x - w * 0.96, lerp(y0, y1, 0.14)), (x - w * 0.74, lerp(y0, y1, 0.38)), (x - w * 0.42, lerp(y0, y1, 0.68)), (x - w * 0.12, lerp(y0, y1, 0.93)), (x, y1), (x + w * 0.12, lerp(y0, y1, 0.93)), (x + w * 0.42, lerp(y0, y1, 0.68)), (x + w * 0.74, lerp(y0, y1, 0.38)), (x + w * 0.96, lerp(y0, y1, 0.14)), (x + w, y0), (x, y0 - w * 0.10)]


def s_carrot(c, t, lt, d):
    BL, RO = L("carrot", 10, "blue", 1, 1.8) - 0.10, L("carrot", 10, "rock", 1, 2.2); k = eio((lt - BL) / 0.32); up = back((lt - 0.02) / 0.35); c.save(); u = eio(lt / d); cam(c, 540, lerp(1020, 1060, u), lerp(1.08, 1.0, u)); sky3(c, (0.12, 0.54, 0.88), (0.50, 0.84, 0.96), (0.96, 0.96, 0.80), 900); [cloudp(c, 160 + 430 * j + 10 * t, 440 + 70 * (j % 2), 0.9, WHITE, 0.85, j) for j in range(3)]
    def soil(q): [blob(q, [(-60, y0), (300, y0 - 16), (700, y0 + 16), (1260, y0), (1260, y1 + 60), (700, y1 + 72), (300, y1 + 40), (-60, y1 + 56)], cc) for y0, y1, cc in ((700, 900, (0.52, 0.34, 0.22)), (900, 1160, (0.62, 0.44, 0.29)), (1160, 1440, (0.54, 0.38, 0.28)), (1440, 1720, (0.60, 0.46, 0.34)), (1720, 2200, (0.46, 0.35, 0.30)))]; speck(q, 0, 740, 1200, 2100, 150, 6, (0.54, 0.40, 0.29), a=0.55); blob(q, [(-60, 690), (300, 672), (700, 702), (1260, 684), (1260, 742), (700, 756), (300, 732), (-60, 748)], (0.36, 0.66, 0.28)); [line(q, [(x, 700), (x + 6, 660 - (x % 5) * 5)], 7, (0.42, 0.74, 0.32)) for x in range(-40, 1260, 26)]
    blit(c, layer("csoil", 1200, 2200, soil), -60, 0); P = carrotshape(560, 712, 1660, 268 * up); blob(c, [(560 + (x - 560) * 1.09, 1180 + (y - 1180) * 1.03) for x, y in P], (0.26, 0.17, 0.13)); spath(c, P); c.save(); c.clip(); c.set_source(lgrad(c, 290, 0, 830, 0, mix((1.0, 0.64, 0.22), (0.52, 0.66, 0.78), k), mix((0.90, 0.36, 0.06), (0.24, 0.36, 0.50), k))); c.paint()
    if k < 1: [scurve(c, [(560 - 260 + 60 * (j % 3), 800 + 92 * j), (560 - 150 + 60 * (j % 3), 808 + 92 * j), (560 - 90 + 60 * (j % 3), 798 + 92 * j)], 9, (0.78, 0.30, 0.04), 0.7 * (1 - k)) for j in range(9)]
    if k > 0:
        R = random.Random(8)
        for j in range(120): x, y, r = R.uniform(280, 840), R.uniform(690, 1660), R.uniform(14, 46); poly(c, [(x + r * math.cos(a_ * TAU / 6 + j), y + r * 0.8 * math.sin(a_ * TAU / 6 + j)) for a_ in range(6)], mix((0.36, 0.50, 0.63), WHITE if R.random() > 0.5 else INK, R.uniform(0.05, 0.28)), 0.8 * k)
        for j in range(9): x, y = 560 + R.uniform(-0.7, 0.7) * 268 * (1 - j / 10), 790 + 88 * j; gem(c, x, y, 0.20 * k, t, face=False); sparkle(c, x + 16, y - 20, 30 * abs(math.sin(t * 4 + j)) * k)
    c.restore()
    for j in range(5): an = (j - 2) * 0.32 + 0.04 * math.sin(t * 3 + j); L_ = 230 * up * (1 - 0.95 * k); scurve(c, [(560, 712), (560 + math.sin(an) * L_ * 0.6, 712 - math.cos(an) * L_ * 0.6), (560 + math.sin(an * 1.5) * L_, 712 - math.cos(an * 1.5) * L_)], 24, mix((0.26, 0.66, 0.26), (0.40, 0.84, 0.36), (j % 2)), 1.0) if k < 0.98 else None
    bunny(c, 206, 712 - 34 * abs(math.sin(t * 7)) * (1 - k), 1.12, t, "love" if k < 0.4 else "sad"); c.restore(); chip(c, "KIMBERLITE", (0.20, 0.36, 0.56), CHY - 70 + 6, clamp((lt - RO) / 0.2), 64)


def pick(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); line(c, [(0, 60), (0, -150)], 15, (0.62, 0.42, 0.24)); scurve(c, [(-84, -112), (-40, -148), (0, -156), (40, -148), (84, -112)], 21, (0.56, 0.61, 0.70)); scurve(c, [(-70, -122), (-36, -148), (0, -156)], 7, WHITE, 0.6); c.restore()


def pitart(q):
    sky3(q, (0.22, 0.58, 0.84), (0.72, 0.86, 0.90), (1.0, 0.90, 0.68), 760); hills(q, 560, (0.78, 0.60, 0.44), 4, 34, -200, 1500, 760, 90); rect(q, 0, 590, 1400, 1700, (0.86, 0.64, 0.40)); speck(q, 0, 600, 1400, 2200, 150, 4, (0.80, 0.58, 0.36), a=0.5)
    for k in range(9): f = 0.90 ** k; cy_ = 980 + 74 * k; cc = mix((0.74, 0.52, 0.34), (0.34, 0.46, 0.58), clamp((k - 0.6) / 3)); ell(q, 640, cy_ + 34, 600 * f, 330 * f, mix(cc, INK, 0.42)); ell(q, 640, cy_, 600 * f, 330 * f, cc); ell(q, 640, cy_ + 9, 588 * f, 318 * f, mix(cc, WHITE, 0.14)); [line(q, [(640 + 600 * f * math.cos(a_), cy_ + 330 * f * math.sin(a_)), (640 + 600 * f * math.cos(a_), cy_ + 330 * f * math.sin(a_) + 34)], 5, mix(cc, INK, 0.5), 0.6) for a_ in [0.12 + 0.19 * j for j in range(16)]]
    ell(q, 640, 1602, 210, 112, (0.16, 0.26, 0.36))


def s_pit(c, t, lt, d):
    MN = L("pit", 10, "miners", 1, 1.2); u = eio(lt / d); c.save(); cam(c, 540, lerp(1060, 1110, u), lerp(1.0, 1.10, u)); blit(c, layer("pit", 1400, 2300, pitart), -100, 0)
    for k in range(7): x0, y0 = 40 + 160 * k, 846 - 60 * math.sin(math.pi * k / 6) + 20; x1, y1 = 470 + 24 * k, 1560; line(c, [(x0, y0), (x1, y1)], 4, (0.34, 0.24, 0.20), 0.8); v = (t * 0.35 + k * 0.21) % 1; bx, by = lerp(x1, x0, v), lerp(y1, y0, v); rr(c, bx - 17, by, 34, 28, 6, (0.42, 0.30, 0.24)); ell(c, bx, by + 2, 17, 9, (0.44, 0.58, 0.72))
    R = random.Random(6)
    for k in range(34):
        lv = 1 + k % 7; f = 0.90 ** lv; an = R.uniform(0.25, 2.9) if k % 3 else R.uniform(3.5, 5.9); x = 540 + 545 * f * math.cos(an); y = 980 + 74 * lv + 290 * f * math.sin(an); s = 0.17 + 0.05 * (math.sin(an) + 1); sw = math.sin(t * 8 + k * 1.7); fc = 1 if math.cos(an) < 0 else -1; folk(c, 4 if k % 2 else 9, x, y, s, t, face=fc, armF=1.7 + 0.8 * sw, elbF=0.3, armB=1.2 + 0.6 * sw, lean=0.16 + 0.10 * sw, phase=k, holdF=lambda q, hx, hy: pick(q, hx, hy, 1.0, 0.7))
    sw = math.sin(t * 7); a_ = eio((lt - MN + 0.55) / 0.4); [blob(c, [(x - r, y), (x - r * 0.6, y - r * 0.7), (x + r * 0.3, y - r * 0.8), (x + r, y), (x, y + r * 0.2)], cc) for x, y, r, cc in ((760, 1800, 120, (0.36, 0.48, 0.60)), (900, 1830, 90, (0.44, 0.58, 0.70)), (640, 1836, 70, (0.30, 0.42, 0.54)))]
    guy(c, lerp(-300, 330, a_), 1860, 1.50, t, mood="scared" if sw > 0 else "happy", lean=0.12 + 0.18 * sw, armF=1.9 + 0.9 * sw, elbF=0.35, armB=1.5 + 0.8 * sw, elbB=0.4, holdF=lambda q, hx, hy: pick(q, hx, hy, 1.15, 0.8)); [ell(c, 700 + 60 * math.cos(q), 1720 - 70 * abs(math.sin(q)) * clamp(-sw), 9, 9, (0.62, 0.76, 0.86), clamp(-sw)) for q in (0.4, 1.0, 1.7, 2.4)]
    c.restore(); chip(c, "KIMBERLEY, 1871 TO 1914", (0.42, 0.26, 0.16), 440, clamp((lt - 0.45) / 0.2), 48)


def s_scales(c, t, lt, d):
    RK, DM = L("scales", 10, "million", 1, 0.9) - 0.20, L("scales", 10, "less", 1, 2.6) - 0.10; fall = clamp((lt - RK) / 0.24); im = lt > RK + 0.24; tl = lerp(0.0, 0.30, back(clamp((lt - RK - 0.22) / 0.40))) if im else 0.0; c.save(); x_, y_, z_, r_ = keys(lt, [(0, 560, 1060, 0.86, 0.0), (DM - 0.1, 560, 1060, 0.86, 0.0), (DM + 0.75, 800, 860, 1.30, 0.0), (d, 822, 846, 1.42, 0.0)]); sx, sy = shake(t, 1.6 * (1 - clamp((lt - RK - 0.24) / 0.4)) if im else 0); cam(c, x_ + sx, y_ + sy, z_, r_)
    g = cairo.RadialGradient(560, 900, 80, 560, 900, 1300); g.add_color_stop_rgb(0, 0.42, 0.80, 0.80); g.add_color_stop_rgb(1, 0.06, 0.28, 0.38); c.set_source(g); c.rectangle(-900, -900, 3000, 4000); c.fill(); srays(c, 560, 900, t, WHITE, 16, 0.09); rect(c, -900, 1690, 3000, 900, (0.10, 0.24, 0.30)); G1, G2 = (0.98, 0.78, 0.30), (0.78, 0.52, 0.12)
    rect(c, 526, 640, 32, 1050, G1); rect(c, 526, 640, 11, 1050, (1.0, 0.92, 0.60)); poly(c, [(360, 1700), (724, 1700), (600, 1610), (484, 1610)], G2); ell(c, 542, 640, 34, 34, G2); BL_ = 372; lx, ly, rx, ry = 542 - BL_ * math.cos(tl), 640 + BL_ * math.sin(tl), 542 + BL_ * math.cos(tl), 640 - BL_ * math.sin(tl); line(c, [(lx, ly), (rx, ry)], 30, G2); line(c, [(lx, ly - 5), (rx, ry - 5)], 14, G1); ell(c, 542, 640, 22, 22, G1)
    PL, PR = ly + 560, ry + 420; sw = 0.02 * math.sin(t * 3)
    for X, Y0, Y1, w in ((lx, ly, PL, 250), (rx, ry, PR, 170)): [line(c, [(X, Y0), (X + q * w, Y1)], 6, G2) for q in (-1, 0, 1)]
    mk = lerp(-1500, 0, fall ** 2); c.save(); c.translate(lx, PL + mk); R = random.Random(4); Q = [(-250, 0), (-226, -120), (-170, -250), (-96, -360), (-20, -430), (60, -396), (130, -300), (196, -170), (250, 0)]; poly(c, Q, (0.34, 0.47, 0.60)) if lt > RK else None
    if lt > RK:
        c.save(); c.new_path(); [c.line_to(*p) for p in Q]; c.close_path(); c.clip(); [poly(c, [(x + r * math.cos(a_ * TAU / 6 + j), y + r * 0.8 * math.sin(a_ * TAU / 6 + j)) for a_ in range(6)], mix((0.40, 0.54, 0.67), WHITE if R.random() > 0.5 else INK, R.uniform(0.05, 0.34))) for j, (x, y, r) in enumerate((R.uniform(-250, 250), R.uniform(-440, 0), R.uniform(24, 62)) for _ in range(80))]; c.restore(); [guy(c, x, y, 0.20, t, hair=None, mood="scared", armF=2.4, armB=-2.4) for x, y in ((-20, -426), (128, -296))]
    c.restore(); blob(c, [(lx - 262, PL - 8), (lx, PL + 6), (lx + 262, PL - 8), (lx + 170, PL + 62), (lx, PL + 84), (lx - 170, PL + 62)], G1); blob(c, [(lx - 262, PL - 8), (lx, PL + 6), (lx + 262, PL - 8), (lx + 230, PL + 14), (lx, PL + 28), (lx - 230, PL + 14)], (1.0, 0.92, 0.60))
    for j, (x, y, s) in enumerate(((-96, -34, 0.34), (-30, -36, 0.40), (44, -36, 0.38), (104, -32, 0.30), (-62, -86, 0.34), (8, -92, 0.42), (76, -82, 0.32), (-24, -140, 0.34), (38, -142, 0.32), (8, -186, 0.32))): gem(c, rx + x, PR + y, s, t, face=j == 5, mood="shock", rot=0.2 * math.sin(j * 2.0))
    [sparkle(c, rx + 130 * math.cos(q * 1.9), PR - 120 + 100 * math.sin(q * 2.3), 44 * abs(math.sin(t * 4 + q))) for q in range(5)]; blob(c, [(rx - 180, PR - 8), (rx, PR + 4), (rx + 180, PR - 8), (rx + 116, PR + 46), (rx, PR + 62), (rx - 116, PR + 46)], G1); blob(c, [(rx - 180, PR - 8), (rx, PR + 4), (rx + 180, PR - 8), (rx + 156, PR + 10), (rx, PR + 20), (rx - 156, PR + 10)], (1.0, 0.92, 0.60))
    if im: [ell(c, lx + sd * (260 + 220 * v), PL + 60 - 40 * v, 60 * (0.4 + v), 44 * (0.4 + v), (0.80, 0.90, 0.92), 0.6 * (1 - v)) for sd in (-1, 1) for v in [clamp((lt - RK - 0.24) / 0.7)]]
    sg = back(clamp((lt - L("scales", 10, "diamonds", 1, 3.5) + 0.15) / 0.22)); c.save(); c.translate(rx - 10, PR + 128); SS(c, max(0.001, sg)); sign(c, 0, 0, 300, 96, "2,722 KG", (0.14, 0.44, 0.78), 60); c.restore(); c.restore()
