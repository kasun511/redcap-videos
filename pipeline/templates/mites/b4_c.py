

# ================================================================== 12  SOAP DOES NOT REACH THEM, AND MOTHER
def foamline(c, t, x0, x1, y, n, seed, r=(26, 62)):
    R = random.Random(seed)
    for k in range(n): x = lerp(x0, x1, (k + 0.5) / n) + R.uniform(-20, 20); q = R.uniform(*r) * (1 + 0.06 * math.sin(t * 3 + k)); yy = y - R.uniform(0, 34); ell(c, x, yy + 6, q, q * 0.94, (0.70, 0.86, 0.96)); ell(c, x, yy, q, q * 0.94, (0.97, 0.99, 1.0)); ell(c, x - q * 0.34, yy - q * 0.36, q * 0.26, q * 0.18, WHITE)


def s_wash(c, t, lt, d):
    u = eio(lt / d); c.save(); sky3(c, (0.24, 0.66, 0.90), (0.60, 0.86, 0.96), (0.86, 0.96, 1.0), 900); cam(c, 650, lerp(960, 1010, u), lerp(1.04, 1.14, u)); blit(c, layer("foll", 1300, 2800, lambda q: (q.rectangle(0, 548, 1300, 2300), q.clip(), follbase(q))), 0, 0)
    c.save(); c.new_path(); c.move_to(650 - _canal(560), -900); [c.line_to(650 - _canal(y), y) for y in range(560, 2701, 60)]; [c.line_to(650 + _canal(y), y) for y in range(2700, 559, -60)]; c.line_to(650 + _canal(560), -900); c.close_path(); c.clip()
    c.set_source_rgba(0.60, 0.84, 1.0, 0.55); c.new_path(); c.move_to(380, 560); c.line_to(920, 560); [c.line_to(920 - 54 * k, 690 + 12 * math.sin(t * 5 + k)) for k in range(11)]; c.close_path(); c.fill(); c.set_source_rgba(*OILC, 0.46); c.rectangle(300, 1420, 800, 1500); c.fill(); blit(c, layer("follH", 700, 3200, lambda q: hairtrunk(q, 350, 3100, 3200, 150, 40, BROWH, 61, collar=False, taper_=0.86)), 300, -540)
    mite(c, 508, 1080, 0.92, t, stiff=0.8, mood="grin", look=(0.2, -0.6), ph=0.4, wave=0.0, legs=lambda sd, k, an: 0.10 if (k == 0 and sd == 1) else an); mite(c, 800, 1160, 0.88, t, stiff=0.8, mood="happy", look=(-0.3, -0.6), ph=1.9, wave=1.0); c.restore()
    umbrella(c, 556, 868, 0.92, rot=0.05 * math.sin(t * 6)); [line(c, [(x_, 700 + 150 * v), (x_, 724 + 150 * v)], 9, (0.66, 0.88, 1.0), 0.95) for x_, v in ((470 + 44 * k, (lt * 2.6 + k * 0.37) % 1) for k in range(5))]
    foamline(c, t, -40, 1340, 560, 26, 4); sx = 650 + 380 * math.sin(lt * 5.2 + 0.4); c.save(); c.translate(sx, 470); c.rotate(0.10 * math.cos(lt * 5.2)); rr(c, -330, -130, 660, 210, 60, (0.94, 0.66, 0.12)); rr(c, -330, -140, 660, 190, 60, (1.0, 0.82, 0.24)); R = random.Random(3); [ell(c, R.uniform(-290, 290), R.uniform(-116, 26), R.uniform(10, 26), R.uniform(8, 18), (0.90, 0.62, 0.10), 0.75) for _ in range(20)]; c.restore(); foamline(c, t, sx - 350, sx + 350, 560, 14, 9, (36, 76))
    for k in range(9): v = (lt * 0.7 + k / 9) % 1; bubble(c, 80 + 140 * k + 24 * math.sin(v * 8 + k), 520 - 330 * v, 16 + 14 * (k % 3), 0.85 * (1 - v))
    c.restore()


