# ================================================================== DIAMONDS: the cast
GICE = [(0.92, 0.99, 1.0), (0.68, 0.90, 1.0), (0.46, 0.74, 0.96), (0.26, 0.54, 0.86)]; GICED = (0.10, 0.28, 0.56); COALC = [(0.12, 0.12, 0.16), (0.20, 0.20, 0.26), (0.31, 0.31, 0.39), (0.46, 0.46, 0.55)]


def gface(c, t, mood="happy", look=(0.0, 0.0), ph=0.0, y=0.0, gap=36, r=19, lid=(0.60, 0.84, 0.97), ink=INK, mouth=(0.50, 0.10, 0.16), cheeks=True):
    """A face for things: eyes, mouth, cheeks."""
    lx, ly = look; bl = (t * 0.9 + ph) % 3.3 < 0.10
    for sd in (-1, 1):
        ex = sd * gap
        if mood == "love": heart(c, ex, y, r * 1.05); continue
        if mood in ("squint", "strain"): line(c, [(ex + sd * 13, y - 10), (ex - sd * 3, y), (ex + sd * 13, y + 10)], 6.5, ink); continue
        if mood == "dead": line(c, [(ex - 11, y - 11), (ex + 11, y + 11)], 6.5, ink); line(c, [(ex + 11, y - 11), (ex - 11, y + 11)], 6.5, ink); continue
        if mood in ("asleep", "calm_shut") or (bl and mood not in ("shock", "scream")): c.new_path(); c.arc(ex, y - 3, r * 0.74, 0.15, math.pi - 0.15); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.stroke(); continue
        k = 1.20 if mood in ("shock", "scream") else 1.0; ell(c, ex, y, r * k, r * 1.08 * k, WHITE); q = 0.40 if mood in ("shock", "scream") else 0.54; ell(c, ex + lx * r * 0.42, y + ly * r * 0.42, r * q, r * q * 1.05, INK); ell(c, ex + lx * r * 0.42 - r * 0.17, y + ly * r * 0.42 - r * 0.22, r * 0.18, r * 0.18, WHITE)
        if mood in ("bored", "sleepy", "smug"): c.new_path(); c.arc(ex, y, r * 1.14, math.pi, TAU); c.close_path(); c.set_source_rgb(*lid); c.fill(); line(c, [(ex - r * 1.1, y), (ex + r * 1.1, y)], 4, ink)
        if mood in ("worry", "sorry", "scream", "sad"): line(c, [(ex + sd * 17, y - r - 6), (ex - sd * 10, y - r - 15)], 6, ink)
        if mood in ("angry", "effort"): line(c, [(ex + sd * 17, y - r - 15), (ex - sd * 10, y - r - 4)], 6.5, ink)
    m = y + 36
    if cheeks:
        for sd in (-1, 1): ell(c, sd * (gap + 24), y + 24, 12, 8, (1.0, 0.44, 0.52), 0.60)
    if mood in ("shock",): ell(c, 0, m + 6, 11, 15, mouth)
    elif mood in ("scream",): ell(c, 0, m + 12, 19, 25, mouth); ell(c, 0, m + 24, 11, 9, (1.0, 0.48, 0.50))
    elif mood in ("worry", "strain", "bored", "effort"): line(c, [(-14, m + 4), (-5, m - 2), (5, m + 4), (14, m - 2)], 5.5, ink)
    elif mood in ("sorry", "sad", "angry"): c.new_path(); c.arc(0, m + 13, 13, math.pi + 0.3, TAU - 0.3); c.set_line_width(5.5); c.set_source_rgb(*ink); c.stroke()
    elif mood in ("grin", "whee"): c.new_path(); c.arc(0, m - 6, 21, 0.0, math.pi); c.close_path(); c.set_source_rgb(*mouth); c.fill(); ell(c, 0, m + 7, 11, 6, (1.0, 0.50, 0.52))
    elif mood == "smug": c.new_path(); c.arc(6, m - 8, 14, 0.2, math.pi * 0.8); c.set_line_width(5.5); c.set_source_rgb(*ink); c.stroke()
    elif mood == "asleep": ell(c, 0, m + 2, 7, 6, mouth)
    else: c.new_path(); c.arc(0, m - 9, 15, 0.25, math.pi - 0.25); c.set_line_width(5.8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.stroke()


def limb2(c, x0, y0, a1, a2, L1, L2, w, col, glove=None):
    x1, y1 = x0 + math.sin(a1) * L1, y0 + math.cos(a1) * L1; x2, y2 = x1 + math.sin(a2) * L2, y1 + math.cos(a2) * L2; line(c, [(x0, y0), (x1, y1), (x2, y2)], w, col)
    if glove: ell(c, x2, y2, w * 1.05, w * 1.0, glove)
    return x2, y2


def gem(c, x, y, s, t, mood="happy", look=(0.0, 0.0), ph=0.0, kind="raw", a=1.0, rot=0.0, face=True, arms=None, legs=0.0, grey=0.0, beard=0.0, specs=False, squash=0.0, shine=1.0, over=None):
    """raw = the eight-sided crystal a diamond grows as; cut = the jewel. arms = (left upper, left lower, right upper, right lower) angles, 0 = down, + = right."""
    if a <= 0: return None
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (1 + 0.30 * squash), s * (1 - 0.34 * squash))
    if a < 1: c.push_group()
    I = [mix(q, g_, grey) for q, g_ in zip(GICE, ((0.62, 0.63, 0.67), (0.48, 0.49, 0.54), (0.36, 0.37, 0.42), (0.24, 0.25, 0.30)))]; ED = mix(GICED, (0.14, 0.14, 0.18), grey); hands = []
    if legs > 0:
        for sd in (-1, 1): sw = 0.40 * math.sin(t * 9 + (0 if sd > 0 else math.pi)) * (legs > 1); limb2(c, sd * 34, 96, sd * 0.10 + sw, sd * 0.02 + sw * 0.4, 56, 50, 15, ED); q_ = 34 * sd + 56 * math.sin(sd * 0.10 + sw) + 50 * math.sin(sd * 0.02 + sw * 0.4); ell(c, q_ + 8, 203, 26, 13, ED)
    if arms:
        for sd, a1, a2 in ((-1, arms[0], arms[1]), (1, arms[2], arms[3])): hands.append(limb2(c, sd * 88, 14, a1, a2, 58, 54, 15, ED, WHITE))
    if kind == "raw":
        T, L_, R_, B, M = (0, -152), (-128, -8), (128, -8), (0, 148), (24, 26); out = [T, R_, B, L_]; line(c, out + [T], 15, ED); poly(c, out, I[1]); poly(c, [T, L_, M], I[0]); poly(c, [T, M, R_], I[1]); poly(c, [B, L_, M], I[2]); poly(c, [B, M, R_], I[3])
        poly(c, [(-8, -120), (-88, -26), (-60, -22), (0, -88)], WHITE, 0.75 * shine); poly(c, [(34, -86), (92, -20), (74, -14), (30, -58)], WHITE, 0.35 * shine); poly(c, [(-92, 8), (-40, 74), (-22, 60), (-64, 14)], WHITE, 0.28 * shine); [line(c, [p, M], 4, WHITE, 0.55 * shine) for p in (T, L_, R_, B)]
    else:
        out = [(-78, -112), (78, -112), (146, -34), (0, 150), (-146, -34)]; line(c, out + [out[0]], 15, ED); poly(c, out, I[1]); TB = [(-78, -112), (-26, -112), (26, -112), (78, -112)]; GD = [(-146, -34), (-72, -34), (0, -34), (72, -34), (146, -34)]
        cr = [(TB[0], GD[0], GD[1]), (TB[0], TB[1], GD[1]), (TB[1], GD[1], GD[2]), (TB[1], TB[2], GD[2]), (TB[2], GD[2], GD[3]), (TB[2], TB[3], GD[3]), (TB[3], GD[3], GD[4])]; [poly(c, list(tr), I[[1, 0, 2, 0, 1, 0, 2][k]]) for k, tr in enumerate(cr)]
        [poly(c, [GD[k], GD[k + 1], (0, 150)], I[[2, 0, 1, 3][k]]) for k in range(4)]; [line(c, [p, (0, 150)], 3.4, WHITE, 0.6 * shine) for p in GD[1:4]]; line(c, [GD[0], GD[4]], 4, WHITE, 0.8 * shine); poly(c, [(-62, -102), (-10, -102), (-30, -84), (-74, -84)], WHITE, 0.8 * shine)
    if beard > 0: b = beard; blob(c, [(-62, 26), (-66, 60 + 20 * b), (-40, 60 + 84 * b), (0, 60 + 120 * b), (40, 60 + 84 * b), (66, 60 + 20 * b), (62, 26), (28, 40), (0, 34), (-28, 40)], (0.97, 0.98, 1.0)); [scurve(c, [(q, 52), (q * 0.9, 60 + 40 * b), (q * 0.7, 60 + 80 * b)], 4, (0.78, 0.84, 0.92)) for q in (-34, 0, 34)]
    if face:
        gface(c, t, mood, look, ph, y=-22, gap=34, r=19)
        if specs: [c.new_path() or c.arc(sd * 34, -22, 28, 0, TAU) or c.set_line_width(6) or c.set_source_rgb(0.86, 0.60, 0.20) or c.stroke() for sd in (-1, 1)]; line(c, [(-7, -24), (7, -24)], 6, (0.86, 0.60, 0.20))
        if beard > 0: [line(c, [(sd * 52, -56), (sd * 18, -60)], 11, (0.97, 0.98, 1.0)) for sd in (-1, 1)]; blob(c, [(-40, 16), (0, 6), (40, 16), (26, 28), (0, 20), (-26, 28)], (0.97, 0.98, 1.0))
    if over: over(c)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore(); return [(x + s * hx, y + s * hy) for hx, hy in hands]


