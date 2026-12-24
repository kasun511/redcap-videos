# ------------------------------------------------------------------ scenes: WHAT IF THE ROCK HAD MISSED
SC = [("rock", 0.0), ("push", 2.36), ("zone", T0(1) - 0.12), ("herd", T0(2) - 0.12), ("arctic", T0(3) - 0.12),
      ("today", T0(4) - 0.12), ("burrow", T0(5) - 0.12), ("grow", T0(6) - 0.12), ("gone", T0(7) - 0.12),
      ("heir", T0(8) - 0.12), ("person", 45.24), ("crow", T0(9) - 0.12), ("branch", T0(10) - 0.12),
      ("flock", T0(11) - 0.12), ("dinner", 61.20)]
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


# ================================================================== 0  THE LAST SKY   (setup A: from the ground, looking up)
def s_rock(c, t, lt, d):
    u = clamp(lt / d); sx, sy = shake(t, 0.35 + 0.75 * u)
    vgrad(c, 0, H, (0.17, 0.05, 0.20), (1.0, 0.50, 0.18)); glow(c, 640, 760, 980, (1.0, 0.42, 0.10), 0.62)
    for k in range(5): cloudp(c, 60 + k * 270 + 20 * math.sin(t + k), 470 + 170 * (k % 3), 1.15, (0.66, 0.20, 0.20), 0.42, k + 4)
    c.save(); cam(c, 540 + sx, lerp(1010, 950, eio(u)) + sy, lerp(1.0, 1.13, eio(u)), 0.012 * math.sin(t * 3))
    hills(c, 1300, (0.42, 0.13, 0.17), 5, 60); poly(c, [(-260, 1420), (-20, 1010), (70, 1010), (320, 1420)], (0.34, 0.10, 0.16)); poly(c, [(-20, 1010), (70, 1010), (48, 1052), (24, 1030), (0, 1056)], (1.0, 0.60, 0.20))
    asteroid(c, lerp(790, 690, u), lerp(560, 660, u), lerp(165, 236, ease(u)), t, 1.0, an=2.25, spin=t * 0.5)
    hills(c, 1420, (0.27, 0.08, 0.14), 8, 44)
    sauropod(c, 940, 1475, 0.32, t, face=-1, neck=0.9, col=(0.22, 0.07, 0.13), belly=(0.36, 0.11, 0.14), pat=None)
    rect(c, -600, 1530, 2400, 900, (0.19, 0.07, 0.11)); glow(c, 640, 1540, 520, (1.0, 0.45, 0.12), 0.30)
    tyranno(c, 300, 1690, 0.86, t, jaw=0.30 + 0.12 * math.sin(t * 5), col=(0.40, 0.20, 0.18), belly=(0.92, 0.50, 0.28), pat=(0.18, 0.07, 0.10), head=-0.40, look=(0.30, -0.25), tilt=0.5)
    c.restore(); fore(c, t * 1.6, (0.16, 0.07, 0.10), dx=-20 * lt); motes(c, t, 46, (1.0, 0.72, 0.30), 3, vy=-150, vx=-60, r=(2, 7), a=0.9); vignette(c, 0.42)


# ================================================================== 1  THE SHOVE   (setup B: space)
def astro(c, x, y, s, t, rot=0.0, face=1, armF=0.25, armB=-0.25, mood="calm", jet=0.0, reach=300, kick=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); hy = -420
    if jet > 0:
        for sx in (-104, -72): f = 60 + 26 * math.sin(t * 40 + sx); blob(c, [(sx - 13, -214), (sx + 13, -214), (sx + 8, -214 + f), (sx, -190 + f * 1.4), (sx - 8, -214 + f)], (0.55, 0.85, 1.0), 0.9 * jet)
    rr(c, -128, -372, 78, 164, 24, (0.80, 0.83, 0.88)); rr(c, -116, -352, 54, 40, 10, (0.52, 0.57, 0.66))
    for sx in (-1, 1): bigarm(c, sx * 46, -318, sx * 62, -318 - reach)
    guy(c, 0, 0, 1.0, t, face=face, armF=armF, armB=armB, elbF=0.0, elbB=0.0, walk=kick, phase=1.2 - t * 6.5, mood=mood, jacket=(0.90, 0.92, 0.96), pants=(0.78, 0.81, 0.88), scarf=False, arms=False)
    ell(c, 6, hy, 122, 124, (0.65, 0.88, 1.0), 0.20); c.new_path(); c.arc(6, hy, 122, 0, TAU); c.set_line_width(9); c.set_source_rgba(0.92, 0.96, 1.0, 0.95); c.stroke()
    c.new_path(); c.arc(6, hy, 98, 3.5, 4.4); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.65); c.stroke(); rr(c, -58, hy + 104, 128, 28, 14, (0.70, 0.74, 0.82)); c.restore()


def s_push(c, t, lt, d):
    """The rock is on its way to Earth; Red Cap gets under it and shoves."""
    HIT = 0.58; u = clamp(lt / d); cosmos(c, t, -60 * lt); k = clamp((lt - HIT) / (d - HIT)); hit = 1 - clamp((lt - HIT) / 0.35) if lt > HIT else 0
    c.save(); cam(c, *keys(lt, [(0, 500, 1000, 0.98, -0.03), (HIT, 530, 1040, 1.10, 0.0), (d, 640, 960, 0.94, 0.05)]))
    if hit > 0: c.translate(*shake(t, 1.4 * hit))
    globe(c, 930, 1740, 600, t, -96 + lt * 4, 22, None)
    x0, y0, xh, yh = 150, 480, 520, 850; ang = math.atan2(yh - y0, xh - x0)
    if lt < HIT: q = lt / HIT; ax, ay = lerp(x0, xh, q), lerp(y0, yh, q); an = ang
    else: ax, ay = xh + 480 * ease(k), yh - 330 * math.sin(k * 1.5); an = lerp(ang, -0.55, clamp(k * 3))
    for j in range(17):                                                                 # where it was going, then where it goes
        q = j / 16
        if lt < HIT + 0.12: px, py, cc = lerp(xh - 40, 850, q), lerp(yh + 60, 1290, q), (1.0, 0.32, 0.25)
        else: kk = q * 1.35; px, py, cc = xh + 480 * ease(kk) + 380 * max(0, kk - 0.8), yh - 330 * math.sin(min(kk, 1.05) * 1.5) - 90 * max(0, kk - 1.05), (0.45, 0.95, 0.55)
        ell(c, px, py, 9, 9, cc, 0.85 * clamp((lt - 0.05) * 6 - q * 2 if lt < HIT + 0.12 else (lt - HIT - 0.12) * 7 - q * 3))
    asteroid(c, ax, ay, 178 * (1 - 0.62 * eio(k)), t, lerp(0.75, 0.30, clamp(k * 2.2)), an, spin=lt * 1.4 + 3.2 * k)
    rec = ease(clamp((lt - HIT) / 0.9)); st = clamp((HIT - lt) / 0.5)
    astro(c, 530 - 22 * st, 1640 + 46 * st + 60 * rec, 0.98, t, rot=-0.05 + 0.10 * rec, mood="worried" if k < 0.25 else "happy", jet=1 - k, reach=310 - 40 * st - 50 * rec, kick=0.55 + 0.25 * math.sin(t * 5))
    if hit > 0:
        for j in range(12): an_ = j * TAU / 12 + 0.2; line(c, [(530 + math.cos(an_) * 130, 1026 + math.sin(an_) * 90), (530 + math.cos(an_) * (220 + 90 * (1 - hit)), 1026 + math.sin(an_) * (170 + 70 * (1 - hit)))], 13 * hit, (1, 0.95, 0.70), hit)
    dust(c, 530, 1040, 170, clamp((lt - HIT) / 0.9), (0.62, 0.55, 0.52), 14, 6); c.restore(); vignette(c, 0.30)