def mumhead(c, t):
    """Mother: long black hair, eyes closed with happiness."""
    HB, HL = (0.13, 0.10, 0.14), (0.34, 0.28, 0.40); blob(c, [(-30, -300), (-230, -230), (-300, 0), (-320, 300), (-260, 560), (-120, 600), (0, 430), (90, 270), (200, 110), (256, -40), (190, -240)], HB); [scurve(c, [(-230 + 30 * k, -120 + 10 * k), (-268 + 34 * k, 160), (-240 + 34 * k, 470)], 8, HL, 0.55) for k in range(4)]
    ell(c, 0, 0, 232, 246, FSK); ell(c, 6, 44, 178, 168, mix(FSK, WHITE, 0.14), 0.6); glow(c, 124, 70, 90, (1.0, 0.36, 0.36), 0.46); glow(c, -100, 76, 80, (1.0, 0.36, 0.36), 0.42); blob(c, [(-236, 30), (-262, -110), (-180, -252), (0, -286), (170, -250), (246, -110), (236, -10), (150, -150), (20, -186), (-110, -150), (-196, -40)], HB); scurve(c, [(-160, -210), (0, -248), (150, -206)], 9, HL, 0.6)
    for sx in (-70, 96): c.new_path(); c.arc(sx, 24, 34, math.pi * 0.10, math.pi * 0.90); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.stroke(); [line(c, [(sx + q * 30, 48 - 6 * abs(q)), (sx + q * 42, 62 - 8 * abs(q))], 7, INK) for q in (-1, 1)]
    ell(c, 24, 72, 20, 14, mix(FSK, FSD, 0.75)); c.new_path(); c.arc(16, 104, 44, 0.25, math.pi - 0.25); c.set_line_width(12); c.set_source_rgb(0.80, 0.28, 0.32); c.stroke(); ell(c, -226, 64, 15, 19, GOLD)


def babyhead(c, t):
    ell(c, 172, 26, 36, 44, mix(FSK, FSD, 0.4)); ell(c, 0, 0, 186, 180, FSK); ell(c, -26, 30, 146, 130, mix(FSK, WHITE, 0.18), 0.6); glow(c, -96, 62, 74, (1.0, 0.34, 0.34), 0.52); glow(c, 104, 62, 74, (1.0, 0.34, 0.34), 0.46)
    blob(c, [(-96, -146), (-40, -196), (40, -200), (104, -146), (50, -160), (10, -132), (-30, -162)], (0.13, 0.10, 0.14)); scurve(c, [(6, -180), (30, -232), (74, -238), (84, -204), (56, -194), (50, -216)], 15, (0.13, 0.10, 0.14)); bl = 0.12 if t % 2.9 < 0.12 else 1.0
    for sx in (-68, 66): ell(c, sx, 6, 27, 33 * bl, INK); ell(c, sx - 9, -8, 10, 11 * bl, WHITE); ell(c, sx + 9, 16, 5, 5 * bl, WHITE, 0.8)
    ell(c, 0, 82, 48, 34, (0.36, 0.72, 0.94)); ell(c, 0, 80, 20, 20, (1.0, 0.86, 0.34)); c.new_path(); c.arc(0, 98, 21, 0, TAU); c.set_line_width(7); c.set_source_rgb(1.0, 0.86, 0.34); c.stroke()


