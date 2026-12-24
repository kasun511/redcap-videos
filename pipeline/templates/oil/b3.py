# ================================================================== 13  THE TOWER   (setup N: outside, then a cutaway, top to bottom)
TRAY = [(-1330, (0.78, 0.92, 1.0), "gas"), (-1010, PETROL, "petrol"), (-420, (0.98, 0.88, 0.60), "jet"), (130, (0.80, 0.52, 0.16), "diesel"), (1010, OIL, "sludge")]
DIES = (0.80, 0.52, 0.16)


def plane(c, x, y, s, t):
    c.save(); c.translate(x, y + 6 * math.sin(t * 2)); c.rotate(-0.12); c.scale(s, s); blob(c, [(-190, -10), (-150, -34), (90, -36), (170, -14), (196, 6), (160, 24), (-120, 26), (-180, 10)], WHITE); poly(c, [(-186, -8), (-226, -110), (-176, -110), (-120, -28)], (0.88, 0.24, 0.20)); poly(c, [(20, 6), (-90, 118), (-40, 118), (80, 6)], (0.72, 0.78, 0.86)); [ell(c, -100 + k * 40, -8, 9, 9, (0.40, 0.62, 0.82)) for k in range(6)]; ell(c, 146, -6, 16, 10, (0.40, 0.62, 0.82)); c.restore()


def s_tower(c, t, lt, d):
    SP = L("tower", 9, "splits", 1, 2.1) - 0.25; PT = L("tower", 9, "petrol", 1, 3.9) - 0.25; DZ = L("tower", 9, "diesel", 1, 5.4) - 0.25; BK = L("tower", 9, "black", 1, 7.0) - 0.30; cut = clamp((lt - SP) / 0.45)
    sky3(c, (0.12, 0.10, 0.34), (0.62, 0.30, 0.50), (1.0, 0.60, 0.36), 1700); K = keys(lt, [(0, 330, 1080, 1.05, 0.03), (1.1, 420, 1010, 0.98, 0.0), (SP + 0.05, 500, 760, 0.86, 0.0), (SP + 0.95, 540, 30, 0.56, 0.0), (PT - 0.05, 540, -80, 0.58, 0.0), (PT + 0.55, 640, -1060, 1.12, 0.02), (DZ, 640, -1010, 1.16, 0.0), (DZ + 0.75, 640, 100, 1.10, -0.01), (BK, 630, 150, 1.12, 0.0), (BK + 0.75, 560, 1010, 1.06, 0.01), (d, 560, 1060, 1.16, 0.0)])
    starfield(c, t, 0.5, 60, 4); c.save(); cam(c, 540 + (K[0] - 540) * 0.5, 960 + (K[1] - 960) * 0.42, 0.55 + 0.45 * K[2]); [cloudp(c, (k * 460 + t * 12) % 2100 - 500, 160 + 240 * (k % 3), 1.2, (0.98, 0.62, 0.62), 0.42, k + 3) for k in range(5)]
    blit(c, layer("ref", 1100, 860, lambda q: refinery(q, 1100, 860)), -480, 560); blit(c, layer("ref", 1100, 860, lambda q: refinery(q, 1100, 860)), 620, 560); flare(c, 60, 470, 0.9, t); flare(c, 1120, 330, 0.8, t + 1); rect(c, -900, 1410, 2900, 1200, (0.24, 0.18, 0.32)); c.restore()
    c.save(); cam(c, *K); GY = 1400; rect(c, -900, GY, 2900, 1200, (0.30, 0.24, 0.36)); rect(c, -900, GY, 2900, 16, (0.60, 0.44, 0.52)); [rect(c, -700 + k * 220, GY + 130 + 120 * (k % 2), 150, 12, (0.98, 0.78, 0.36), 0.6) for k in range(11)]
    # crude comes in from the left, through the furnace
    line(c, [(-900, 1240), (330, 1240)], 92, (0.40, 0.44, 0.54)); line(c, [(-900, 1240), (330, 1240)], 64, OIL); [oildrop(c, -300 + (k * 118 + t * 260) % 760, 1240, 24, t, 1.0, face=k % 3 == 0, rim=0.5) for k in range(7)]; [rr(c, -260 + k * 190, 1184, 34, 112, 8, (0.62, 0.66, 0.76)) for k in range(3)]
    rr(c, 10, 960, 250, 440, 24, (0.44, 0.34, 0.40)); rr(c, 10, 960, 214, 440, 24, (0.58, 0.44, 0.46)); rect(c, 96, 700, 72, 270, (0.44, 0.34, 0.40)); [ell(c, 132 + 60 * q, 690 - 240 * q, 26 + 60 * q, 22 + 46 * q, (0.95, 0.80, 0.78), 0.5 * (1 - q)) for q in [((t * 0.5 + k / 4) % 1) for k in range(4)]]
    rr(c, 44, 1060, 150, 250, 20, (0.16, 0.08, 0.08)); glow(c, 118, 1220, 210, (1.0, 0.56, 0.14), 0.9); [blob(c, [(60 + k * 24, 1306), (52 + k * 24, 1240), (70 + k * 24, 1130 + 40 * math.sin(t * 11 + k * 2)), (88 + k * 24, 1240), (82 + k * 24, 1306)], cc) for cc, st in (((1.0, 0.44, 0.10), 0), ((1.0, 0.82, 0.32), 1)) for k in range(st, 6 - st)]
    guy(c, -60, GY + 40, 0.86, t, face=1, armF=1.7 + 0.2 * math.sin(t * 7), armB=0.2, mood="happy", jacket=(0.96, 0.50, 0.16), scarf=False)
    X0, X1, TP = 300, 780, -1560
    rr(c, X0 - 26, TP - 26, X1 - X0 + 52, GY - TP + 26, 150, (0.36, 0.38, 0.50))
    if cut < 1: rr(c, X0, TP, X1 - X0, GY - TP, 130, (0.62, 0.62, 0.74)); rr(c, X0, TP, (X1 - X0) * 0.6, GY - TP, 130, (0.76, 0.76, 0.86)); [rect(c, X0 - 50, 1300 - k * 230, X1 - X0 + 100, 16, (0.92, 0.72, 0.36)) for k in range(13)]; [ell(c, X0 - 44, 1290 - k * 230, 11, 11, (1.0, 0.94, 0.66)) for k in range(13)]
    if cut > 0:
        c.save(); c.push_group(); g = cairo.LinearGradient(0, TP, 0, GY); [g.add_color_stop_rgb(p, *k) for p, k in ((0, (0.62, 0.86, 0.96)), (0.30, (0.98, 0.86, 0.56)), (0.62, (1.0, 0.62, 0.26)), (1, (0.86, 0.26, 0.10)))]; r = 128; c.new_path(); c.arc(X1 - r, TP + r, r, -math.pi / 2, 0); c.line_to(X1, GY); c.line_to(X0, GY); c.arc(X0 + r, TP + r, r, math.pi, 1.5 * math.pi); c.close_path(); c.set_source(g); c.fill_preserve(); c.clip()
        for k in range(130):                                                              # each part climbs until it is cool enough to turn back to liquid
            sp = (k * 7) % 4; top = TRAY[sp][0] - 80; q = (t * (0.24 + 0.05 * (k % 3)) + k * 0.0771) % 1.0; y = lerp(1060, top - 30, q); x = X0 + 60 + (k * 97) % 360 + 26 * math.sin(t * 2 + k); cc = TRAY[sp][1]
            if q < 0.93: ell(c, x, y, 19, 19, cc, 0.62); c.new_path(); c.arc(x, y, 19, 0, TAU); c.set_line_width(3); c.set_source_rgba(1, 1, 1, 0.75); c.stroke()
            else: ell(c, x, lerp(top - 30, TRAY[sp][0] + 10, (q - 0.93) / 0.07), 11, 15, cc)
        for j, (y, col, nm) in enumerate(TRAY[:-1]): w = 8 * math.sin(t * 3 + j); poly(c, [(X0, y + w), (X1, y - w), (X1, y + 76), (X0, y + 76)], col); poly(c, [(X0, y + w), (X1, y - w), (X1, y - w + 11), (X0, y + w + 11)], mix(col, WHITE, 0.55)); rect(c, X0, y + 76, X1 - X0, 15, (0.36, 0.38, 0.48)); [rr(c, X0 + 80 + n * 130, y - 34, 62, 26, 12, (0.50, 0.52, 0.62)) or rect(c, X0 + 102 + n * 130, y - 14, 18, 92, (0.50, 0.52, 0.62)) for n in range(3)]
        y = 1010; poly(c, [(X0, y + 10 * math.sin(t * 2)), (X0 + 160, y - 14), (X0 + 320, y + 12), (X1, y - 8 * math.sin(t * 2)), (X1, GY), (X0, GY)], OIL); [(lambda q: (ell(c, X0 + 70 + (k * 83) % 350, y + 20 - 20 * math.sin(q * math.pi), 38 * math.sin(q * math.pi), 34 * math.sin(q * math.pi), (0.20, 0.14, 0.12)), ell(c, X0 + 58 + (k * 83) % 350, y + 8 - 30 * math.sin(q * math.pi), 12 * math.sin(q * math.pi), 7 * math.sin(q * math.pi), OILHI)))((t * 0.9 + k * 0.21) % 1) for k in range(7)]
        c.pop_group_to_source(); c.paint_with_alpha(cut); c.restore()
        [rect(c, X0 - 26, 1300 - k * 230, 26, 14, (0.92, 0.72, 0.36)) for k in range(13)]
        for y, col, nm in TRAY[1:]:                                                       # what comes out of each floor, and who drinks it
            py = y + 40 if nm != "sludge" else 1290; line(c, [(X1 + 20, py), (900, py), (900, py + 60)], 52, (0.52, 0.55, 0.66)); line(c, [(X1 + 20, py), (900, py), (900, py + 56)], 30, col); fl = 190; (poly(c, [(888, py + 80), (912, py + 80), (910 + 4 * math.sin(t * 20), py + 60 + fl), (888 + 4 * math.sin(t * 17), py + 60 + fl)], col) if nm != "sludge" else None)
            if nm != "sludge": rect(c, X1 + 26, py + 390, 420, 24, (0.60, 0.50, 0.58)); rect(c, X1 + 40, py + 414, 14, 90, (0.46, 0.38, 0.48))
            if nm == "petrol": car(c, 940, py + 390, 0.36, t, tank=0.9, driver=True, col=(0.96, 0.74, 0.20))
            elif nm == "jet": plane(c, 960, py + 320, 0.74, t)
            elif nm == "diesel": tipper(c, 975, py + 390, 0.185, t, 0.0, 0.0)
    c.restore(); vignette(c, 0.28)


