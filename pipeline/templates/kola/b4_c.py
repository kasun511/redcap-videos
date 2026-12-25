

# ================================================================== 11  THE SCREAMS
def headset(c, x, y, s, face=1):
    hx, hy = headxy(x, y, s, face); c.save(); c.translate(hx, hy); c.scale(s * face, s); c.new_path(); c.arc(-4, -10, 90, math.pi * 1.02, math.pi * 1.98); c.set_line_width(15); c.set_source_rgb(0.16, 0.16, 0.20); c.stroke(); [rr(c, q, -34, 34, 74, 15, (0.16, 0.16, 0.20)) or rr(c, q + 6, -26, 22, 58, 11, (0.90, 0.30, 0.26)) for q in (-104, 68)]; c.restore()


def s_scream(c, t, lt, d):
    SC_, BO = L("scream", 11, "screams", 1, 1.6) - 0.10, L("scream", 11, "bottom", 1, 2.5); u = eio(lt / d); on = clamp((lt - SC_) / 0.2); sx, sy = shake(t, 0.55 * on); c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 832, 1.0, 0.0), (SC_ - 0.1, 540, 838, 1.0, 0.0), (SC_ + 0.5, 540, 846, 1.02, 0.0), (d, 540, 850, 1.03, 0.0)]); cam(c, x_ + sx, y_ + sy, z_, r_); sky3(c, (0.06, 0.04, 0.14), (0.20, 0.10, 0.28), (0.44, 0.22, 0.34), 760); ell(c, 850, 420, 66, 66, (0.96, 0.92, 0.80))
    blit(c, layer("scg", 1300, 2600, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1300, 2600, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), strata(q, 1300, 800, 2600, 7, [(0.30, 0.22, 0.30), (0.38, 0.26, 0.30), (0.26, 0.20, 0.30), (0.42, 0.28, 0.28)]), spath(q, [(-60, 776), (300, 762), (650, 772), (1000, 760), (1360, 778), (1360, 850), (1000, 834), (650, 856), (300, 836), (-60, 858)]), q.set_source(lgrad(q, 0, 756, 0, 856, (0.78, 0.80, 0.94), (0.44, 0.46, 0.66))), q.fill())), -110, 0); deepwall(c, 540, 470, 768, 1780, 4, 0.9); glow(c, 540, 1710, 560, (1.0, 0.36, 0.06), 0.60 + 0.10 * math.sin(t * 13))
    [flame_(c, 340 + 66 * k, 1786, 1.25 + 0.25 * (k % 2), t, k * 1.7) for k in range(7)]; my = lerp(860, 1190, eio(lt / (SC_ + 0.1))); line(c, [(300, 700), (420, 640), (540, 700), (540, my - 70)], 8, (0.10, 0.10, 0.14)); rr(c, 516, my - 74, 48, 96, 16, (0.34, 0.36, 0.44)); ell(c, 540, my + 48, 46, 52, (0.62, 0.66, 0.75)); [line(c, [(540 + 15 * k, my + 6), (540 + 15 * k, my + 90)], 4, (0.34, 0.36, 0.44)) for k in (-2, -1, 0, 1, 2)]
    for k, (x, y, s, ph) in enumerate(((420, 1440, 0.84, 0.0), (668, 1410, 0.78, 1.6), (540, 1580, 0.94, 3.1))): ghosty(c, x, y + 240 * (1 - on), s * (0.6 + 0.4 * on), t, on, ph)
    if on > 0:
        for k in range(4): v = (t * 0.9 + k / 4) % 1; c.new_path(); c.arc(540, my + 50, 90 + 260 * v, -math.pi * 0.94, -math.pi * 0.06); c.set_line_width(13); c.set_source_rgba(1.0, 0.86, 0.60, 0.7 * (1 - v) * on); c.stroke()
        txt(c, "AAAAH!", 540, 985 - 12 * abs(math.sin(t * 16)), 136 * (0.9 + 0.1 * math.sin(t * 22)), (1.0, 0.84, 0.26), stroke=20)
    guy(c, 232, 778, 1.02, t, mood="calm" if lt < SC_ else "scared", armF=1.0 if lt < SC_ else 1.80, elbF=0.4 if lt < SC_ else 1.42, armB=-0.3 if lt < SC_ else -1.80, elbB=0.0 if lt < SC_ else -1.42, shiver=1.2 * on); headset(c, 232 + math.sin(t * 50) * 3.6 * on, 778, 1.02); c.restore()