def s_mum(c, t, lt, d):
    MO, BA = L("mum", 12, "mother", 1, 1.6), L("mum", 12, "baby", 1, 2.7); g = cairo.RadialGradient(560, 900, 60, 560, 900, 1300); g.add_color_stop_rgb(0, 1.0, 0.92, 0.80); g.add_color_stop_rgb(1, 0.96, 0.60, 0.56); c.set_source(g); c.paint(); srays(c, 560, 960, t, WHITE, 14, 0.16)
    x_, y_, z_, r_ = keys(lt, [(0, 566, 1030, 2.5, 0.0), (0.86, 570, 1036, 2.75, 0.0), (MO + 0.1, 560, 1040, 1.0, 0.0), (d, 556, 1030, 1.07, 0.0)]); c.save(); cam(c, x_, y_, z_, r_); [heart(c, 120 + 210 * k, 560 + 60 * math.sin(k * 2.0) - 26 * ((t * 0.5 + k * 0.3) % 1), 22 + 7 * (k % 2), (1.0, 0.52, 0.56), 0.75, 0.2 * math.sin(t * 2 + k)) for k in range(5)]
    rk = 0.016 * math.sin(t * 1.8); c.save(); c.translate(560, 1900); c.rotate(rk); c.translate(-560, -1900); blob(c, [(180, 1130), (20, 1240), (-140, 1420), (-200, 2000), (900, 2100), (900, 1500), (620, 1240), (500, 1130)], (0.90, 0.44, 0.36)); rr(c, 300, 1040, 150, 180, 50, FSD); c.save(); c.translate(366, 856); c.rotate(0.13); mumhead(c, t); c.restore()
    blob(c, [(520, 1250), (760, 1190), (960, 1290), (1030, 1540), (930, 1780), (620, 1820), (420, 1700), (420, 1430)], (0.62, 0.82, 0.96)); [scurve(c, [(470 + 30 * k, 1420 + 60 * k), (700, 1500 + 70 * k), (1000 - 10 * k, 1430 + 80 * k)], 9, (0.46, 0.68, 0.88), 0.8) for k in range(3)]; c.save(); c.translate(706, 1092); c.rotate(-0.16); babyhead(c, t); c.restore(); blob(c, [(500, 1250), (630, 1300), (790, 1292), (912, 1234), (970, 1340), (810, 1412), (610, 1410), (468, 1340)], (0.76, 0.90, 1.0))
    line(c, [(96, 1450), (240, 1740), (700, 1752)], 164, (0.76, 0.32, 0.27)); line(c, [(96, 1444), (240, 1732), (700, 1744)], 148, (0.94, 0.50, 0.41)); ell(c, 760, 1756, 84, 66, FSK); [line(c, [(760 + 22 * k, 1716), (806 + 18 * k, 1712)], 30, mix(FSK, FSD, 0.14)) for k in range(3)]
    path = [(420, 906), (464, 932), (506, 960), (538, 998), (550, 1048), (558, 1102), (576, 1158)]
    for k in range(16): v = k / 15; q = v * (len(path) - 1); j = min(len(path) - 2, int(q)); ell(c, lerp(path[j][0], path[j + 1][0], q - j), lerp(path[j][1], path[j + 1][1], q - j) + 10, 3.4, 3.4, WHITE, 0.9)
    for k in range(3):
        v = clamp(0.06 + 0.26 * lt / 1.0 * 0.9 + 0.17 * (2 - k) - 0.03); q = v * (len(path) - 1); j = min(len(path) - 2, int(q)); px, py = lerp(path[j][0], path[j + 1][0], q - j), lerp(path[j][1], path[j + 1][1], q - j); an = math.atan2(path[j + 1][1] - path[j][1], path[j + 1][0] - path[j][0]); c.save(); c.translate(px, py + 6); c.rotate(an * 0.9); mitew(c, 0, 0, 0.17 - 0.012 * k, t, walk=1.0, mood="grin", ph=k * 1.4, hold=(lambda q_, hx, hy: suitcase(q_, hx + 6, hy + 34, 1.15)) if k != 1 else None); c.restore()
    c.restore(); c.restore()


