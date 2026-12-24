# ================================================================== 7  THE KITCHEN   (setup H: down the same black layer, into the heat)
def seam(x): return 1250 + 0.62 * max(0.0, x - 500) + 26 * math.sin(x * 0.006)


def hotrock(c, t):
    """One tilted black layer. The left end is as hot as a kettle; the right end is deeper and hotter."""
    dgrad(c, 300, 3100, ((0, (0.44, 0.31, 0.27)), (0.32, (0.62, 0.30, 0.18)), (0.62, (0.86, 0.34, 0.12)), (1, (1.0, 0.62, 0.16)))); c.new_path(); c.rectangle(-900, -1600, 4600, 5900); c.fill()
    for j, (dy, col, a) in enumerate(((-760, (0.36, 0.26, 0.25), 1), (-560, (0.44, 0.30, 0.25), 1), (-390, (0.52, 0.32, 0.23), 1), (-200, (0.60, 0.33, 0.20), 1))):
        c.new_path(); c.move_to(-900, seam(-900) + dy); [c.line_to(x, seam(x) + dy) for x in range(-900, 3700, 60)]; [c.line_to(x, seam(x) + dy + 160) for x in range(3640, -960, -60)]; c.close_path(); c.set_source_rgba(*col, 0.72); c.fill()
    for j in range(4): scurve(c, [(x, seam(x) + 420 + j * 190 + 14 * math.sin(x * 0.01 + j)) for x in range(-900, 3700, 200)], 26, (1.0, 0.72, 0.30), 0.20 + 0.06 * j)
    R = random.Random(14); [ell(c, x := R.uniform(-600, 3000), seam(x) + R.uniform(-700, 1100), R.uniform(8, 34), R.uniform(6, 18), mix((0.60, 0.32, 0.20), INK if k % 2 else (1, 0.8, 0.5), 0.25), 0.5) for k in range(120)]
    for k in range(12): x = 100 + k * 210; glow(c, x, seam(x) + 520 + 60 * math.sin(k * 2.0), 260, (1.0, 0.62, 0.16), 0.20 + 0.10 * math.sin(t * 2.2 + k))


def seamband(c, th=250):
    c.new_path(); c.move_to(-900, seam(-900)); [c.line_to(x, seam(x)) for x in range(-900, 3700, 40)]; [c.line_to(x, seam(x) + th) for x in range(3660, -940, -40)]; c.close_path()