def coalman(c, x, y, s, t, mood="happy", look=(0.0, 0.0), ph=0.0, a=1.0, rot=0.0, squash=0.0, arms=None, legs=0.0, face=True, crack=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (1 + 0.45 * squash), s * (1 - 0.70 * squash))
    if a < 1: c.push_group()
    K = COALC
    if legs > 0: [limb2(c, sd * 40, 96, sd * 0.10, sd * 0.02, 50, 44, 15, K[0]) and ell(c, 40 * sd + 14 * sd, 196, 26, 13, K[0]) for sd in (-1, 1)]
    if arms: [limb2(c, sd * 104, 10, a1, a2, 58, 54, 15, K[0], (0.92, 0.92, 0.96)) for sd, a1, a2 in ((-1, arms[0], arms[1]), (1, arms[2], arms[3]))]
    out = [(-132, -28), (-104, -104), (-30, -136), (58, -122), (124, -70), (140, 20), (104, 96), (28, 126), (-62, 118), (-124, 62)]; line(c, out + [out[0]], 12, (0.05, 0.05, 0.08)); poly(c, out, K[1]); poly(c, [(-104, -104), (-30, -136), (-14, -62), (-72, -34)], K[3]); poly(c, [(-30, -136), (58, -122), (40, -58), (-14, -62)], K[2]); poly(c, [(58, -122), (124, -70), (96, -10), (40, -58)], K[1])
    poly(c, [(-132, -28), (-104, -104), (-72, -34), (-94, 30)], K[2]); poly(c, [(-124, 62), (-94, 30), (-50, 72), (-62, 118)], K[0]); poly(c, [(104, 96), (140, 20), (96, -10), (74, 64)], K[0]); poly(c, [(-62, 118), (-50, 72), (74, 64), (104, 96), (28, 126)], (0.08, 0.08, 0.11)); poly(c, [(-92, -92), (-40, -116), (-34, -98), (-78, -74)], WHITE, 0.30)
    if crack > 0: [line(c, p, 7 * crack, (0.03, 0.03, 0.05)) for p in ([(-20, -130), (4, -84), (-16, -46), (10, -8)], [(134, 0), (92, 14), (70, 52)], [(-126, 20), (-84, 26), (-62, 66), (-30, 80)])]
    if face: gface(c, t, mood, look, ph, y=-14, gap=36, r=20, lid=K[2], ink=(0.96, 0.96, 0.98) if mood in ("asleep", "dead", "squint", "strain") else (0.02, 0.02, 0.04), mouth=(0.86, 0.24, 0.30), cheeks=False)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def hazard(c, x, y, w, h, off=0.0, n=60):
    c.save(); c.rectangle(x, y, w, h); c.clip(); rect(c, x, y, w, h, (1.0, 0.78, 0.12)); [poly(c, [(x + k * n * 2 - h + off, y + h), (x + k * n * 2 + n - h + off, y + h), (x + k * n * 2 + n + off, y), (x + k * n * 2 + off, y)], (0.10, 0.10, 0.13)) for k in range(int(w / n / 2) + 3)]; c.restore()