# ================================================================== 14  THE BOTTOM OF THE BARREL   (setup O: road level)
def s_road(c, t, lt, d):
    sky3(c, (0.12, 0.46, 0.76), (0.60, 0.84, 0.90), (1.0, 0.90, 0.66), 1500); glow(c, 820, 760, 560, (1.0, 0.95, 0.70), 0.7); [cloudp(c, (k * 430 + t * 18) % 1700 - 300, 440 + 110 * (k % 3), 0.95, WHITE, 0.7, k + 1) for k in range(4)]
    v = 190 * lt; c.save(); cam(c, *keys(lt, [(0, 640, 1290, 1.42, -0.03), (d, 540, 1160, 1.06, 0.01)])); hills(c, 1270, (0.44, 0.70, 0.54), 101, 70, -900, 2100); [P_tree(c, -200 + k * 210, 1330, 0.62 + 0.1 * (k % 3), 1 + k % 3) for k in range(9)]; GY = 1420
    rect(c, -900, GY - 90, 3000, 1500, (0.80, 0.66, 0.46)); R = random.Random(8); [ell(c, R.uniform(-800, 2000), R.uniform(GY - 80, GY + 700), R.uniform(8, 30), R.uniform(6, 16), mix((0.70, 0.56, 0.40), INK if k % 2 else WHITE, 0.2)) for k in range(120)]
    FX = 660 + v; poly(c, [(-900, GY - 20), (FX, GY - 20), (FX + 70, GY + 40), (FX + 40, GY + 300), (-900, GY + 300)], (0.13, 0.12, 0.14)); poly(c, [(-900, GY - 20), (FX, GY - 20), (FX + 10, GY - 6), (-900, GY - 6)], (0.34, 0.33, 0.37)); [ell(c, x_, R.uniform(GY + 14, GY + 290), R.uniform(5, 14), R.uniform(4, 9), (0.42, 0.40, 0.42)) for _ in range(150) if (x_ := R.uniform(-800, 1500)) < FX - 10]; [rect(c, -820 + k * 210, GY + 130, 120, 22, WHITE, 0.9) for k in range(7) if -820 + k * 210 + 120 < 330 + v]
    HX = FX + 60; poly(c, [(HX - 210, 820), (HX + 210, 820), (HX + 90, 1090), (HX - 90, 1090)], (0.96, 0.72, 0.16)); poly(c, [(HX - 210, 820), (HX + 210, 820), (HX + 198, 850), (HX - 198, 850)], (1.0, 0.86, 0.42)); blob(c, [(HX - 190, 824), (HX - 90, 770), (HX + 40, 786), (HX + 190, 824)], OIL); [line(c, [(HX + sx * 170, 860), (HX + sx * 190, GY - 40)], 18, (0.52, 0.50, 0.56)) for sx in (-1, 1)]
    blob(c, [(HX - 70, 1080), (HX + 70, 1080), (HX + 50, 1240), (HX + 90 + 10 * math.sin(t * 9), GY + 20), (HX - 110 + 10 * math.sin(t * 7), GY + 20), (HX - 50, 1240)], OIL); [scurve(c, [(HX - 40 + k * 26, 1090), (HX - 34 + k * 22 + 5 * math.sin(t * 8 + k), 1230), (HX - 60 + k * 36, GY)], 7, OILHI, 0.7) for k in range(4)]; [ell(c, HX - 80 + (k * 41) % 160, 1120 + (k * 67 + t * 600) % 280, 9, 8, (0.60, 0.56, 0.54)) for k in range(9)]
    for k in range(9): q = (t * 0.6 + k / 9.0) % 1; ell(c, 240 + v + k * 60 + 20 * math.sin(t + k), GY - 30 - 210 * q, 24 + 50 * q, 18 + 34 * q, WHITE, 0.34 * (1 - q))
    roller(c, 250 + v, GY - 18, 0.98, t, 1.0); c.restore(); vignette(c, 0.18)


# ================================================================== 15  TOP AND BOTTOM   (setup P: tracking the car)
def barrel(c, x, y, s, t, hiT=0.0, hiB=0.0):
    """Glass oil drum. Four equal bands on purpose: this shows the order, not the shares."""
    c.save(); c.translate(x, y); c.scale(s, s); W_, H_ = 270, 400; w = 7 * math.sin(t * 5)
    if hiT: glow(c, 0, -300, 330, (1.0, 0.82, 0.30), 0.7 * hiT)
    if hiB: glow(c, 0, -60, 300, (1.0, 0.50, 0.20), 0.6 * hiB)
    c.save(); c.new_path(); r = 46; c.arc(W_ / 2 - r, -H_ + r, r, -math.pi / 2, 0); c.arc(W_ / 2 - r, -r, r, 0, math.pi / 2); c.arc(-W_ / 2 + r, -r, r, math.pi / 2, math.pi); c.arc(-W_ / 2 + r, -H_ + r, r, math.pi, 1.5 * math.pi); c.close_path(); c.set_source_rgba(0.86, 0.94, 1.0, 0.5); c.fill_preserve(); c.clip(); y0 = -H_ + 34; U = H_ - 34
    for f, h_, col in ((0.0, 0.25, PETROL), (0.25, 0.25, (0.98, 0.90, 0.66)), (0.50, 0.25, DIES), (0.75, 0.25, OIL)): poly(c, [(-W_, y0 + f * U + w), (W_, y0 + f * U - w), (W_, y0 + (f + h_) * U + 12), (-W_, y0 + (f + h_) * U + 12)], col); poly(c, [(-W_, y0 + f * U + w), (W_, y0 + f * U - w), (W_, y0 + f * U - w + 7), (-W_, y0 + f * U + w + 7)], mix(col, WHITE, 0.45))
    rect(c, -W_ / 2 + 22, -H_, 26, H_, WHITE, 0.35); c.restore()
    for yy in (-H_ + 6, -H_ * 0.66, -H_ * 0.33, -10): rr(c, -W_ / 2 - 12, yy - 11, W_ + 24, 22, 11, (0.86, 0.26, 0.22))
    c.restore()