def s_cook(c, t, lt, d):
    B = L("cook", 5, "boiling", 1, 2.1); O = L("cook", 5, "oil", 1, 4.0) - 0.1; HT = L("cook", 5, "hotter", 2, 4.8) - 0.1; G = L("cook", 5, "gas", 1, 6.4) - 0.12
    c.save(); cam(c, *keys(lt, [(0, 520, 760, 0.86, 0.03), (1.35, 520, 1120, 1.02, 0.0), (B + 0.3, 520, 1130, 1.10, 0.0), (O + 0.4, 560, 1290, 1.24, 0.01), (HT, 600, 1290, 1.16, 0.0), (HT + 1.05, 1690, 2010, 1.04, -0.02), (d, 1700, 1980, 1.12, -0.03)])); hotrock(c, t)
    seamband(c); c.set_source_rgb(0.12, 0.08, 0.08); c.fill(); R = random.Random(51)
    c.save(); seamband(c); c.clip()
    for k in range(64):                                                                   # the same dead plankton, cooked from left to right
        x = -300 + k * 46; y = seam(x) + 60 + 66 * (k % 3); s = R.uniform(0.50, 0.70); near = x < 1150; go = clamp((lt - (O - 0.55 + 0.02 * (k % 14) if near else HT - 0.2)) / 0.4); gas = clamp((lt - (G - 0.35 + 0.02 * (k % 12))) / 0.35) if not near else 0
        if go < 1: plank(c, k % 5, x, y, s, 0.0, ph=k, dead=1.0, rot=R.uniform(-1, 1), a=1 - go)
        else: R.uniform(-1, 1)
        if go > 0 and gas < 1: oildrop(c, x, y + 6 * math.sin(t * 3 + k), 40 * back(go) * s / 0.6 * (1 - gas), t, 1.0, face=k % 3 == 0, rim=0.9)
        if gas > 0: bubble(c, x + 5 * math.sin(t * 9 + k), y, 44 * back(gas) * s / 0.6, 1.0, GASC)
    c.restore()
    for k in range(18):                                                                   # and it starts to climb out
        x = -40 + k * 62; q = clamp((lt - O - 0.08 * (k % 6)) / 2.4); (oildrop(c, x + 20 * math.sin(k), seam(x) - 20 - 330 * q, 20 + 5 * (k % 3), t, 1 - q, stretch=0.6, rim=0.8) if 0 < q < 1 else None)
        x = 1240 + k * 62; q = (lt - G - 0.05 * (k % 7)) / 1.5 % 1.0 if lt > G else 0; (bubble(c, x + 16 * math.sin(t * 5 + k), seam(x) - 20 - 760 * q, 20 + 7 * (k % 3), 1 - 0.6 * q, GASC) if q > 0 else None)
    # a small kitchen, cut into the rock
    blob(c, [(130, 1210), (110, 960), (210, 800), (470, 740), (760, 770), (900, 900), (920, 1090), (880, 1230), (500, 1236)], (0.24, 0.13, 0.12)); blob(c, [(160, 1200), (146, 970), (236, 830), (480, 776), (740, 800), (868, 916), (886, 1090), (850, 1210), (500, 1216)], (0.34, 0.17, 0.13)); glow(c, 640, 1170, 330, (1.0, 0.52, 0.14), 0.55)
    boil = clamp((lt - B + 0.35) / 0.3); rr(c, 500, 1150, 300, 40, 14, (0.24, 0.24, 0.28)); [blob(c, [(520 + k * 44, 1152), (514 + k * 44, 1126), (530 + k * 44, 1092 - 10 * math.sin(t * 14 + k)), (546 + k * 44, 1126), (540 + k * 44, 1152)], (1.0, 0.62, 0.16)) for k in range(6)]; kettle(c, 640, 1086, 0.82, t, boil)
    guy(c, 300, 1214, 0.82, t, face=1, armF=1.15 + 0.35 * boil + 0.10 * math.sin(t * 8), elbF=0.5, armB=0.9, elbB=0.9, mood="happy" if boil < 0.5 or lt > O else "worried", jacket=(0.96, 0.96, 0.98), scarf=False); rr(c, 262, 1010, 84, 110, 12, (0.92, 0.30, 0.24), 0.95)
    c.restore(); a1 = clamp((lt - B - 0.1) / 0.3) * (1 - clamp((lt - HT) / 0.2)); a2 = clamp((lt - HT - 0.75) / 0.3); chip(c, "60 TO 120 °C", (0.52, 0.18, 0.10), CHY - 70, a1, 58); chip(c, "ABOVE 120 °C", (0.70, 0.22, 0.04), CHY - 70, a2, 58); vignette(c, 0.24)


# ================================================================== 8  UP THROUGH THE GAPS   (setup I: inside the rock)
PATHS = [_porepath(x, seed=k) for k, x in enumerate((540, 250, 820, 60, 1010, 400, 700))]


def along(P, u):
    q = clamp(u) * (len(P) - 1); i = min(len(P) - 2, int(q)); f = q - i; return tuple(lerp(a, b, f) for a, b in zip(P[i], P[i + 1]))