def pressrig(c, t, y, load=0.0, top=372, base=1368):
    """A hydraulic press. y = the underside of the plate."""
    S1_, S2_, S3_ = (0.62, 0.67, 0.76), (0.40, 0.45, 0.56), (0.86, 0.89, 0.95)
    for x in (92, 900): c.set_source(lgrad(c, x, 0, x + 92, 0, S3_, S2_)); c.rectangle(x, top + 40, 92, base - top); c.fill(); rect(c, x + 16, top + 40, 12, base - top, WHITE, 0.5); [ell(c, x + 46, top + 210 + 180 * k, 13, 13, S2_) for k in range(5)]
    c.set_source(lgrad(c, 400, 0, 680, 0, S3_, S2_)); c.rectangle(400, top + 160, 280, 190); c.fill(); rect(c, 388, top + 330, 304, 34, S2_); c.set_source(lgrad(c, 462, 0, 618, 0, WHITE, S1_)); c.rectangle(462, top + 362, 156, max(0, y - 90 - top - 362)); c.fill(); rect(c, 480, top + 362, 14, max(0, y - 90 - top - 362), WHITE, 0.8)
    rr(c, 208, y - 98, 664, 98, 14, mix(S2_, INK, 0.25)); rr(c, 216, y - 94, 648, 84, 12, S1_); hazard(c, 230, y - 40, 620, 26, 0)
    rr(c, 40, base, 1000, 120, 16, mix(S2_, INK, 0.25)); rr(c, 48, base + 4, 984, 104, 14, S1_); rect(c, 60, base + 12, 960, 12, WHITE, 0.5); hazard(c, 70, base + 62, 940, 34, 0); [rr(c, x, base + 112, 150, 520, 10, S2_) for x in (110, 820)]