def s_drive(c, t, lt, d):
    A = L("drive", 10, "top", 1, 1.1) - 0.15; B = L("drive", 10, "drives", 1, 2.3) - 0.10; hT = clamp((lt - A) / 0.25) * (1 - clamp((lt - B) / 0.25)); hB = clamp((lt - B) / 0.25); v = 820 * lt
    sky3(c, (0.08, 0.44, 0.74), (0.52, 0.84, 0.90), (1.0, 0.90, 0.64), 1500); glow(c, 260, 700, 560, (1.0, 0.95, 0.70), 0.7); [cloudp(c, (k * 430 - v * 0.05) % 1900 - 400, 420 + 120 * (k % 3), 1.0, WHITE, 0.7, k + 1) for k in range(5)]
    c.save(); cam(c, *keys(lt, [(0, 520, 820, 1.26, 0.02), (A, 530, 900, 1.10, 0.0), (B - 0.05, 470, 1080, 1.20, 0.0), (B + 0.6, 430, 1310, 1.30, -0.01), (d, 505, 1188, 0.92, 0.0)])); GY = 1420
    c.save(); c.translate(-(v * 0.12) % 600, 0); hills(c, 1250, (0.50, 0.74, 0.66), 111, 90, -1200, 3000); c.restore(); [P_con(c, (k * 260 - v * 0.35) % 2600 - 700, 1370, 0.60 + 0.1 * (k % 3), 1 + k % 3, (0.26, 0.54, 0.42)) for k in range(10)]; rect(c, -900, 1350, 3000, 200, (0.46, 0.68, 0.36)); [P_fern(c, (k * 330 - v * 0.8) % 2700 - 800, 1410, 0.46, 1 + k % 3, (0.30, 0.58, 0.28)) for k in range(8)]
    rect(c, -900, GY - 6, 3000, 170, (0.12, 0.11, 0.13)); rect(c, -900, GY - 6, 3000, 14, (0.36, 0.35, 0.40)); [ell(c, (k * 73 - v) % 2600 - 760, GY + 30 + (k * 47) % 120, 8 + k % 4 * 5, 7 + k % 3 * 3, (0.44, 0.42, 0.44)) for k in range(70)]; rect(c, -900, GY + 160, 3000, 120, (0.62, 0.52, 0.42)); [ell(c, (k * 61 - v) % 2600 - 760, GY + 176 + (k * 31) % 92, 16, 12, mix((0.74, 0.64, 0.52), INK, 0.2 * (k % 2))) for k in range(80)]; rect(c, -900, GY + 276, 3000, 1200, (0.44, 0.30, 0.22)); [ell(c, (k * 97 - v) % 2600 - 760, GY + 300 + (k * 53) % 420, 12, 9, (0.56, 0.40, 0.30)) for k in range(60)]
    if hB > 0: g = cairo.LinearGradient(0, GY - 6, 0, GY + 160); g.add_color_stop_rgba(0, 1.0, 0.62, 0.24, 0.55 * hB * (0.7 + 0.3 * math.sin(t * 9))); g.add_color_stop_rgba(1, 1.0, 0.5, 0.2, 0.0); c.new_path(); c.rectangle(-900, GY - 6, 3000, 170); c.set_source(g); c.fill()
    bob = 4 * math.sin(t * 17); rr(c, 330, GY - 498 + bob, 330, 18, 9, (0.30, 0.32, 0.38)); barrel(c, 494, GY - 496 + bob, 0.94, t, hT, hB); car(c, 500, GY, 1.28, t, tank=0.55 + 0.25 * hT, roll=1.0, col=(0.20, 0.60, 0.74), slosh=1.0)
    if hT > 0:                                                                            # off the top, into the tank
        P = [(372, GY - 800), (240, GY - 860), (120, GY - 700), (96, GY - 420), (150, GY - 214)]; scurve(c, P, 34, (0.86, 0.90, 0.95), 0.5 * hT); scurve(c, P, 20, PETROL, hT); [ell(c, *(lambda q: (lerp(P[int(q * 3.99)][0], P[int(q * 3.99) + 1][0], q * 3.99 % 1), lerp(P[int(q * 3.99)][1], P[int(q * 3.99) + 1][1], q * 3.99 % 1)))((t * 1.3 + k / 7) % 1), 9, 9, (1.0, 0.95, 0.70), hT) for k in range(7)]
    if hB > 0:                                                                            # off the bottom, onto the road behind
        P = [(368, GY - 520), (170, GY - 470), (10, GY - 300), (-60, GY - 40)]; scurve(c, P, 40, (0.86, 0.90, 0.95), 0.5 * hB); scurve(c, P, 25, OIL, hB); blob(c, [(-150, GY + 4), (-90, GY - 34), (-30, GY - 38), (30, GY + 4)], OIL, hB)
    [line(c, [((k * 230 - v * 1.6) % 2300 - 500, 900 + (k * 97) % 460), ((k * 230 - v * 1.6) % 2300 - 330, 900 + (k * 97) % 460)], 6, WHITE, 0.45) for k in range(9)]; c.restore(); vignette(c, 0.18)


# ================================================================== 16  A RACE WITH A BICYCLE   (setup Q: above and below the ground)
def s_pipe(c, t, lt, d):
    v = 560 * lt; sky3(c, (0.14, 0.48, 0.80), (0.66, 0.86, 0.92), (1.0, 0.90, 0.72), 1300); glow(c, 820, 660, 520, (1.0, 0.95, 0.72), 0.7); [cloudp(c, (k * 430 - v * 0.05) % 1900 - 400, 420 + 100 * (k % 3), 0.95, WHITE, 0.75, k + 6) for k in range(5)]
    BK = L("pipe", 11, "fast", 1, 2.2); c.save(); cam(c, *keys(lt, [(0, 520, 1500, 1.90, 0.02), (0.25, 520, 1490, 1.80, 0.015), (1.15, 540, 1108, 1.06, 0.0), (BK, 540, 1146, 0.98, 0.0), (d, 552, 1110, 1.04, -0.015)])); GY = 1150
    rect(c, -900, 960, 3000, 220, (0.24, 0.62, 0.78)); [line(c, [((k * 170 - v * 0.08) % 2200 - 600, 985 + (k * 29) % 90), ((k * 170 - v * 0.08) % 2200 - 530, 985 + (k * 29) % 90)], 5, WHITE, 0.55) for k in range(16)]; lngship(c, 930 - v * 0.10, 1000, 0.52, t); hills(c, 1090, (0.50, 0.74, 0.46), 121, 30, -900, 2000, 1200)
    for k in range(4):
        hx = (k * 1000 + 560 - v * 0.62) % 4000 - 900; cottage(c, hx, GY - 14, 0.62, t, 1.0)
    rect(c, -900, GY - 24, 3000, 60, (0.42, 0.68, 0.34)); slab(c, lambda x: GY + 26, (0.62, 0.44, 0.32), -900, 2100, 3000); slab(c, lambda x: GY + 120, (0.54, 0.37, 0.28), -900, 2100, 3000); slab(c, lambda x: GY + 560 + 14 * math.sin((x + v) * 0.006), (0.46, 0.31, 0.25), -900, 2100, 3000); slab(c, lambda x: GY + 760 + 14 * math.sin((x + v) * 0.005 + 1), (0.38, 0.26, 0.23), -900, 2100, 3000); [ell(c, (k * 113 - v) % 2700 - 800, GY + 70 + (k * 67) % 860, 12 + k % 4 * 6, 9 + k % 3 * 5, mix((0.62, 0.46, 0.34), INK if k % 2 else WHITE, 0.2), 0.8) for k in range(80)]
    PY = GY + 350; [rect(c, (k * 1000 + 560 - v) % 4000 - 900 + 120, GY - 20, 26, PY - GY - 60, (0.66, 0.70, 0.80)) for k in range(4)]
    rr(c, -1000, PY - 132, 3200, 264, 20, (0.56, 0.60, 0.72)); rect(c, -1000, PY - 132, 3200, 26, (0.82, 0.86, 0.94)); rect(c, -1000, PY - 98, 3200, 196, (0.10, 0.26, 0.46)); rect(c, -1000, PY - 98, 3200, 20, (0.06, 0.16, 0.32)); [rr(c, (k * 520 - v) % 3120 - 900, PY - 150, 60, 300, 10, (0.44, 0.48, 0.60)) for k in range(6)]
    for k in range(44): q = (k * 97 + 40 * math.sin(t * 0.8 + k)) % 2300 - 600; yy = PY + 72 * math.sin(k * 2.7 + t * 1.5); bubble(c, q, yy, 14 + k % 4 * 6, 0.85, GASC)
    [line(c, [((k * 260 - v * 0.35) % 2300 - 600, PY - 64 + (k * 41) % 130), ((k * 260 - v * 0.35) % 2300 - 480, PY - 64 + (k * 41) % 130)], 5, (0.70, 0.92, 1.0), 0.5) for k in range(10)]
    gx, gy_ = 520 + 14 * math.sin(t * 2), PY + 8 * math.sin(t * 4); glow(c, gx, gy_, 190, GASC, 0.5); ell(c, gx, gy_, 76, 74, (0.62, 0.90, 1.0), 0.92); ell(c, gx - 26, gy_ - 30, 18, 12, WHITE, 0.9); pface(c, gx + 6, gy_ + 2, 1.5, t, 0.4, 0.0, 0); [line(c, [(gx - 100 - k * 34, gy_ - 34 + k * 34), (gx - 170 - k * 30, gy_ - 34 + k * 34)], 9, (0.80, 0.95, 1.0), 0.7) for k in range(3)]
    bicycle(c, 510 + 10 * math.sin(t * 1.7), GY + 6, 1.0, t, 0.86); [P_fern(c, (k * 420 - v) % 2900 - 900, GY + 40, 0.44, 1 + k % 3, (0.28, 0.54, 0.26)) for k in range(7)]
    c.restore(); chip(c, "24 TO 32 KM/H", (0.10, 0.34, 0.56), CHY - 70, clamp((lt - BK - 0.1) / 0.3), 56); vignette(c, 0.18)