def s_fake(c, t, lt, d):
    FK, SO, LO = L("fake", 11, "fake", 1, 0.4) - 0.10, L("fake", 11, "sound", 1, 1.5), L("fake", 11, "loop", 1, 2.6) - 0.15; on = clamp((lt - FK) / 0.08); c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 960, 1.05, 0.0), (SO - 0.1, 540, 960, 1.0, 0.0), (LO, 540, 1130, 1.20, 0.0), (d, 540, 1150, 1.26, 0.0)]); cam(c, x_, y_, z_, r_); W1, W2 = mix((0.10, 0.08, 0.16), (0.94, 0.80, 0.60), on), mix((0.06, 0.05, 0.10), (0.80, 0.60, 0.44), on); rect(c, -300, -300, 1800, 2000, W1); [rr(c, -300 + 150 * k, 330 + 150 * j, 138, 138, 8, mix(W1, W2, 0.55)) or poly(c, [(-300 + 150 * k + 20, 330 + 150 * j + 118), (-300 + 150 * k + 69, 330 + 150 * j + 22), (-300 + 150 * k + 118, 330 + 150 * j + 118)], mix(W1, W2, 0.85)) for j in range(7) for k in range(12)]; rect(c, -300, 1400, 1800, 1000, mix((0.05, 0.04, 0.08), (0.50, 0.30, 0.20), on)); rect(c, -300, 1400, 1800, 20, mix((0.08, 0.06, 0.12), (0.70, 0.46, 0.32), on))
    line(c, [(540, -300), (540, 470)], 8, (0.20, 0.18, 0.24)); poly(c, [(500, 470), (580, 470), (650, 560), (430, 560)], (0.24, 0.52, 0.50)); glow(c, 540, 580, 520, (1.0, 0.92, 0.66), 0.55 * on)
    # the "ghosts": two people under bed sheets, and one shouting into a bucket
    for k, (x, y, s, ph) in enumerate(((190, 1250, 1.25, 0.0), (890, 1250, 1.25, 1.6))):
        up = 150 * eio((lt - FK - 0.25 - 0.1 * k) / 0.35); folk(c, 9 if k == 0 else 6, x, 1560, 1.12, t, face=1 if k == 0 else -1, mood="happy", armF=2.7, elbF=0.1, armB=-2.7, elbB=-0.1) if on > 0 else None; ghosty(c, x, y - 200 - up * 1.5, s, t if on < 1 else t * 0.2, 1.0, ph)
    if on > 0: bx = 540; folk(c, 8, bx, 1500, 1.02, t, mood="happy", mouth=0.6 + 0.4 * math.sin(t * 18), armF=1.5, elbF=0.8, armB=1.3, elbB=0.9); c.save(); c.translate(bx + 116, 1500 - 420 * 1.02 + 26); c.rotate(1.35); poly(c, [(-62, -46), (62, -46), (46, 74), (-46, 74)], (0.52, 0.58, 0.68)); poly(c, [(-62, -46), (-20, -46), (-16, 74), (-46, 74)], (0.80, 0.84, 0.91)); ell(c, 0, -46, 62, 16, (0.30, 0.34, 0.42)); c.restore()
    tapedeck(c, 540, 1500, 1.22, t, 1.0)
    lp_ = clamp((lt - LO) / 0.25)
    if lp_ > 0: c.new_path(); c.arc(540, 1392, 330 * back(lp_), t * 3.4, t * 3.4 + 5.2); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*RED, 0.95); c.stroke(); an = t * 3.4 + 5.2; px, py = 540 + 330 * math.cos(an), 1392 + 330 * math.sin(an); q = an + math.pi / 2; poly(c, [(px + 62 * math.cos(q), py + 62 * math.sin(q)), (px + 50 * math.cos(q + 2.1), py + 50 * math.sin(q + 2.1)), (px + 50 * math.cos(q - 2.1), py + 50 * math.sin(q - 2.1))], RED)
    c.restore(); fl = 1 - clamp((lt - FK) / 0.18) if lt > FK else 0
    if fl > 0: c.set_source_rgba(1, 1, 0.94, 0.7 * fl); c.paint()