def cloudpuff(c, x, y, r, col, a, n=9, seed=1, u=0.0):
    R = random.Random(seed)
    for k in range(n): an = R.uniform(0, TAU); q = r * R.uniform(0.3, 1.0) * (0.4 + u); ell(c, x + math.cos(an) * q * 1.3, y + math.sin(an) * q * 0.62, r * R.uniform(0.24, 0.46) * (0.6 + 0.6 * u), r * R.uniform(0.22, 0.40) * (0.6 + 0.6 * u), mix(col, WHITE, R.uniform(0, 0.22)), a)


def mantletile(q, w, h, seed=3, n=230):
    """Deep rock: pea-green olivine, dark green pyroxene, red garnets."""
    rect(q, 0, 0, w, h, (0.34, 0.42, 0.16)); R = random.Random(seed); cols = [(0.56, 0.68, 0.24), (0.64, 0.74, 0.30), (0.46, 0.58, 0.20), (0.40, 0.54, 0.24), (0.22, 0.36, 0.20), (0.70, 0.78, 0.38)]
    cell = 150; J = lambda i, j: (i * cell + random.Random(i * 7919 + j * 104729 + seed).uniform(-0.38, 0.38) * cell, j * cell + random.Random(i * 6151 + j * 3571 + seed + 9).uniform(-0.38, 0.38) * cell)
    for j in range(-1, int(h / cell) + 2):
        for i in range(-1, int(w / cell) + 2):
            P = [J(i, j), J(i + 1, j), J(i + 1, j + 1), J(i, j + 1)]; col = cols[R.randrange(len(cols))]; m = (sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4); poly(q, P, col); poly(q, [P[0], P[1], m], mix(col, WHITE, 0.20)); poly(q, [P[2], P[3], m], mix(col, INK, 0.16)); line(q, P + [P[0]], 5, mix(col, INK, 0.45), 0.7)
    for k in range(int(w * h / 90000)): x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(24, 48); P = [(x + r * math.cos(a_ * TAU / 7 + k), y + r * math.sin(a_ * TAU / 7 + k)) for a_ in range(7)]; poly(q, P, (0.62, 0.08, 0.16)); poly(q, [P[0], P[1], P[2], (x, y)], (0.92, 0.30, 0.34)); poly(q, [P[2], P[3], (x, y)], (0.80, 0.18, 0.24)); line(q, P + [P[0]], 5, (0.36, 0.03, 0.08))


def heatglow(c, t, a=0.5, y0=1100):
    g = cairo.LinearGradient(0, y0, 0, H + 60); g.add_color_stop_rgba(0, 1.0, 0.44, 0.08, 0.0); g.add_color_stop_rgba(1, 1.0, 0.40, 0.06, a * (0.88 + 0.12 * math.sin(t * 3))); c.set_source(g); c.paint(); g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0.10, 0.04, 0.02, 0.55 * min(1, a * 1.6)); g.add_color_stop_rgba(1, 0.10, 0.04, 0.02, 0.0); c.set_source(g); c.paint()


def pod(c, x, y, s, t, depth=None, mood="happy", squash=0.0, sweat=0.0, drill=True, lampon=1.0):
    """The deep-diving pod: a round window, a drill underneath, a depth display."""
    c.save(); c.translate(x, y); c.scale(s * (1 + 0.22 * squash), s * (1 - 0.24 * squash)); Y1, Y2, Y3 = (1.0, 0.76, 0.16), (0.86, 0.54, 0.08), (1.0, 0.90, 0.52)
    if lampon > 0: poly(c, [(-60, 240), (60, 240), (260, 700), (-260, 700)], (1.0, 0.96, 0.70), 0.16 * lampon)
    if drill:
        a = t * 11; poly(c, [(-92, 210), (92, 210), (0, 392)], (0.46, 0.50, 0.60)); [poly(c, [(-92 + 15.3 * k + 4, 210 + 30 * k), (92 - 15.3 * k - 4, 226 + 30 * k + 8 * math.sin(a + k)), (92 - 15.3 * k - 10, 240 + 30 * k), (-92 + 15.3 * k + 10, 224 + 30 * k)], (0.82, 0.86, 0.93)) for k in range(6)]
    rr(c, -214, -190, 58, 330, 26, Y2); rr(c, 156, -190, 58, 330, 26, Y2); rr(c, -176, -246, 352, 466, 120, Y2); rr(c, -168, -240, 330, 450, 112, Y1); rr(c, -140, -222, 60, 380, 30, Y3, 0.8); rr(c, -90, -290, 180, 56, 20, (0.46, 0.50, 0.60)); [ell(c, sd * 128, q, 9, 9, Y2) for sd in (-1, 1) for q in (-170, 130)]
    ell(c, 0, -48, 134, 134, (0.42, 0.46, 0.56)); ell(c, 0, -48, 116, 116, (0.14, 0.34, 0.48)); c.save(); c.new_path(); c.arc(0, -48, 112, 0, TAU); c.clip(); rect(c, -130, -180, 260, 260, (0.20, 0.44, 0.58)); guy(c, -4, 300, 0.80, t, mood=mood, armF=1.0, elbF=1.1, armB=-0.6, scarf=True); c.restore(); c.new_path(); c.arc(0, -48, 96, math.pi * 1.08, math.pi * 1.42); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.5); c.stroke()
    if depth is not None: rr(c, -128, 112, 256, 78, 14, (0.10, 0.12, 0.16)); txt(c, depth, 0, 152, 50, (0.36, 1.0, 0.62))
    if sweat > 0: [ell(c, sd * (170 + 20 * v), -200 + 150 * v, 9, 14, (0.62, 0.88, 1.0), sweat * (1 - v)) for sd, v in ((-1, (t * 1.3) % 1), (1, (t * 1.3 + 0.5) % 1))]
    c.restore()