# ================================================================== 17  THE STINK   (setup R: a kitchen, and what is under it)
def stink(c, x, y, s, t, a=1.0, n=3): [scurve(c, [(x + (k - 1) * 54 * s + 16 * s * math.sin(t * 5 + j * 1.2 + k), y - j * 46 * s) for j in range(6)], 13 * s, (0.52, 0.80, 0.24), a * 0.85) for k in range(n)]


def s_stink(c, t, lt, d):
    AD = L("stink", 11, "stink", 1, 1.5) - 0.18; LK = L("stink", 11, "leak", 1, 2.9) - 0.15; g_ = clamp((lt - AD - 0.40) / 1.0); nose = clamp((lt - LK - 0.15) / 0.25); win = eio((lt - LK - 0.75) / 0.35); FL = 1390
    vgrad(c, 0, H, (0.98, 0.84, 0.62), (0.94, 0.72, 0.52)); c.save(); cam(c, *keys(lt, [(0, 590, 1010, 1.40, -0.02), (AD - 0.15, 580, 1020, 1.28, 0.0), (AD + 0.40, 330, 1340, 1.34, 0.0), (AD + 1.05, 470, 1230, 1.16, 0.0), (LK + 0.1, 500, 1020, 1.16, 0.0), (d, 470, 1000, 1.06, 0.012)]))
    [rect(c, -300 + k * 120, 200, 60, FL - 200, (1.0, 0.90, 0.72), 0.55) for k in range(16)]; rect(c, -600, 1010, 2300, 380, (0.86, 0.94, 0.92)); [line(c, [(-600, 1010 + j * 76), (1700, 1010 + j * 76)], 4, (0.66, 0.80, 0.80)) for j in range(6)]; [line(c, [(-600 + j * 76, 1010), (-600 + j * 76, FL)], 4, (0.66, 0.80, 0.80)) for j in range(31)]
    rr(c, 60, 560, 330, 380, 14, (0.60, 0.38, 0.24)); rect(c, 84, 584, 282, 332, (0.50, 0.82, 0.96)); cloudp(c, 190 + 20 * math.sin(t), 740, 0.5, WHITE, 0.9, 3); hills_ = [(84, 860), (180, 820), (280, 850), (366, 810), (366, 916), (84, 916)]; poly(c, hills_, (0.50, 0.76, 0.42))
    pw = 141 * (1 - win) + 24 * win
    for sx in (-1, 1): x0 = 84 if sx < 0 else 366; poly(c, [(x0, 584 - 30 * win), (x0 - sx * pw, 584 + 6 * win), (x0 - sx * pw, 916 - 6 * win), (x0, 916 + 30 * win)], (0.78, 0.94, 1.0), 0.45); line(c, [(x0, 584 - 30 * win), (x0 - sx * pw, 584 + 6 * win), (x0 - sx * pw, 916 - 6 * win), (x0, 916 + 30 * win), (x0, 584 - 30 * win)], 15, (0.72, 0.48, 0.32))
    rr(c, 610, 520, 400, 210, 14, (0.40, 0.62, 0.66)); line(c, [(810, 530), (810, 720)], 6, (0.28, 0.46, 0.50)); [ell(c, 810 + sx * 24, 630, 8, 8, GOLD) for sx in (-1, 1)]
    rr(c, 560, 1070, 600, 330, 12, (0.40, 0.62, 0.66)); rr(c, 540, 1050, 640, 36, 10, (0.94, 0.90, 0.86)); rr(c, 660, 1110, 330, 270, 14, (0.24, 0.26, 0.32)); rr(c, 690, 1180, 270, 160, 12, (0.12, 0.13, 0.17)); [ell(c, 706 + k * 60, 1146, 15, 15, (0.88, 0.90, 0.94)) for k in range(5)]; rr(c, 650, 1030, 360, 24, 8, (0.18, 0.19, 0.24)); [rr(c, 690 + k * 170, 1012, 110, 20, 8, (0.30, 0.31, 0.38)) for k in range(2)]
    rect(c, -600, FL, 2300, 40, (0.62, 0.42, 0.28)); slab(c, lambda x: FL + 40, (0.50, 0.36, 0.28), -700, 1800, 2700); slab(c, lambda x: FL + 330, (0.42, 0.30, 0.25), -700, 1800, 2700); R = random.Random(2); [ell(c, R.uniform(-500, 1600), R.uniform(FL + 70, FL + 700), R.uniform(8, 24), R.uniform(6, 14), (0.60, 0.46, 0.36), 0.7) for _ in range(60)]
    PY = FL + 170; front = lerp(150, 1500, ease(g_)); rr(c, -800, PY - 62, 1460, 124, 12, (0.62, 0.66, 0.76)); rect(c, 588, 1050, 72, PY + 40 - 1050, (0.62, 0.66, 0.76)); rect(c, -800, PY - 44, 1444, 88, (0.12, 0.30, 0.50)); rect(c, 602, 1050, 42, PY + 44 - 1050, (0.12, 0.30, 0.50)); RS = PY + 44 - 1050; GR = (0.46, 0.74, 0.22)
    if g_ > 0: rect(c, 140, PY - 44, max(0, min(front, 644) - 140), 88, GR); (rect(c, 602, PY + 44 - min(1, (front - 602) / RS) * RS, 42, min(1, (front - 602) / RS) * RS, GR) if front > 602 else None)
    [bubble(c, 623 + 6 * math.sin(t * 6 + k), y_, 11, 0.9, GASC if y_ < PY + 44 - max(0, front - 602) else (0.82, 0.96, 0.50)) for k in range(5) if (y_ := lerp(PY - 50, 1070, (t * 0.42 + k / 5) % 1))]
    [bubble(c, -500 + (k * 83 + t * 190) % 1110, PY + 24 * math.sin(k * 2 + t * 3), 12 + k % 3 * 4, 0.9, GASC if -500 + (k * 83 + t * 190) % 1110 > front or -500 + (k * 83 + t * 190) % 1110 < 140 or g_ <= 0 else (0.82, 0.96, 0.50)) for k in range(17)]
    c.save(); c.translate(150, PY - 62); rr(c, -30, -60, 60, 66, 10, (0.52, 0.55, 0.64)); blob(c, [(-90, -260), (90, -260), (100, -130), (34, -66), (-34, -66), (-100, -130)], (0.80, 0.94, 0.62)); blob(c, [(-84, -200 + 40 * g_), (84, -200 + 40 * g_), (92, -132), (30, -74), (-30, -74), (-92, -132)], GR); rr(c, -54, -304, 108, 46, 12, (0.86, 0.26, 0.22)); ell(c, 0, -158, 42, 50, (0.98, 0.94, 0.80)); line(c, [(-20, -176), (-6, -160), (6, -178), (22, -158)], 6, (0.40, 0.44, 0.24)); c.restore(); stink(c, 150, FL - 190, 0.8, t, clamp((lt - AD + 0.3) / 0.3) * (1 - 0.4 * nose)); [oildrop(c, 150, PY - 30 + 30 * ((t * 3 + k / 2) % 1), 1, t) or ell(c, 150, PY - 60 + 60 * ((t * 3 + k / 2) % 1), 11, 14, GR, clamp((lt - AD) * 5)) for k in range(2)]
    if lt < AD + 0.5: [(lambda q: ell(c, 745 + 40 * math.sin(k + q * 5), 1000 - 260 * q, 18 + 40 * q, 16 + 34 * q, (0.70, 0.90, 1.0), 0.55 * (1 - q)))((t * 0.8 + k / 6) % 1) for k in range(6)]
    if front > 1150:                                                                      # the loose joint
        q0 = clamp((front - 1150) / 260); [(lambda q: ell(c, lerp(700, 220, q ** 0.8) if win > 0.2 else 700 - 300 * q + 60 * math.sin(k + q * 6), lerp(1000, 760, q) + 40 * math.sin(k * 2 + q * 5), 30 + 78 * q, 26 + 60 * q, (0.60, 0.84, 0.30), 0.50 * q0 * (1 - q) + 0.05))((t * 0.7 + k / 13) % 1) for k in range(13)]; stink(c, 740, 990, 1.0, t, q0 * (1 - 0.6 * win))
    gx = lerp(470, 440, nose); away, fresh = win > 0.02, win > 0.98                          # pinch, turn, open the window, wave it out
    guy(c, gx, FL + 30, 1.12, t, face=-1 if away else 1, armF=2.1 + 0.35 * math.sin(t * 13) if fresh else 2.35 if away else lerp(0.5, 1.77, nose), elbF=0.0 if away else lerp(0.2, 1.52, nose), armB=-0.2, lean=0.16 * (1 - nose) * (lt < AD) - 0.10 * nose * (not away), mood="happy" if nose <= 0 or fresh else "scared", scarf=False)
    c.restore(); vignette(c, 0.20)