# ================================================================== 12  UP, AND DOWN
def moonland(q):
    g = cairo.LinearGradient(0, 1080, 0, 2100); g.add_color_stop_rgb(0, 0.86, 0.87, 0.92); g.add_color_stop_rgb(1, 0.52, 0.54, 0.62); q.set_source(g); spath(q, [(-100, 1180), (240, 1120), (560, 1160), (900, 1104), (1300, 1150), (1600, 1110), (1600, 2400), (-100, 2400)]); q.fill(); R = random.Random(4)
    for k in range(34): x, y = R.uniform(0, 1500), R.uniform(1230, 2050); r = R.uniform(16, 70) * (0.6 + (y - 1230) / 900); ell(q, x, y, r * 1.12, r * 0.42, (0.96, 0.97, 1.0), 0.8); ell(q, x, y + r * 0.05, r, r * 0.35, (0.56, 0.58, 0.67)); ell(q, x, y + r * 0.12, r * 0.84, r * 0.25, (0.44, 0.46, 0.55))


def s_moon(c, t, lt, d):
    AL, AW = L("moon", 12, "almost", 1, 1.7) - 0.12, L("moon", 12, "away", 1, 3.7); c.save(); cosmos(c, t, 20 * lt); x_, y_, z_, r_ = keys(lt, [(0, 540, 1080, 1.14, 0.0), (AL, 540, 1010, 1.0, 0.0), (AL + 0.9, 560, 900, 0.94, 0.0), (d, 560, 890, 0.96, 0.0)]); cam(c, x_, y_, z_, r_); blit(c, layer("moonl", 1500, 2300, moonland), -210, 0); globe(c, 800, 610, 108, t, 20, 20)
    hp = (lt * 0.72) % 1; hx = 262 + 46 * lt; hy = 1560 - 190 * math.sin(math.pi * hp); ell(c, hx, 1572, 92 * (1 - 0.4 * math.sin(math.pi * hp)), 16, (0.20, 0.22, 0.30), 0.35); [ell(c, hx - 70 - 74 * k, 1600 + 12 * (k % 2), 25, 10, (0.46, 0.48, 0.57)) for k in range(5)]
    a_ = eio((lt - AL) / 0.8)
    if a_ > 0:
        x0, y0, x1, y1 = hx + 130, 930, 712, 672; n = 13; [ell(c, lerp(x0, x1, k / n), lerp(y0, y1, k / n) - 60 * math.sin(math.pi * k / n), 9, 9, GOLD, clamp(a_ * n - k)) for k in range(n + 1)]
    spaceman(c, hx, hy, 1.42, t, armF=1.5 + 0.7 * math.sin(math.pi * hp), elbF=0.5, armB=-1.2 - 0.5 * math.sin(math.pi * hp), elbB=-0.4, mood="happy", lean=0.10); fx = 960; line(c, [(fx, 1500), (fx, 1180)], 12, (0.90, 0.92, 0.97)); w = 0; poly(c, [(fx, 1180), (fx - 170, 1188), (fx - 170, 1290), (fx, 1284)], RED); redhat(c, fx - 86, 1250, 0.44)
    if a_ > 0: lab(c, 790, 446, "384,400 KM", INK, clamp((lt - AL - 0.5) / 0.2), 62, GOLD)
    c.restore()