# ================================================================== 2  THE UNLUCKY 13%   (setup C: the whole planet)
def s_zone(c, t, lt, d):
    cosmos(c, t, 30 * lt); sw = eio(clamp((lt - 3.78) / 0.85)); lon0 = lerp(lerp(-62, -84, eio(lt / 3.6)), -158, sw); lat0 = lerp(17, 6, sw); R_ = 500
    c.save(); cam(c, *keys(lt, [(0, 540, 1080, 1.10, 0.05), (1.6, 520, 1030, 1.30, 0.02), (3.7, 540, 1010, 1.08, -0.02), (d, 540, 972, 1.0, 0.0)])); cx_, cy_ = 540, 1130
    spots = clamp((lt - 0.55) / 2.0) * 1.0; globe(c, cx_, cy_, R_, t, lon0, lat0, float(spots) if spots > 0.01 else None)
    def at(lo, la): p = _proj(np.array([lo]), np.array([la]), lon0, lat0); return cx_ + float(p[0][0]) * R_, cy_ + float(p[1][0]) * R_, float(p[2][0])
    x, y, z = at(-89.6, 21.3)
    if sw < 0.95 and z > 0.1: a = 1 - sw; crosshair(c, x, y, lerp(140, 66, ease(lt / 0.7)) * 1.06, t, (0.30, 0.02, 0.04), 0.8 * a * clamp(lt * 5)); crosshair(c, x, y, lerp(140, 66, ease(lt / 0.7)), t, WHITE, a * clamp(lt * 5)); glow(c, x, y, 110, (1, 0.5, 0.1), 0.35 * a * (0.6 + 0.4 * math.sin(t * 8)))
    x, y, z = at(-150, 2); f = clamp((lt - 4.10) / 0.55)                                        # the same rock, dropped in open ocean
    if 0 < f < 1: q = f * f; asteroid(c, lerp(x + 520, x, q), lerp(y - 760, y, q), lerp(62, 30, q), t, 1.0, an=2.15, spin=t)
    s_ = clamp((lt - 4.65) / 1.2)
    if s_ > 0:
        for j in range(3):
            v = clamp(s_ * 1.5 - j * 0.22)
            if 0 < v < 1: c.save(); c.translate(x, y); c.scale(1, 0.72); c.new_path(); c.arc(0, 0, 26 + 230 * ease(v), 0, TAU); c.restore(); c.set_line_width(12 * (1 - v) + 1); c.set_source_rgba(0.90, 0.98, 1.0, 0.85 * (1 - v)); c.stroke()
        for j in range(9): an = -math.pi / 2 + (j - 4) * 0.22; h_ = 120 * math.sin(math.pi * clamp(s_ * 1.6)); taper(c, x, y, x + math.cos(an) * h_, y + math.sin(an) * h_, 15 * (1 - s_), 5 * (1 - s_), (0.88, 0.97, 1.0), 0.9)
    for j, (off, fn) in enumerate(((0.50, 2), (-0.56, 0), (0.02, 1))):                          # and they simply carry on
        p = clamp((lt - 4.55 - j * 0.12) / 0.35)
        if p > 0:
            th = off - 0.10 + (lt - 4.5) * 0.075; hop = abs(math.sin(clamp((lt - 4.95 - j * 0.1) / 0.5) * math.pi)) * 26
            c.save(); c.translate(cx_ + math.sin(th) * (R_ + hop - 4), cy_ - math.cos(th) * (R_ + hop - 4)); c.rotate(th); k_ = back(p)
            (tricera if fn == 0 else tyranno if fn == 1 else sauropod)(c, 0, 0, (0.29, 0.27, 0.215)[fn] * k_, t, walk=1.0, **({"jaw": 0.55} if fn == 1 else {"neck": 0.9} if fn == 2 else {})); c.restore()
    c.restore(); a = clamp((lt - 1.75) / 0.4) * (1 - clamp((lt - 3.75) / 0.25)); chip(c, "ORANGE = OIL-RICH ROCK", (0.72, 0.30, 0.04), CHY - 70, a)


# ================================================================== 3  BONES, THEN THE LIVING THING   (setups D and E)
def badlands(c, t):
    vgrad(c, 0, H, (0.20, 0.62, 0.86), (1.0, 0.86, 0.62)); ell(c, 250, 520, 86, 86, (1, 0.97, 0.82), 0.95); glow(c, 250, 520, 420, (1, 0.95, 0.75), 0.6)
    for k in range(3): cloudp(c, (k * 520 + t * 12) % 1700 - 300, 640 + 90 * k, 0.8, WHITE, 0.75, k + 1)


def mesas(c):
    R = random.Random(2); rect(c, -2600, 1322, 6800, 1500, (0.90, 0.66, 0.44))
    for k in range(9):
        x = -1200 + k * 460 + R.uniform(-60, 60); w = R.uniform(300, 520); h = R.uniform(260, 520); y = 1330
        for j in range(7): f0, f1 = j / 7, (j + 1) / 7; ww0, ww1 = w * (1 - 0.32 * f0), w * (1 - 0.32 * f1); poly(c, [(x - ww0 / 2, y - h * f0), (x + ww0 / 2, y - h * f0), (x + ww1 / 2, y - h * f1), (x - ww1 / 2, y - h * f1)], [(0.72, 0.34, 0.24), (0.86, 0.52, 0.34), (0.94, 0.76, 0.56), (0.64, 0.30, 0.26)][(j + k) % 4])


def lushworld(c, t, big=True):
    hills(c, 1180, (0.42, 0.66, 0.58), 11, 90, -1600, 3200); hills(c, 1270, (0.30, 0.55, 0.42), 12, 70, -1600, 3200)
    for k in range(13): P_con(c, -1250 + k * 300 + 40 * (k % 3), 1350, 0.72 + 0.12 * (k % 3), 1 + k % 3, [(0.20, 0.44, 0.34), (0.26, 0.52, 0.33), (0.17, 0.39, 0.36)][k % 3])
    rect(c, -2400, 1330, 6200, 1700, (0.38, 0.62, 0.30)); hills(c, 1345, (0.38, 0.62, 0.30), 21, 26, -1600, 3200, 1400)


def s_herd(c, t, lt, d):
    live = clamp((lt - 3.62) / 0.62); sx, sy, ss = 520, 1500, 0.80
    K = keys(lt, [(0, 40, 1090, 1.20, 0.03), (1.9, 760, 1060, 1.10, 0.0), (3.5, 1235, 860, 1.16, -0.03), (4.55, 760, 1120, 0.62, 0.0), (d, 660, 1110, 0.565, 0.012)])
    if live < 1:
        badlands(c, t); c.save(); cam(c, K[0] * 0.35 + 540 * 0.65, K[1], 1.0 + 0.5 * (K[2] - 1.0)); mesas(c); c.restore(); c.save(); cam(c, *K)
        rect(c, -2600, 1330, 6800, 1900, (0.90, 0.66, 0.44)); hills(c, 1350, (0.90, 0.66, 0.44), 31, 22, -1800, 3400, 1500)
        for k in range(26): R = random.Random(k); ell(c, R.uniform(-900, 2300), R.uniform(1400, 1900), R.uniform(12, 46), R.uniform(8, 24), mix((0.78, 0.50, 0.34), INK, R.uniform(0, 0.2)))
        saurobones(c, sx, sy, ss, t, 1.0, neck=0.35)
        c.new_path(); c.move_to(-700, 1500); [c.line_to(-700 + j * 60, 1452 + 24 * math.sin(j * 1.1) + 14 * math.sin(j * 2.7)) for j in range(52)]; c.line_to(2500, 2700); c.line_to(-700, 2700); c.close_path(); c.set_source_rgb(0.84, 0.58, 0.38); c.fill()   # still half in the rock
        R = random.Random(5)
        for k in range(8): P_fern(c, -520 + k * 330, 1560 + 90 * (k % 3), 0.42 + 0.10 * (k % 2), 1 + k % 3, (0.52, 0.60, 0.40))
        for k in range(7): x = -300 + k * 290; line(c, [(x, 1590), (x, 1500)], 8, (0.93, 0.90, 0.82)); poly(c, [(x, 1500), (x + 44, 1514), (x, 1530)], [(0.90, 0.26, 0.22), (0.98, 0.80, 0.26)][k % 2])
        line(c, [(-300, 1520), (1440, 1520)], 4, WHITE, 0.75); line(c, [(-300, 1566), (1440, 1566)], 4, WHITE, 0.55)
        for k in range(30): x, y, q = R.uniform(-600, 2000), R.uniform(1640, 2300), R.uniform(20, 72); blob(c, [(x - q, y), (x - q * 0.6, y - q * 0.6), (x + q * 0.3, y - q * 0.75), (x + q, y - q * 0.1), (x + q * 0.8, y + q * 0.2), (x - q * 0.7, y + q * 0.2)], mix((0.72, 0.44, 0.30), INK, R.uniform(0, 0.22))); blob(c, [(x - q * 0.7, y - q * 0.3), (x - q * 0.3, y - q * 0.62), (x + q * 0.4, y - q * 0.66), (x + q * 0.1, y - q * 0.3)], (0.92, 0.66, 0.46), 0.6)
        for k in range(5): scurve(c, [(-700 + j * 330, 1700 + k * 120 + 22 * math.sin(j * 1.3 + k)) for j in range(9)], 7, (0.70, 0.45, 0.30), 0.55)
        rr(c, 1010, 1520, 150, 110, 12, (0.56, 0.36, 0.22)); [rect(c, 1010, 1540 + j * 32, 150, 8, (0.42, 0.26, 0.16)) for j in range(3)]
        guy(c, 1090, 1590, 0.86, t, face=-1, sit=1.0, armF=1.15 + 0.22 * math.sin(t * 11), elbF=0.35, armB=0.4, mood="happy", holdF=lambda q, hx, hy: (line(q, [(hx, hy), (hx + 44, hy - 26)], 13, (0.45, 0.28, 0.16)), poly(q, [(hx + 38, hy - 40), (hx + 78, hy - 62), (hx + 88, hy - 34), (hx + 50, hy - 14)], (0.95, 0.88, 0.70))))
        dust(c, 1010, 1450, 90, (t * 1.3) % 1.0, (0.92, 0.74, 0.54), 7, 4); c.restore()
    if live > 0:
        c.save()
        if live < 1:                                                                    # life opens outward from the skull
            hx = (sx + 1160 * ss - K[0]) * K[2] + W / 2; hy = (sy - 960 * ss - K[1]) * K[2] + H / 2; c.new_path(); c.arc(hx, hy, 40 + 2300 * ease(live) ** 1.5, 0, TAU); c.clip()
        cretsky(c, t); c.save(); cam(c, *K); lushworld(c, t)
        sauropod(c, 1560, 1430, 0.44, t, face=-1, walk=0.8, neck=0.8, ph=1.4, col=(0.52, 0.58, 0.44)); sauropod(c, -330, 1420, 0.36, t, face=1, walk=0.8, neck=0.6, ph=2.6, col=(0.50, 0.56, 0.50))
        sauropod(c, sx, sy, ss, t, walk=0.0, neck=0.35, chew=1.0)
        tyranno(c, 1390, 1930, 0.62, t, face=-1, walk=0.9, jaw=0.35 + 0.3 * math.sin(t * 3)); tricera(c, 90, 1980, 0.68, t, walk=0.7); tricera(c, -330, 2010, 0.42, t, walk=0.9, ph=1.0, col=(0.50, 0.54, 0.56))
        for k in range(11): P_fern(c, -620 + k * 260, 1700 + 130 * (k % 4), 0.62 + 0.14 * (k % 3), 1 + k % 3, (0.30, 0.56, 0.27))
        for k in range(5): flyer(c, 300 + k * 190 + (t * 90) % 500, 420 + 70 * math.sin(k * 2.1), 0.8, t, 1, (0.30, 0.26, 0.24), ph=k)
        c.restore(); fore(c, t, (0.16, 0.42, 0.22), dx=-K[0] * 0.25); c.restore()
        if live < 1:
            hx = (sx + 1160 * ss - K[0]) * K[2] + W / 2; hy = (sy - 960 * ss - K[1]) * K[2] + H / 2; c.new_path(); c.arc(hx, hy, 40 + 2300 * ease(live) ** 1.5, 0, TAU); c.set_line_width(20); c.set_source_rgba(1, 1, 0.9, 0.8 * (1 - live)); c.stroke()
    chip(c, "ALAMOSAURUS", (0.16, 0.42, 0.30), CHY - 70, clamp((lt - 4.55) / 0.35)); vignette(c, 0.22)