# ================================================================== 13  NOT GUILTY
def s_free(c, t, lt, d):
    NO = L("free", 13, "no", 1, 3.2) - 0.06; ST = L("free", 13, "harm", 1, 3.3) + 0.10; x_, y_, z_, r_ = keys(lt, [(0, 540, 1010, 1.12, 0.0), (NO - 0.3, 540, 1010, 1.02, 0.0), (ST, 540, 1000, 1.0, 0.0), (d, 540, 990, 1.07, 0.0)]); c.save(); cam(c, x_, y_, z_, r_)
    rect(c, -200, -200, 1500, 1780, (0.72, 0.78, 0.88)); rect(c, -200, 1560, 1500, 700, (0.40, 0.44, 0.56)); rect(c, -200, 1540, 1500, 24, (0.54, 0.58, 0.70)); S_ = 1.70; hh = 436 * S_
    for k in range(1, 5): yy = 1560 - hh * k / 3; line(c, [(-200, yy), (1300, yy)], 9 if k == 3 else 6, (0.24, 0.28, 0.42), 0.85); txt(c, f"0.{k} MM", 166, yy - 34, 46, (0.24, 0.28, 0.42)) if yy > 420 else None
    for k in range(1, 9): yy = 1560 - hh * (k - 0.5) / 3; line(c, [(-200, yy), (1300, yy)], 3, (0.24, 0.28, 0.42), 0.35) if yy > 380 else None
    fr = clamp((lt - NO) / 0.2); fl = max([1 - abs(lt - q) / 0.10 for q in (0.55, 0.95, 1.65)] + [0]); jp = math.sin(math.pi * clamp((lt - ST) / 0.42)); shv = 3 * math.sin(t * 40) * (1 - fr); board = lambda q: None
    mite(c, 560 + shv, 1572 - 284 * S_ - 70 * jp, S_, t, mood="grin" if fr > 0.5 else "worry", stiff=1, look=(0.7 * math.sin(lt * 4.4), 0) if fr < 0.5 else (0, 0), legs=(lambda sd, k, an: lerp(1.9, an - 0.55, back(fr))))
    if fr < 1:
        for k in range(4):
            a_ = 1 - fr; yk = 1572 - 284 * S_ + (-92 + 34 * k) * S_ + 74 + 900 * fr ** 2; c.save(); c.translate(560 + shv, yk); c.rotate(1.2 * fr * (-1) ** k)
            for j in range(13): v = j / 12; ell(c, -150 + 300 * v, 26 * math.sin(math.pi * v), 14, 8, (0.42, 0.46, 0.56), a_); ell(c, -150 + 300 * v, 26 * math.sin(math.pi * v) - 1, 9, 4, (0.74, 0.78, 0.86), a_)
            for sd in (-1, 1): c.new_path(); c.arc(sd * 168, 0, 27, 0, TAU); c.set_line_width(14); c.set_source_rgba(0.42, 0.46, 0.56, a_); c.stroke(); c.new_path(); c.arc(sd * 168, -1, 27, 0, TAU); c.set_line_width(6); c.set_source_rgba(0.84, 0.88, 0.94, a_); c.stroke()
            c.restore()
    sb = back(clamp((lt - 0.05) / 0.3)); c.save(); c.translate(560 + shv, 1410 + 560 * fr ** 2 + (1 - sb) * 500); c.rotate(-0.04 + 0.5 * fr); shadow_rr(c, -260, -92, 520, 184, 16, INK); rr(c, -248, -80, 496, 160, 12, (0.13, 0.14, 0.20)); txt(c, "SUSPECT", 0, -30, 56, WHITE); txt(c, "FACE MITE", 0, 36, 66, GOLD); c.restore(); c.restore()
    if fl > 0: c.set_source_rgba(1, 1, 1, 0.85 * fl); c.paint()
    q = clamp((lt - ST) / 0.16)
    if q > 0:
        R = random.Random(3)
        for k in range(46): v = (lt - ST) * R.uniform(0.7, 1.3); an = R.uniform(-2.7, -0.45); sp = R.uniform(500, 1150); X = 540 + math.cos(an) * sp * v; Y = 1150 + math.sin(an) * sp * v + 760 * v * v; c.save(); c.translate(X, Y); c.rotate(R.uniform(0, 6) + 6 * v); rect(c, -14, -9, 28, 18, [GOLD, RED, BLUE, GREEN, (0.98, 0.42, 0.66)][k % 5]); c.restore()
        c.save(); c.translate(540, 1420); c.rotate(-0.11); SS(c, lerp(2.4, 1.0, ease(q))); shadow_rr(c, -430, -110, 860, 220, 30, (0.96, 0.99, 0.96), min(1, q * 2)); c.new_path(); rr(c, -414, -94, 828, 188, 22, GREEN, min(1, q * 2)); rr(c, -398, -78, 796, 156, 14, (0.96, 0.99, 0.96), min(1, q * 2)); txt(c, "NOT GUILTY", 0, 4, 124, GREEN, a=min(1, q * 2)); c.restore()


