# ================================================================== 0  THE HYDRAULIC PRESS
def workshop(q):
    q.set_source(lgrad(q, 0, 0, 0, 1500, (0.10, 0.34, 0.40), (0.24, 0.56, 0.60))); q.rectangle(-300, -300, 1700, 2500); q.fill()
    for j in range(16):
        for k in range(12): rr(q, -300 + 150 * k + (75 if j % 2 else 0), -120 + 104 * j, 142, 96, 8, WHITE, 0.035)
    q.set_source(lgrad(q, 0, 1500, 0, 1920, (0.20, 0.30, 0.36), (0.09, 0.15, 0.20))); q.rectangle(-300, 1500, 1700, 900); q.fill(); rect(q, -300, 1488, 1700, 16, (0.07, 0.24, 0.30)); glow(q, 540, 1050, 760, (1.0, 0.94, 0.66), 0.62)


def dustpile(c, x, y, s, t, a=1.0, eyes=1.0):
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s); blob(c, [(-300, 0), (-220, -34), (-120, -84), (-30, -120), (60, -112), (150, -70), (240, -30), (310, 0), (0, 14)], (0.10, 0.10, 0.13), a); blob(c, [(-150, -60), (-40, -108), (50, -98), (10, -66), (-90, -44)], (0.24, 0.24, 0.30), a); R = random.Random(7)
    [poly(c, [(px - q, py), (px, py - q), (px + q, py), (px, py + q * 0.7)], mix((0.10, 0.10, 0.13), WHITE, R.uniform(0, 0.28)), a) for px, py, q in ((R.uniform(-290, 300), R.uniform(-46, 4), R.uniform(7, 20)) for _ in range(34))]
    if eyes > 0: c.save(); c.translate(0, -52); gface(c, t, "sad", (0, -0.7), 0.4, y=0, gap=36, r=22, lid=(0.2, 0.2, 0.26), ink=(0.62, 0.62, 0.70), cheeks=False); c.restore()
    c.restore()


def ringbox(c, x, y, s, t, full=False, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); poly(c, [(-66, -10), (66, -10), (80, -92), (-80, -92)], (0.42, 0.10, 0.20)); poly(c, [(-56, -18), (56, -18), (66, -80), (-66, -80)], (0.96, 0.92, 0.88)); rr(c, -72, -14, 144, 70, 12, (0.62, 0.14, 0.26)); rr(c, -72, -14, 144, 24, 10, (0.80, 0.24, 0.36)); rr(c, -30, -20, 60, 12, 5, (0.98, 0.95, 0.90))
    if full: c.new_path(); c.arc(0, -36, 24, 0, TAU); c.set_line_width(8); c.set_source_rgb(*GOLD); c.stroke(); gem(c, 0, -76, 0.20, t, kind="cut", face=False)
    c.restore()


def goggles(c, x, y, s, face=1, up=False):
    hx, hy = headxy(x, y, s, face); c.save(); c.translate(hx, hy + (-46 * s if up else 0)); c.scale(s * face, s); rect(c, -74, 2, 148, 14, (0.18, 0.18, 0.22)); [ell(c, q, 12, 27, 25, (0.86, 0.60, 0.16)) or ell(c, q, 12, 20, 18, (0.62, 0.88, 0.98), 0.75) for q in (-6, 42)]; c.restore()


def s_press(c, t, lt, d, again=False):
    if again: HIT, X_, LIFT, y = 99, 99, 99, lerp(700, 880, eio(lt / d))
    else:
        HIT, X_ = WORD(0, "not", 1, 0.9), WORD(0, "coal", 1, 1.6); LIFT = HIT + 0.42; y = lerp(880, 958, eio(lt / (HIT - 0.12))) if lt < HIT - 0.10 else lerp(958, 1322, clamp((lt - HIT + 0.10) / 0.11) ** 2) if lt < LIFT else lerp(1322, 800, eio((lt - LIFT) / 0.55))
    hit = lt > HIT; im = clamp((lt - HIT) / 0.35); sx, sy = shake(t, 1.6 * (1 - im)) if hit else (0, 0); c.save(); cam(c, 540 + sx, 990 + sy, lerp(1.0, 1.05, lt / d) + (0.04 * math.sin(math.pi * clamp((lt - HIT) / 0.25)) if hit else 0)); blit(c, layer("wshop", 1700, 2500, lambda q: (q.translate(300, 300), workshop(q))), -300, -300); srays(c, 540, 1100, t, (1.0, 0.96, 0.70), 14, 0.07, 1500)
    if not hit:
        j = (2.2 + 3.0 * clamp((lt - 0.4) / 0.6)) * math.sin(t * 38); sq = clamp((y - 958) / 364) if not again else 0; coalman(c, 540 + (j if not again else 0), 1172 + 200 * sq * 0.6, 1.55, t, mood="scream" if (lt > 0.55 and not again) else ("shock" if not again else "worry"), look=(0.0, -0.9), squash=sq, arms=(-1.9 - 0.15 * math.sin(t * 9), -2.6, 1.9 + 0.15 * math.sin(t * 9), 2.6), ph=0.7)
        [ell(c, 540 + sd * (250 + 22 * v), 1040 + 120 * v, 10, 15, (0.62, 0.88, 1.0), 0.95 * (1 - v)) for sd, v in ((-1, (t * 1.6) % 1), (1, (t * 1.6 + 0.5) % 1))]
    else: dustpile(c, 540, 1370, lerp(0.7, 1.15, ease(im)), t, 1.0, 1.0)
    pressrig(c, t, y, top=400)
    # the machine's promise, painted on its own top beam
    c.save(); c.translate(0, 28); rr(c, 96, 372, 888, 188, 22, (0.10, 0.12, 0.17)); rr(c, 106, 380, 868, 170, 18, (1.0, 0.80, 0.16)); rr(c, 124, 394, 832, 142, 14, (0.13, 0.16, 0.22)); coalman(c, 262, 468, 0.44, t, face=False); arrow(c, 390, 466, 640, 466, WHITE, 30); gem(c, 800, 470, 0.46, t, kind="cut", face=False); sparkle(c, 872, 418, 26 * (0.6 + 0.4 * math.sin(t * 6))); c.restore()
    if hit:
        R = random.Random(5)
        for k in range(54):
            v = lt - HIT; an = R.choice((0, math.pi)) + R.uniform(-0.62, 0.42) * R.choice((1, 1, 0.5)); sp = R.uniform(500, 1500); X = 540 + math.cos(an) * (150 + sp * v); Y = 1330 - abs(math.sin(an)) * sp * v * 0.9 + 1300 * v * v; q = R.uniform(8, 24)
            if Y < 1900: c.save(); c.translate(X, Y); c.rotate(R.uniform(0, 6) + 9 * v); poly(c, [(-q, 0), (-q * 0.3, -q), (q, -q * 0.3), (q * 0.4, q)], COALC[R.randrange(3)]); c.restore()
        for k in range(16): v = clamp((lt - HIT) / 1.2); sd = 1 if k % 2 else -1; r = R.uniform(60, 130) * (0.4 + 0.9 * ease(v)); ell(c, 540 + sd * (120 + (90 + 40 * k) * ease(v)), 1330 - 90 * v * R.uniform(0.2, 1.4), r, r * 0.72, (0.17, 0.17, 0.21), 0.62 * (1 - v))
        q_ = clamp((lt - X_ + 0.04) / 0.12)
        if q_ > 0: cross(c, 520, 494, lerp(170, 96, ease(q_)), RED, 40)
    gy = 1900; mo = "happy" if not hit or again else ("scared" if im < 1 else "worried"); guy(c, 176, gy, 1.34, t, mood=mo, armF=1.25, elbF=0.55, armB=-0.3, holdF=lambda q, hx, hy: ringbox(q, hx + 40, hy - 6, 0.92, t, False, -0.08)); goggles(c, 176, gy, 1.34); c.restore()