def pencilman(c, x, y, s, t, rot=0.0, mood="happy", look=(0.0, 0.0), face=True, arms=None, L_=420, a=1.0, ph=0.0):
    """A pencil standing on its point: x, y = the tip."""
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); YL, YD, YW = (1.0, 0.78, 0.16), (0.88, 0.58, 0.08), (1.0, 0.90, 0.50)
    if arms: [limb2(c, sd * 66, -L_ * 0.52, a1, a2, 62, 56, 15, INK, WHITE) for sd, a1, a2 in ((-1, arms[0], arms[1]), (1, arms[2], arms[3]))]
    poly(c, [(-66, -140), (66, -140), (0, 0)], (0.96, 0.80, 0.58)); poly(c, [(20, -140), (66, -140), (0, 0)], (0.86, 0.66, 0.44)); poly(c, [(-22, -46), (22, -46), (0, 0)], (0.22, 0.23, 0.28)); poly(c, [(-22, -46), (-8, -46), (-2, -8)], (0.50, 0.52, 0.58)); rect(c, -66, -L_, 132, L_ - 138, YL); rect(c, -66, -L_, 34, L_ - 138, YW); rect(c, 32, -L_, 34, L_ - 138, YD)
    [c.new_path() or c.arc(-44 + 44 * k, -140, 22, math.pi, TAU) or c.set_source_rgb(*(0.96, 0.80, 0.58)) or c.fill() for k in range(3)]; rect(c, -70, -L_ - 46, 140, 48, (0.74, 0.78, 0.86)); [rect(c, -70, -L_ - 40 + 15 * k, 140, 5, (0.52, 0.57, 0.66)) for k in range(3)]; rr(c, -64, -L_ - 116, 128, 74, 26, (0.98, 0.52, 0.60))
    if face: c.save(); c.translate(0, -L_ * 0.72); gface(c, t, mood, look, ph, y=0, gap=30, r=18, lid=YL); c.restore()
    c.restore()


# ---- real crystal structures, turned in three dimensions
def _lattices():
    """72 atoms twice over: an eight-sided chip of real diamond lattice, and four real honeycomb sheets of graphite."""
    fcc = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]; pts = []
    for cx_ in range(-3, 3):
        for cy_ in range(-3, 3):
            for cz_ in range(-3, 3):
                for f in fcc: q = (cx_ + f[0] - .125, cy_ + f[1] - .125, cz_ + f[2] - .125); pts += [q, (q[0] + .25, q[1] + .25, q[2] + .25)]
    pts.sort(key=lambda p: (round(abs(p[0]) + abs(p[1]) + abs(p[2]), 4), p)); dia = [(p[0] * 0.98, p[1] * 0.98, p[2] * 0.98) for p in pts[:72]]
    gra = []; b = 0.42
    for l in range(4):
        sh = []
        for i in range(3):
            for j in range(3): x0, z0 = 1.7320508 * b * (i + (j % 2) / 2), 1.5 * b * j; sh += [(x0, z0), (x0, z0 + b)]
        mx, mz = sum(p[0] for p in sh) / 18, sum(p[1] for p in sh) / 18; gra += [(p[0] - mx + 0.12 * (l % 2), (l - 1.5) * 0.62, p[1] - mz) for p in sh]
    dia.sort(key=lambda p: (round(p[1], 3), p[0], p[2])); gra.sort(key=lambda p: (round(p[1], 3), p[0], p[2])); return dia, gra


DIA, GRA = _lattices()


def _bonds(P, dmax): return [(i, j) for i in range(len(P)) for j in range(i + 1, len(P)) if sum((P[i][k] - P[j][k]) ** 2 for k in range(3)) < dmax ** 2]


BDIA, BGRA = _bonds(DIA, 0.44), _bonds(GRA, 0.44)