def s_creep(c, t, lt, d):
    u0 = 0.10 + 0.50 * eio(lt / (d + 0.6)); hx, hy, _ = along(PATHS[0], u0); dgrad(c, 0, H, ((0, (0.16, 0.56, 0.78)), (1, (0.08, 0.34, 0.60)))); c.paint()
    c.save(); cam(c, lerp(540, hx, 0.45), hy - 60, *keys(lt, [(0, 1.34, 0.04), (d, 1.02, -0.03)])); [ell(c, -100 + (k * 173) % 1300, 2000 - (k * 271) % 3300 - 60 * (lt % 1), 5, 5, (0.70, 0.92, 1.0), 0.6) for k in range(60)]
    def sand(q): [grain(q, x + 420, y + 1500, r, k) for k, (x, y, r) in enumerate(GRAINS)]
    blit(c, layer("sand", 1940, 4020, sand), -420, -1500)
    for k in range(44):                                                                   # company
        P = PATHS[1 + k % 6]; u = 0.02 + 0.022 * (k // 6) * 5.4 + 0.42 * eio(lt / (d + 0.6)) * (1.0 + 0.10 * (k % 3)); x, y, r = along(P, u % 1.0)
        if k % 4 == 3: bubble(c, x + 5 * math.sin(t * 7 + k), y, max(14, min(30, r * 0.62)), 1.0, GASC)
        else: x2, y2, _ = along(P, (u + 0.01) % 1.0); oildrop(c, x, y, max(15, min(34, r * 0.72)), t, 1.0, face=k % 5 == 0, stretch=0.35, rim=0.65)
    for j in range(5): q = u0 - 0.018 * (j + 1); x, y, r = along(PATHS[0], q); oildrop(c, x, y, 26 - 3 * j, t, 1.0, stretch=0.4, rim=0.7)
    oildrop(c, hx, hy, 52, t, 1.0, face=True, stretch=0.30 + 0.25 * math.sin(t * 6), rim=1.0); c.restore(); vignette(c, 0.24)


# ================================================================== 9  THE CAP   (setup J: the trap, seen whole)
def dome(x, dy=0.0, A=430, w=430): return 1310 - A * math.exp(-((x - 540) / w) ** 2) + dy


def between(c, f0, f1, x0=-900, x1=2000, step=30):
    c.new_path(); c.move_to(x0, f0(x0)); [c.line_to(x, f0(x)) for x in range(x0, x1, step)]; [c.line_to(x, f1(x)) for x in range(x1 - step, x0 - step, -step)]; c.close_path()


def trap(c, t, fill, red=0.0, well=None):
    """Anticline: sand below, sealed by tight rock above. Gas floats on oil, oil floats on water."""
    sky3(c, (0.12, 0.50, 0.78), (0.52, 0.82, 0.90), (0.98, 0.92, 0.70), 900); [cloudp(c, (k * 520 + t * 20) % 2000 - 400, 260 + 90 * (k % 2), 0.9, WHITE, 0.75, k + 4) for k in range(3)]
    for j, (dy, col) in enumerate(((-560, (0.46, 0.66, 0.34)), (-532, (0.62, 0.46, 0.33)), (-410, (0.74, 0.58, 0.42)), (-290, (0.60, 0.47, 0.38)))): slab(c, lambda x, dy=dy, j=j: dome(x, dy, 430 - 70 * (3 - j) - (40 if j == 0 else 0)) + 60 - 20 * (3 - j), col, -900, 2000, 3200, 30)
    speck(c, -500, 560, 1600, 1200, 60, 61, (0.64, 0.50, 0.38), (5, 14), 0.5)
    bot = lambda x: dome(x, 0); topc = lambda x: dome(x, -150)
    slab(c, bot, (0.86, 0.72, 0.48), -900, 2000, 3400, 30); c.save(); between(c, bot, lambda x: 1980); c.clip(); rect(c, -900, 700, 2900, 1700, (0.46, 0.62, 0.70)); R = random.Random(71)
    GOC, OWC = lerp(885, 1010, fill), lerp(890, 1235, fill)
    if fill > 0: rect(c, -900, 700, 2900, OWC - 700, (0.15, 0.10, 0.09)); rect(c, -900, 700, 2900, GOC - 700, (0.50, 0.80, 0.96)); rect(c, -900, OWC - 5, 2900, 10, (0.46, 0.34, 0.26)); rect(c, -900, GOC - 5, 2900, 10, (0.86, 0.96, 1.0))
    blit(c, layer("dots", 1700, 1200, lambda q: [ell(q, R.uniform(0, 1700), R.uniform(0, 1200), rr_ := R.uniform(12, 25), rr_ * 0.9, (0.93, 0.80, 0.56)) for _ in range(900)]), -310, 860, 0.62); c.restore()
    slab(c, lambda x: 1980 + 14 * math.sin(x * 0.01), (0.40, 0.30, 0.29), -900, 2000, 3400, 30)
    between(c, topc, bot); c.set_source_rgb(*mix((0.42, 0.42, 0.50), CAP, red)); c.fill(); c.save(); between(c, topc, bot); c.clip(); [scurve(c, [(x, dome(x, -150 + 30 * k)) for x in range(-900, 2000, 90)], 4, mix((0.30, 0.30, 0.38), CAP2, red), 0.8) for k in range(1, 5)]; between(c, topc, lambda x: dome(x, -124)); c.set_source_rgba(*mix((0.62, 0.62, 0.70), (1.0, 0.46, 0.40), red), 0.9); c.fill(); c.restore()


def s_caprock(c, t, lt, d):
    ST = L("caprock", 6, "stops", 1, 0.6); CR = L("caprock", 6, "cap", 1, 1.4); fill = ease(clamp((lt - 0.25) / 1.5)); red = clamp((lt - CR + 0.05) / 0.22); b = back(clamp((lt - CR + 0.05) / 0.34)); bump = math.exp(-max(0, lt - CR) * 5) * (lt > CR)
    c.save(); cam(c, *keys(lt, [(0, 540, 1260, 1.50, -0.02), (ST + 0.1, 540, 1170, 1.34, 0.0), (CR, 540, 850, 1.0, 0.0), (d, 556, 880, 0.90, 0.01)])); c.translate(*shake(t, 0.7 * bump)); trap(c, t, fill, red)
    for k in range(34):                                                                   # they arrive, hit the ceiling, and stay
        x = 200 + (k * 97) % 690; q = (lt * 0.75 + k * 0.073) % 1.0; y = lerp(1950, dome(x, 34), q); done = fill > 0.9 and y < 1240
        if not done and q < 0.99: (bubble(c, x, y, 17 + k % 3 * 5, 1.0, GASC) if k % 4 == 0 else oildrop(c, x, y, 18 + k % 3 * 5, t, 1.0, face=k % 7 == 0, stretch=0.4, rim=0.6))
    if red > 0:                                                                           # the pun writes itself
        a = red; br = [(770, 1078), (900, 1120), (1030, 1150 - 10 * b), (1128, 1178 - 14 * b), (1140, 1212 - 14 * b), (1090, 1232 - 10 * b), (930, 1216), (800, 1170)]; blob(c, [(x + 4, y + 16) for x, y in br], mix(CAP2, INK, 0.35), a); blob(c, br, CAP2, a); scurve(c, [(806, 1108), (930, 1142), (1060, 1172 - 10 * b)], 9, (1.0, 0.42, 0.36), 0.8 * a); ell(c, 540, dome(540, -150) - 8 * b, 62 * b, 38 * b, CAP2, a); [scurve(c, [(540 + dx * q, dome(540 + dx * q, -150) + 146 * (q ** 3)) for q in (0.05, 0.3, 0.55, 0.8, 1.0)], 7, CAP2, 0.75 * a) for dx in (-330, -170, 170, 330)]
    if red > 0:                                                                           # and now the hill is wearing it
        bl = 0.12 if 0.62 < lt - CR < 0.74 else 1.0
        for ex_ in (440, 640): ell(c, ex_, 1118, 38 * b, 46 * b * bl, WHITE, red); ell(c, ex_ + 10, 1120 - 12 * (1 - clamp((lt - CR - 0.2) / 0.2)), 18 * b, 23 * b * bl, INK, red); ell(c, ex_ + 16, 1110, 7 * b, 7 * b * bl, WHITE, red)
        c.new_path(); c.arc(546, 1168, 46, 0.25, math.pi - 0.25); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, red); c.stroke()
    gy = dome(540, -560, 180) + 4; look = clamp((lt - ST) / 0.3); hop = 46 * abs(math.sin(clamp((lt - CR) / 0.45) * math.pi)); guy(c, 540, gy - hop, 0.66, t, face=1, armF=2.55 * red + 0.3, elbF=0.35 * red, armB=-0.3, mood="happy" if red > 0.5 else "calm"); [P_fern(c, x, dome(x, -560, 180) + 14, 0.34, 1 + k % 3, (0.30, 0.56, 0.28)) for k, x in enumerate((-60, 130, 300, 780, 960, 1130))]
    c.restore(); vignette(c, 0.20)