# ================================================================== 4  FOUR MONTHS OF NIGHT   (setup F, then a close-up)
def s_arctic(c, t, lt, d):
    vgrad(c, 0, H, (0.02, 0.05, 0.17), (0.12, 0.30, 0.46)); starfield(c, t, 0.9, 110, 5); aurora(c, t, 760, 0.8 + 0.6 * clamp((lt - 3.4) / 1.2))
    c.save(); cam(c, *keys(lt, [(0, 520, 960, 0.86, 0.02), (1.05, 540, 990, 0.90, 0.0), (2.35, 805, 1330, 1.62, -0.03), (3.55, 815, 1330, 1.76, -0.02), (d, 540, 960, 0.88, 0.02)]))
    hills(c, 1190, (0.20, 0.40, 0.58), 14, 110, -900, 2000); hills(c, 1290, (0.32, 0.54, 0.70), 15, 60, -900, 2000)
    for k in range(12): P_con(c, -420 + k * 180, 1400 + 12 * (k % 2), 0.62 + 0.14 * (k % 3), 1 + k % 3, (0.09, 0.24, 0.30), 1.0)
    sauropod(c, 1000 - lt * 16, 1420, 0.0001, t); tyranno(c, 1040 - lt * 20, 1410, 0.20, t, face=-1, walk=0.8, col=(0.46, 0.56, 0.68), belly=(0.60, 0.70, 0.80), pat=None, feather=(0.62, 0.72, 0.84))
    rect(c, -1200, 1420, 3600, 1400, (0.68, 0.82, 0.93)); hills(c, 1432, (0.68, 0.82, 0.93), 16, 26, -1000, 2200, 1500); hills(c, 1610, (0.80, 0.91, 0.98), 18, 30, -1000, 2200, 2800)
    WH = dict(col=(0.74, 0.78, 0.84), belly=(0.93, 0.94, 0.97), pat=(0.42, 0.48, 0.60), feather=(0.86, 0.90, 0.96)); br = 0.02 * math.sin(t * 1.6)
    tyranno(c, 330, 1600, 0.74, t, sit=0.9, head=0.42 + br, tilt=-0.9, look=(0.25, 0.30), **WH)
    blob(c, [(520, 1560), (600, 1470), (760, 1430), (930, 1440), (1050, 1500), (1100, 1580), (820, 1640)], (0.56, 0.46, 0.38)); R = random.Random(3)
    pk = [clamp((lt - 1.5 - k * 0.42) / 0.35) for k in range(3)]
    for k, (cx_, cs, f) in enumerate(((812, 0.66, 1), (968, 0.56, -1), (668, 0.54, 1))): chick(c, cx_, (1532, 1540, 1546)[k] + 120 * (1 - back(pk[k])), cs, t, ph=k * 1.3 + 0.4, face=f)
    for k in range(34): x = 540 + k * 16; an = -math.pi / 2 + R.uniform(-1.2, 1.2); y = 1584 + R.uniform(-10, 26); line(c, [(x, y), (x + math.cos(an) * 60, y + math.sin(an) * 46)], 9, mix((0.62, 0.50, 0.38), INK, R.uniform(0, 0.35)))
    blob(c, [(420, 1640), (560, 1560), (800, 1588), (1010, 1556), (1190, 1640), (900, 1760)], (0.86, 0.95, 1.0))
    for k in range(3):                                                                    # breath in the cold
        q = (t * 0.55 + k * 0.33) % 1.0; ell(c, 660 + q * 110, 1245 - q * 60, 18 + 52 * q, 14 + 38 * q, WHITE, 0.30 * (1 - q))
    c.restore()
    for k, (x, s_) in enumerate(((-40, 1.25), (150, 0.85), (930, 0.90), (1120, 1.35))): c.save(); c.translate(x + 26 * math.sin(lt * 0.6), H + 250); c.rotate(0.02 * math.sin(t * 1.2 + k)); P_con(c, 0, 0, s_, 1 + k % 3, (0.05, 0.14, 0.22), 1.0); c.restore()
    snowfall(c, t, 110, 0.9); chip(c, "ALASKA, 70 MILLION YEARS AGO", (0.12, 0.34, 0.52), CHY - 70, clamp((lt - 2.75) / 0.35), 46); vignette(c, 0.34)


# ================================================================== 5  TODAY, WITHOUT US   (setup G: street level)
TW = [(-60, 250, 760, (0.34, 0.40, 0.56), 0.00), (190, 210, 980, (0.52, 0.38, 0.46), 0.30), (400, 180, 640, (0.30, 0.46, 0.56), 0.12), (640, 240, 1080, (0.38, 0.36, 0.54), 0.42), (880, 200, 820, (0.56, 0.44, 0.42), 0.06), (1090, 260, 930, (0.32, 0.42, 0.52), 0.24)]