def atoms(c, x, y, R_, t, u, ang, tilt=0.42, col=(0.30, 0.78, 1.0), press=0.0, a=1.0):
    """64 carbon atoms: u = 0 four loose sheets (pencil lead), u = 1 one locked block (diamond)."""
    ca, sa, ct, st_ = math.cos(ang), math.sin(ang), math.cos(tilt), math.sin(tilt); Q = []
    for k, (d, g) in enumerate(zip(DIA, GRA)):
        X, Y, Z = (lerp(g[j], d[j], u) for j in range(3)); Y *= 1 - 0.16 * press; j_ = (1 - u) * 0.02; X += j_ * math.sin(t * 5 + k); X, Z = X * ca + Z * sa, -X * sa + Z * ca; Y, Z = Y * ct - Z * st_, Y * st_ + Z * ct; f = 1 / (1 + 0.16 * (Z + 1)); Q.append((x + X * R_ * f, y + Y * R_ * f, Z, f))
    if a < 1: c.push_group()
    for B_, al in ((BGRA, clamp(1 - u * 5)), (BDIA, clamp((u - 0.80) / 0.20))):
        if al > 0.03: [line(c, [Q[i][:2], Q[j][:2]], 15 * Q[i][3] * (R_ / 420), mix((0.62, 0.68, 0.80), WHITE, 0.4 - 0.2 * Q[i][2]), 0.85 * al) for i, j in sorted(B_, key=lambda p: -(Q[p[0]][2] + Q[p[1]][2]))]
    cc = mix((0.46, 0.49, 0.58), col, u)
    for X, Y, Z, f in sorted(Q, key=lambda p: -p[2]): r = 32 * f * (R_ / 420); k = clamp(0.5 - 0.35 * Z); ell(c, X, Y, r * 1.12, r * 1.12, mix(cc, INK, 0.62)); ell(c, X, Y, r, r, mix(mix(cc, INK, 0.40), cc, k)); ell(c, X - r * 0.32, Y - r * 0.34, r * 0.34, r * 0.28, WHITE, 0.35 + 0.55 * k)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


# ---- magma, eruption, dinosaurs' cinema, bones
MG1, MG2, MG3 = (1.0, 0.72, 0.20), (0.98, 0.42, 0.08), (0.80, 0.16, 0.06)


def magmacol(c, x, w, y0, y1, t, v=900.0, seed=1, foam=1.0):
    """A pipe full of fizzy magma: y0 = the foaming head, y1 = the bottom of the picture."""
    if y1 <= y0: return
    e = lambda y, sd: x + sd * (w / 2 + 14 * math.sin(y * 0.012 + sd + t * 3) + 9 * math.sin(y * 0.03 + t * 5)); ys = [y0 + (y1 - y0) * k / 16 for k in range(17)]
    c.new_path(); c.move_to(e(ys[0], -1), ys[0]); [c.line_to(e(y, -1), y) for y in ys[1:]]; [c.line_to(e(y, 1), y) for y in ys[::-1]]; c.close_path(); c.set_source(lgrad(c, x - w / 2, 0, x + w / 2, 0, MG2, MG3)); c.fill_preserve(); c.save(); c.clip(); glow(c, x, (y0 + y1) / 2, w * 1.1, MG1, 0.55)
    R = random.Random(seed)
    for k in range(int(26 + (y1 - y0) / 26)): px = x + R.uniform(-0.46, 0.46) * w; py = y1 - ((R.uniform(0, 1) * (y1 - y0 + 200) + t * v * R.uniform(0.8, 1.3)) % (y1 - y0 + 200)); r = R.uniform(7, 27); ell(c, px + 8 * math.sin(t * 5 + k), py, r, r, (1.0, 0.94, 0.62), 0.80); ell(c, px + 8 * math.sin(t * 5 + k) - r * 0.3, py - r * 0.34, r * 0.32, r * 0.24, WHITE)
    c.restore(); line(c, [(e(y, -1), y) for y in ys], 10, (1.0, 0.86, 0.42), 0.85); line(c, [(e(y, 1), y) for y in ys], 10, (1.0, 0.62, 0.20), 0.85)
    if foam > 0:
        for k in range(15): px = x + (k / 14 - 0.5) * w * 1.12; r = (34 + 24 * R.random()) * (1 + 0.14 * math.sin(t * 9 + k * 1.7)) * foam; py = y0 - 6 + 16 * math.sin(t * 7 + k); ell(c, px, py + 7, r, r * 0.95, (0.96, 0.50, 0.14)); ell(c, px, py, r, r * 0.95, (1.0, 0.90, 0.58)); ell(c, px - r * 0.3, py - r * 0.34, r * 0.28, r * 0.2, WHITE, 0.9)
        for k in range(8): v_ = (t * 1.5 + k / 8) % 1; ell(c, x + (k / 7 - 0.5) * w * 1.1 + 40 * math.sin(k * 3.0) * v_, y0 - 40 - 190 * v_ + 130 * v_ * v_, 15 * (1 - 0.5 * v_), 15 * (1 - 0.5 * v_), (1.0, 0.92, 0.60), 0.9 * (1 - v_))