# ================================================================== 18  THE COAL SWAMP   (setup S)
def swampback(q):
    for k in range(11): scaletree(q, 60 + k * 170, 1500 - 30 * (k % 3), 900 + 160 * ((k * 5) % 4), k + 3, mix((0.34, 0.50, 0.42), (0.60, 0.78, 0.66), 0.45))


def swampfront(q):
    for k in range(6): scaletree(q, 40 + k * 330, 1560, 1180 + 130 * (k % 3), k + 31, (0.34, 0.42, 0.30))


def s_swamp(c, t, lt, d):
    OP = L("swamp", 12, "once", 1, 2.3) - 0.10; op = clamp((lt - OP) / 0.6)
    vgrad(c, 0, H, (0.30, 0.24, 0.30), (0.66, 0.42, 0.30)); glow(c, 540, 900, 720, (1.0, 0.72, 0.42), 0.5); c.save(); cam(c, *keys(lt, [(0, 540, 1040, 1.0, 0.03), (OP, 540, 1010, 1.24, 0.0), (d, 540, 1000, 1.3, 0.0)])); [ell(c, 80 + (k * 191) % 950, 420 + (k * 137) % 1200, 40 + k % 5 * 20, 26 + k % 4 * 10, (0.40, 0.28, 0.28), 0.35) for k in range(26)]
    guy(c, 540, 2180, 2.1, t, face=1, armF=2.60, armB=-2.60, mood="happy")
    c.save(); c.translate(540, 1010); c.rotate(0.05 * math.sin(t * 2)); F = [(-270, 40), (-210, -170), (-40, -260), (150, -230), (270, -80), (250, 120), (90, 240), (-120, 230), (-240, 160)]; poly(c, F, (0.09, 0.09, 0.11)); poly(c, [F[1], F[2], F[3], (20, -90), (-120, -60)], (0.24, 0.24, 0.29)); poly(c, [F[3], F[4], (90, 20), (20, -90)], (0.16, 0.16, 0.20)); poly(c, [F[0], F[1], (-120, -60), (-90, 90), F[8]], (0.14, 0.14, 0.17)); poly(c, [(20, -90), (90, 20), (60, 130), (-90, 90), (-120, -60)], (0.20, 0.20, 0.25)); poly(c, [F[4], F[5], F[6], (60, 130), (90, 20)], (0.12, 0.12, 0.15)); line(c, [(-200, -160), (-50, -244)], 7, (0.60, 0.62, 0.70)); line(c, [(20, -90), (90, 20)], 5, (0.46, 0.48, 0.56)); c.save(); c.translate(-6, 74); c.scale(0.60, 0.60); fern(c, 0, 0, 0.62, (0.62, 0.62, 0.66), 2); c.restore(); c.restore(); [(ell(c, hx, 1236, 47, 45, (0.18, 0.18, 0.22)), ell(c, hx, 1232, 43, 41, (0.27, 0.27, 0.33))) for hx in (378, 702)]; c.restore()
    if op > 0:                                                                            # look inside the lump and it is still a forest
        c.save(); c.new_path(); c.arc(540, 960, 40 + 1300 * ease(op) ** 1.3, 0, TAU); c.clip(); vgrad(c, 0, H, (0.40, 0.70, 0.62), (0.94, 0.92, 0.64)); glow(c, 720, 640, 620, (1.0, 0.98, 0.72), 0.75); u = lt - OP; c.save(); c.translate(-60 - 34 * u, 0); blit(c, layer("swB", 1900, 1700, swampback), -160, 0); c.restore(); beams(c, t, 6, 0.13, (1.0, 1.0, 0.80), 1700, 200, 60); c.save(); c.translate(-70 * u, 0); blit(c, layer("swF", 1900, 1700, swampfront), -140, 30); c.restore()
        rect(c, 0, 1500, W, 500, (0.24, 0.44, 0.40)); [line(c, [((k * 157 - 60 * u) % 1300 - 100, 1540 + (k * 37) % 330), ((k * 157 - 60 * u) % 1300 + 40 + k % 4 * 30, 1540 + (k * 37) % 330)], 7, (0.62, 0.80, 0.62), 0.5) for k in range(22)]; hills(c, 1520, (0.28, 0.40, 0.24), 131, 24, -100, 1300, 1600, 70); [P_fern(c, (k * 210 - 90 * u) % 1500 - 180, 1590 + 40 * (k % 2), 0.80 + 0.14 * (k % 3), 1 + k % 3, [(0.24, 0.50, 0.26), (0.32, 0.58, 0.28)][k % 2]) for k in range(8)]
        bigfly(c, lerp(1300, 250, clamp(u / 1.9)), 760 + 70 * math.sin(u * 3), 1.65, t, face=-1); bigfly(c, 880 - 60 * u, 1120 + 30 * math.sin(t * 2), 0.7, t + 1, face=-1); fore(c, t, (0.10, 0.30, 0.18), dx=-120 * u); motes(c, t, 34, (1.0, 1.0, 0.72), 6, vy=-12, vx=10, r=(2, 7), a=0.7); c.restore()
        if op < 1: c.new_path(); c.arc(540, 960, 40 + 1300 * ease(op) ** 1.3, 0, TAU); c.set_line_width(26 * (1 - op) + 4); c.set_source_rgb(0.09, 0.09, 0.11); c.stroke()
        chip(c, "ABOUT 300 MILLION YEARS AGO", (0.14, 0.36, 0.26), CHY - 70, clamp((u - 0.75) / 0.3), 46)
    vignette(c, 0.24)


# ================================================================== 19  A HUNDRED WINDOWS   (setup T: night)
def s_grid(c, t, lt, d):
    OV = L("grid", 12, "over", 1, 1.3); sky3(c, (0.03, 0.05, 0.20), (0.14, 0.14, 0.38), (0.46, 0.26, 0.42), 1700); starfield(c, t, 0.9, 110, 8); glow(c, 540, 1500, 900, (0.96, 0.50, 0.36), 0.35)
    c.save(); cam(c, *keys(lt, [(0, 250, 1190, 1.30, 0.03), (0.85, 420, 1000, 0.98, 0.0), (OV + 0.2, 560, 940, 0.94, 0.0), (d, 570, 930, 1.0, -0.01)])); [blit(c, layer(f"ng{k}", 210, 620, lambda q, k=k: tower(q, 210, 620, [(0.18, 0.18, 0.34), (0.24, 0.18, 0.34), (0.16, 0.22, 0.36)][k % 3], 200 + k, 0.35)), -700 + k * 260, 1600 - 420 - 90 * (k % 3)) for k in range(11)]
    rect(c, -900, 1590, 3000, 1200, (0.14, 0.12, 0.24)); rect(c, -900, 1590, 3000, 12, (0.44, 0.34, 0.50)); coaltower(c, 40, 1600, 0.74, t); coaltower(c, -260, 1600, 0.60, t + 2)
    blob(c, [(-330, 1640), (-250, 1560), (-150, 1520), (-40, 1550), (40, 1640)], (0.07, 0.07, 0.09)); [ell(c, -270 + (k * 41) % 270, 1580 + (k * 23) % 50, 13, 9, (0.24, 0.24, 0.30)) for k in range(18)]; line(c, [(-900, 1730), (160, 1730), (160, 1600)], 46, (0.50, 0.55, 0.68)); line(c, [(-900, 1730), (160, 1730), (160, 1600)], 26, (0.24, 0.52, 0.80)); [bubble(c, -500 + (k * 90 + t * 260) % 640, 1730, 11, 0.9, GASC) for k in range(8)]
    BX, BY, CW, CH = 250, 440, 62, 108; rr(c, BX - 36, BY - 60, CW * 10 + 72, 1180, 14, (0.24, 0.24, 0.42)); rect(c, BX - 36 + (CW * 10 + 72) * 0.82, BY - 40, (CW * 10 + 72) * 0.18, 1150, (0.17, 0.17, 0.32)); rect(c, BX - 60, BY - 78, CW * 10 + 120, 26, (0.36, 0.36, 0.56)); line(c, [(BX + 310, BY - 78), (BX + 310, BY - 210)], 12, (0.36, 0.36, 0.56)); ell(c, BX + 310, BY - 214, 12, 12, RED, 0.5 + 0.5 * math.sin(t * 6))
    sweep = clamp((lt - 0.55) / (OV + 0.55 - 0.55)); n = int(100 * sweep)                                      # 33 coal + 22 gas = 55 of 100 windows, the 2025 shares
    for k in range(100):
        r, q = divmod(k, 10); x, y = BX + q * CW + 8, BY + (9 - r) * CH + 10; on = k < n; cc = (1.0, 0.60, 0.18) if k < 33 else (0.36, 0.76, 1.0) if k < 55 else (0.40, 0.44, 0.60); dim = on or k >= 55
        if on and k < 55: glow(c, x + 23, y + 38, 62, cc, 0.35)
        rr(c, x, y, 46, 76, 6, cc if on else (0.13, 0.13, 0.24)); (rect(c, x + 21, y, 4, 76, mix(cc, INK, 0.35)) if on else None)
    for k in range(3): x = 940 + k * 330; pylon(c, x, 1600, 0.86 - 0.1 * k, (0.40, 0.42, 0.60))
    [scurve(c, [(120, 1200 + j * 30), (520, 1300 + j * 26), (940, 1215 + j * 86)], 5, (0.70, 0.74, 0.90), 0.8) for j in range(2)]; [ell(c, lerp(120, 940, q), 1200 + 390 * q * (1 - q) + 12 * q, 10, 10, (1.0, 0.92, 0.50)) or glow(c, lerp(120, 940, q), 1200 + 390 * q * (1 - q) + 12 * q, 40, (1.0, 0.85, 0.40), 0.7) for q in [((t * 0.9 + k / 4) % 1) for k in range(4)]]
    c.restore(); vignette(c, 0.26); [chip(c, tx, cc, CHY - 70, clamp((lt - 0.55 - f_ * OV) / 0.28), 48, x_) for tx, cc, f_, x_ in (("COAL 33%", (0.80, 0.38, 0.05), 0.33, 271), ("GAS 22%", (0.12, 0.44, 0.76), 0.55, 606), ("2025", (0.34, 0.32, 0.52), 0.70, 875))]