def s_today(c, t, lt, d):
    OUT = 3.40; g_ = clamp((lt - OUT) / 1.2); sky3(c, (0.16, 0.30, 0.66), (0.72, 0.50, 0.70), (1.0, 0.70, 0.40), 1500); glow(c, 330, 900, 760, (1.0, 0.80, 0.46), 0.75); ell(c, 330, 880, 120, 120, (1, 0.93, 0.70), 0.95)
    for k in range(4): cloudp(c, (k * 430 + t * 16) % 1700 - 300, 460 + 110 * (k % 3), 0.95, (1.0, 0.86, 0.78), 0.62, k + 5)
    c.save(); cam(c, *keys(lt, [(0, 500, 1290, 1.34, 0.02), (1.7, 540, 1120, 1.02, 0.0), (3.3, 560, 1080, 0.98, -0.01), (d, 540, 1040, 0.80, 0.012)]))
    if 0 < g_ < 1: c.translate(*shake(t, 0.55 * math.sin(math.pi * g_)))
    fy = 1470
    for k in range(9):                                                                   # far skyline -> far forest
        q = clamp((lt - OUT - 0.05 * k) / 0.6); w_, h_ = 170, 420 + 90 * ((k * 7) % 4); x = -330 + k * 190
        if q < 1: c.save(); c.new_path(); c.rectangle(-900, -400, 3000, fy + 400); c.clip(); blit(c, layer(f"far{k}", w_, h_, lambda qq, h_=h_, k=k: tower(qq, 170, h_, (0.62, 0.50, 0.60), 40 + k, 0.35)), x, fy - h_ + eio(q) * h_); c.restore()
        if q > 0: P_con(c, x + 85, fy, 0.95 * back(q) + 0.001, 1 + k % 3, (0.34, 0.56, 0.48))
    sauropod(c, 1235 - lt * 20, fy + 6, 0.88, t, face=-1, walk=0.7, neck=0.95, chew=0.6)
    for k, (x, w_, h_, col, dl) in enumerate(TW):
        q = clamp((lt - OUT - dl) / 0.75)
        if q < 1:
            c.save(); c.new_path(); c.rectangle(-900, -600, 3200, fy + 620); c.clip(); blit(c, layer(f"tw{k}", w_, h_, lambda qq, w_=w_, h_=h_, col=col, k=k: tower(qq, w_, h_, col, 60 + k)), x + math.sin(t * 40 + k) * 4 * (q > 0), fy + 20 - h_ + q * q * h_); c.restore()
        if q > 0.25: P_tree(c, x + w_ / 2, fy + 26, 1.05 * back(clamp((q - 0.25) / 0.6)) + 0.001, 1 + k % 3, [(0.30, 0.58, 0.32), (0.22, 0.50, 0.32), (0.42, 0.62, 0.28)][k % 3])
        dust(c, x + w_ / 2, fy + 18, 190, q, (0.86, 0.74, 0.66), 10, k + 1)
    rect(c, -900, fy + 10, 3000, 1500, (0.30, 0.31, 0.38)); rect(c, -900, fy + 10, 3000, 26, (0.62, 0.62, 0.66))
    for k in range(12): rect(c, -700 + k * 210, fy + 220, 120, 16, (0.95, 0.90, 0.70), 0.9)
    if g_ > 0:                                                                           # asphalt gives way to grass from the left
        x1 = lerp(-900, 2100, eio(g_)); rect(c, -900, fy + 10, x1 + 900, 1500, (0.36, 0.60, 0.28)); [ell(c, x1 - 20, fy + 60 + j * 90, 70, 64, (0.36, 0.60, 0.28)) for j in range(14)]
    for k, (x, y, col) in enumerate(((150, fy + 190, (0.86, 0.26, 0.24)), (905, fy + 300, (0.95, 0.78, 0.25)))):      # parked cars
        q = clamp((lt - OUT - 0.25 - 0.25 * k) / 0.3)
        if q < 1: c.save(); c.translate(x, y); SS(c, 1 - q); rr(c, -120, -78, 240, 62, 24, col); blob(c, [(-70, -74), (-44, -124), (48, -124), (82, -74)], mix(col, INK, 0.12)); blob(c, [(-52, -78), (-36, -112), (40, -112), (62, -78)], (0.72, 0.88, 0.96)); [ell(c, w_, -18, 25, 25, INK) for w_ in (-66, 68)]; c.restore()
        if q > 0: P_fern(c, x, y + 6, 0.9 * back(q) + 0.001, 1 + k, (0.26, 0.54, 0.26))
    tricera(c, 985 - lt * 20, fy + 160, 0.46, t, face=-1, walk=0.9); tyranno(c, 10 + lt * 40, fy + 330, 0.64, t, walk=1.0, jaw=0.25 + 0.25 * math.sin(t * 2.6))
    c.restore(); fore(c, t, (0.16, 0.42, 0.22), a=clamp((g_ - 0.25) / 0.6)); a = clamp((lt - 0.45) / 0.35) * (1 - clamp((lt - 3.1) / 0.25)); chip(c, "66 MILLION YEARS LATER", (0.44, 0.24, 0.36), CHY - 70, a); vignette(c, 0.22)


# ================================================================== 6  UNDER THEIR FEET   (setup H: cutaway)
def bigfoot(c, x, y, s, lift):
    """One leg of something enormous."""
    c.save(); c.translate(x, y - lift); SS(c, s); col = (0.48, 0.32, 0.24)
    taper(c, 330, -2300, 60, -900, 520, 210, col); taper(c, 60, -900, -40, -300, 205, 96, col); taper(c, -40, -300, 34, -60, 92, 70, mix(col, INK, 0.07))
    for k in range(6): scurve(c, [(-110 + k * 6, -420 + k * 62), (-30, -400 + k * 62), (60, -424 + k * 62)], 9, mix(col, INK, 0.25), 0.5)
    for k, (dx, L_) in enumerate(((-120, 120), (60, 190), (190, 180))): taper(c, 34, -56, 34 + dx * 0.9 + (30 if k else -10), -26, 66, 42, mix(col, INK, 0.05 + 0.05 * k)); poly(c, [(20 + dx, -56), (34 + dx + (70 if k else -70), -4), (30 + dx, -2)], (0.95, 0.90, 0.78))
    c.restore()


def s_burrow(c, t, lt, d):
    GY = 830; vgrad(c, 0, H, (0.24, 0.58, 0.70), (0.96, 0.88, 0.62)); beats = (0.42, 1.30, 2.45, 3.75, 4.95); near = min((abs(lt - b), b) for b in beats); hit = 0 if lt < near[1] else math.exp(-(lt - near[1]) * 7)
    c.save(); cam(c, *keys(lt, [(0, 560, 820, 0.86, 0.02), (0.6, 560, 850, 0.88, 0.0), (1.9, 470, 1290, 1.42, 0.0), (2.9, 560, 1300, 1.20, 0.01), (d, 610, 1300, 1.40, -0.015)])); c.translate(*shake(t, 0.9 * hit))
    for k in range(9): P_con(c, -420 + k * 240, GY + 8, 0.80 + 0.12 * (k % 3), 1 + k % 3, (0.22, 0.46, 0.38))
    for k in range(6): P_cycad(c, -260 + k * 330, GY + 14, 0.75, 1 + k % 2)
    for k, b in enumerate(beats):                                                        # the giant walks through
        x = 330 + k * 250; up = clamp((b - lt) / 0.55); gone_ = clamp((lt - b - 1.35) / 0.5)
        if up < 1 and gone_ < 1: bigfoot(c, x - 160 * eio(up) + 220 * eio(gone_), GY + 26, 0.86, 620 * eio(up) + 700 * eio(gone_)); dust(c, x + 40, GY + 8, 250, clamp((lt - b) / 0.8), (0.86, 0.74, 0.56), 12, k + 2)
    for j, col in enumerate(((0.44, 0.30, 0.21), (0.37, 0.24, 0.18), (0.31, 0.20, 0.17), (0.25, 0.16, 0.16))): hills(c, GY + (0, 210, 470, 760)[j], col, 41 + j, 16 if j else 5, -900, 2100, 2900, 120)
    rect(c, -1000, GY - 14, 3200, 30, (0.40, 0.62, 0.28)); R = random.Random(6)
    for k in range(60): x = -500 + k * 36; line(c, [(x, GY), (x + R.uniform(-12, 12), GY - R.uniform(18, 46))], 7, mix((0.40, 0.62, 0.28), INK, R.uniform(0, 0.25)))
    for k in range(46): x, y = R.uniform(-600, 1700), R.uniform(GY + 70, 2100); q = R.uniform(9, 34); ell(c, x, y, q, q * 0.72, mix((0.58, 0.46, 0.36), INK, R.uniform(0, 0.45)), 0.9)
    for k in range(9): x = R.uniform(-300, 1400); scurve(c, [(x, GY + 6), (x + R.uniform(-40, 40), GY + 90), (x + R.uniform(-90, 90), GY + R.uniform(170, 300))], R.uniform(5, 11), (0.60, 0.44, 0.30), 0.8)
    for x, y, an_ in ((250, 1650, 0.3), (640, 1770, -0.5), (930, 1640, 0.8), (420, 1900, -0.2), (60, 1030, 0.4)):                    # old bones in older ground
        c.save(); c.translate(x, y); c.rotate(an_); taper(c, -52, 0, 52, 0, 10, 10, (0.80, 0.71, 0.57)); [ell(c, ex_, ey_, 15, 13, (0.80, 0.71, 0.57)) for ex_ in (-58, 58) for ey_ in (-9, 9)]; c.restore()
    cave = [(150, 1330), (190, 1180), (340, 1110), (560, 1090), (800, 1110), (960, 1190), (1010, 1330), (960, 1450), (760, 1490), (400, 1490), (200, 1450)]
    blob(c, [(900, 1220), (980, 1120), (1060, 960), (1120, GY - 6), (1230, GY - 6), (1180, 990), (1100, 1180), (990, 1330)], (0.13, 0.08, 0.09)); blob(c, [(x_ + (x_ - 580) * 0.05, y_ + (y_ - 1300) * 0.08) for x_, y_ in cave], (0.17, 0.10, 0.11)); blob(c, cave, (0.115, 0.07, 0.085))
    c.save(); spath(c, cave); c.clip(); glow(c, 640, 1290, 460, (1.0, 0.72, 0.36), 0.40); hills(c, 1466, (0.50, 0.38, 0.22), 7, 7, 100, 1050, 1600, 60); c.restore()
    for k in range(44): x = 240 + k * 16; line(c, [(x, 1478), (x + R.uniform(-34, 34), 1478 - R.uniform(8, 34))], 6, mix((0.88, 0.72, 0.36), INK, R.uniform(0, 0.35)))
    for k in range(5): mammal(c, 262 + k * 108 - 46 * clamp((lt - 2.7) / 0.6) * (k > 0), 1476 + 7 * (k % 2), 0.50 - 0.05 * (k % 2), t, face=1 if k not in (2, 4) else -1, big=0.0, ph=k * 1.1, scared=0.4 + 0.6 * hit, col=[(0.62, 0.44, 0.30), (0.74, 0.58, 0.42), (0.50, 0.38, 0.31), (0.68, 0.50, 0.34), (0.58, 0.42, 0.34)][k])
    e = eio((lt - 2.55) / 0.95)
    if e > 0: mammal(c, lerp(1200, 800, e), 1486, 1.42, t, face=-1, walk=clamp((1 - e) * 5), big=0.52, mask=1.0, scared=0.7 * hit, col=(0.60, 0.48, 0.40), ph=0.5)
    for k in range(26): x = 200 + (k * 137) % 780; f = (lt * 1.1 + k * 0.137) % 1.0; ell(c, x, 1110 + f * 360, 4 + k % 4, 4 + k % 4, (0.66, 0.50, 0.36), 0.85 * (1 - f) * (0.25 + hit))
    c.restore(); chip(c, "REPENOMAMUS, 12 TO 14 KG", (0.46, 0.28, 0.16), CHY - 70, clamp((lt - 3.75) / 0.35)); vignette(c, 0.36)