def s_down(c, t, lt, d):
    ST, BE, TW = L("down", 12, "straight", 1, 0.4), L("down", 12, "best", 1, 1.7), L("down", 12, "12", 1, 3.0) - 0.12; c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 760, 1.0, 0.0), (ST + 0.3, 540, 960, 1.0, 0.0), (BE, 548, 1000, 1.04, 0.0), (d, 556, 1040, 1.12, 0.0)]); cam(c, x_, y_, z_, r_); g = cairo.LinearGradient(0, -200, 0, 1240); [g.add_color_stop_rgb(p, *k) for p, k in ((0, (0.03, 0.03, 0.12)), (0.45, (0.08, 0.14, 0.36)), (0.8, (0.30, 0.56, 0.80)), (1, (0.80, 0.92, 0.96)))]; c.set_source(g); c.rectangle(-300, -500, 1800, 1800); c.fill(); R = random.Random(2); [ell(c, R.uniform(-100, 1200), R.uniform(-200, 700), 2.6, 2.6, WHITE, R.uniform(0.3, 0.9)) for _ in range(60)]
    blit(c, layer("dwn", 1300, 2700, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1300, 2700, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), strata(q, 1300, 1260, 2700, 5), spath(q, [(-60, 1236), (300, 1222), (650, 1232), (1000, 1220), (1360, 1238), (1360, 1312), (1000, 1296), (650, 1318), (300, 1298), (-60, 1320)]), q.set_source(lgrad(q, 0, 1216, 0, 1318, (0.52, 0.80, 0.42), (0.28, 0.56, 0.28))), q.fill())), -110, 0)
    moonball(c, 270, 520, 128, t); [line(c, [(270, y), (270, y - 24)], 13, WHITE, 0.95) for y in range(1190, 760, -52)]; poly(c, [(270, 664), (226, 746), (314, 746)], WHITE); lab(c, 270, 960, "UP: 384,400 KM", INK, 1.0, 42, WHITE)
    k = eio((lt - ST - 0.1) / 0.5); deepwall(c, 770, 190, 1226, 1226 + 250 * k, 2, 0.0) if k > 0 else None; dr = 172 * k; c.save(); c.rectangle(300, 200, 900, 1270); c.clip() if k < 1 else c.new_path(); guy(c, 770, 1240 + dr, 1.02, t, mood="worried" if lt > BE else "happy", armF=1.15, elbF=1.75, armB=-1.15, elbB=-1.75); c.restore()
    a_ = clamp((lt - TW) / 0.18); dimline(c, 930, 1236, 1476, GOLD, clamp((lt - BE) / 0.2)); lab(c, 770, 1580, "DOWN: 12 KM", INK, a_, 60, GOLD); c.restore()


# ================================================================== 13  THE WASHING UP
def kitchen(q):
    rect(q, 0, 0, 1700, 2300, (0.66, 0.86, 0.88)); [rr(q, 6 + 142 * k, 6 + 142 * j, 130, 130, 8, mix((0.78, 0.93, 0.94), WHITE, 0.10 * ((j + k) % 2))) for j in range(10) for k in range(12)]; rr(q, 420, 300, 860, 620, 20, (0.96, 0.98, 1.0)); rect(q, 450, 330, 800, 560, (0.10, 0.20, 0.44)); [ell(q, x, y, 3, 3, WHITE, 0.8) for x, y in ((520, 400), (640, 470), (760, 380), (930, 450), (1100, 390), (1190, 520), (580, 600))]; ell(q, 1090, 480, 54, 54, (1.0, 0.96, 0.80)); rect(q, 838, 330, 22, 560, (0.96, 0.98, 1.0)); rect(q, 450, 596, 800, 22, (0.96, 0.98, 1.0)); rect(q, 0, 1340, 1700, 60, (0.92, 0.94, 0.97)); rect(q, 0, 1400, 1700, 900, (0.26, 0.52, 0.58)); [rr(q, 60 + 420 * k, 1500, 380, 560, 16, (0.32, 0.60, 0.66)) for k in range(4)]; [ell(q, 400 + 420 * k, 1760, 14, 14, (0.92, 0.94, 0.97)) for k in range(4)]