# ================================================================== 10  NOT A LAKE   (setup K: his idea of it, then the real thing)
def spongerock(q):
    rect(q, 0, 0, 2400, 1500, (0.78, 0.60, 0.40)); R = random.Random(81)
    for k in range(1500): x, y, r = R.uniform(0, 2400), R.uniform(0, 1500), R.uniform(7, 26); ell(q, x, y, r, r * R.uniform(0.6, 0.95), mix((0.92, 0.76, 0.52), [(0.70, 0.48, 0.32), (1.0, 0.88, 0.66), (0.62, 0.44, 0.32)][k % 3], 0.45))
    for k in range(560): x, y, r = R.uniform(0, 2400), R.uniform(0, 1500), R.uniform(8, 22); blob(q, [(x - r, y), (x - r * 0.3, y - r * 0.7), (x + r, y - r * 0.2), (x + r * 0.5, y + r * 0.7), (x - r * 0.5, y + r * 0.5)], OIL); ell(q, x - r * 0.2, y - r * 0.2, r * 0.26, r * 0.14, (0.86, 0.66, 0.44), 0.8)


def swimring(c, x, y, s, front=True):
    c.save(); c.translate(x, y); c.scale(s, s * 0.42); c.new_path(); (c.arc(0, 0, 100, 0, math.pi) if front else c.arc(0, 0, 100, math.pi, TAU)); c.restore(); c.set_line_width(46 * s); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(1.0, 0.80, 0.20); c.stroke()
    if front: [ell(c, x + math.cos(a) * 100 * s, y + math.sin(a) * 42 * s, 13 * s, 16 * s, (0.92, 0.28, 0.24)) for a in (0.35, 1.05, 1.75, 2.45, 3.0)]