# ================================================================== 7  THE GROWTH SPURT   (setup I: the camera walks with it)
def s_grow(c, t, lt, d):
    p = clamp(lt / d); gx = 260 + 2500 * p; k = eio((lt - 1.9) / 3.0); S0, S1 = 0.36, 0.36 * 100 ** (1 / 3.0)          # 100x the mass is 4.64x the length
    s = lerp(S0, S1, k); GY = 1490; new = clamp((lt - 1.75) / 0.55)
    vgrad(c, 0, H, (0.30, 0.10, 0.13), (0.92, 0.46, 0.22)); glow(c, 260, 760, 520, (1.0, 0.56, 0.24), 0.55)
    K = keys(lt, [(0, 60, 1345, 1.62, 0.03), (1.6, 60, 1330, 1.50, 0.0), (4.9, 40, 1130, 0.98, 0.0), (d, 20, 1090, 0.92, -0.012)]); cx_ = gx + K[0]
    def far(): cam(c, 540 + (cx_ - 540) * 0.35, K[1], K[2], K[3])                                   # far layer, slower
    c.save(); far(); hills(c, 1260, (0.40, 0.16, 0.16), 51, 90, -900, 3400); poly(c, [(300, 1420), (520, 1040), (620, 1040), (860, 1420)], (0.32, 0.11, 0.14)); glow(c, 570, 1040, 150, (1.0, 0.45, 0.15), 0.6); c.restore()
    if new > 0:
        c.save(); c.new_path(); c.rectangle(W * (1 - eio(new)), 0, W, H); c.clip(); cretsky(c, t); far(); hills(c, 1230, (0.42, 0.68, 0.62), 52, 100, -900, 3400)
        for j in range(24): P_con(c, -400 + j * 170, 1400, 0.70 + 0.1 * (j % 3), 1 + j % 3, (0.24, 0.50, 0.40))
        c.restore()
    c.save(); c.save(); cam(c, cx_, K[1], K[2], K[3]); B0 = 1050
    rect(c, -1200, GY - 60, 1200 + B0, 1600, (0.36, 0.20, 0.17)); hills(c, GY - 52, (0.36, 0.20, 0.17), 53, 18, -1000, B0, GY + 300); rect(c, B0, GY - 60, 5000, 1600, (0.40, 0.62, 0.30)); [ell(c, B0 + 10, GY - 20 + j * 80, 90, 70, (0.40, 0.62, 0.30)) for j in range(10)]
    R = random.Random(8)
    for j in range(9):                                                                    # what the fire left
        x = -260 + j * 165; h_ = R.uniform(150, 420); taper(c, x, GY - 20, x + R.uniform(-30, 30), GY - h_, 24, 10, (0.17, 0.09, 0.10)); taper(c, x, GY - h_ * 0.6, x + R.uniform(-90, 90), GY - h_ * 0.85, 10, 4, (0.17, 0.09, 0.10)); (glow(c, x, GY - 30, 70, (1, 0.45, 0.12), 0.5 + 0.2 * math.sin(t * 7 + j)) if j % 3 == 0 else None)
    for j in range(15): P_fern(c, 760 + j * 150, GY + 6, 0.42 + 0.05 * j if j < 9 else 0.85, 1 + j % 3, (0.34, 0.62, 0.28))
    for j in range(9): (P_tree if j % 2 else P_cycad)(c, 1500 + j * 260, GY + 10, 0.80 + 0.12 * (j % 3), 1 + j % 3)
    mammal(c, gx, GY + 70, s, t, walk=1.0, big=k, col=mix((0.52, 0.38, 0.28), (0.46, 0.34, 0.28), k))
    tx = gx + lerp(210, 380, k); mammal(c, tx, GY + 128, S0, t, walk=1.0, big=0.0, ph=1.3, col=(0.62, 0.46, 0.32), a=clamp((lt - 1.2) / 0.4))      # a first survivor, for scale
    for j in range(16): P_fern(c, -300 + j * 240, GY + 300 + 40 * (j % 2), 0.72, 1 + j % 3, (0.20, 0.10, 0.11) if -300 + j * 240 < B0 - 100 else (0.30, 0.56, 0.27))
    c.restore(); fore(c, t, (0.14, 0.06, 0.08) if new < 0.5 else (0.16, 0.42, 0.22), dx=-gx * 0.9)
    if new < 1: motes(c, t, 60, (0.80, 0.72, 0.68), 4, vy=60, vx=-50, r=(2, 7), a=0.65 * (1 - new))
    else: motes(c, t, 26, (1.0, 0.95, 0.65), 5, vy=-16, vx=14, r=(2, 6), a=0.7)
    chip(c, "FROM RAT SIZE TO WOLF SIZE", (0.20, 0.42, 0.24), CHY - 70, clamp((lt - 4.75) / 0.35), 48); vignette(c, 0.24)


# ================================================================== 8  NO YOU   (setup J: face to face, then the cap)
CAPX, CAPY = 742, 1512


def clearing(c, t, blurry=0.0):
    vgrad(c, 0, H, (0.14, 0.40, 0.44), (0.72, 0.88, 0.52)); glow(c, 600, 620, 720, (1.0, 0.98, 0.66), 0.62)
    c.save(); c.new_path()
    for k in range(6): x = 160 + k * 190 + 26 * math.sin(t * 0.5 + k); poly(c, [(x, -40), (x + 80, -40), (x - 180, 1700), (x - 380, 1700)], (1.0, 1.0, 0.75), 0.085)
    c.restore()


def s_gone(c, t, lt, d):
    A, Y = 1.18, 3.34; clearing(c, t); ap = clamp((lt - A) / 0.5); me = clamp((lt - Y) / 0.55)
    c.save(); cam(c, *keys(lt, [(0, 540, 1090, 1.02, -0.02), (1.0, 500, 1090, 1.12, 0.0), (2.9, 700, 1080, 1.26, 0.015), (3.7, 730, 1120, 1.28, 0.0), (d, 742, 1370, 1.66, 0.0)]))
    for k in range(8): P_tree(c, -160 + k * 205, 1450, 1.20 + 0.12 * (k % 3), 1 + k % 3, [(0.20, 0.44, 0.34), (0.26, 0.52, 0.33), (0.17, 0.39, 0.36)][k % 3])
    rect(c, -900, 1440, 3000, 1500, (0.36, 0.60, 0.30)); hills(c, 1452, (0.36, 0.60, 0.30), 61, 18, -800, 1900, 1600)
    q = clamp(lt / 1.4); ax, ay = lerp(1150, 120, q), lerp(560, 700, q)
    if q < 1: line(c, [(ax + 30, ay - 5), (ax + 330, ay - 46)], 12, (1, 0.92, 0.70), 0.55); asteroid(c, ax, ay, 24, t, 0.0, spin=t * 3)          # there it goes, missing
    P_fern(c, 80, 1530, 0.9, 1, (0.26, 0.54, 0.26)); P_fern(c, 1040, 1530, 0.9, 2, (0.26, 0.54, 0.26))
    if ap < 1: ape(c, 330, 1530, 1.10 * (1 - 0.18 * ap), t, a=1 - ap)
    if ap > 0: dust(c, 330, 1300, 300, ap, (0.55, 0.42, 0.34), 20, 9); [ell(c, 330 + math.cos(k * 2.4) * 260 * ease(ap) * (0.4 + (k % 5) / 6), 1290 + math.sin(k * 2.4) * 240 * ease(ap) * (0.4 + (k % 5) / 6) - 60 * ap, 11 * (1 - ap), 11 * (1 - ap), (0.42, 0.28, 0.22)) for k in range(26)]
    hx, hy = 742 + 7, 1530 - 430 * 1.08                                                       # his cap's place in the world
    if me < 1: guy(c, 742, 1530, 1.08, t, face=-1 if 1.1 < lt < 2.6 else 1, armF=0.3 + (1.9 + 0.3 * math.sin(t * 10)) * (lt < 1.1) + 0.5 * me, armB=-0.3 - 0.4 * me, mood="happy" if lt < 1.1 else "scared", alpha=1 - me, cap=me <= 0.02, hair=(0.35, 0.22, 0.14))
    if me > 0:
        [ell(c, 742 + math.cos(k * 2.4) * 40 + ease(me) * (60 + 11 * k), 1500 - (k * 41) % 420 - 190 * ease(me) * ((k % 4) / 3), 13 * (1 - me), 13 * (1 - me), [(0.16, 0.36, 0.55), (1.0, 0.84, 0.70), (0.86, 0.16, 0.16)][k % 3], 0.9) for k in range(40)]
        f = clamp((lt - Y - 0.38) / 0.42); b = clamp((lt - Y - 0.80) / 0.34); yy = lerp(hy, CAPY - 14, f * f) - (56 * math.sin(math.pi * b) if f >= 1 else 0); ell(c, CAPX + 6, CAPY + 12, 96 * (0.4 + 0.6 * f), 16, (0.10, 0.24, 0.14), 0.45 * f)
        redhat(c, lerp(hx, CAPX, f), yy, 1.08, rot=0.30 * math.sin(math.pi * f) - 0.22 * math.sin(math.pi * b)); dust(c, CAPX, CAPY + 6, 130, clamp((lt - Y - 0.80) / 0.6), (0.72, 0.84, 0.54), 9, 3)
    c.restore(); fore(c, t, (0.14, 0.38, 0.22), dx=-30 * lt); motes(c, t, 40, (1.0, 1.0, 0.72), 6, vy=-12, vx=10, r=(2, 7), a=0.7); vignette(c, 0.30)