# ================================================================== 1  DEAD PLANTS, AND A VERY OLD CRYSTAL
def s_swamp(c, t, lt, d):
    u = eio((lt - 0.46) / 0.52); c.save(); cam(c, 540, 1010, lerp(1.10, 1.0, eio(lt / d))); sky3(c, (0.16, 0.34, 0.30), (0.56, 0.72, 0.44), (0.98, 0.92, 0.62), 1500); glow(c, 780, 640, 460, (1.0, 0.98, 0.74), 0.8)
    def wood(q):
        for k, (x, h, sd) in enumerate(((90, 980, 3), (330, 1080, 5), (560, 900, 8), (790, 1100, 2), (1010, 960, 9), (1230, 1060, 4), (1440, 940, 6))): scaletree(q, x, 1290, h, sd, (0.30, 0.42, 0.28))
        for k in range(12): fern(q, 60 + 130 * k, 1300, 0.85, mix((0.22, 0.50, 0.24), (0.42, 0.62, 0.28), (k % 3) / 2), k)
    c.save(); c.translate(0, 1500); c.scale(1 + 0.10 * u, lerp(1.0, 0.13, u)); c.translate(0, -1300); c.push_group(); blit(c, layer("coalwood", 1520, 1320, wood), -220, 0); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(0.07, 0.07, 0.10, 0.90 * u); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint(); c.restore()
    if u < 0.5: bigfly(c, 700 - 160 * lt, 720 + 20 * math.sin(t * 3), 1.0, t, -1)
    rect(c, -200, 1488, 1500, 700, (0.36, 0.26, 0.20)); speck(c, -200, 1500, 1300, 2000, 60, 3, (0.36, 0.26, 0.20), a=0.5); rect(c, -200, 1340, 1500, 160, (0.08, 0.08, 0.11), clamp((u - 0.6) / 0.3))
    top = lerp(-1700, 0, eio((lt - 0.50) / 0.50))
    if top > -1690:
        for k, (y0, y1, cc) in enumerate(((1200, 1312, (0.46, 0.35, 0.28)), (960, 1200, (0.68, 0.52, 0.36)), (700, 960, (0.55, 0.42, 0.32)), (420, 700, (0.74, 0.58, 0.40)), (-400, 420, (0.62, 0.48, 0.34)))): blob(c, [(-240, y0 + top), (200, y0 + top - 14), (700, y0 + top + 16), (1320, y0 + top), (1320, y1 + top + 60), (800, y1 + top + 48), (300, y1 + top + 66), (-240, y1 + top + 50)], cc)
        blit(c, layer("swspk", 1500, 1360, lambda q: speck(q, 0, 0, 1500, 1330, 150, 5, (0.60, 0.46, 0.33), a=0.5)), -200, top)
    pp = back((lt - 0.88) / 0.26); coalman(c, 540, 1420 - 60 * pp, 1.35 * pp, t, mood="grin", arms=(-2.2, -2.7 + 0.2 * math.sin(t * 9), 2.2, 2.7 + 0.2 * math.sin(t * 9))) if pp > 0 else None
    if pp > 0: c.save(); c.translate(560, 1420 - 60 * pp - 128 * 1.35 * pp); c.rotate(0.3 + 0.1 * math.sin(t * 5)); fern(c, 0, 0, 0.26 * pp, (0.30, 0.62, 0.28), 2); c.restore()
    c.restore()


def sprout(c, x, y, s, t, k, face=True):
    if k <= 0: return
    c.save(); c.translate(x, y); SS(c, s * k); GR, GL = (0.26, 0.62, 0.26), (0.52, 0.82, 0.36); w = 6 * math.sin(t * 2.2)
    for P in ([(0, 0), (4, -60), (-34 + w, -118)], [(0, 0), (4, -60), (40 + w, -126)], [(-14, 0), (-34, -40), (-66 + w, -72)], [(14, 0), (36, -36), (74 + w, -64)]): scurve(c, P, 13, GR); ell(c, *P[-1], 17, 20, GL); ell(c, P[-1][0] - 5, P[-1][1] - 7, 5, 6, WHITE, 0.6)
    if face: ell(c, 3, -58, 40, 38, GR); ell(c, 3, -60, 34, 32, GL); c.save(); c.translate(3, -64); c.scale(0.62, 0.62); gface(c, t, "grin", (-0.7, -0.5), 1.2, y=0, gap=24, r=19); c.restore()
    c.restore()