# ================================================================== 20  THIS PHONE   (setup U: over your own shoulder)
def s_phone(c, t, lt, d):
    vgrad(c, 0, H, (0.16, 0.12, 0.34), (0.50, 0.28, 0.42)); glow(c, 900, 520, 620, (1.0, 0.70, 0.40), 0.6); [ell(c, 90 + (k * 173) % 1000, 380 + (k * 211) % 1300, 34 + k % 4 * 18, 34 + k % 4 * 18, [(1.0, 0.76, 0.46), (0.62, 0.60, 0.98), (0.98, 0.56, 0.60)][k % 3], 0.16) for k in range(18)]
    def screen(q): lt_ = (lt * 1.0) % 2.4; q.save(); q.translate(0, 46); SS(q, 420 / 1080); q.new_path(); q.rectangle(0, 0, W, H); q.clip(); s_pump(q, lt_, lt_, 3.0); q.restore(); rect(q, 0, 0, 420, 46, INK); rect(q, 0, 792, 420, 60, INK); rr(q, 330, 14, 52, 24, 6, (0.80, 0.82, 0.88)); rr(q, 334, 18, 44 * clamp(0.45 + lt * 0.25), 16, 4, GREEN); poly(q, [(360, 14), (350, 28), (357, 28), (353, 39), (365, 24), (358, 24)], (1.0, 0.90, 0.40)); [ell(q, 180 + k * 30, 822, 7, 7, WHITE, 0.7) for k in range(3)]
    c.save(); cam(c, *keys(lt, [(0, 540, 880, 1.72, 0.04), (0.9, 540, 930, 1.24, 0.0), (d, 540, 950, 1.10, -0.03)])); P = [(540, 1390), (560, 1600), (300, 1760), (-80, 1720), (-500, 1800)]; scurve(c, P, 26, (0.92, 0.92, 0.96)); scurve(c, P, 9, (1.0, 0.78, 0.34), 0.6 + 0.4 * math.sin(t * 8))
    handphone(c, 540, 960, 0.98, t, screen, 0.04 * math.sin(t * 1.4)); c.restore(); vignette(c, 0.26)


# ================================================================== 21  WAITING   (setup V: one litre, filled by hand)
def beard(c, gx, gy, u, t):
    """Grows from the chin of a seated Red Cap, over the knee and along the ground."""
    C = [(gx + 16, gy - 300), (gx + 22, gy - 230), (gx + 34, gy - 160), (gx + 70, gy - 96), (gx + 118, gy - 44), (gx + 160, gy - 2), (gx + 214, gy + 18)]; g_ = 0.10 + 0.90 * ease(clamp(u * 1.1)); full = min(1.0, u * 7); wh, gr = (0.95, 0.95, 0.97), (0.76, 0.77, 0.84)
    def P(f): q = clamp(f) * (len(C) - 1); i = min(len(C) - 2, int(q)); return lerp(C[i][0], C[i + 1][0], q - i), lerp(C[i][1], C[i + 1][1], q - i)
    L_, R_ = [], []; W0 = 62 * full
    for j in range(11):
        r = j / 10.0; f = r * g_; (x0, y0), (x1, y1) = P(f - 0.02), P(f + 0.02); n = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / n, (x1 - x0) / n; w = W0 * (1 - r ** 1.6) + 3; sw = 5 * math.sin(t * 3 + r * 5) * r; x, y = P(f); L_.append((x + nx * w + sw, y + ny * w)); R_.append((x - nx * w + sw, y - ny * w))
    blob(c, L_ + R_[::-1], wh); [scurve(c, [(lerp(a[0], b[0], m), lerp(a[1], b[1], m)) for a, b in list(zip(L_, R_))[:9]], 4, gr) for m in (0.24, 0.42, 0.60, 0.78)]
    for sx in (-1, 1): blob(c, [(gx + 27, gy - 308), (gx + 27 + sx * 26 * full, gy - 316), (gx + 27 + sx * 52 * full, gy - 296), (gx + 27 + sx * 34 * full, gy - 288), (gx + 27, gy - 294)], wh); scurve(c, [(gx + 27, gy - 296), (gx + 27 + sx * 30 * full, gy - 290), (gx + 27 + sx * 50 * full, gy - 297)], 4, gr)


def s_wait(c, t, lt, d):
    u = clamp(lt / (d - 0.15)); day = (lt * 1.9) % 1.0; nt = clamp(0.5 - 0.9 * math.sin(day * TAU)); sky3(c, mix((0.12, 0.50, 0.80), (0.05, 0.06, 0.24), nt), mix((0.60, 0.86, 0.92), (0.18, 0.18, 0.46), nt), mix((1.0, 0.90, 0.66), (0.56, 0.32, 0.50), nt), 1400)
    if nt > 0.3: starfield(c, t, nt, 80, 6)
    an = day * TAU; ell(c, 540 - 620 * math.cos(an), 900 - 420 * math.sin(an), 76, 76, (1.0, 0.94, 0.66)); ell(c, 540 + 620 * math.cos(an), 900 + 420 * math.sin(an), 60, 60, (0.92, 0.94, 1.0))
    c.save(); cam(c, *keys(lt, [(0, 500, 1280, 1.62, 0.02), (1.5, 545, 1160, 1.12, 0.0), (d, 550, 1170, 1.24, -0.01)])); hills(c, 1300, mix((0.42, 0.68, 0.54), (0.16, 0.22, 0.40), nt), 141, 70, -900, 2000)
    k_ = int(lt / d * 4); wx = lerp(1350, -250, (lt / d * 4) % 1); (tyranno(c, wx, 1400, 0.42, t, face=-1, walk=1.4) if k_ == 0 else tricera(c, wx, 1400, 0.46, t, face=-1, walk=1.4) if k_ == 1 else mammal(c, wx, 1400, 1.3, t, face=-1, walk=1.4, big=1.0) if k_ == 2 else ape(c, wx, 1400, 0.7, t))
    GY = 1500; rect(c, -900, 1392, 3000, 1500, mix((0.56, 0.66, 0.38), (0.22, 0.26, 0.36), nt)); hills(c, 1400, mix((0.56, 0.66, 0.38), (0.22, 0.26, 0.36), nt), 142, 18, -900, 2000, 1600); [P_fern(c, -300 + k * 190, 1440 + 24 * (k % 2), 0.46, 1 + (k + int(lt * 3)) % 3, mix((0.30, 0.56, 0.28), (0.14, 0.24, 0.34), nt)) for k in range(10)]; slab(c, lambda x: 1640 + 10 * math.sin(x * 0.008), (0.52, 0.38, 0.28), -900, 2000, 3000); speck(c, -300, 1660, 1400, 1770, 46, 19, (0.52, 0.38, 0.28), (5, 15), 0.6); [ammonite(c, ax_, 1712, 34, (0.86, 0.76, 0.58)) for ax_ in (210, 760)]; slab(c, lambda x: 1782 + 12 * math.sin(x * 0.007 + 1), OIL, -900, 2000, 3000); [oildrop(c, 60 + k * 128, 1850 + 40 * (k % 2) + 6 * math.sin(t * 3 + k), 32 + 5 * (k % 3), t, 1.0, face=k % 3 == 0, rim=0.9) for k in range(9)]
    blob(c, [(700, 1540), (720, 1180), (640, 1060), (660, 960), (820, 900), (1010, 930), (1180, 1100), (1250, 1540)], (0.46, 0.40, 0.42)); blob(c, [(716, 1500), (740, 1190), (664, 1064), (690, 980), (820, 930), (900, 950), (800, 1150), (800, 1500)], (0.62, 0.55, 0.54)); [scurve(c, [(760 + k * 90, 1500), (790 + k * 80, 1260), (770 + k * 90, 1080)], 7, (0.34, 0.29, 0.32), 0.6) for k in range(4)]; line(c, [(700, 1100), (590, 1110), (584, 1150)], 40, (0.62, 0.66, 0.74)); line(c, [(700, 1092), (590, 1102)], 10, (0.88, 0.91, 0.96))
    q = (lt * 2.1) % 1.0; lv_ = GY + 20 + lerp(-6, -222, u) * 0.80; ell(c, 584, lerp(1170, lv_, q * q), 11, 15, PETROL); bottle(c, 584, GY + 20, 0.80, t, u, shine=0.35 * u, cap=False)
    sb = 1.0; gx, gy = 300, GY + 40; guy(c, gx, gy, 1.0, t, face=1, sit=1.0, armF=0.75, elbF=1.1, armB=0.4, mood="calm" if u < 0.9 else "happy", scarf=False)
    if u > 0.05: beard(c, gx, gy, u, t)                                                    # it takes a while
    if u > 0.45: b = back(clamp((u - 0.45) / 0.10)); [line(c, [(gx - 44 + j * 14, gy - 396), (gx - 54 + j * 17, gy - 396 - 22 * b + 4 * (j % 2))], 8, (0.56, 0.40, 0.26)) for j in range(8)]; crow(c, gx + 6, gy - 402, 0.30 * b + 0.001, t, face=1)
    if u > 0.65: a = clamp((u - 0.65) / 0.15); cx_, cy_ = gx - 74, gy - 250; [line(c, [(cx_, cy_), (cx_ + math.cos(j * 0.36 + 2.3) * 110, cy_ + math.sin(j * 0.36 + 2.3) * 110)], 3, WHITE, 0.8 * a) for j in range(6)]; [line(c, [(cx_ + math.cos(j * 0.36 + 2.3) * r, cy_ + math.sin(j * 0.36 + 2.3) * r) for j in range(6)], 3, WHITE, 0.8 * a) for r in (36, 70, 102)]
    c.restore(); vignette(c, 0.22)