# ================================================================== 9  FINDERS KEEPERS   (setup K: ground level)
def s_heir(c, t, lt, d):
    clearing(c, t); on = clamp((lt - 0.62) / 0.26); up = eio((lt - 0.70) / 0.5)
    c.save(); cam(c, *keys(lt, [(0, 720, 1340, 1.60, 0.0), (0.55, 690, 1330, 1.54, 0.0), (1.25, 560, 1130, 1.14, -0.02), (d, 560, 1120, 1.18, -0.02)]))
    for k in range(8): P_tree(c, -160 + k * 205, 1450, 1.20 + 0.12 * (k % 3), 1 + k % 3, [(0.20, 0.44, 0.34), (0.26, 0.52, 0.33), (0.17, 0.39, 0.36)][k % 3])
    rect(c, -900, 1440, 3000, 1500, (0.36, 0.60, 0.30)); hills(c, 1452, (0.36, 0.60, 0.30), 61, 18, -800, 1900, 1600); P_fern(c, 80, 1530, 0.9, 1, (0.26, 0.54, 0.26)); P_fern(c, 1040, 1530, 0.9, 2, (0.26, 0.54, 0.26))
    raptor(c, lerp(400, 470, eio(lt / 0.6)), 1545, 1.12, t, walk=1 - clamp(lt / 0.55), cap=clamp(on * 1.15), bow=lerp(1.55, 0.0, up), jaw=0.25 * (1 - up), look=(0.3, 0.12 * (1 - up)))
    if on <= 0: ell(c, CAPX + 6, CAPY + 12, 96, 16, (0.10, 0.24, 0.14), 0.45); redhat(c, CAPX, CAPY - 14 - 8 * abs(math.sin(lt * 9)) * (lt > 0.35), 1.08, rot=0.06 * math.sin(t * 13) * (lt > 0.35))
    c.restore(); fore(c, t, (0.14, 0.38, 0.22), dx=-140 - 40 * lt); motes(c, t, 40, (1.0, 1.0, 0.72), 6, vy=-12, vx=10, r=(2, 7), a=0.7); vignette(c, 0.30)


# ================================================================== 10  THE 1982 IDEA   (setup L: museum, tilt from the feet to the face)
def museum(c, t):
    def bg(q):
        g = cairo.LinearGradient(0, 0, 0, 1700); g.add_color_stop_rgb(0, 0.10, 0.13, 0.26); g.add_color_stop_rgb(1, 0.30, 0.24, 0.40); q.set_source(g); q.paint()
        for k in range(5):                                                                 # arches
            x = 40 + k * 400; rr(q, x, 330, 300, 1260, 150, (0.17, 0.17, 0.33)); rr(q, x + 26, 356, 248, 1230, 124, (0.24, 0.27, 0.48)); rect(q, x - 58, 300, 54, 1300, (0.38, 0.33, 0.52)); rect(q, x - 70, 290, 78, 34, (0.52, 0.45, 0.64)); rect(q, x - 70, 1560, 78, 40, (0.52, 0.45, 0.64))
        rect(q, 0, 250, 2000, 30, (0.52, 0.45, 0.64))
    blit(c, layer("museum", 2000, 2100, bg), -460, 0)


def s_person(c, t, lt, d):
    vgrad(c, 0, H, (0.10, 0.13, 0.26), (0.30, 0.24, 0.40)); say = clamp((lt - 3.60) / 0.35)
    c.save(); cam(c, *keys(lt, [(0, 540, 1500, 1.72, 0.02), (0.55, 540, 1470, 1.70, 0.015), (2.55, 540, 905, 1.34, -0.01), (3.35, 540, 890, 1.40, -0.01), (4.15, 540, 1060, 0.90, 0.0), (d, 540, 1040, 0.98, 0.012)])); museum(c, t)
    saurobones(c, 640, 1560, 0.52, t, 0.40, neck=0.9)
    rect(c, -900, 1570, 3000, 1300, (0.40, 0.30, 0.34)); [rect(c, -900, 1590 + j * 74, 3000, 5, (0.55, 0.42, 0.44), 0.6) for j in range(12)]; [line(c, [(540 + (k - 7) * 120, 1572), (540 + (k - 7) * 420, 2600)], 5, (0.55, 0.42, 0.44), 0.55) for k in range(15)]
    for sx in (-1, 1): poly(c, [(540 + sx * 560, 250), (540 + sx * 500, 250), (540 - sx * 40, 1600), (540 + sx * 300, 1600)], (1.0, 0.93, 0.70), 0.13)
    glow(c, 540, 1060, 620, (1.0, 0.90, 0.62), 0.40); c.save(); c.translate(540, 1600); c.scale(1, 0.24); glow(c, 0, 0, 440, (1.0, 0.92, 0.66), 0.55); c.restore()
    poly(c, [(300, 1700), (780, 1700), (752, 1500), (328, 1500)], (0.62, 0.56, 0.66)); rect(c, 306, 1478, 468, 34, (0.80, 0.74, 0.82)); poly(c, [(300, 1700), (780, 1700), (776, 1670), (304, 1670)], (0.42, 0.37, 0.48))
    rr(c, 368, 1532, 344, 118, 12, (0.90, 0.74, 0.36)); rr(c, 378, 1542, 324, 98, 8, (0.98, 0.86, 0.54)); txt(c, "DINOSAUROID", 540, 1576, 38, INK); txt(c, "DALE RUSSELL", 540, 1618, 27, (0.36, 0.24, 0.12))
    dinoperson(c, 540, 1484, 0.98, t, wave=eio((lt - 1.75) / 0.4) * (1 - eio((lt - 4.3) / 0.4)), shrug=eio((lt - 4.5) / 0.4), cap=1.0, talk=0.0)
    if lt > 3.2:                                                                          # the critics
        e = eio((lt - 3.3) / 0.7); no = math.sin(t * 9) * 0.10 * say; coat = (0.93, 0.94, 0.97)
        guy(c, lerp(-260, 150, e), 1830, 0.98, t, face=1, armF=1.95 + 0.10 * math.sin(t * 6), armB=0.1, lean=no, mood="worried", jacket=coat, scarf=False, cap=False, hair=(0.62, 0.62, 0.66), walk=1 - clamp((lt - 3.7) / 0.3), mouth=0.6 * say * abs(math.sin(t * 9)))
        guy(c, lerp(1350, 935, e), 1840, 0.94, t, face=-1, armF=0.95, elbF=1.5, armB=0.7, elbB=1.5, lean=-no * 0.8, mood="worried", jacket=(0.52, 0.30, 0.42), scarf=False, cap=False, hair=(0.24, 0.15, 0.12), walk=1 - clamp((lt - 3.7) / 0.3), phase=1.2)
    c.restore(); motes(c, t, 24, (1.0, 0.92, 0.70), 8, vy=-9, vx=5, r=(2, 5), a=0.5); vignette(c, 0.38)