def plaque(c, x, y, a, l1, l2, col, w=450):
    if a <= 0: return
    k = back(a); c.save(); c.translate(x, y); c.scale(k, k); rect(c, -12, 30, 24, 120, (0.44, 0.30, 0.20)); shadow_rr(c, -w / 2, -66, w, 132, 16, col); rr(c, -w / 2 + 9, -57, w - 18, 114, 11, mix(col, WHITE, 0.16)); rr(c, -w / 2 + 13, -53, w - 26, 106, 9, col); txt(c, l1, 0, -18, 50, WHITE); txt(c, l2, 0, 32, 32, mix(col, WHITE, 0.72)); c.restore()


def barren(q):
    sky3(q, (0.24, 0.12, 0.36), (0.80, 0.36, 0.40), (1.0, 0.72, 0.46), 1450); R = random.Random(4); [ell(q, R.uniform(0, 1400), R.uniform(0, 700), 2.2, 2.2, WHITE, R.uniform(0.3, 0.8)) for _ in range(70)]
    poly(q, [(880, 1220), (1050, 760), (1110, 740), (1180, 760), (1400, 1240)], (0.42, 0.20, 0.30)); poly(q, [(1050, 760), (1110, 740), (1180, 760), (1150, 800), (1100, 790)], (1.0, 0.52, 0.20)); poly(q, [(0, 1200), (180, 930), (320, 1010), (520, 880), (760, 1200)], (0.50, 0.25, 0.34)); poly(q, [(0, 1290), (300, 1130), (700, 1220), (1100, 1120), (1400, 1260), (1400, 2200), (0, 2200)], (0.58, 0.32, 0.32))
    q.set_source(lgrad(q, 0, 1330, 0, 2000, (0.74, 0.44, 0.34), (0.40, 0.20, 0.22))); spath(q, [(-60, 1390), (300, 1340), (700, 1370), (1100, 1330), (1460, 1380), (1460, 2300), (-60, 2300)]); q.fill(); [line(q, [(x, y), (x + R.uniform(40, 120), y + R.uniform(-14, 24)), (x + R.uniform(130, 220), y + R.uniform(-10, 40))], 6, (0.34, 0.16, 0.18), 0.55) for x, y in ((R.uniform(0, 1300), R.uniform(1420, 1900)) for _ in range(22))]
    [blob(q, [(x - r, y), (x - r * 0.6, y - r * 0.6), (x + r * 0.2, y - r * 0.72), (x + r, y), (x, y + r * 0.2)], mix((0.52, 0.28, 0.28), WHITE, R.uniform(0, 0.15))) for x, y, r in ((R.uniform(0, 1400), R.uniform(1400, 1900), R.uniform(24, 70)) for _ in range(14))]


def rocker(c, x, y, s, rk):
    c.save(); c.translate(x, y); c.rotate(rk); SS(c, s); K, K2 = (0.50, 0.30, 0.18), (0.68, 0.44, 0.26); c.new_path(); c.arc(0, -330, 340, math.pi * 0.28, math.pi * 0.72); c.set_line_width(22); c.set_source_rgb(*K); c.stroke(); [line(c, [(px, -14), (px * 0.94, -150)], 18, K) for px in (-120, 120)]; rr(c, -160, -170, 320, 34, 12, K2); [line(c, [(px, -160), (px * 1.05 - 20, -430)], 18, K) for px in (-130, 130)]; [rr(c, -150, -420 + 74 * k, 260, 26, 10, K2) for k in range(3)]; c.restore()


def s_old(c, t, lt, d):
    DM, PL = L("old", 1, "diamonds", 1, 0.5), L("old", 1, "plant", 1, 2.0) - 0.30; u = eio(lt / d); c.save(); x_, y_, z_, r_ = keys(lt, [(0, 440, 1080, 1.20, 0.0), (PL - 0.2, 480, 1060, 1.10, 0.0), (PL + 0.5, 560, 1090, 1.02, 0.0), (d, 556, 1090, 1.06, 0.0)]); cam(c, x_, y_, z_, r_); blit(c, layer("barren", 1400, 2300, barren), -160, 0); moonball(c, 300, 560, 170, t)
    for k in range(5): v = (t * 0.16 + k / 5) % 1; ell(c, 950 + 40 * math.sin(v * 5 + k) + 60 * v, 740 - 330 * v, 40 + 80 * v, 34 + 60 * v, (0.56, 0.36, 0.44), 0.55 * (1 - v))
    rk = 0.055 * math.sin(t * 2.4); rocker(c, 330, 1480, 1.0, rk); c.save(); c.translate(330, 1480); c.rotate(rk); c.translate(-330, -1480); gem(c, 330, 1190, 1.42, t, mood="happy" if lt < PL + 0.3 else "smug", look=(0.1, 0) if lt < PL else (0.9, 0.5), beard=1.0, specs=True, arms=(-0.5, 0.4, 0.62, 0.9)); c.restore(); line(c, [(566, 1300), (580, 1490)], 18, (0.44, 0.26, 0.16)); c.new_path(); c.arc(546, 1298, 22, math.pi, TAU); c.set_line_width(18); c.set_source_rgb(0.44, 0.26, 0.16); c.stroke()
    k_ = back((lt - PL) / 0.40); [ell(c, 850 + q, 1486 - 6 * abs(q) / 40, 26, 14, (0.46, 0.24, 0.22)) for q in (-40, 0, 40)] if k_ > 0 else None; sprout(c, 850, 1482, 1.35, t, k_); c.restore(); plaque(c, 292, 1610, clamp((lt - DM) / 0.2), "1 TO 3 BILLION", "YEARS OLD", (0.16, 0.40, 0.70), 440); plaque(c, 806, 1610, clamp((lt - PL - 0.45) / 0.2), "HALF A BILLION", "YEARS OLD", (0.20, 0.52, 0.24), 440)