# ================================================================== 13b  THE CLEANERS
def s_mop(c, t, lt, d):
    CL = L("mop", 13, "clear", 1, 2.0); u = eio(lt / d); c.save(); cam(c, 540, lerp(1040, 1100, u), lerp(1.0, 1.10, u)); sky3(c, (0.14, 0.56, 0.86), (0.54, 0.84, 0.96), (1.0, 0.94, 0.80), 1250); [cloudp(c, 130 + 390 * k + 14 * t % 60, 500 + 110 * (k % 2), 1.0, WHITE, 0.8, k) for k in range(3)]
    [blit(c, layer(f"mpH{k}", 700, 1500, lambda q: hairtrunk(q, 300, 1420, 1600, w_, ln, mix(BROWH, (0.90, 0.80, 0.72), hz), 40 + k)), X - 300, Y - 1420) for k, (X, Y, w_, ln, hz) in enumerate(((60, 1210, 84, 150, 0.30), (960, 1200, 78, 110, 0.38)))]; blit(c, layer("flk", 2200, 1100, flake), -420, 1120)
    sgn = back(clamp((lt - 0.62) / 0.28)); c.save(); c.translate(812, 1290); c.scale(max(0.001, sgn), max(0.001, sgn)); c.translate(-812, -1290); [rect(c, x, 900, 18, 380, (0.50, 0.34, 0.22)) for x in (700, 904)]; sign(c, 812, 850, 420, 190, "", (1.0, 0.76, 0.14), 40); [poly(c, [(612 + 50 * k, 946), (640 + 50 * k, 946), (612 + 50 * k, 922), (584 + 50 * k, 922)], INK, 0.0) for k in range(8)]; txt(c, "NOT PROVEN", 812, 818, 58, INK); txt(c, "YET", 812, 886, 66, INK); c.restore()
    hole(c, 540, 1500, 300, 124, oil=False); cl = clamp((lt - 0.5) / (d - 0.9)); c.save(); c.new_path(); c.rectangle(-300, 0, 1800, 1500); c.save(); c.translate(540, 1500); c.scale(284, 114); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.clip(); lift_ = eio((lt - 0.35) / 0.8)
    mite(c, 540, 1500 - 34 * 1.14 + 120 * (1 - lift_), 1.14, t, stiff=1, mood="strain" if lt < 1.0 else "grin", hat=lambda q: hardhat(q, -136), legs=lambda sd, k, an: 0.12 if k == 0 else an, ph=1.0); c.restore()
    py = 1500 - 34 * 1.14 + 120 * (1 - lift_) - 236 * 1.14 - 70 * eio((lt - 0.9) / 0.5); blob(c, [(476, py + 40), (470, py - 26), (520, py - 66), (580, py - 60), (616, py - 16), (604, py + 44), (540, py + 60)], (0.84, 0.70, 0.40)); blob(c, [(484, py - 20), (520, py - 60), (580, py - 56), (606, py - 14), (560, py - 26)], (0.42, 0.30, 0.22)); [ell(c, 520 + 40 * k, py + 14, 9, 7, (0.70, 0.54, 0.28)) for k in range(2)]
    sw = math.sin(t * 8); mite(c, 176, 1690 - 284 * 1.02, 1.02, t, rot=0.05 * sw, stiff=1, mood="happy", hat=lambda q: hardhat(q, -136), look=(0.7, 0.3), ph=0.2, legs=lambda sd, k, an: 1.30 + 0.14 * sw if (sd == 1 and k in (0, 1)) else an); mop(c, 330 + 30 * sw, 1510, 1.05, -0.24 - 0.20 * sw)
    mite(c, 906, 1700 - 284 * 1.02, 1.02, t, rot=-0.05 * sw, stiff=1, mood="grin", hat=lambda q: hardhat(q, -136, col=(0.98, 0.98, 1.0)), look=(-0.7, 0.3), ph=2.2, wave=0.0); bucket(c, 770, 1720, 1.05, t)
    for k in range(9): a_ = math.sin(math.pi * ((lt * 1.3 + k * 0.29) % 1)); an = k * TAU / 9; sparkle(c, 540 + 370 * math.cos(an), 1500 + 170 * math.sin(an), 40 * a_, a_ * cl, (1.0, 0.98, 0.80))
    c.restore()