# ================================================================== 11  THE CLEVER ONE   (setup M: close-up on the eye)
def s_crow(c, t, lt, d):
    vgrad(c, 0, H, (0.12, 0.34, 0.30), (0.62, 0.78, 0.36)); R = random.Random(7)
    for k in range(34): x, y = R.uniform(-60, W + 60), R.uniform(260, H); q = R.uniform(50, 150); ell(c, x + 16 * math.sin(t * 0.6 + k), y, q, q, mix((0.40, 0.68, 0.32), (0.95, 0.95, 0.55), R.random()), 0.17)
    pull = eio((lt - 1.45) / 0.45); poke = math.sin(t * 11) * (1 - pull)
    c.save(); cam(c, *keys(lt, [(0, 560, 1080, 0.98, 0.03), (1.4, 590, 1030, 1.14, 0.0), (2.1, 560, 950, 1.36, -0.02), (d, 556, 935, 1.44, -0.03)]))
    c.save(); c.translate(0, 0); blob(c, [(-300, 1400), (200, 1330), (700, 1350), (1300, 1280), (1500, 1300), (1500, 1560), (900, 1600), (200, 1590), (-300, 1620)], (0.40, 0.27, 0.19)); blob(c, [(-300, 1400), (200, 1330), (700, 1350), (1300, 1280), (1300, 1330), (700, 1396), (200, 1376), (-300, 1450)], (0.54, 0.38, 0.26))
    for k in range(7): scurve(c, [(-300, 1450 + k * 24), (300, 1420 + k * 22), (800, 1436 + k * 20), (1400, 1380 + k * 24)], 6, (0.29, 0.19, 0.14), 0.6)
    blob(c, [(740, 1500), (770, 900), (820, 700), (960, 640), (1300, 620), (1300, 1500)], (0.36, 0.24, 0.17)); [scurve(c, [(800 + k * 60, 1450), (800 + k * 62, 1100), (840 + k * 56, 700)], 7, (0.26, 0.17, 0.13), 0.7) for k in range(7)]
    ell(c, 858, 1042, 74, 60, (0.13, 0.08, 0.08)); c.new_path(); c.save(); c.translate(858, 1042); c.scale(74, 60); c.arc(0, 0, 1, 0, TAU); c.restore(); c.set_line_width(13); c.set_source_rgb(0.56, 0.41, 0.28); c.stroke(); c.restore()
    crow(c, 300 - 90 * pull + 9 * poke, 1348, 1.42, t, stick=1.0, peck=0.02 * poke - 0.10 * pull, tilt=0.05 * poke - 0.16 * pull, grub=clamp(pull * 3))
    c.restore(); fore(c, t, (0.14, 0.36, 0.20), dx=-26 * lt); motes(c, t, 26, (1.0, 1.0, 0.7), 9, vy=-14, vx=16, r=(3, 9), a=0.55); vignette(c, 0.36)


# ================================================================== 12  THE ONE BRANCH   (setup N: craning up the family tree)
BR = [(1560, -1, 430, 760, 1010, "tri"), (1500, 1, 420, 800, 1180, "saur"), (1330, -1, 330, 640, 860, "rex"), (1250, 1, 350, 690, 980, "tri"), (1120, -1, 200, 560, 800, "saur"), (1060, 1, 215, 610, 820, "rex")]