def eruptfx(c, x, y, lt, t, s=1.0):
    """Rock, fire and diamonds leaving the ground."""
    if lt <= 0: return
    R = random.Random(9); g_ = ease(lt / 0.9); glow(c, x, y - 260 * s, 760 * s * g_, (1.0, 0.56, 0.16), 0.75)
    for k in range(46):
        v = (R.random() + lt * R.uniform(0.35, 0.75)) % 1; v = v if lt > 1.2 else min(v, lt * 1.6); h = 1250 * s * v * g_; r = (46 + 170 * v) * s * R.uniform(0.7, 1.2); ell(c, x + R.uniform(-1, 1) * (40 + 250 * v ** 1.4) * s + 14 * math.sin(t * 2 + k), y - h, r, r * 0.86, mix(mix(MG1, MG2, clamp(v * 3)), (0.24, 0.17, 0.20), clamp(v * 2.4 - 0.35)), 0.88 * min(1, 5 * (1 - v)))
    poly(c, [(x - 92 * s, y + 20), (x - 56 * s, y - 520 * s * g_), (x + 56 * s, y - 520 * s * g_), (x + 92 * s, y + 20)], MG2, 0.85); poly(c, [(x - 44 * s, y + 20), (x - 22 * s, y - 600 * s * g_), (x + 22 * s, y - 600 * s * g_), (x + 44 * s, y + 20)], (1.0, 0.92, 0.56), 0.95)
    for k in range(40):
        t0_ = R.uniform(0, 2.4) if k > 18 else 0.0; v = lt - t0_
        if v < 0: continue
        an = -math.pi / 2 + R.uniform(-0.85, 0.85); sp = R.uniform(700, 1700) * s; X = x + math.cos(an) * sp * v; Y = y + math.sin(an) * sp * v + 900 * s * v * v
        if Y > y + 60: continue
        q = R.uniform(12, 34) * s
        if k % 4 == 0: gem(c, X, Y, 0.20 * s * R.uniform(0.8, 1.5), t, face=False, rot=v * 5 + k); sparkle(c, X, Y - 10, 34 * s * abs(math.sin(t * 7 + k)))
        else: c.save(); c.translate(X, Y); c.rotate(v * 6 + k); poly(c, [(-q, 0), (-q * 0.3, -q), (q, -q * 0.4), (q * 0.5, q)], (0.24, 0.20, 0.24)); poly(c, [(-q, 0), (-q * 0.3, -q), (0, 0)], (0.98, 0.52, 0.18)); c.restore()


def chair(c, x, y, s, col=(0.62, 0.38, 0.22)):
    c.save(); c.translate(x, y); SS(c, s); [rr(c, px, -330, 26, 330, 8, mix(col, INK, 0.2 if px in (-120, 74) else 0)) for px in (-120, 74, -150, 104)]; rr(c, -170, -350, 320, 44, 14, col); [rr(c, px, -680, 30, 350, 10, col) for px in (-158, 108)]; [rr(c, -150, -660 + 96 * k, 280, 40, 12, mix(col, WHITE, 0.12)) for k in range(3)]; c.restore()


def popcorn(c, x, y, s, t):
    c.save(); c.translate(x, y); SS(c, s); [ell(c, -50 + 25 * k, -66 - 12 * abs(math.sin(k * 2.2 + t)), 22, 20, (1.0, 0.95, 0.74)) or ell(c, -46 + 25 * k, -70 - 12 * abs(math.sin(k * 2.2 + t)), 9, 8, (0.98, 0.80, 0.36)) for k in range(5)]; poly(c, [(-66, -62), (66, -62), (48, 70), (-48, 70)], WHITE); [poly(c, [(-66 + 38 * k, -62), (-47 + 38 * k, -62), (-34 + 27.5 * k, 70), (-48 + 27.5 * k, 70)], (0.90, 0.20, 0.22)) for k in range(4)]; c.restore()


def bone(c, x0, y0, x1, y1, w, col=(0.96, 0.94, 0.86)):
    line(c, [(x0, y0), (x1, y1)], w, col); an = math.atan2(y1 - y0, x1 - x0) + math.pi / 2
    for X, Y in ((x0, y0), (x1, y1)): [ell(c, X + math.cos(an) * w * 0.42 * sd, Y + math.sin(an) * w * 0.42 * sd, w * 0.62, w * 0.62, col) for sd in (-1, 1)]