# ================================================================== 14  NOWHERE ELSE TO GO
def s_nowhere(c, t, lt, d):
    CA, EL = L("nowhere", 14, "cannot", 1, 2.0), L("nowhere", 14, "else", 1, 3.1); u = eio(lt / d); c.save(); cosmos(c, t, 60 * u); cam(c, 540, lerp(1040, 1010, u), lerp(1.06, 1.0, u)); glow(c, 540, 1500, 1000, (1.0, 0.66, 0.50), 0.34)
    def hill(q):
        q.translate(800, 1500); g = cairo.RadialGradient(0, -200, 100, 0, 0, 1480); g.add_color_stop_rgb(0, *mix(FSK, WHITE, 0.16)); g.add_color_stop_rgb(1, 0.78, 0.42, 0.40); q.set_source(g); q.new_path(); q.arc(0, 0, 1480, 0, TAU); q.fill(); q.new_path(); q.arc(0, 0, 1480, 0, TAU); q.clip(); R = random.Random(5)
        for r in range(8):
            for k in range(26): an = -math.pi / 2 + (k - 13 + 0.5 * (r % 2)) * (0.055 + 0.006 * r); rr_ = 1440 - 62 * r ** 1.16; x, y = rr_ * math.cos(an), rr_ * math.sin(an); s_ = 40 + 9 * r; blob(q, [(x + s_ * math.cos(a_) * R.uniform(0.84, 1.12), y + 8 + s_ * 0.40 * math.sin(a_)) for a_ in [q_ * TAU / 7 for q_ in range(7)]], (0.78, 0.44, 0.36), 0.40); blob(q, [(x + s_ * math.cos(a_) * R.uniform(0.84, 1.12), y + s_ * 0.40 * math.sin(a_)) for a_ in [q_ * TAU / 7 for q_ in range(7)]], mix(FSK, (1.0, 0.66, 0.52), R.uniform(0.05, 0.55)))
    blit(c, layer("hill", 1600, 1000, hill), 540 - 800, 1450 - 20); [blit(c, layer(f"mpH{k}", 700, 1500, lambda q: hairtrunk(q, 300, 1420, 1600, w_, ln, mix(BROWH, (0.90, 0.80, 0.72), hz), 40 + k)), X - 300, Y - 1420) for k, (X, Y, w_, ln, hz) in enumerate(((20, 1540, 84, 150, 0.30),))]
    PX = 606; rect(c, PX - 15, 560, 30, 960, (0.52, 0.34, 0.22)); rect(c, PX - 15, 560, 10, 960, (0.70, 0.48, 0.30)); rr(c, PX - 26, 540, 52, 30, 10, (0.52, 0.34, 0.22)); ell(c, PX, 1520, 90, 20, (0.70, 0.40, 0.34), 0.6)
    for k, (s_, y0, sd, cc) in enumerate((("DOG", 660, 1, (0.20, 0.52, 0.80)), ("CAT", 830, -1, (0.88, 0.50, 0.18)), ("PILLOW", 1000, 1, (0.46, 0.34, 0.76)))):
        a_ = back(clamp((lt - 0.15 - 0.16 * k) / 0.28)); w_ = 330 if k < 2 else 400; c.save(); c.translate(PX, y0); c.scale(a_, a_); c.rotate(0.03 * (-1) ** k); x0, x1 = (-70, w_ - 70) if sd > 0 else (70 - w_, 70); poly(c, [(x0, -56 + 9), (x1, -56 + 9), (x1 + (62 if sd > 0 else 0), 9), (x1, 56 + 9), (x0, 56 + 9), (x0 - (62 if sd < 0 else 0), 9)], (0, 0, 0), 0.22); poly(c, [(x0, -56), (x1, -56), (x1 + (62 if sd > 0 else 0), 0), (x1, 56), (x0, 56), (x0 - (62 if sd < 0 else 0), 0)], cc); txt(c, s_, (x0 + x1) / 2, 0, 70, WHITE)
        xk = back(clamp((lt - CA - 0.10 - 0.24 * k) / 0.18)); cross(c, (x0 + x1) / 2, 0, 74 * xk, RED, 26, 1.0) if xk > 0 else None; c.restore()
    look_ = (0.7, -0.7) if lt < EL - 0.2 else (0, 0.1); mite(c, 262, 1512 - 284 * 1.24, 1.24, t, stiff=1, mood="happy" if lt < CA + 0.25 else "sorry", look=look_, rot=0.04 * math.sin(t * 2), hat=lambda q: (blob(q, [(-62, -146), (-44, -200), (44, -200), (62, -146)], (0.86, 0.72, 0.46)), ell(q, 0, -146, 92, 17, (0.80, 0.64, 0.38)), rect(q, -56, -162, 112, 13, (0.50, 0.24, 0.20))) and None); suitcase(c, 452, 1490, 1.45); c.restore()