def s_branch(c, t, lt, d):
    LINE = 540; grow_ = clamp((lt - 1.75) / 1.7); burn = clamp((lt - 1.15) / 0.8)
    vgrad(c, 0, H, (0.05, 0.10, 0.24), (0.10, 0.28, 0.34)); starfield(c, t, 0.55, 80, 11)
    c.save(); cam(c, *keys(lt, [(0, 540, 1300, 1.12, -0.03), (1.6, 540, 990, 0.92, 0.0), (d, 640, 330, 1.04, 0.02)]))
    vg = cairo.LinearGradient(0, -700, 0, LINE); vg.add_color_stop_rgb(0, 0.16, 0.50, 0.66); vg.add_color_stop_rgb(1, 0.42, 0.76, 0.72); c.new_path(); c.rectangle(-900, -900, 3000, LINE + 900); c.set_source(vg); c.fill()              # after
    for k in range(7): cloudp(c, -260 + k * 280 + 14 * math.sin(t + k), -40 - 150 * (k % 3) + 330 * (k % 2), 0.9, WHITE, 0.35, k + 3)
    rect(c, -900, 1760, 3000, 900, (0.16, 0.24, 0.20)); hills(c, 1766, (0.16, 0.24, 0.20), 71, 20, -800, 1900, 2000); TR = (0.36, 0.60, 0.52)
    for k, (y0, sd, dx, ytop, _, kind) in enumerate(BR):                                       # every branch stops at the line
        pts = [(540 + sd * 20, y0), (540 + sd * dx * 0.55, y0 - 90), (540 + sd * dx * 0.95, y0 - 300), (540 + sd * dx, LINE + 14)]; dead = burn * clamp(1.4 - k * 0.08)
        blob(c, tube(pts, [34, 27, 21, 14]), mix(TR, (0.34, 0.30, 0.34), dead)); ell(c, pts[-1][0], LINE + 14, 20, 20, mix(TR, (0.95, 0.42, 0.16), burn))
        x, y = 540 + sd * (dx * 0.97 + 10), y0 - 250; sil = dict(col=mix((0.62, 0.84, 0.66), (0.40, 0.36, 0.42), dead * 0.8), belly=mix((0.86, 0.94, 0.78), (0.52, 0.48, 0.52), dead * 0.8), pat=None); f = -sd if kind != "saur" else sd
        {"tri": lambda: tricera(c, x, y, 0.27, t, face=f, frill=mix((0.93, 0.62, 0.42), (0.50, 0.42, 0.44), dead * 0.8), **sil), "rex": lambda: tyranno(c, x, y, 0.235, t, face=f, jaw=0.3, **sil), "saur": lambda: sauropod(c, x - 40 * f, y, 0.185, t, face=f, neck=0.95, **sil)}[kind]()
    blob(c, tube([(540, 1790), (546, 1500), (536, 1200), (544, 980), (548, 800), (552, 660), (552, LINE + 14)], [92, 66, 52, 40, 27, 19, 14]), TR); ell(c, 552, LINE + 14, 20, 20, mix(TR, (0.95, 0.42, 0.16), burn))
    g_ = 0.55 + 0.45 * math.sin(t * 9); rect(c, -900, LINE - 15, 3000, 30, (1.0, 0.44, 0.14), 0.95); rect(c, -900, LINE - 5, 3000, 10, (1.0, 0.90, 0.60)); [glow(c, 60 + k * 240, LINE, 190, (1.0, 0.45, 0.12), (0.26 + 0.12 * g_) * (0.4 + 0.6 * burn)) for k in range(5)]
    la = clamp((lt - 1.20) / 0.35)                          # only once the line has dropped clear of the badge and the captions
    if la > 0: rr(c, 90, LINE - 92, 470, 64, 20, (0.44, 0.14, 0.08), 0.94 * la); txt(c, "66 MILLION YEARS AGO", 325, LINE - 60, 34, (1, 0.90, 0.72), a=la)
    A_ = [(548, 860), (640, 780), (726, 680), (742, 560), (724, 420), (748, 260), (724, 80), (736, -120), (730, -330)]; n = 2 + grow_ * 6.0; m = int(n); pts = A_[:m + 1] + ([(lerp(A_[m][0], A_[m + 1][0], n - m), lerp(A_[m][1], A_[m + 1][1], n - m))] if m + 1 < len(A_) else [])
    if lt > 1.1:                                                                          # the one that got through
        gl = clamp((lt - 1.1) / 0.4); [glow(c, x, y, 120, (1.0, 0.86, 0.40), 0.30 * gl) for x, y in pts]; scurve(c, pts, 26, (1.0, 0.80, 0.30), gl); scurve(c, pts, 10, (1.0, 0.96, 0.72), gl); ell(c, *pts[-1], 19, 19, (1, 0.98, 0.85), gl)
        for k in range(15):
            a = clamp((grow_ - 0.42 - 0.035 * k) / 0.14)
            if a > 0: yy = 380 - (k // 2) * 88; sd = -1 if k % 2 else 1; L_ = (150 + 64 * (k % 3)) * back(a); x0 = 738; x1, y1 = x0 + sd * L_, yy - 74 * a; scurve(c, [(x0, yy + 30), (x0 + sd * L_ * 0.55, yy), (x1, y1)], 9, (1.0, 0.84, 0.40)); flyer(c, x1 + sd * 26, y1 - 32, 0.62 * back(a), t, k, [(0.20, 0.36, 0.66), (0.86, 0.30, 0.24), (0.18, 0.52, 0.36), (0.96, 0.96, 0.98), (0.93, 0.52, 0.64), (0.42, 0.28, 0.22), (0.26, 0.28, 0.36), (0.12, 0.48, 0.64)][k % 8], ph=k * 1.7, face=sd)
    c.restore(); motes(c, t, 34, (1.0, 0.86, 0.50), 10, vy=-50, vx=6, r=(2, 6), a=0.6); vignette(c, 0.30)


# ================================================================== 13  ELEVEN THOUSAND KINDS   (setup O: flying with them)
FC = [(0.16, 0.34, 0.66), (0.88, 0.30, 0.22), (0.16, 0.54, 0.36), (0.97, 0.97, 0.99), (0.95, 0.52, 0.64), (0.44, 0.29, 0.21), (0.24, 0.27, 0.36), (0.10, 0.50, 0.68), (0.98, 0.72, 0.18), (0.52, 0.26, 0.58)]


def s_flock(c, t, lt, d):
    u = lt / d; sky3(c, (0.08, 0.42, 0.84), (0.40, 0.76, 0.95), (1.0, 0.86, 0.60)); glow(c, 770, 560, 640, (1.0, 0.95, 0.70), 0.75); ell(c, 770, 560, 100, 100, (1, 0.98, 0.86))
    for k in range(9): v = 90 + 60 * (k % 3); cloudp(c, W + 300 - (k * 330 + lt * v + 200) % 1900, 380 + (k * 217) % 1250, 1.0 + 0.35 * (k % 3), WHITE, 0.70, k + 1)
    R = random.Random(21); birds_ = []
    for k in range(80): z = R.uniform(0.28, 1.45) ** 1.15; birds_.append((z, R.uniform(-0.15, 1.15), R.uniform(0.18, 0.98), k, R.uniform(0, 6)))
    for j, (yy, cc, v) in enumerate(((1610, (0.44, 0.70, 0.66), 60), (1700, (0.26, 0.54, 0.40), 130))):        # the forest far below
        c.save(); c.translate(-(lt * v) - 100, 0); hills(c, yy, cc, 81 + j, 44, -300, 2100, 2300); [P_con(c, -200 + k * 118, yy + 70 + 26 * (k % 2), 0.36 + 0.10 * j + 0.05 * (k % 3), 1 + k % 3, mix(cc, INK, 0.10)) for k in range(18)]; c.restore()
    c.save(); cam(c, 540, lerp(1010, 930, eio(u)), lerp(1.12, 0.96, eio(u)), 0.05 - 0.09 * eio(u))
    for z, fx, fy, k, ph in sorted(birds_):
        sp_ = 140 + 230 * z; x = -260 + ((fx * 1600) + lt * sp_) % 1640; y = 260 + fy * 1420 + 54 * math.sin(t * 1.3 + ph) - 30 * lt * z; flyer(c, x, y, 0.42 + 0.86 * z * 0.75, t, k, mix(FC[k % 10], (0.62, 0.80, 0.94), clamp(0.55 - z * 0.45)), ph=ph)
    c.restore(); vignette(c, 0.16)


# ================================================================== 14  DINNER   (setup P: across the table)
def drumstick(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); taper(c, 0, 0, 92, 0, 11, 11, (0.98, 0.95, 0.86)); ell(c, 96, -10, 14, 14, (0.98, 0.95, 0.86)); ell(c, 96, 10, 14, 14, (0.98, 0.95, 0.86))
    blob(c, [(34, -20), (-10, -44), (-70, -46), (-102, -6), (-76, 38), (-14, 42), (34, 18)], (0.76, 0.43, 0.16)); blob(c, [(10, -22), (-26, -36), (-66, -32), (-60, -14), (-14, -14)], (0.92, 0.62, 0.28), 0.8); c.restore()


def s_dinner(c, t, lt, d):
    stare = eio((lt - 1.55) / 0.45); sw = math.sin(t * 1.4) * 0.05
    vgrad(c, 0, H, (0.56, 0.24, 0.20), (0.90, 0.56, 0.34))
    c.save(); cam(c, *keys(lt, [(0, 560, 1040, 0.98, 0.0), (1.5, 565, 1030, 1.04, 0.0), (d, 560, 1020, 1.13, -0.02)]))
    for k in range(17): rect(c, -520 + k * 130, 0, 62, 1500, (0.66, 0.30, 0.24), 0.34)
    glow(c, 470, 860, 820, (1.0, 0.86, 0.52), 0.55)
    c.save(); c.translate(-90, 60); c.push_group()                                              # the shadow on the wall knows
    tyranno(c, 330, 1470, 0.98 + 0.10 * stare, t, jaw=0.15 + 0.75 * stare * (0.7 + 0.3 * math.sin(t * 6)), col=(0.24, 0.07, 0.09), belly=(0.24, 0.07, 0.09), pat=None, head=-0.06 * stare)
    c.pop_group_to_source(); c.paint_with_alpha(0.60); c.restore()
    c.save(); c.translate(560, 330); c.rotate(sw); line(c, [(0, -600), (0, 60)], 9, (0.26, 0.14, 0.14)); poly(c, [(-130, 160), (130, 160), (62, 50), (-62, 50)], (0.18, 0.44, 0.46)); ell(c, 0, 166, 62, 24, (1, 0.96, 0.76)); glow(c, 0, 190, 300, (1.0, 0.92, 0.62), 0.55); c.restore()
    guy(c, 905, 1745, 1.36, t, face=-1, sit=1.0, armF=1.05 - 0.10 * stare, elbF=2.05 - 0.75 * stare, armB=0.7, elbB=0.6, mood="happy" if lt < 1.45 else "worried", mouth=0.8 * abs(math.sin(t * 7)) * (lt < 1.45), holdF=lambda q, hx, hy: drumstick(q, hx + 26, hy - 40, 0.62, 2.05))
    rect(c, -700, 1500, 2600, 1300, (0.52, 0.30, 0.20)); rect(c, -700, 1500, 2600, 44, (0.68, 0.42, 0.27)); [rect(c, -700, 1580 + j * 96, 2600, 7, (0.42, 0.23, 0.16), 0.7) for j in range(9)]
    c.save(); c.translate(620, 1548); c.scale(1, 0.30); ell(c, 0, 16, 214, 214, INK, 0.25); ell(c, 0, 0, 206, 206, (0.95, 0.95, 0.98)); ell(c, 0, 0, 150, 150, (0.86, 0.87, 0.92)); c.restore()
    for k, (dx, dy, r_) in enumerate(((-66, -34, 0.2), (58, -40, 2.7), (0, -74, 0.7))): drumstick(c, 620 + dx, 1548 + dy, 0.96, r_)
    for k in range(3): q = (t * 0.45 + k * 0.33) % 1.0; scurve(c, [(590 + k * 34 + 18 * math.sin(q * 9 + j), 1440 - q * 170 - j * 26) for j in range(4)], 9, WHITE, 0.32 * math.sin(math.pi * q))
    c.save(); c.translate(260, 1552); c.scale(1, 0.2); ell(c, 0, 0, 150, 150, INK, 0.28); c.restore()
    chicken(c, 250, 1552, 1.24, t, face=1, walk=0.55 * (1 - clamp((lt - 1.2) / 0.4)), stare=stare)
    for x, y, q in ((905, 1700, 1.0),): poly(c, [(x - 74, y - 230), (x + 74, y - 230), (x + 58, y), (x - 58, y)], (0.80, 0.93, 1.0), 0.34); poly(c, [(x - 68, y - 150 + 5 * math.sin(t * 3)), (x + 68, y - 150 - 5 * math.sin(t * 3)), (x + 56, y - 8), (x - 56, y - 8)], (0.95, 0.60, 0.20), 0.85); line(c, [(x + 6, y - 40), (x + 52, y - 300)], 12, (0.95, 0.30, 0.30)); line(c, [(x - 54, y - 210), (x - 46, y - 40)], 8, WHITE, 0.6)
    c.save(); c.translate(330, 1790); c.rotate(-0.10); rr(c, -190, -70, 380, 150, 14, (0.93, 0.90, 0.84)); rr(c, -176, -56, 352, 122, 10, (0.86, 0.30, 0.26)); [line(c, [(-60 + j * 15, -92), (-60 + j * 15, -34)], 7, (0.80, 0.83, 0.88)) for j in range(4)]; line(c, [(-37, -34), (-37, 96)], 12, (0.80, 0.83, 0.88)); line(c, [(50, 96), (50, 6)], 13, (0.80, 0.83, 0.88)); blob(c, [(42, 8), (40, -86), (60, -96), (66, -40), (60, 8)], (0.88, 0.90, 0.94)); c.restore(); c.restore(); vignette(c, 0.34)


FN = {"rock": s_rock, "push": s_push, "zone": s_zone, "herd": s_herd, "arctic": s_arctic, "today": s_today, "burrow": s_burrow, "grow": s_grow,
      "gone": s_gone, "heir": s_heir, "person": s_person, "crow": s_crow, "branch": s_branch, "flock": s_flock, "dinner": s_dinner}
FLASH = {"push"}


def render(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    name, lt, d, k = scene_at(t)
    FN[name](c, t, lt, d); c.identity_matrix()
    if name in FLASH and lt < 0.14: c.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.14)); c.paint()
    elif lt < 0.1 and k > 0 and name != "heir": c.set_source_rgba(0, 0, 0, 0.40 * (1 - lt / 0.1)); c.paint()
    return surf


if __name__ == "__main__":
    if sys.argv[1] == "still":
        import os; os.makedirs(B + "st", exist_ok=True)
        for a in sys.argv[2:]: render(float(a)).write_to_png(B + f"st/{float(a):06.2f}.png")
    else:
        a0, a1, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(int(round(a0 * FPS)), int(round(a1 * FPS))): p.stdin.write(bytes(render(i / FPS).get_data()))
        p.stdin.close(); p.wait(); print("rendered", out)