# ================================================================== 22  GONE IN TEN MINUTES   (setup W: tracking, fast)
def s_burn(c, t, lt, d):
    TM = L("burn", 13, "10", 1, 1.9); u = clamp(lt / (TM + 0.35)); v = 1500 * lt; sky3(c, (0.94, 0.42, 0.26), (1.0, 0.66, 0.34), (1.0, 0.88, 0.56), 1500); glow(c, 760, 900, 620, (1.0, 0.95, 0.66), 0.8); ell(c, 760, 900, 130, 130, (1.0, 0.97, 0.80)); [cloudp(c, (k * 430 - v * 0.05) % 1900 - 400, 420 + 130 * (k % 3), 1.0, (1.0, 0.86, 0.70), 0.6, k + 2) for k in range(5)]
    c.save(); cam(c, *keys(lt, [(0, 540, 1160, 0.98, -0.03), (TM - 0.2, 540, 1050, 1.02, 0.0), (d, 540, 1040, 1.12, 0.015)])); c.translate(*shake(t, 0.12)); GY = 1480; c.save(); c.translate(-(v * 0.10) % 600, 0); hills(c, 1330, (0.80, 0.44, 0.36), 151, 90, -1200, 3000); c.restore()
    [blit(c, layer(f"bt{k}", 200, 560, lambda q, k=k: tower(q, 200, 560, [(0.62, 0.34, 0.40), (0.72, 0.42, 0.40), (0.52, 0.30, 0.42)][k % 3], 300 + k, 0.5)), (k * 300 - v * 0.30) % 2700 - 700, 1420 - 380 - 80 * (k % 3)) for k in range(9)]; [(lambda x: (rect(c, x, 1010, 14, 440, (0.42, 0.28, 0.34)), line(c, [(x + 6, 1012), (x + 90, 1004)], 12, (0.42, 0.28, 0.34)), ell(c, x + 92, 1012, 24, 10, (1.0, 0.95, 0.70))))((k * 640 - v) % 3200 - 700) for k in range(5)]
    rect(c, -900, 1430, 3000, 1500, (0.17, 0.15, 0.20)); rect(c, -900, 1430, 3000, 14, (0.46, 0.38, 0.42)); [rect(c, (k * 330 - v) % 2970 - 700, 1610, 200, 20, (0.98, 0.84, 0.40)) for k in range(9)]; [rect(c, (k * 230 - v * 1.2) % 2990 - 700, 1760, 150, 9, (0.40, 0.36, 0.44), 0.8) for k in range(13)]
    car(c, 520 + 16 * math.sin(t * 2.2), GY + 44, 1.12, t, tank=1 - u, roll=2.0, col=(0.20, 0.60, 0.74), slosh=1.4, hot=0.6); [(lambda q: ell(c, 90 - 260 * q, GY - 40 - 70 * q, 16 + 40 * q, 14 + 30 * q, (0.86, 0.72, 0.66), 0.55 * (1 - q)))((t * 1.6 + k / 6) % 1) for k in range(6)]; [line(c, [((k * 210 - v * 1.7) % 2400 - 600, 980 + (k * 83) % 520), ((k * 210 - v * 1.7) % 2400 - 380, 980 + (k * 83) % 520)], 6, WHITE, 0.5) for k in range(10)]
    bottle(c, 330, 1015, 1.42, t, 1 - u, shine=0.5); stopwatch(c, 740, 828, 1.30, u, t); c.restore(); chip(c, "AT 7 LITRES PER 100 KM", (0.40, 0.16, 0.22), CHY - 70, clamp((lt - TM + 0.3) / 0.3), 48); vignette(c, 0.20)


# ================================================================== 23  VERY OLD SUNLIGHT   (setups X and Y: the roadside, then straight into the sun)
def carback(c, x, y, s, t, col=(0.20, 0.60, 0.74)):
    c.save(); c.translate(x, y + 3 * math.sin(t * 15)); c.scale(s, s); dk = mix(col, INK, 0.30); ell(c, 0, 6, 330, 26, (0, 0, 0), 0.35); [rr(c, sx * 214 - 44, -90, 88, 96, 20, (0.10, 0.10, 0.13)) for sx in (-1, 1)]
    blob(c, [(-190, -250), (-160, -400), (-110, -440), (110, -440), (160, -400), (190, -250)], col); blob(c, [(-158, -256), (-132, -386), (-96, -410), (96, -410), (132, -386), (158, -256)], (0.98, 0.84, 0.58)); ell(c, -62, -300, 50, 52, SKIN); c.new_path(); c.arc(-62, -308, 53, math.pi, TAU); c.close_path(); c.set_source_rgb(*CAP); c.fill(); rr(c, -116, -318, 108, 16, 8, CAP2); rr(c, -112, -256, 100, 20, 10, (0.30, 0.30, 0.36))
    rr(c, -262, -262, 524, 204, 48, col); rr(c, -262, -262, 524, 70, 40, mix(col, WHITE, 0.24)); rr(c, -272, -96, 544, 56, 22, dk); [rr(c, sx * 210 - 40, -206, 80, 48, 14, (0.94, 0.20, 0.16)) for sx in (-1, 1)]; [glow(c, sx * 210, -182, 90, (1.0, 0.30, 0.20), 0.45) for sx in (-1, 1)]; rr(c, -84, -176, 168, 58, 8, WHITE); txt(c, "RED CAP", 0, -147, 32, INK); ell(c, 158, -48, 16, 16, (0.20, 0.20, 0.24)); c.restore()


PASS = (-1.0, -46, 40)


def passenger(c, cx_, cy_, t):
    """A tyrannosaur standing up through the sunroof, tiny arms in the wind."""
    ro, ox, oy = PASS; c.save(); c.new_path(); c.rectangle(-900, -900, 2900, 900 + cy_ - 446); c.clip(); c.translate(cx_ + ox, cy_ - 446 + oy + 5 * math.sin(t * 6)); c.rotate(ro); c.translate(0, 480 * 0.60); tyranno(c, 0, 0, 0.60, t, jaw=0.30 + 0.12 * math.sin(t * 5), head=0.62 + 0.04 * math.sin(t * 6), walk=0.0); c.restore(); redhat(c, cx_ + ox + 22, cy_ - 446 + oy - 292 + 5 * math.sin(t * 6), 0.66, rot=-0.22)