def s_planet(c, t, lt, d):
    u = ease(lt / (d * 0.95)); z = lerp(3.4, 1.0, u); c.save(); cosmos(c, t, 90 - 40 * u); cam(c, 540, lerp(700, 960, u), z, lerp(-0.10, 0.0, u)); X, Y, R_ = 540, 960, 404; glow(c, X, Y, R_ * 1.42, (1.0, 0.70, 0.50), 0.55)
    c.save(); c.new_path(); c.arc(X, Y, R_, 0, TAU); c.clip(); rect(c, X - R_, Y - R_, 2 * R_, 2 * R_, FSK); bigface(c, X, Y + 66, 0.91, t, cap=False, lid=0.10, look=(0.4 * math.sin(t * 1.3), 0.0), mouth="smile", coat=False, scarf=False, blink=True); g = cairo.RadialGradient(X - 170, Y - 200, 120, X, Y, R_ * 1.06); g.add_color_stop_rgba(0, 1, 1, 1, 0.10); g.add_color_stop_rgba(0.55, 0.3, 0.05, 0.15, 0.0); g.add_color_stop_rgba(1, 0.14, 0.02, 0.18, 0.72); c.set_source(g); c.paint(); c.restore()
    c.new_path(); c.arc(X, Y, R_ + 5, math.pi * 0.86, math.pi * 1.66); c.set_line_width(9); c.set_source_rgba(1.0, 0.92, 0.80, 0.75); c.stroke()
    for an, s_, ph, fl in ((-1.92, 0.36, 0.0, True), (-0.98, 0.32, 1.3, False), (-0.30, 0.30, 2.2, False), (-2.72, 0.30, 3.1, False), (0.62, 0.28, 4.0, False), (2.62, 0.28, 5.0, False)):
        c.save(); c.translate(X + math.cos(an) * (R_ - 4), Y + math.sin(an) * (R_ - 4)); c.rotate(an + math.pi / 2)
        if fl: line(c, [(62, 0), (62, -190)], 8, WHITE); w_ = 8 * math.sin(t * 6); blob(c, [(62, -190), (120, -196 + w_), (186, -184 - w_), (186, -112 - w_), (120, -122 + w_), (62, -116)], (0.16, 0.62, 0.56)); heart(c, 122, -152, 22, WHITE)
        mite(c, 0, -284 * s_, s_, t, stiff=1, mood="grin", wave=1.0, ph=ph); c.restore()
    oa = t * 0.9; mx, my = X + 520 * math.cos(oa), Y - 40 + 150 * math.sin(oa) - 470; c.save(); c.translate(mx, my); c.rotate(0.3 * math.sin(t)); mite(c, 0, 0, 0.44, t, rot=1.2, mood="grin", wave=1.0, hat=lambda q: (q.new_path(), q.arc(0, -96, 86, 0, TAU), q.set_source_rgba(0.80, 0.94, 1.0, 0.35), q.fill_preserve(), q.set_source_rgb(0.90, 0.95, 1.0), q.set_line_width(9), q.stroke()) and None); c.restore(); c.restore()


# ================================================================== 15  LIGHTS OFF
EYES = [(-222, -176, 0.8), (214, -176, 0.8), (-118, -188, 0.66), (112, -188, 0.66), (-340, 60, 1.0), (330, 40, 0.95), (-268, 210, 1.1), (262, 226, 1.0), (4, 60, 1.05), (-150, 360, 0.9), (150, 372, 0.85), (0, 420, 0.7), (-376, -120, 0.75), (372, -140, 0.7), (-90, 190, 0.7), (100, 180, 0.7), (-300, 330, 0.65), (320, 330, 0.7)]