def skelcap(c, x, y, s, t, armF=0.2, elbF=0.0, armB=-0.2, elbB=0.0, hold=None, sit=True):
    """Red Cap, a very long time later. Same rig as guy()."""
    B1, B2 = (0.96, 0.94, 0.86), (0.72, 0.69, 0.60); c.save(); c.translate(x, y); SS(c, s); hipy = -150 + (80 if sit else 0)
    for sd in (-1, 1):
        if sit: kx, ky = sd * 14 + 78, hipy + 8; bone(c, sd * 14, hipy, kx, ky, 15, mix(B1, B2, 0.3 if sd < 0 else 0)); bone(c, kx, ky, kx + 10, hipy + 76, 14, mix(B1, B2, 0.3 if sd < 0 else 0)); rr(c, kx - 8, hipy + 70, 54, 18, 9, B1)
    c.translate(0, hipy)
    def arm(a, e, hold_=None, sh=0.0): ex, ey = math.sin(a) * 80, -165 + math.cos(a) * 80; hx, hy = ex + math.sin(a + e) * 72, ey + math.cos(a + e) * 72; bone(c, 0, -165, ex, ey, 14, mix(B1, B2, sh)); bone(c, ex, ey, hx, hy, 13, mix(B1, B2, sh)); [line(c, [(hx, hy), (hx + math.sin(a + e + q) * 22, hy + math.cos(a + e + q) * 22)], 6, mix(B1, B2, sh)) for q in (-0.6, -0.2, 0.2, 0.6)]; (hold_(c, hx, hy) if hold_ else None)
    arm(armB, elbB, None, 0.35); line(c, [(0, -196), (0, -4)], 20, B2); [ell(c, 0, -186 + 26 * k, 13, 9, B1) for k in range(8)]
    for k in range(5): w = [50, 60, 62, 56, 42][k]; [scurve(c, [(0, -172 + 26 * k), (sd * w, -166 + 26 * k), (sd * w * 0.82, -146 + 26 * k)], 11, B1) for sd in (-1, 1)]
    ell(c, 0, -6, 48, 26, B1); ell(c, -18, -6, 13, 10, B2); ell(c, 18, -6, 13, 10, B2); rr(c, -55, -205, 110, 30, 14, mix(SCARF, (0.5, 0.4, 0.4), 0.35)); arm(armF, elbF, hold); c.save(); c.translate(6, -270 + 2 * math.sin(t * 2)); ell(c, 0, 0, 72, 74, B1); rr(c, -40, 40, 92, 52, 18, B1); [ell(c, q, 12, 19, 22, (0.16, 0.12, 0.14)) or ell(c, q + 4, 8, 5, 6, (1.0, 0.95, 0.7), 0.9) for q in (-10, 42)]; poly(c, [(12, 34), (24, 34), (18, 46)], (0.16, 0.12, 0.14)); rect(c, -26, 60, 72, 5, (0.30, 0.26, 0.26)); [rect(c, -24 + 14 * k, 52, 4, 22, (0.30, 0.26, 0.26)) for k in range(6)]
    c.new_path(); c.arc(0, -10, 74, math.pi, TAU); c.close_path(); c.set_source_rgb(*CAP); c.fill(); rr(c, -76, -24, 152, 22, 11, CAP2); rr(c, 40, -26, 70, 18, 9, CAP2); c.restore(); c.restore()


def snail(c, x, y, s, t):
    c.save(); c.translate(x, y); SS(c, s); st_ = 1 + 0.06 * math.sin(t * 3); blob(c, [(-90 * st_, 0), (-60, -22), (0, -26), (70, -30), (104, -64), (128, -58), (130, -20), (110, 0)], (0.86, 0.72, 0.48)); [line(c, [(112, -58), (112 + q, -98 + 4 * math.sin(t * 3 + q))], 6, (0.86, 0.72, 0.48)) or ell(c, 112 + q, -100 + 4 * math.sin(t * 3 + q), 9, 9, WHITE) or ell(c, 114 + q, -100 + 4 * math.sin(t * 3 + q), 4.5, 4.5, INK) for q in (-6, 16)]
    ell(c, 0, -62, 60, 56, (0.60, 0.32, 0.22)); ell(c, 0, -62, 51, 47, (0.80, 0.48, 0.30)); c.new_path(); [c.line_to(0 + (6 + 5.6 * k * 0.5) * math.cos(k * 0.55), -62 + (6 + 5.2 * k * 0.5) * math.sin(k * 0.55)) for k in range(16)]; c.set_line_width(7); c.set_source_rgb(0.60, 0.32, 0.22); c.stroke(); c.new_path(); c.arc(112, -30, 9, 0.2, 2.4); c.set_line_width(4); c.set_source_rgb(*INK); c.stroke(); c.restore()


def bunny(c, x, y, s, t, mood="happy", face=1):
    F1, F2 = (0.90, 0.86, 0.82), (0.74, 0.68, 0.64); c.save(); c.translate(x, y); c.scale(s * face, s); ell(c, -96, -52, 28, 26, WHITE); ell(c, -20, -66, 88, 70, F2); ell(c, -16, -72, 80, 62, F1); ell(c, 60, -8, 34, 14, F1); ell(c, -36, -8, 48, 16, F1)
    for q, r_ in ((36, -0.24), (66, 0.10)): c.save(); c.translate(q, -166); c.rotate(r_ + 0.05 * math.sin(t * 3 + q)); ell(c, 0, -56, 19, 66, F1); ell(c, 0, -54, 9, 48, (1.0, 0.70, 0.74)); c.restore()
    ell(c, 56, -138, 52, 48, F1); c.save(); c.translate(68, -142); c.scale(0.80, 0.80); gface(c, t, mood, (0.2, 0.8), 0.7, y=0, gap=24, r=16, lid=F1); c.restore(); ell(c, 70, -126, 8, 6, (0.98, 0.52, 0.60)); c.restore()