def s_lake(c, t, lt, d):
    J = 0.55; SO = L("lake", 7, "solid", 1, 2.1) - 0.10; SP = L("lake", 7, "soaked", 1, 3.0) - 0.1; stone = clamp((lt - SO) / 0.28); LV = 1290
    dgrad(c, 0, H, ((0, (0.30, 0.20, 0.34)), (0.6, (0.58, 0.32, 0.30)), (1, (0.40, 0.22, 0.22)))); c.paint(); air = clamp((lt - J) / max(0.2, SO + 0.12 - J)); x = lerp(330, 640, air); y = lerp(860, LV + 4, air) - 265 * math.sin(math.pi * air) if lt > J else 860 + 10 * abs(math.sin(lt * 9)); hit = clamp((lt - SO - 0.12) / 0.01); sq = clamp((lt - SP) / 0.35)
    c.save(); cam(c, *keys(lt, [(0, 520, 1000, 1.06, -0.02), (J + 0.6, 560, 960, 0.98, 0.0), (SO + 0.1, 590, 1080, 1.10, 0.0), (SP - 0.1, 610, 1110, 1.22, 0.01), (d, 660, 1110, 1.52, 0.0)])); c.translate(*shake(t, 1.2 * math.exp(-max(0, lt - SO - 0.12) * 8) * hit))
    for k in range(9): xx = -260 + k * 190; h_ = 210 + 120 * math.sin(k * 2.3); blob(c, [(xx - 110, 200), (xx - 50, 330 + h_ * 0.4), (xx, 420 + h_), (xx + 46, 330 + h_ * 0.4), (xx + 110, 200)], (0.24, 0.14, 0.22))
    hills(c, 1130, (0.34, 0.18, 0.24), 83, 90, -900, 2000); glow(c, 640, 900, 520, (1.0, 0.72, 0.46), 0.35)
    poly(c, [(-900, 880), (250, 880), (270, 950), (120, 1000), (90, 1500), (-900, 1500)], (0.42, 0.24, 0.26)); rect(c, -900, 868, 1160, 20, (0.66, 0.42, 0.36)); bend = 16 * math.sin(lt * 34) * math.exp(-max(0, lt - J) * 4) if lt > J else 6; scurve(c, [(150, 858), (300, 862 + bend * 0.4), (440, 866 + bend)], 24, (0.90, 0.92, 0.96)); rr(c, 150, 862, 70, 30, 8, (0.30, 0.34, 0.44))
    vg = cairo.LinearGradient(0, LV, 0, LV + 900); vg.add_color_stop_rgb(0, 0.26, 0.17, 0.22); vg.add_color_stop_rgb(0.25, 0.12, 0.08, 0.11); vg.add_color_stop_rgb(1, 0.07, 0.05, 0.07); c.new_path(); c.move_to(-900, LV + 1600); [c.line_to(-900 + k * 60, LV + 9 * math.sin(k * 0.9 + t * 2.2)) for k in range(50)]; c.line_to(2100, LV + 1600); c.close_path(); c.set_source(vg); c.fill()
    for k in range(12): xx = -200 + (k * 211 + t * 26) % 1500; line(c, [(xx, LV + 40 + k * 44), (xx + 120 + 40 * math.sin(k), LV + 40 + k * 44)], 9, (0.86, 0.52, 0.62) if k % 2 else (0.52, 0.52, 0.80), 0.42)
    if stone > 0: c.save(); c.new_path(); c.arc(640, LV + 20, 40 + 1500 * ease(stone), 0, TAU); c.clip(); c.new_path(); c.rectangle(-900, LV, 3000, 1600); c.clip(); blit(c, layer("sponge", 2400, 1500, spongerock), -560, LV); rect(c, -900, LV, 3000, 16, (1.0, 0.90, 0.68)); c.restore()
    if lt < SO + 0.12:
        rot = 0.0 if lt < J else 0.5 * math.sin(math.pi * air); c.save(); c.translate(x, y); c.rotate(rot); swimring(c, 0, -150, 0.92, False); guy(c, 0, 0, 0.86, t, face=1, armF=2.7 if lt > J else 0.6 + 0.4 * math.sin(t * 9), armB=2.5 if lt > J else -0.4, mood="happy", scarf=False, walk=0.3 if lt > J else 0.0); swimring(c, 0, -150, 0.92, True); rr(c, -34, -404, 118, 42, 18, (0.16, 0.50, 0.70)); rr(c, -24, -397, 44, 28, 12, (0.80, 0.96, 1.0)); rr(c, 32, -397, 44, 28, 12, (0.80, 0.96, 1.0)); c.restore()
    elif sq <= 0:
        f = lt - SO - 0.12; fl = math.exp(-f * 7); c.save(); c.translate(640, LV + 4); c.scale(1 + 0.45 * fl, 1 - 0.5 * fl); swimring(c, 0, -110, 0.92, False); guy(c, 0, 0, 0.86, t, face=1, sit=1.0, armF=0.7, armB=-0.7, mood="scared", scarf=False); swimring(c, 0, -80, 0.92, True); c.restore(); [icon_star(c, 650 + math.cos(t * 6 + k * TAU / 5) * 120, LV - 400 + math.sin(t * 6 + k * TAU / 5) * 34, 20) for k in range(5)]; dust(c, 640, LV + 6, 260, clamp(f / 0.5), (0.94, 0.82, 0.62), 14, 8)
    else:                                                                                 # wring it out
        k_ = 0.5 + 0.5 * math.sin((lt - SP) * 11 - 1.4); swimring(c, 640, LV - 120, 0.92, False); guy(c, 640, LV + 4, 0.86, t, face=1, armF=1.35, elbF=0.35, armB=1.2, elbB=0.45, mood="happy", scarf=False); swimring(c, 640, LV - 120, 0.92, True); sx = 1 - 0.20 * k_; bx, by = 812, LV - 262
        c.save(); c.translate(bx, by); c.scale(sx, 1 + 0.10 * k_); blob(c, [(-104, -66), (-30, -84), (70, -76), (108, -20), (96, 60), (20, 84), (-76, 74), (-112, 10)], (0.62, 0.44, 0.30)); blob(c, [(-96, -60), (-30, -76), (62, -70), (98, -18), (84, 50), (14, 72), (-70, 62), (-102, 8)], (0.88, 0.70, 0.46)); R = random.Random(5); [ell(c, R.uniform(-78, 78), R.uniform(-54, 54), rr_ := R.uniform(8, 17), rr_ * 0.8, OIL) for _ in range(17)]; c.restore()
        for j in range(9): q = ((lt - SP) * 1.5 + j / 9.0) % 1.0; oildrop(c, bx - 60 + (j * 47) % 130, by + 74 + (LV - by - 80) * q * q, 15 * (0.6 + 0.5 * k_), t, 1.0, stretch=0.6, rim=0.35)
        ell(c, bx, LV + 8, 60 + 90 * sq, 13 + 8 * sq, OIL); ell(c, bx - 20, LV + 4, 30 + 30 * sq, 4, (0.80, 0.58, 0.42), 0.7); ell(c, 742, LV - 270, 20, 20, (0.25, 0.25, 0.30))
    c.restore(); vignette(c, 0.28)