# ================================================================== 2  THE CAKE
def flamey(c, x, y, s, t, ph):
    f = 0.85 + 0.15 * math.sin(t * 19 + ph); w = 5 * math.sin(t * 13 + ph); glow(c, x, y - 26 * s, 74 * s, (1.0, 0.72, 0.26), 0.55); blob(c, [(x - 15 * s, y - 14 * s), (x - 10 * s, y - 34 * s), (x + w * s, y - 66 * s * f), (x + 11 * s, y - 34 * s), (x + 15 * s, y - 14 * s), (x, y - 2 * s)], (1.0, 0.56, 0.12)); blob(c, [(x - 7 * s, y - 13 * s), (x + w * 0.4 * s, y - 42 * s * f), (x + 7 * s, y - 13 * s), (x, y - 5 * s)], (1.0, 0.93, 0.52))


def s_cake(c, t, lt, d):
    BL = L("cake", 2, "billion", 1, 1.1); u = lt / d; c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 1100, 1.30, 0.0), (BL + 0.1, 540, 1000, 1.02, 0.0), (d, 540, 990, 1.07, 0.0)]); cam(c, x_, y_, z_, r_); g = cairo.RadialGradient(540, 1000, 60, 540, 1000, 1200); g.add_color_stop_rgb(0, 0.80, 0.30, 0.42); g.add_color_stop_rgb(1, 0.20, 0.06, 0.24); c.set_source(g); c.paint()
    for r in range(2): [poly(c, [(x, 420 + 130 * r + 30 * math.sin(x * 0.01 + r)), (x + 92, 420 + 130 * r + 30 * math.sin((x + 92) * 0.01 + r)), (x + 46, 520 + 130 * r + 30 * math.sin((x + 46) * 0.01 + r))], [GOLD, (0.30, 0.74, 0.86), (0.98, 0.98, 1.0), (0.40, 0.80, 0.46)][(j + r) % 4]) for j, x in enumerate(range(-100 + 40 * r, 1200, 110))]
    gem(c, 372, 860, 1.62, t, mood="shock" if lt > BL + 0.3 else "happy", look=(0.3, 0.8), beard=1.0, specs=True, arms=(-0.6, 0.2, 0.7, 0.4)); poly(c, [(300, 640), (444, 640), (378, 470)], (0.30, 0.74, 0.86)); [ell(c, 340 + 32 * k, 610 - 34 * (k % 2), 10, 10, WHITE) for k in range(3)]; ell(c, 378, 468, 22, 22, GOLD)
    glow(c, 540, 1120, 620, (1.0, 0.66, 0.24), 0.26 + 0.05 * math.sin(t * 17))
    ar = eio((lt - BL + 0.15) / 0.35)
    fo = clamp((lt - BL - 0.36) / 0.15)
    if ar > 0:
        gx = lerp(1360, 850, ar); fo = clamp((lt - BL - 0.36) / 0.15); ext = lambda q, hx, hy: (rr(q, hx - 20, hy - 34, 62, 150, 22, (0.88, 0.16, 0.16)), rr(q, hx - 10, hy - 60, 40, 32, 8, (0.18, 0.18, 0.22)), line(q, [(hx + 26, hy - 50), (hx + 74, hy - 84), (hx + 104, hy - 60)], 13, (0.18, 0.18, 0.22))) and None; guy(c, gx, 1270, 1.36, t, face=-1, mood="scared", walk=1.0 * (ar < 0.98), armF=1.30, elbF=0.45, armB=1.0, elbB=0.7, holdF=ext)
    for y0, w_, h_, cc in ((1240, 900, 210, (0.99, 0.90, 0.86)), (1440, 1010, 240, (0.98, 0.72, 0.76))): rr(c, 540 - w_ / 2, y0, w_, h_, 34, mix(cc, (0.70, 0.30, 0.36), 0.22)); rr(c, 540 - w_ / 2, y0, w_, h_ - 20, 34, cc); [ell(c, 540 - w_ / 2 + 44 + (w_ - 88) * k / 11, y0 + 16, 42, 34 + 22 * ((k * 7) % 3), WHITE) for k in range(12)]; [ell(c, 540 - w_ / 2 + 60 + (w_ - 120) * k / 9, y0 + h_ - 56, 15, 15, [RED, (0.30, 0.74, 0.86), GOLD][k % 3]) for k in range(10)]
    rr(c, -60, 1672, 1200, 400, 30, (0.52, 0.22, 0.34)); s_ = "3,000,000,000"; X = 540 - 414
    for k, ch in enumerate(s_):
        w_ = 74 if ch != "," else 30; a_ = back((lt - 0.10 - 0.05 * k) / 0.2)
        if a_ > 0: txt(c, ch, X + w_ / 2, 1180 + (1 - a_) * 80 + (28 if ch == "," else 0), 128, [(1.0, 0.98, 0.94), (0.62, 0.88, 1.0), (1.0, 0.86, 0.42)][k % 3], stroke=10); flamey(c, X + w_ / 2, 1128 + (1 - a_) * 80, 1.15, t, k * 1.3) if ch != "," else None
        X += w_
    if ar > 0 and fo > 0: [ell(c, lerp(700, 430 + 40 * (k % 4), (lt * 2.6 + k / 12) % 1), lerp(1020, 1090, (lt * 2.6 + k / 12) % 1) + 26 * math.sin(k * 2.0), 22 + 60 * ((lt * 2.6 + k / 12) % 1), 18 + 46 * ((lt * 2.6 + k / 12) % 1), WHITE, 0.85 * fo * (1 - 0.7 * ((lt * 2.6 + k / 12) % 1))) for k in range(12)]
    c.restore()


# ================================================================== 3  STRAIGHT DOWN
DCOL = [(0, (0.46, 0.30, 0.20)), (300, (0.62, 0.46, 0.30)), (900, (0.56, 0.42, 0.32)), (1400, (0.44, 0.36, 0.32)), (2000, (0.50, 0.42, 0.40)), (3000, (0.40, 0.36, 0.40)), (4200, (0.44, 0.30, 0.34)), (5600, (0.46, 0.24, 0.24)), (7200, (0.52, 0.34, 0.16)), (8600, (0.50, 0.58, 0.22)), (12000, (0.52, 0.62, 0.24))]