def s_wash(c, t, lt, d):
    PL, RE = L("wash", 13, "plate", 1, 1.8), L("wash", 13, "remember", 1, 2.5); END = d - 0.78
    if lt >= END: s_plate(c, t, 0.02 + (lt - END) * 0.2, 4.38, back_=True); fl = 1 - clamp((lt - END) / 0.16); (c.set_source_rgba(1, 1, 1, 0.55 * fl), c.paint()) if fl > 0 else None; return
    c.save(); zz = eio((lt - RE + 0.10) / (END - RE + 0.10)); x_, y_, z_ = lerp(540, 560, zz), lerp(1000, 760, zz), lerp(1.0, 1.0, zz); cam(c, 540, 975, lerp(1.0, 1.05, lt / d)); blit(c, layer("kitch", 1700, 2300, kitchen), -310, 0); up = eio((lt - PL + 0.15) / 0.40); hole_ = eio((lt - PL - 0.25) / 0.45)
    scurve(c, [(860, 1340), (860, 1010), (760, 960), (690, 1010), (690, 1070)], 40, (0.52, 0.58, 0.68)); scurve(c, [(852, 1340), (852, 1012), (758, 968), (690, 1012)], 12, WHITE, 0.7); rect(c, 676, 1070, 28, 300, (0.70, 0.90, 1.0), 0.75 * (1 - up)); scr = math.sin(t * 13) * (1 - up); PX, PY = 590 + 20 * scr, lerp(1210, 760, up); PR_ = lerp(200, 262, up)
    guy(c, 210, 1720, 1.75, t, mood="happy" if hole_ < 0.2 else "scared", armF=lerp(1.25, 2.05, up) + 0.08 * scr, elbF=0.10, armB=lerp(0.9, -0.4, up), elbB=lerp(0.8, 0.0, up)); dish(c, PX, PY, PR_, t, lerp(0.80, 1.0, up), rot=0.05 * scr)
    if hole_ > 0:
        r = PR_ * 0.66 * hole_; g = cairo.RadialGradient(PX, PY, r * 0.05, PX, PY, r); g.add_color_stop_rgb(0, 0.90, 0.28, 0.06); g.add_color_stop_rgb(0.22, 0.28, 0.06, 0.05); g.add_color_stop_rgb(1, 0.06, 0.05, 0.09); c.new_path(); c.arc(PX, PY, r, 0, TAU); c.set_source(g); c.fill()
        for k in range(6): q = ((t * 0.7 + k / 6) % 1); rr_ = r * (0.12 + 0.88 * q ** 2); c.new_path(); c.arc(PX, PY, rr_, 0, TAU); c.set_line_width(3 + 7 * q); c.set_source_rgba(0.62, 0.44, 0.40, 0.55 * q); c.stroke()
    sb = 1 - up
    if sb > 0.05: rr(c, PX + 60 + 90 * math.cos(t * 13), PY - 60 + 60 * math.sin(t * 13), 170, 104, 26, (1.0, 0.82, 0.24), sb); foamline(c, t, PX - 210, PX + 210, PY + 90, 9, 5, (30 * sb + 4, 60 * sb + 6))
    rr(c, 330, 1330, 620, 74, 20, (0.80, 0.84, 0.90)); foamline(c, t, 350, 930, 1345, 13, 3, (30, 66)); [bubble(c, 420 + 90 * k + 20 * math.sin(t * 2 + k), 1300 - 420 * ((t * 0.35 + k * 0.19) % 1), 16 + 8 * (k % 3), 0.85 * (1 - (t * 0.35 + k * 0.19) % 1)) for k in range(6)]; c.restore()