def icon_star(c, x, y, r): poly(c, [(x + math.cos(-math.pi / 2 + k * math.pi / 5) * (r if k % 2 == 0 else r * 0.45), y + math.sin(-math.pi / 2 + k * math.pi / 5) * (r if k % 2 == 0 else r * 0.45)) for k in range(10)], (1.0, 0.86, 0.30))


# ================================================================== 11  THROUGH THE CAP   (setup L: riding the bit)
def s_drill(c, t, lt, d):
    CP = L("drill", 8, "cap", 1, 1.2); CT, CB = 2500, 2820; brk = clamp((lt - CP - 0.24) / 0.2); keysd = [(0, 420), (0.35, 900), (CP - 0.12, CT - 60), (CP + 0.24, CB - 6), (d, CB + 520)]
    by = keys(lt, [(a, b, 0) for a, b in keysd])[0]; grind = 1 if CP - 0.12 < lt < CP + 0.24 else 0; up = clamp((lt - CP - 0.42) / max(0.1, d - CP - 0.42))
    c.save(); cam(c, 540, by - 130 - 200 * up, lerp(0.92, 1.12, clamp(lt / 1.2)), 0.02 * math.sin(lt * 2)); c.translate(*shake(t, 0.35 + 0.9 * grind)); rect(c, -900, -900, 2900, 1200, (0.52, 0.80, 0.92)); slab(c, lambda x: 300, (0.46, 0.64, 0.34), -900, 2000, 6000)
    for j in range(11): y0 = 330 + j * 205; slab(c, lambda x, j=j, y0=y0: y0 + 16 * math.sin(x * 0.006 + j * 1.7), STR[j % 7], -900, 2000, 6000, 40); speck(c, -200, y0 + 20, 1300, y0 + 190, 26, 100 + j, STR[j % 7], (5, 17), 0.55); (ammonite(c, 160 + (j * 257) % 760 + (120 if 380 < 160 + (j * 257) % 760 < 700 else 0) * 2, y0 + 100, 42) if j % 3 == 1 else None)
    slab(c, lambda x: CT, CAP, -900, 2000, 6000); slab(c, lambda x: CT, (1.0, 0.46, 0.40), -900, 2000, CT + 22); [line(c, [(-900, CT + 60 + k * 58), (2000, CT + 60 + k * 58)], 6, CAP2, 0.8) for k in range(5)]
    slab(c, lambda x: CB, (0.20, 0.13, 0.11), -900, 2000, 6000); blit(c, layer("sponge", 2400, 1500, spongerock), -560, CB, 0.80); rect(c, -900, CB, 2900, 12, (0.96, 0.78, 0.50), 0.8)
    HW = 172; rect(c, 540 - HW, 300, 2 * HW, by - 300 + 40, (0.17, 0.12, 0.11)); ell(c, 540, by + 40, HW, 60, (0.17, 0.12, 0.11))
    for x_, y1, w_ in ((HW + 58, 1000, 46), (HW + 14, 1900, 34)):                            # steel casing, cemented in, in two stages
        if by > y1 + 200:
            for sx in (-1, 1): rect(c, 540 + sx * (x_ + 20) - (w_ + 26) / 2, 300, w_ + 26, y1 - 300, (0.70, 0.70, 0.72)); rect(c, 540 + sx * x_ - w_ / 4, 300, w_ / 2, y1 - 300, (0.86, 0.89, 0.94))
    rush = up
    if rush > 0:                                                                          # oil and gas find the way out
        h_ = lerp(0, 1700, ease(rush)); rect(c, 540 - HW + 8, by - h_, 2 * HW - 16, h_ + 50, OIL); [ell(c, 540 - HW + 40 + (k * 61) % (2 * HW - 80), by - (k * 97 + t * 1500) % max(60, h_), 14 + k % 3 * 8, 22 + k % 3 * 9, (0.44, 0.30, 0.22) if k % 3 else GASC, 0.9) for k in range(36)]
    else:
        for k in range(38): sx = -1 if k % 2 else 1; yy_ = by - 60 - (k * 83 + t * 950) % 1500; yy_ < 330 or ell(c, 540 + sx * (HW - 40 + 12 * math.sin(k * 3)), yy_, 9 + k % 4 * 4, 8 + k % 3 * 3, [STR[k % 7], (0.80, 0.70, 0.56)][k % 2] if not grind else CAP, 0.95)
    rect(c, 540 - 46, by - 2400, 92, 2110, (0.62, 0.66, 0.74)); rect(c, 540 - 34, by - 2400, 20, 2110, (0.90, 0.93, 0.97)); [rr(c, 540 - 62, by - 560 - k * 420, 124, 90, 16, (0.48, 0.52, 0.60)) for k in range(5)]; [line(c, [(496, by - 330 - (k * 70 + t * 400) % 1700), (584, by - 350 - (k * 70 + t * 400) % 1700)], 5, (0.42, 0.46, 0.54), 0.7) for k in range(24)]
    tricone(c, 540, by - 40, 1.18, t, 1.0)
    for k in range(26): R = random.Random(int(t * 30) * 31 + k); an = R.uniform(-math.pi, 0) if k % 3 else R.uniform(0, math.pi); r_ = R.uniform(120, 260); ell(c, 540 + math.cos(an) * r_ * 0.9, by + 60 + math.sin(an) * r_ * 0.5, R.uniform(5, 15), R.uniform(4, 11), CAP if CT - 90 < by < CB + 60 else (0.86, 0.72, 0.54), 0.95)
    if grind: sparks(c, 540, by + 90, t, 26, 260, 3, 0.9)
    c.restore(); vignette(c, 0.30)