def dcol(y):
    for (a, p), (b, q) in zip(DCOL, DCOL[1:]):
        if y <= b: return mix(p, q, clamp((y - a) / (b - a)))
    return DCOL[-1][1]


def s_dive(c, t, lt, d):
    GO, CO, MI, KE, KM = L("dive", 3, "go", 1, 1.6), L("dive", 3, "coal", 1, 3.0), L("dive", 3, "mine", 1, 4.6), L("dive", 3, "keep", 1, 5.3), L("dive", 3, "kilometres", 1, 7.3)
    P = keys(lt, [(0, -250), (GO + 0.1, -250), (CO + 0.05, 1500), (MI - 0.2, 3080), (KE, 3190), (KM + 0.1, 9300), (d, 9500)])[0]; v_ = (keys(lt + 0.03, [(0, -250), (GO + 0.1, -250), (CO + 0.05, 1500), (MI - 0.2, 3080), (KE, 3190), (KM + 0.1, 9300), (d, 9500)])[0] - P) / 0.03; fast = clamp((v_ - 1700) / 2200); sx, sy = shake(t, 0.35 * fast + 0.12 * (lt > GO)); cy = P + 170 + 90 * clamp(v_ / 3000)
    c.save(); cam(c, 540 + sx, cy + sy, lerp(1.16, 1.0, eio(lt / (GO + 0.2)))); y0, y1 = cy - 1000, cy + 1000
    if y0 < 40: c.save(); c.translate(0, -1180); cretsky(c, t); c.restore(); [cloudp(c, 180 + 400 * k, -860 + 90 * (k % 2), 1.1, WHITE, 0.85, k) for k in range(3)]; hills(c, -60, (0.42, 0.66, 0.34), 3, 60, -200, 1300, 60)
    for k in range(max(0, int(y0 // 250) - 1), int(y1 // 250) + 2):
        yy = k * 250; c.new_path(); c.move_to(-60, yy + 18 * math.sin(k * 1.7)); [c.line_to(-60 + 100 * j, yy + 22 * math.sin(k * 1.7 + j * 0.62)) for j in range(13)]; c.line_to(1140, yy + 330); c.line_to(-60, yy + 330); c.close_path(); c.set_source_rgb(*mix(dcol(yy), WHITE if k % 2 else INK, 0.07)); c.fill()
    spk = layer("dvspk", 1100, 1000, lambda q: (speck(q, 0, 0, 1100, 1000, 90, 5, (0.5, 0.44, 0.40), r=(4, 15), a=0.40), [scurve(q, [(x, y), (x + 40, y - 12), (x + 90, y + 4)], 6, WHITE, 0.16) for x, y in ((100, 200), (820, 340), (420, 640), (900, 820), (160, 900))])); [blit(c, spk, -10, m * 1000 + 40) for m in range(max(0, int((y0 - 40) // 1000)), int(y1 // 1000) + 1) if m * 1000 + 40 >= 0]
    if y1 > 6800:
        a_ = clamp((cy - 6600) / 1700); mt = layer("mtile", 1200, 1200, lambda q: mantletile(q, 1200, 1200)); [blit(c, mt, -60, m * 1200, a_) for m in range(int(y0 // 1200), int(y1 // 1200) + 1)]
    # the way down
    c.set_source(lgrad(c, 330, 0, 750, 0, (0.10, 0.07, 0.10), (0.20, 0.14, 0.17))); c.rectangle(334, -30, 412, max(0, P + 150)); c.fill() if P > -30 else c.new_path()
    if y0 < 1800 and y1 > 1300:
        rect(c, -60, 1390, 1200, 330, (0.09, 0.09, 0.12)); [poly(c, [(x, 1390 + (k % 4) * 80), (x + 60, 1410 + (k % 4) * 80), (x + 30, 1452 + (k % 4) * 80)], (0.24, 0.24, 0.30)) for k, x in enumerate(range(-40, 1120, 74))]; c.set_source(lgrad(c, 330, 0, 750, 0, (0.10, 0.07, 0.10), (0.20, 0.14, 0.17))); c.rectangle(334, 1380, 412, max(0, min(350, P + 150 - 1380))); c.fill()
        for k, (x, y, s) in enumerate(((150, 1500, 0.92), (930, 1560, 1.0), (180, 1660, 0.60), (890, 1420, 0.56))): coalman(c, x, y + 8 * math.sin(t * 4 + k), s, t, mood="grin", look=(0.9 if x < 540 else -0.9, clamp((P - y) / 400, -1, 1)), arms=(-2.3, -2.8 + 0.4 * math.sin(t * 11 + k), 2.3, 2.8 + 0.4 * math.sin(t * 11 + k)), ph=k)
    if y0 < 3500 and y1 > 2700:
        rect(c, -60, 2900, 1200, 440, (0.13, 0.10, 0.12)); rect(c, -60, 3330, 1200, 26, (0.34, 0.26, 0.24)); [line(c, [(x, 2900), (x, 3332)], 30, (0.52, 0.34, 0.20)) for x in (30, 320, 760, 1050)]; rect(c, -60, 2900, 1200, 30, (0.60, 0.40, 0.24)); [glow(c, x, 2990, 230, (1.0, 0.86, 0.46), 0.60) or ell(c, x, 2984, 18, 22, (1.0, 0.96, 0.74)) or line(c, [(x, 2930), (x, 2964)], 5, (0.3, 0.3, 0.36)) for x in (175, 905)]
        for x, fc, ph in ((150, 1, 0.3), (930, -1, 1.7)): folk(c, 4, x, 3332, 0.74, t, face=fc, mood="scared" if abs(P - 3200) < 420 else "happy", armF=1.9 + 0.3 * math.sin(t * 7 + ph), elbF=0.5, phase=ph)
        sign(c, 540, 2790, 620, 118, "DEEPEST MINE: 4 KM", (0.16, 0.34, 0.60), 54)
    if fast > 0: R = random.Random(int(t * 30)); [line(c, [(x, y), (x, y - 160 - 260 * fast)], 6, WHITE, 0.30 * fast) for x, y in ((R.choice((R.uniform(-20, 320), R.uniform(760, 1100))), R.uniform(y0, y1)) for _ in range(16))]
    km = lerp(4, 150, clamp((lt - KE - 0.10) / (KM - KE)) ** 1.5); dp = ("3" if lt < GO - 1.05 else "2" if lt < GO - 0.52 else "1" if lt < GO else "GO!") if lt < GO + 0.35 else ("\u2193 \u2193 \u2193" if lt < MI - 0.32 else f"{int(round(km))} KM")
    if P < 100: line(c, [(540, -1300), (540, P - 280)], 13, (0.36, 0.38, 0.46))
    sway = (1 - eio((lt - GO) / 0.3)); pop3 = max([1 - abs(lt - q) / 0.12 for q in (0.02, GO - 1.05, GO - 0.52, GO)] + [0])
    if P < 100: rect(c, -60, -760, 1200, 0, INK); [flyer(c, (x0 + 170 * lt) % 1500 - 200, -640 + 40 * math.sin(t * 2 + x0), 0.6, t, 2, (0.24, 0.30, 0.42), x0) for x0 in (0, 260, 420)]
    pod(c, 540 + 10 * sway * math.sin(t * 2.6), P + 8 * sway * math.sin(t * 3.4), 0.98 + 0.03 * pop3 * sway, t, dp, mood="happy" if lt < GO + 0.3 else "scared", sweat=clamp((P - 6000) / 2500)); [gravel_(c, 540, P + 385, t, k) for k in range(10)] if lt > GO + 0.2 else None; c.restore(); hg = clamp((P - 5200) / 3600)
    if hg > 0: heatglow(c, t, 0.62 * hg)


def gravel_(c, x, y, t, k):
    v = (t * 2.3 + k * 0.137) % 1; an = -math.pi / 2 + (k - 4.5) * 0.30; r = 60 + 260 * v; ell(c, x + math.cos(an) * r, y + math.sin(an) * r * 0.8 + 150 * v * v, 13 * (1 - 0.5 * v), 11 * (1 - 0.5 * v), (0.78, 0.62, 0.44), 1 - v)


# ================================================================== 4  HOT, AND SQUEEZED
def deeprock(c, t, dx=0.0, dy=0.0, hot=0.62, name="mrock"):
    blit(c, layer(name, 1500, 2300, lambda q: mantletile(q, 1500, 2300, 7)), -210 + dx, -190 + dy); heatglow(c, t, hot, 900)


def s_mantle(c, t, lt, d):
    HO = L("mantle", 4, "hot", 1, 1.3); u = eio(lt / d); c.save(); cam(c, 540, 960, lerp(1.0, 1.08, u)); deeprock(c, t, hot=0.80); glow(c, 540, 1000, 620, (1.0, 0.56, 0.16), 0.42 + 0.05 * math.sin(t * 5))
    for k in range(7): v = (t * 0.30 + k / 7) % 1; x0 = 90 + 150 * k; scurve(c, [(x0 + 26 * math.sin(j * 1.3 + t * 4 + k), 1840 - 1300 * v - 46 * j) for j in range(5)], 11, (1.0, 0.86, 0.50), 0.34 * math.sin(math.pi * v))
    hq = clamp((lt - HO + 0.1) / 0.5); pod(c, 430, 1010, 1.42, t, "150 KM", mood="scared", sweat=1.0, drill=False, lampon=0); c.save(); c.translate(430, 1010); c.scale(1.42, 1.42); rr(c, -168, -240, 330, 450, 112, (1.0, 0.20, 0.04), 0.30 * hq); c.restore()
    TX, TY, TH = 900, 1330, 700; rr(c, TX - 74, TY - TH - 70, 148, TH + 190, 74, (0.97, 0.98, 1.0)); rr(c, TX - 34, TY - TH - 30, 68, TH + 60, 34, (0.86, 0.90, 0.95)); lv = lerp(0.25, 0.93, eio((lt - 0.15) / (HO + 0.35))); rr(c, TX - 26, TY - TH * lv, 52, TH * lv + 30, 24, (0.94, 0.20, 0.10)); ell(c, TX, TY + 40, 62, 62, (0.94, 0.20, 0.10)); ell(c, TX - 20, TY + 20, 15, 13, WHITE, 0.6); [line(c, [(TX + 38, TY - 60 - 90 * k), (TX + 62, TY - 60 - 90 * k)], 7, (0.40, 0.44, 0.54)) for k in range(8)]
    c.restore(); chip(c, "900 TO 1,200 \u00b0C", (0.80, 0.20, 0.08), CHY - 70, clamp((lt - HO) / 0.2), 62)


def seacube(c, x, y, s, t, k, big=False):
    c.save(); c.translate(x, y); SS(c, s); g = cairo.LinearGradient(0, -48, 0, 48); g.add_color_stop_rgb(0, 0.34, 0.76, 0.96); g.add_color_stop_rgb(1, 0.03, 0.16, 0.44); c.new_path(); c.rectangle(-46, -46, 92, 92); c.set_source(g); c.fill(); scurve(c, [(-46, -34), (-22, -40), (0, -33), (22, -40), (46, -34)], 5, WHITE, 0.8); j = (k * 7) % 4; fx = -10 + 9 * math.sin(t * 2 + k)
    if j == 0: ell(c, fx, 8, 20, 12, (1.0, 0.62, 0.22)); poly(c, [(fx - 16, 8), (fx - 34, -4), (fx - 34, 20)], (1.0, 0.62, 0.22)); ell(c, fx + 10, 5, 3.4, 3.4, INK)
    elif j == 1: ell(c, fx, 14, 22, 17, (0.20, 0.16, 0.34)); poly(c, [(fx + 4, 14), (fx + 24, 10), (fx + 20, 24)], (0.86, 0.90, 0.98)); ell(c, fx + 6, 6, 4, 4, WHITE); line(c, [(fx + 4, -2), (fx + 16, -18), (fx + 28, -14)], 3, (0.20, 0.16, 0.34)); ell(c, fx + 29, -13, 6, 6, (1.0, 0.94, 0.52))
    elif j == 2: [ell(c, -20 + 18 * q, 20 - ((t * 20 + 20 * q + 9 * k) % 50), 5, 5, WHITE, 0.55) for q in range(3)]
    else: ell(c, 0, -2, 18, 14, (0.98, 0.60, 0.80), 0.9); [scurve(c, [(-12 + 8 * q, 8), (-14 + 8 * q + 4 * math.sin(t * 4 + q), 20), (-12 + 8 * q, 32)], 3.4, (0.98, 0.60, 0.80), 0.9) for q in range(4)]
    c.new_path(); c.rectangle(-46, -46, 92, 92); c.set_line_width(5); c.set_source_rgb(0.86, 0.96, 1.0); c.stroke(); poly(c, [(-36, -26), (-24, -26), (-30, 30), (-38, 30)], WHITE, 0.35); c.restore()


def s_squeeze(c, t, lt, d):
    SQ, DP = L("squeeze", 4, "squeeze", 1, 0.3), L("squeeze", 4, "deepest", 1, 3.1); T_ = [SQ + 0.10 + 0.047 * k for k in range(45)]; n = sum(1 for q in T_ if lt > q + 0.16); w = n / 45; last = max([1 - clamp((lt - q - 0.16) / 0.07) for q in T_ if lt > q + 0.16] + [0]); sx, sy = shake(t, 0.30 * last); c.save(); cam(c, 540 + sx, lerp(1000, 962, eio(lt / d)) + sy, lerp(1.14, 1.0, eio(lt / (SQ + 1.6)))); deeprock(c, t, hot=0.75, name="mrock"); glow(c, 540, 1300, 560, (1.0, 0.56, 0.16), 0.35)
    base = 1218 + 88 * w; pod(c, 540, 1398 + 34 * w, 0.90, t, None, mood="scared", squash=0.95 * w, sweat=1.0, drill=False, lampon=0); rr(c, 244, base, 592, 30, 10, (0.52, 0.34, 0.20)); rr(c, 244, base, 592, 11, 6, (0.72, 0.50, 0.30))
    for k in range(45):
        if lt < T_[k]: break
        u = clamp((lt - T_[k]) / 0.16); X = 540 + (k % 5 - 2) * 98; Y = base - 48 - 98 * (k // 5); seacube(c, X, lerp(Y - 760, Y, u * u), 1.0, t, k)
    c.restore(); chip(c, "EACH ONE: 11 KM OF SEA", (0.05, 0.34, 0.66), CHY - 40, clamp((lt - DP) / 0.2), 52)


# ================================================================== 5  LOCKED
def s_lattice(c, t, lt, d):
    LK, DI = L("lattice", 5, "locks", 1, 1.0), L("lattice", 5, "diamond", 1, 2.3) - 0.12; u = eio((lt - LK + 0.16) / 0.26); pr = eio((lt - 0.10) / (LK - 0.1)); g = cairo.RadialGradient(540, 960, 60, 540, 960, 1200); g.add_color_stop_rgb(0, 0.10, 0.26, 0.50); g.add_color_stop_rgb(1, 0.02, 0.05, 0.16); c.set_source(g); c.paint(); [line(c, [(0, y), (W, y)], 2, (0.4, 0.7, 1.0), 0.09) or line(c, [(y * 0.6, 0), (y * 0.6, H)], 2, (0.4, 0.7, 1.0), 0.09) for y in range(0, 1920, 96)]
    fl = 1 - clamp((lt - LK) / 0.30) if lt > LK else 0; sx, sy = shake(t, 0.9 * fl); c.save(); cam(c, 540 + sx, 960 + sy, lerp(1.0, 1.10, eio(lt / d)) + 0.05 * fl); gk = eio((lt - DI) / 0.30)
    if gk > 0: glow(c, 540, 960, 760, (0.50, 0.84, 1.0), 0.45 * gk); gem(c, 540, 972, 3.62 * lerp(0.86, 1.0, back(gk)), t, face=False, a=0.55 * gk)
    atoms(c, 540, 965, lerp(440, 392, u), t, u, 0.5 + 0.55 * t, press=pr * (1 - u), a=1 - 0.55 * max(0, gk))
    if gk > 0: c.save(); c.translate(540, 940); SS(c, 3.0 * back(gk)); gface(c, t, "grin", (0, 0), 0.5, y=0, gap=32, r=17); c.restore(); [sparkle(c, 540 + 430 * math.cos(q), 960 + 470 * math.sin(q), 54 * abs(math.sin(t * 3 + q * 2)) * gk, gk) for q in (0.5, 2.4, 3.9, 5.4)]
    jy = lerp(0, 150, pr) - 260 * eio((lt - LK - 0.10) / 0.35)
    for sd in (-1, 1):
        c.save(); c.translate(540, 960); c.scale(1, sd); yy = 900 - jy; c.new_path(); c.move_to(-760, 1300); c.line_to(-760, yy); [c.line_to(-760 + 95 * k, yy + (24 if k % 2 else -14)) for k in range(17)]; c.line_to(760, 1300); c.close_path(); c.set_source(lgrad(c, 0, yy, 0, yy + 420, (1.0, 0.56, 0.16), (0.36, 0.42, 0.14))); c.fill(); c.new_path(); [c.line_to(-760 + 95 * k, yy + (24 if k % 2 else -14)) for k in range(17)]; c.set_line_width(12); c.set_source_rgb(1.0, 0.84, 0.44); c.stroke(); c.restore()
        if lt < LK: [arrow(c, 540 + q, 960 - sd * (820 - jy), 540 + q, 960 - sd * (700 - jy), WHITE, 26, 0.9) for q in (-250, 0, 250)]
    c.restore()
    if fl > 0: c.set_source_rgba(0.86, 0.96, 1.0, 0.75 * fl ** 2); c.paint(); c.new_path(); c.arc(540, 960, 300 + 900 * (1 - fl), 0, TAU); c.set_line_width(26 * fl); c.set_source_rgba(1, 1, 1, fl); c.stroke()


def s_pencil(c, t, lt, d):
    PE = L("pencil", 5, "pencil", 1, 1.4) - 0.12; g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.98, 0.72, 0.32); g.add_color_stop_rgb(1, 0.99, 0.88, 0.62); c.set_source(g); c.paint(); srays(c, 540, 1150, t, WHITE, 16, 0.16); u = eio(lt / d); c.save(); cam(c, 540, 975, lerp(1.0, 1.06, u))
    ell(c, 540, 1640, 520, 60, (0.70, 0.40, 0.14), 0.28); k1, k2 = back((lt - 0.02) / 0.25), back((lt - PE + 0.10) / 0.28); hug = clamp((lt - PE - 0.10) / 0.2)
    if k2 > 0: c.save(); c.translate(744, 1640); c.scale(1.50 * k2, 1.50 * k2); pencilman(c, 0, 0, 1.0, t, rot=0.05 * math.sin(t * 3) - 0.04, mood="grin", look=(-0.7, 0), arms=(-1.9 - 0.2 * hug, -2.3, 1.2, 2.4 + 0.3 * math.sin(t * 9)), L_=330, ph=1.0); c.restore()
    gem(c, 318, 1380, 1.62 * k1, t, mood="grin", look=(0.7, -0.1), arms=(-1.2, -2.4 - 0.3 * math.sin(t * 9), 1.7, 1.5 + 0.3 * hug), legs=1.0, rot=0.04 * math.sin(t * 3)) if k1 > 0 else None
    for X, kk, uu, cc, lb_, lc in ((290, k1, 1.0, (0.06, 0.18, 0.40), "LOCKED", (0.14, 0.44, 0.80)), (790, k2, 0.0, (0.20, 0.20, 0.27), "LOOSE", (0.34, 0.36, 0.44))):
        if kk <= 0: continue
        r = 222 * kk; ell(c, X, 676 + 10, r + 22, r + 22, (0.5, 0.2, 0.0), 0.20); ell(c, X, 676, r + 20, r + 20, WHITE); ell(c, X, 676, r, r, cc); c.save(); c.new_path(); c.arc(X, 676, r, 0, TAU); c.clip(); atoms(c, X, 676, 176, t, uu, 0.6 + 0.7 * t, col=(0.30, 0.78, 1.0)); c.restore(); lab(c, X, 676 + r + 6, lb_, WHITE, clamp((kk - 0.5) * 2), 44, lc)
    c.restore()


# ================================================================== 6  THE LONG WAIT
def waitroom(c, t, webs=(0.0, 0.0), clock=0.0):
    P = [(150, 700), (300, 560), (540, 520), (800, 570), (940, 720), (990, 1000), (960, 1330), (900, 1560), (540, 1600), (170, 1560), (110, 1300), (90, 980)]; blob(c, [(540 + (x - 540) * 1.06, 1060 + (y - 1060) * 1.06) for x, y in P], (0.26, 0.30, 0.10)); blob(c, P, (0.16, 0.09, 0.09)); glow(c, 540, 1180, 520, (1.0, 0.56, 0.20), 0.45)
    line(c, [(806, 700), (806, 1530)], 22, (0.70, 0.74, 0.82)); rr(c, 660, 640, 300, 186, 22, (0.10, 0.36, 0.62)); rr(c, 670, 650, 280, 166, 16, (0.16, 0.48, 0.80)); txt(c, "NEXT LIFT", 810, 694, 46, WHITE); txt(c, "?", 810, 768, 86, GOLD)
    rr(c, 150, 1330, 560, 38, 14, (0.62, 0.40, 0.24)); [rect(c, x, 1366, 28, 170, (0.44, 0.27, 0.16)) for x in (190, 640)]; rr(c, 150, 1180, 560, 34, 12, (0.62, 0.40, 0.24)); [rect(c, x, 1180, 22, 160, (0.44, 0.27, 0.16)) for x in (180, 656)]
    if webs[0] > 0: cobweb(c, 160, 640, 1.25 * webs[0], 0.8)
    wallclock(c, 330, 760, 84, clock)


def waitwebs(c, t, k):
    if k <= 0: return
    cobweb(c, 172, 1214, 0.9 * k, 0.85); c.save(); c.translate(640, 1330); c.scale(-1, -1); cobweb(c, 0, 0, 0.66 * k, 0.8); c.restore(); spiderlet(c, 300, 860 + 18 * math.sin(t * 2), 0.60, t, thread=560)


def s_wait(c, t, lt, d):
    B1, B2, B3 = L("wait", 6, "billion", 1, 1.7), L("wait", 6, "two", 1, 3.2), L("wait", 6, "three", 1, 4.2); bd = 0.42 * eio((lt - B1) / 0.3) + 0.30 * eio((lt - B2) / 0.3) + 0.28 * eio((lt - B3) / 0.3); u = eio(lt / d); pu = sum(math.sin(math.pi * clamp((lt - q) / 0.30)) for q in (B1, B2, B3)); c.save(); cam(c, 540, lerp(1030, 1050, u), lerp(1.02, 1.16, u)); deeprock(c, t, hot=0.60); waitroom(c, t, (eio((lt - B2) / 0.4), 0), lt * lerp(2.0, 9.0, u))
    md = "happy" if lt < B1 else "bored" if lt < B3 else "asleep"; waitgem(c, t, md, (0.8 * math.sin(lt * 2.4), -0.2) if lt < B1 else (0.6, -0.5), bd, pu, lt < B3); waitwebs(c, t, eio((lt - B3) / 0.3))
    if lt > B3: zzz(c, 560, 1010, 1.3, t, (1.0, 0.95, 0.84))
    c.restore()


def waitgem(c, t, md, look, bd, pu=0.0, swing=False, dy=0.0):
    gem(c, 420, 1180 - 14 * pu + dy, 1.62 + 0.06 * pu, t, mood=md, look=look, beard=bd, arms=(-0.4, 0.5, 0.4, -0.5) if md != "shock" else (-2.2, -2.6, 2.2, 2.6), ph=0.4); [limb2(c, 420 + sd * 44, 1352 + dy, sd * 0.05 + 0.18 * math.sin(t * 4 + sd) * swing, 0.0, 70, 58, 24, GICED) for sd in (-1, 1)]; [ell(c, 420 + sd * 44 + 12, 1486 + dy, 40, 20, GICED) for sd in (-1, 1)]