def s_bed(c, t, lt, d):
    TO, LI, RE = L("bed", 15, "turn", 1, 1.4), L("bed", 15, "light", 1, 1.9) + 0.06, L("bed", 15, "remember", 1, 2.6); on = lt < LI; u = lt / d; pull = 60 * eio((lt - LI + 0.16) / 0.12) * (1 - eio((lt - LI - 0.10) / 0.18)); hand = eio((lt - TO + 0.35) / 0.40) * (1 - eio((lt - LI - 0.12) / 0.35)); wd = clamp((lt - RE - 0.25) / 0.2)
    c.save(); x_, y_, z_, r_ = keys(lt, [(0, 560, 940, 1.05, 0.0), (LI, 560, 950, 1.0, 0.0), (d, 540, 1040, 1.22, 0.0)]); cam(c, x_, y_, z_, r_); sky3(c, (0.20, 0.42, 0.52), (0.30, 0.56, 0.62), (0.46, 0.70, 0.70), 1700); [rect(c, x, -200, 5, 2400, (0.24, 0.48, 0.56), 0.6) for x in range(-160, 1300, 130)]
    rr(c, -170, 760, 1420, 980, 150, (0.80, 0.84, 0.95)); rr(c, -120, 800, 1320, 900, 130, (0.94, 0.96, 1.0)); bigface(c, 540, 1150, 0.86, t, lid=0.30 if on else 0.0, look=(0.55, -0.55) if on else (0.75 * math.sin(lt * 3.2) if wd > 0 else 0, 0.5 * wd), cross=0.0, mouth="smile" if on else ("wavy" if wd > 0 else "flat"), pup=1.0 if on else 1.30, brow=0.0 if on else 0.8 * wd, browin=-0.6 * wd, blink=False, coat=False)
    q_ = 1560; blob(c, [(-200, q_ + 40), (120, q_ - 26), (540, q_ + 16), (960, q_ - 26), (1280, q_ + 40), (1300, 2300), (-220, 2300)], (0.86, 0.36, 0.34)); blob(c, [(-200, q_ + 40), (120, q_ - 26), (540, q_ + 16), (960, q_ - 26), (1280, q_ + 40), (1280, q_ + 120), (960, q_ + 60), (540, q_ + 100), (120, q_ + 60), (-200, q_ + 120)], (0.98, 0.94, 0.88)); [poly(c, [(x, y), (x + 58, y + 58), (x, y + 116), (x - 58, y + 58)], (0.94, 0.52, 0.42), 0.75) for y in (1720, 1860) for x in range(-100, 1300, 190)]
    bulbpull(c, 850, 520, 0.92, on, pull)
    if hand > 0: hx, hy = lerp(1300, 940, hand), lerp(1500, 520 + 0.92 * (262 + pull) + 8, hand); line(c, [(hx + 40, hy + 40), (1240, 1560)], 128, (0.40, 0.62, 0.86)); [line(c, [(hx + 40 + q * 60, hy + 150 + q * 150 - 60), (hx + 130 + q * 60, hy + 80 + q * 150 - 60)], 14, (0.30, 0.50, 0.74), 0.7) for q in (0.8, 1.7, 2.6)]; ell(c, hx, hy, 54, 50, FSK); [line(c, [(hx - 34 + 22 * k, hy - 30), (hx - 40 + 22 * k, hy + 8)], 24, mix(FSK, FSD, 0.16 + 0.06 * k)) for k in range(4)]
    if not on:
        dk = min(1.0, 0.80 + 0.20 * eio((lt - LI) / 0.4)); c.save(); nightfx(c, dk, (0.17, 0.19, 0.44)); c.restore(); g = cairo.LinearGradient(300, 0, 700, 1500); g.add_color_stop_rgba(0, 0.62, 0.72, 1.0, 0.13); g.add_color_stop_rgba(1, 0.62, 0.72, 1.0, 0.0); poly(c, [(180, -100), (520, -100), (980, 1500), (260, 1500)], (0.62, 0.72, 1.0), 0.07)
        if wd >= 0:
            for sd in (-1, 1): ex, ey = 540 + sd * 160 * 0.86, 1150 - 44 * 0.86; c.save(); c.new_path(); c.save(); c.translate(ex, ey); c.scale(79, 67); c.arc(0, 0, 1, 0, TAU); c.restore(); c.clip(); rect(c, ex - 100, ey - 90, 200, 180, (0.96, 0.98, 1.0), 0.92); lx, ly = (0.75 * math.sin(lt * 3.2) if wd > 0 else 0) * 24, 12 * wd; ell(c, ex + lx, ey + ly, 26 - 8 * wd, 27 - 8 * wd, (0.03, 0.03, 0.06)); ell(c, ex + lx - 9, ey + ly - 10, 7, 7, WHITE); c.restore()
        for k, (px, py, s_) in enumerate(EYES):
            t0_ = LI + 0.42 + 0.075 * k; a_ = back(clamp((lt - t0_) / 0.14)); bl = 0.10 if (t * 0.8 + k * 0.71) % 2.6 < 0.11 else 1.0
            if a_ <= 0: continue
            X, Y = 540 + px * 0.86, 1150 + py * 0.86; glow(c, X, Y, 70 * s_, (0.72, 1.0, 0.86), 0.34 * min(1, a_))
            for sd in (-1, 1): ell(c, X + sd * 17 * s_, Y, 14 * s_ * a_, 16 * s_ * a_ * bl, (0.90, 1.0, 0.94)); ell(c, X + sd * 17 * s_ + 2, Y + 2, 6 * s_ * a_, 7 * s_ * a_ * bl, (0.04, 0.08, 0.10))
    c.restore()