# ================================================================== 12  THE WELLHEAD   (setup M: daylight again)
def s_tree(c, t, lt, d):
    sky3(c, (0.10, 0.34, 0.66), (0.96, 0.62, 0.44), (1.0, 0.84, 0.50), 1500); glow(c, 300, 1050, 720, (1.0, 0.86, 0.50), 0.8); ell(c, 300, 1050, 120, 120, (1.0, 0.96, 0.78)); [cloudp(c, (k * 420 + t * 20) % 1700 - 300, 450 + 120 * (k % 3), 1.0, (1.0, 0.86, 0.76), 0.62, k + 2) for k in range(4)]
    c.save(); cam(c, *keys(lt, [(0, 560, 1180, 1.20, 0.03), (d, 580, 1070, 1.04, 0.0)])); hills(c, 1400, (0.74, 0.44, 0.34), 87, 50, -900, 2000); rect(c, -900, 1470, 2900, 1400, (0.88, 0.66, 0.44)); hills(c, 1482, (0.88, 0.66, 0.44), 88, 18, -900, 2000, 1700); derrick(c, 830, 1480, 0.78, t); [ell(c, -300 + (k * 173) % 1700, 1540 + (k * 91) % 420, 30 + k % 5 * 12, 8, (0.74, 0.52, 0.34), 0.7) for k in range(30)]
    xmastree(c, 420, 1600, 1.16, t, clamp(lt / 0.4)); guy(c, 748, 1700, 1.04, t, face=-1, armF=2.5 + 0.2 * math.sin(t * 12), armB=0.3, mood="happy", jacket=(0.96, 0.50, 0.16), scarf=False); c.restore(); vignette(c, 0.20)