def s_sunlight(c, t, lt, d):
    CUT = L("sunlight", 14, "your", 1, 2.0) - 0.14; OLD = L("sunlight", 14, "very", 1, 4.2) - 0.1
    if lt < CUT:
        v = 520 * lt; sky3(c, (0.20, 0.42, 0.72), (0.96, 0.66, 0.52), (1.0, 0.84, 0.52), 1500); glow(c, 860, 1080, 700, (1.0, 0.90, 0.56), 0.8); [cloudp(c, (k * 430 - v * 0.05) % 1900 - 400, 430 + 120 * (k % 3), 1.0, (1.0, 0.88, 0.80), 0.66, k + 2) for k in range(5)]
        c.save(); cam(c, *keys(lt, [(0, 600, 1090, 1.02, 0.02), (0.9, 560, 1060, 1.12, 0.0), (CUT, 540, 1040, 1.24, -0.01)])); GY = 1440; hills(c, 1330, (0.72, 0.48, 0.44), 161, 70, -900, 2100); [P_con(c, -300 + k * 210, 1400, 0.62 + 0.1 * (k % 3), 1 + k % 3, (0.34, 0.40, 0.40)) for k in range(9)]; rect(c, -900, 1390, 3000, 1500, (0.62, 0.58, 0.36)); hills(c, 1400, (0.62, 0.58, 0.36), 162, 16, -900, 2000, 1500); [P_fern(c, -300 + k * 230, 1450 + 20 * (k % 2), 0.50, 1 + k % 3, (0.44, 0.52, 0.28)) for k in range(8)]
        rect(c, -900, 1560, 3000, 900, (0.20, 0.18, 0.24)); rect(c, -900, 1560, 3000, 14, (0.52, 0.44, 0.46)); [rect(c, -800 + k * 330, 1740, 200, 20, (0.98, 0.84, 0.40)) for k in range(9)]
        no = math.sin(t * 7) * 0.05; tyranno(c, 470, 1530, 0.98, t, jaw=0.18 + 0.10 * math.sin(t * 6), head=-0.06 + no, look=(-0.2, 0.2), walk=0.0); sx_, sy_ = 760, 1290; line(c, [(sx_, 1540), (sx_, sy_ - 60)], 20, (0.62, 0.42, 0.26)); c.save(); c.translate(sx_, sy_ - 150); c.rotate(0.05 * math.sin(t * 5)); rr(c, -200, -96, 400, 192, 12, (0.80, 0.62, 0.40)); rr(c, -188, -84, 376, 168, 10, (0.94, 0.80, 0.58)); txt(c, "IT WASN'T", 0, -34, 60, INK); txt(c, "ME", 0, 34, 66, (0.80, 0.18, 0.14)); c.restore()
        car(c, lerp(-560, 2300, clamp((lt - 0.35) / 1.45)), 1720, 1.10, t, tank=0.6, roll=1.6, col=(0.20, 0.60, 0.74), mood="happy"); c.restore(); vignette(c, 0.20); return
    u = lt - CUT; q = clamp((lt - OLD) / (d - OLD)); HZ = 1130; SR_ = lerp(330, 470, eio(q)); vgrad(c, 0, H, (0.92, 0.34, 0.22), (1.0, 0.72, 0.30)); c.save(); cam(c, *keys(u, [(0, 540, 1040, 1.10, 0.03), (OLD - CUT, 540, 940, 1.0, 0.0), (d - CUT - 1.2, 540, 900, 1.05, 0.0), (d - CUT, 540, 1010, 1.18, 0.0)]))
    rect(c, -900, -900, 2900, 2100, (0.94, 0.38, 0.22)); g = cairo.LinearGradient(0, 100, 0, HZ); g.add_color_stop_rgb(0, 0.80, 0.26, 0.26); g.add_color_stop_rgb(0.6, 1.0, 0.56, 0.22); g.add_color_stop_rgb(1, 1.0, 0.86, 0.46); c.new_path(); c.rectangle(-900, -900, 2900, HZ + 900); c.set_source(g); c.fill()
    for k in range(18): an = k * TAU / 18 + t * 0.10; poly(c, [(540, 760), (540 + math.cos(an - 0.07) * 1700, 760 + math.sin(an - 0.07) * 1700), (540 + math.cos(an + 0.07) * 1700, 760 + math.sin(an + 0.07) * 1700)], (1.0, 0.92, 0.56), 0.16)
    glow(c, 540, 760, 880, (1.0, 0.92, 0.50), 0.75); ell(c, 540, 760, SR_, SR_, (1.0, 0.90, 0.46)); ell(c, 540, 760, SR_ * 0.93, SR_ * 0.93, (1.0, 0.96, 0.70)); [cloudp(c, (k * 520 + t * 12) % 2000 - 500, 560 + 170 * (k % 3), 1.0, (1.0, 0.78, 0.52), 0.5, k + 3) for k in range(4)]
    for k in range(26):                                                                   # what comes out of the exhaust is what went in
        f = (u * 0.30 + k * 0.0385) % 1.0
        if f / 0.30 > u + 0.5: continue
        an = k * 2.4; x = lerp(620, 540 + math.cos(an) * SR_ * 0.72, ease(f)) + 60 * math.sin(f * 7 + k); y = lerp(1500, 760 + math.sin(an) * SR_ * 0.70, f ** 0.8); s = lerp(0.26, 0.86, f) * (1 - clamp((f - 0.9) / 0.1)); glow(c, x, y, 120 * s + 10, (1.0, 0.97, 0.62), 0.6); plank(c, k % 5, x, y, s, t, ph=k, mood=1)
    if lt > OLD: b = back(clamp((lt - OLD - 0.25) / 0.5)); plank(c, 4, 540, 760 + 12 * math.sin(t * 2), 2.5 * b + 0.001, t, face=True); shades(c, 540, 764 + 12 * math.sin(t * 2), 2.5 * b + 0.001)
    hills(c, HZ - 20, (0.62, 0.24, 0.26), 171, 60, -900, 2000, HZ + 60); rect(c, -900, HZ, 2900, 1700, (0.48, 0.24, 0.24)); g = cairo.LinearGradient(0, HZ, 0, HZ + 700); g.add_color_stop_rgba(0, 1.0, 0.76, 0.36, 0.75); g.add_color_stop_rgba(1, 1.0, 0.6, 0.3, 0.0); c.new_path(); c.rectangle(-900, HZ, 2900, 700); c.set_source(g); c.fill()
    poly(c, [(512, HZ), (568, HZ), (1500, 2300), (-420, 2300)], (0.22, 0.16, 0.22)); poly(c, [(512, HZ), (517, HZ), (-340, 2300), (-420, 2300)], (0.98, 0.84, 0.50)); poly(c, [(563, HZ), (568, HZ), (1500, 2300), (1420, 2300)], (0.98, 0.84, 0.50))
    for k in range(11):
        f0 = ((k + u * 2.6) % 11) / 11; f1 = min(1, f0 + 0.045); p0, p1 = f0 ** 2.6, f1 ** 2.6; y0, y1 = HZ + 1170 * p0, HZ + 1170 * p1; poly(c, [(540 - 2 - 34 * p0, y0), (540 + 2 + 34 * p0, y0), (540 + 2 + 34 * p1, y1), (540 - 2 - 34 * p1, y1)], (0.98, 0.84, 0.50))
    fs = 0.52 - 0.26 * (d - CUT - u)
    for k in range(10):
        f = ((k + u * 2.6) % 10) / 10; p = f ** 2.6; [None if sx > 0 and fs > 0.02 and abs(f - fs) < 0.11 else (lambda x, y, s_: P_con(c, x, y, s_, 1 + k % 3, (0.28, 0.14, 0.20)))(540 + sx * (90 + 1300 * p), HZ + 30 + 1170 * p, 0.10 + 1.7 * p) for sx in (-1, 1)]
    if fs > 0.02:                                                                         # and here comes the petrol station again
        p = fs ** 2.6; s_ = 0.10 + 1.7 * p; c.save(); c.translate(568 + 932 * p + 330 * s_, HZ + 24 + 1170 * p); c.scale(s_, s_); glow(c, 0, -300, 420, (1.0, 0.95, 0.70), 0.5); [rect(c, sx * 210 - 14, -520, 28, 520, (0.80, 0.83, 0.88)) for sx in (-1, 1)]; pump(c, 0, 0, 0.60, t); rect(c, -290, -600, 580, 92, WHITE); [poly(c, [(-290 + k * 116, -600), (-232 + k * 116, -600), (-262 + k * 116, -508), (-320 + k * 116 if k else -290, -508)], (0.88, 0.22, 0.20)) for k in range(5)]; c.restore()
    ride = clamp((u - 0.2) / 0.3); cx_, cy_ = 540 + 14 * math.sin(t * 1.6), 1640; passenger(c, cx_, cy_, t); carback(c, cx_, cy_, 1.04, t)
    c.restore(); vignette(c, 0.22)
