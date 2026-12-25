

# ================================================================== 7  VAMPIRES
def flake(q):
    q.set_source(lgrad(q, 0, 0, 0, 760, mix(FSK, (1.0, 0.80, 0.58), 0.4), (0.90, 0.54, 0.42))); spath(q, [(-60, 90), (300, 40), (700, 80), (1100, 30), (1500, 76), (2000, 40), (2260, 90), (2260, 1100), (-60, 1100)]); q.fill(); R = random.Random(2)
    for r in range(11):
        yy = 90 + 74 * r ** 1.12; s_ = 60 + 20 * r
        for k in range(int(2300 / s_ / 1.7) + 1): xx = k * s_ * 1.7 + (s_ if r % 2 else 0) - 50; P = [(xx + s_ * math.cos(a_) * R.uniform(0.82, 1.12), yy + s_ * 0.33 * math.sin(a_) * R.uniform(0.8, 1.15)) for a_ in [q_ * TAU / 7 for q_ in range(7)]]; blob(q, [(px, py + 9) for px, py in P], (0.78, 0.44, 0.36), 0.45); blob(q, P, mix(FSK, (1.0, 0.66, 0.52), R.uniform(0.05, 0.55)))


def s_sun(c, t, lt, d):
    HI = 0.50; DV = d - 0.42; c.save(); z = lerp(1.0, 1.10, eio(lt / d)); cam(c, 540, 1010, z); sky3(c, (0.10, 0.50, 0.90), (0.42, 0.80, 0.96), (1.0, 0.95, 0.70), 1300); srays(c, 830, 600, t, (1.0, 0.98, 0.72), 14, 0.34, 1700, 0.25); glow(c, 830, 600, 520, (1.0, 0.95, 0.60), 0.95); ell(c, 830, 600, 150, 150, (1.0, 0.92, 0.40)); ell(c, 830, 600, 126, 126, (1.0, 0.97, 0.66))
    blit(c, layer("p7a", 700, 1500, lambda q: hairtrunk(q, 300, 1420, 1600, 84, 150, mix(BROWH, (1.0, 0.84, 0.62), 0.30), 40)), 120 - 300, 1330 - 1420); blit(c, layer("flk", 2200, 1100, flake), -500, 1180); hit = clamp((lt - HI) / 0.14); dv = eio((lt - DV) / 0.26); up = back(lt / 0.34) - 1.15 * dv
    poly(c, [(770, 690), (900, 690), (700, 1420), (300, 1420)], (1.0, 0.98, 0.72), 0.50 * hit * (1 - dv)); hide = lambda sd, k, an: lerp(an, -1.22, hit) if k == 0 else an
    peek(c, 520, 1440, 262, 1.62, t, up=up, ry=104, mood="squint" if hit > 0.5 else "happy", cape=True, legs=hide, over=hit > 0.5, look=(0.4, -0.3))
    if hit > 0.4 and dv < 0.6:
        for k in range(7): v = (lt * 1.5 + k / 7) % 1; ell(c, 430 + 34 * k + 26 * math.sin(v * 6 + k), 1150 - 330 * v, 22 + 40 * v, 20 + 36 * v, (0.94, 0.94, 0.97), 0.62 * (1 - v))
        shk = 1
    c.restore()


def s_wait(c, t, lt, d):
    u = eio(lt / (d * 0.92)); light = mix(mix((0.45, 0.80, 1.0), (1.0, 0.58, 0.34), clamp(u * 2)), (0.30, 0.22, 0.62), clamp(u * 2 - 1)); c.save(); cam(c, 540, lerp(960, 1040, u), lerp(1.0, 1.10, u)); den(c, t, light, 1 - 0.5 * u); wallclock(c, 322, 862, 84, lt * 2.6)
    watch = lambda q, hx, hy: (rr(q, hx - 24, hy - 6, 40, 40, 10, (0.96, 0.96, 1.0)), rr(q, hx - 18, hy, 28, 28, 7, (0.20, 0.60, 0.86))) and None
    bored = lambda sd, k, an: (0.62 + 0.10 * math.sin(t * 6)) if (k == 0 and sd == 1) else an
    mite(c, 236, 1506 - 284 * 0.96 + 20, 0.96, t, rot=-0.05, mood="bored", look=(0.5, -0.9), stiff=1, ph=0.6); mite(c, 540, 1530 - 284 * 1.08 + 20, 1.08, t, mood="bored", look=(0.6, -0.2), stiff=1, legs=bored, hold=watch, ph=1.8); c.save(); c.translate(812, 1510); c.rotate(0.10); mite(c, 0, -284 * 0.94 + 24, 0.94, t, mood="asleep", stiff=1, ph=2.9); c.restore(); zzz(c, 890, 1080, 1.0, t, (1.0, 0.95, 0.80)); c.restore()


# ================================================================== 8  THE SAME HORMONE
def eveningroom(c, t, k=0.0):
    sky3(c, mix((0.36, 0.22, 0.56), (0.10, 0.10, 0.34), k), mix((0.92, 0.46, 0.46), (0.22, 0.20, 0.52), k), mix((1.0, 0.74, 0.46), (0.36, 0.30, 0.62), k), 1700); glow(c, 860, 620, 520, (1.0, 0.72, 0.44), 0.55 * (1 - k))


def s_hormone(c, t, lt, d):
    H_ = L("hormone", 8, "hormone", 1, 2.3); u = eio(lt / d); c.save(); cam(c, lerp(540, 640, u), lerp(980, 1090, u), lerp(1.0, 1.42, u)); eveningroom(c, t); bigface(c, 540, 1010, 1.12, t, cap=False, lid=lerp(0.18, 0.46, u), look=(0.2, 0.1), mouth="flat", blink=False)
    nightfx(c, 0.42, (0.62, 0.46, 0.72)); R = random.Random(4)
    for k in range(17):
        x0 = 540 + R.uniform(-380, 380); y0 = 1010 + R.choice((R.uniform(130, 400), R.uniform(-230, -180), R.uniform(120, 300))); s0 = R.uniform(0.10, 1.9); v = lt - s0
        if v <= 0: continue
        g_ = ease(v / 0.5); r = R.uniform(26, 40) * g_; ell(c, x0, y0, 24 * g_, 11 * g_, (0.46, 0.20, 0.40), 0.55 * (1 - clamp((v - 0.6) / 0.6))); melo(c, x0 + 16 * math.sin(t * 1.8 + k), y0 - 20 - 64 * max(0, v - 0.30), r, t, k, a=1 - clamp((v - 2.2) / 0.6))
    c.restore(); chip(c, "MELATONIN", (0.42, 0.32, 0.86), CHY - 70, clamp((lt - H_) / 0.2), 60)


def s_tellyou(c, t, lt, d):
    BD = L("tellyou", 8, "bed", 1, 1.06); y_ = eio(clamp((lt - 0.12) / 0.45)) * (1 - 0.65 * eio((lt - BD - 0.18) / 0.3)); u = lt / d; c.save(); cam(c, 540, 960, lerp(1.0, 1.07, u)); eveningroom(c, t, 0.75); pl = back((lt - 0.30) / 0.4)
    c.save(); c.translate(0, (1 - pl) * 900); rr(c, -60, 640, 1200, 900, 190, (0.80, 0.84, 0.98)); rr(c, -20, 680, 1120, 820, 160, (0.92, 0.94, 1.0)); c.restore(); bigface(c, 540, 1100, 0.96, t, cap=False, lid=lerp(0.50, 1.0, eio((lt - 0.15) / 0.55)), mouth="yawn", mk=y_, brow=0.9 * y_, blink=False)
    q_ = clamp((lt - BD + 0.42) / 0.24); nightcap(c, 540, lerp(250, 905, q_ ** 2) , 0.95, t) if q_ > 0 else None; nightfx(c, 0.36, (0.50, 0.46, 0.86)); [melo(c, x + 14 * math.sin(t * 2 + k), y - 24 * lt, r, t, k) for k, (x, y, r) in enumerate(((120, 760, 34), (950, 860, 40), (90, 1240, 30), (990, 1330, 32)))]; c.restore()


def alarmdrop(c, x, y, r, t, ring):
    """The same drop, but for the mites it is an alarm clock."""
    c.save(); c.translate(x + 9 * math.sin(t * 70) * ring, y); c.rotate(0.10 * math.sin(t * 60) * ring); [ell(c, sd * r * 0.52, -r * 1.02, r * 0.40, r * 0.34, GOLD) or line(c, [(sd * r * 0.52, -r * 0.8), (sd * r * 0.62, -r * 0.5)], r * 0.13, (0.80, 0.52, 0.14)) for sd in (-1, 1)]; [line(c, [(sd * r * 0.55, r * 0.9), (sd * r * 0.80, r * 1.34)], r * 0.16, (0.80, 0.52, 0.14)) for sd in (-1, 1)]; melo(c, 0, 0, r, t)
    if ring > 0: [c.new_path() or c.arc(sd * r * 0.4, -r * 0.8, r * (0.62 + 0.24 * k), (-2.36 if sd < 0 else -0.78) - 0.50, (-2.36 if sd < 0 else -0.78) + 0.50) or c.set_line_width(r * 0.11) or c.set_source_rgba(1.0, 0.94, 0.62, ring * (0.5 + 0.5 * math.sin(t * 34 + k * 2))) or c.stroke() for sd in (-1, 1) for k in range(3)]
    c.restore()


def s_tellthem(c, t, lt, d):
    UP = L("tellthem", 8, "get", 1, 1.14) - 0.10; c.save(); u = eio(lt / d); cam(c, 540, 1060, lerp(1.16, 1.04, u)); den(c, t, (0.34, 0.26, 0.72), 0.9); rg = clamp((lt - 0.34) / 0.10); wake = lt > UP; dy = lerp(420, 1010, eio(lt / 0.34)); jp = math.sin(math.pi * clamp((lt - UP) / 0.40)) if wake else 0
    for k, (x, s, rot) in enumerate(((300, 1.06, -0.13), (784, 1.08, 0.15))):
        c.save(); c.translate(x, 1520); c.rotate(rot * (1 - eio((lt - UP) / 0.2))); arms = (lambda sd, j, an: an - 0.75 * eio((lt - UP) / 0.25)) if wake else None
        mite(c, 0, -284 * s + 20 - 150 * (math.sin(math.pi * clamp((lt - UP - 0.05 * k) / 0.40)) if wake else 0), s, t, mood="shock" if wake and lt < UP + 0.42 else ("grin" if wake else "asleep"), stiff=1, legs=arms, ph=0.6 + k * 1.3, look=(0.5 if k == 0 else -0.5, -0.4)); c.restore()
    if not wake: zzz(c, 330, 1060, 0.9, t); zzz(c, 850, 1060, 0.9, t + 0.5)
    alarmdrop(c, 540, dy + 20 * math.sin(t * 3), 118, t, rg); c.restore()


# ================================================================== 9  ACROSS YOUR FACE IN THE DARK
NSK = (0.47, 0.41, 0.70); NRIM = (0.80, 0.84, 1.0)


def profbase(q):
    q.translate(900, 0); xs = [-900 + 8 * k for k in range(401)]; q.set_source(lgrad(q, 0, 830, 0, 1900, mix(NSK, WHITE, 0.12), (0.20, 0.17, 0.42))); q.new_path(); q.move_to(-900, 2300); [q.line_to(x, prof(x)) for x in xs]; q.line_to(2300, 2300); q.close_path(); q.fill_preserve(); q.save(); q.clip()
    glow(q, 560, 1330, 300, (0.86, 0.36, 0.56), 0.34); R = random.Random(3); [ell(q, x, prof(x) + R.uniform(24, 420), R.uniform(2, 5), R.uniform(2, 4), (0.24, 0.18, 0.44), 0.5) for x in (R.uniform(-300, 1380) for _ in range(330))]
    blob(q, [(-900, 1360), (-560, 1360), (-380, 1290), (-280, 1250), (-250, 1330), (-300, 1450), (-280, 1600), (-330, 1800), (-300, 2300), (-900, 2300)], (0.09, 0.07, 0.19)); [scurve(q, [(-420 + 14 * k, 1290 + 60 * k), (-560 + 10 * k, 1380 + 70 * k), (-760, 1420 + 90 * k)], 8, (0.26, 0.22, 0.44), 0.6) for k in range(7)]
    scurve(q, [(286, 1196), (330, 1236), (392, 1250), (440, 1236)], 13, (0.12, 0.09, 0.24)); [line(q, [(300 + 34 * k, 1214 + 12 * k - 3 * k * k), (292 + 36 * k, 1244 + 14 * k - 3 * k * k)], 8, (0.12, 0.09, 0.24)) for k in range(4)]; scurve(q, [(1026, 1064), (980, 1088), (930, 1092)], 11, (0.36, 0.16, 0.38)); scurve(q, [(836, 1000), (800, 1010), (770, 980), (776, 950)], 9, (0.30, 0.24, 0.50)); ell(q, 822, 984, 20, 13, (0.18, 0.12, 0.32)); q.restore()
    line(q, [(x, prof(x) + 3) for x in xs], 9, NRIM, 0.85)
    for k in range(34): x = R.uniform(96, 300); y = prof(x); q_ = R.uniform(0.2, 0.9); scurve(q, [(x, y + 6), (x + 14 * q_, y - 22), (x + 36 * q_, y - R.uniform(34, 62))], R.uniform(6, 9), mix((0.09, 0.07, 0.19), NRIM, R.random() * 0.22))
    q.set_source_rgba(0.62, 0.66, 0.96, 1); spath(q, [(-980, 1540), (-600, 1560), (-300, 1660), (200, 1720), (900, 1700), (1500, 1560), (2300, 1500), (2400, 2300), (-980, 2300)]); q.fill(); [scurve(q, [(-900 + 420 * k, 1700 + 30 * (k % 2)), (-700 + 420 * k, 1760), (-540 + 420 * k, 1740)], 10, (0.44, 0.48, 0.82), 0.7) for k in range(7)]


def lantern(c, x, y, s, t):
    glow(c, x, y, 150 * s, (1.0, 0.82, 0.40), 0.75); line(c, [(x, y - 40 * s), (x, y - 20 * s)], 5 * s, (0.86, 0.66, 0.26)); rr(c, x - 17 * s, y - 22 * s, 34 * s, 46 * s, 9 * s, (0.80, 0.56, 0.20)); rr(c, x - 12 * s, y - 16 * s, 24 * s, 34 * s, 6 * s, (1.0, 0.95, 0.66))


def s_walk(c, t, lt, d):
    CL, WK, DK, DT = L("walk", 9, "climb", 1, 0.5), L("walk", 9, "walk", 1, 1.5), L("walk", 9, "dark", 1, 2.9), L("walk", 9, "date", 1, 4.2); X = lerp(300, 640, eio((lt - WK) / (DT - WK + 0.1))); x_, y_, z_, r_ = keys(lt, [(0, 520, 1010, 1.0, 0.0), (WK, 470, 980, 1.16, 0.0), (DK + 0.3, 600, 900, 1.32, 0.0), (DT - 0.1, 740, 880, 1.62, 0.0), (d, 752, 872, 1.74, 0.0)])
    c.save(); sky3(c, (0.05, 0.05, 0.20), (0.13, 0.13, 0.40), (0.36, 0.28, 0.62), 1500); starfield(c, t, 1.0, 80, 5); c.save(); cam(c, lerp(540, x_, 0.35), lerp(960, y_, 0.35), 1 + (z_ - 1) * 0.35); glow(c, 760, 640, 560, (0.80, 0.84, 1.0), 0.50); ell(c, 760, 640, 190, 190, (0.98, 0.96, 0.84)); [ell(c, 760 + a_, 640 + b_, r, r * 0.9, (0.88, 0.85, 0.72), 0.7) for a_, b_, r in ((-60, -50, 38), (50, 30, 50), (-40, 80, 26), (80, -80, 22))]; c.restore()
    cam(c, x_, y_, z_, r_); blit(c, layer("prof", 3200, 2300, profbase), -900, 0)
    for k, (x0, v, s, ph) in enumerate(((60, 96, 0.40, 0.4), (-130, 90, 0.38, 1.7), (470, 0, 0.0, 0), (985, -40, 0.32, 3.0), (1230, -66, 0.36, 4.4), (196, 74, 0.34, 5.2), (590, 22, 0.32, 2.4))):
        if s == 0: continue
        cu = back((lt - CL - 0.10 * k) / 0.34); w = clamp((lt - WK) / 0.3); xx = x0 + v * max(0, lt - WK)
        if cu > 0: onprof(c, xx, s, t, dy=6 + 190 * (1 - cu), face=1 if v > 0 else -1, walk=w * 0.9, ph=ph, mood="grin", look=(0.4, 0), hold=(lambda q, hx, hy: lantern(q, hx, hy, 1.5, t)) if k in (0, 4, 5) else None)
    cu = back((lt - CL + 0.05) / 0.32); arrive = clamp((lt - DT + 0.05) / 0.2)
    if cu > 0: onprof(c, X, 0.46, t, dy=6 + 190 * (1 - cu), walk=clamp((lt - WK) / 0.3) * (1 - arrive) * 1.0, mood="love" if arrive > 0.5 else "happy", look=(0.6, -0.1), hold=lambda q, hx, hy: rose(q, hx, hy, 1.7, 0.2))
    bow = lambda q: (blob(q, [(0, -22), (-46, -52), (-50, 0)], (0.98, 0.36, 0.56)), blob(q, [(0, -22), (46, -52), (50, 0)], (0.98, 0.36, 0.56)), ell(q, 0, -24, 13, 13, (0.86, 0.22, 0.44))) and None
    onprof(c, 806, 0.44, t, face=-1, dy=-26, mood="love" if arrive > 0.5 else "happy", look=(0.2, -0.4) if lt < DT - 0.4 else (0.6, 0), ph=2.2, col=(0.98, 0.86, 0.92), hat=bow)
    if arrive > 0: [heart(c, 730 + 30 * k + 20 * math.sin(t * 3 + k), 700 - 90 * ((lt - DT) * 0.9 + k * 0.25) % 220 - 0, 18 + 5 * k, a=min(1, arrive), rot=0.2 * math.sin(t * 4 + k)) for k in range(3)]
    c.restore(); a_ = clamp((lt - WK - 0.25) / 0.2) * (1 - clamp((lt - DK - 0.55) / 0.2)); chip(c, "12 MM AN HOUR", (0.24, 0.22, 0.56), CHY - 70, a_, 58)


# ================================================================== 10  DINNER FOR TWO
def s_date(c, t, lt, d):
    WH = L("date", 10, "while", 1, 2.5) - 0.05; o = eio((lt - WH - 0.10) / 0.22); x_, y_, z_, r_ = keys(lt, [(0, 540, 1090, 1.72, 0.0), (WH - 0.2, 540, 1080, 1.60, 0.0), (WH + 0.35, 540, 1000, 1.02, 0.0), (d, 540, 990, 1.0, 0.0)]); c.save(); sky3(c, (0.20, 0.20, 0.50), (0.24, 0.22, 0.54), (0.30, 0.24, 0.56)); cam(c, x_, y_, z_, r_); rr(c, -200, 300, 1480, 1800, 200, (0.74, 0.78, 0.96))
    bigface(c, 540, 960, 1.78, t, cap=False, lid=1.0, lidR=1.0 - 0.72 * o, cross=o, mouth="sleep" if o < 0.3 else "wavy", breathe=1.0, coat=False, blink=False); c.save(); nightfx(c, 1.0, (0.40, 0.40, 0.78)); c.restore()
    TY = 1192 + 2 * math.sin(t * 2); fl = 0.85 + 0.15 * math.sin(t * 21); glow(c, 540, TY - 90, 420, (1.0, 0.68, 0.32), 0.62 * fl); glow(c, 540, TY - 90, 170, (1.0, 0.86, 0.50), 0.55 * fl); fr = o > 0.5
    mite(c, 420, TY - 60, 0.50, t, rot=0.12, stiff=1, mood="shock" if fr else "love", look=(0.2, -1.0) if fr else (0.9, 0), hold=None if fr else (lambda q, hx, hy: rose(q, hx, hy, 1.5, 0.3)), wave=0.0); bow = lambda q: (blob(q, [(0, -150), (-54, -190), (-58, -126)], (0.98, 0.36, 0.56)), blob(q, [(0, -150), (54, -190), (58, -126)], (0.98, 0.36, 0.56)), ell(q, 0, -154, 15, 15, (0.86, 0.22, 0.44))) and None
    mite(c, 660, TY - 60, 0.50, t, rot=-0.12, stiff=1, mood="shock" if fr else "love", look=(-0.2, -1.0) if fr else (-0.9, 0), ph=1.2, col=(0.98, 0.86, 0.92), hat=bow)
    rect(c, 534, TY - 20, 12, 74, (0.46, 0.26, 0.20)); ell(c, 540, TY - 22, 74, 19, (0.94, 0.94, 1.0)); poly(c, [(466, TY - 22), (614, TY - 22), (600, TY + 22), (570, TY + 8), (540, TY + 24), (510, TY + 8), (480, TY + 22)], (0.90, 0.24, 0.32)); ell(c, 540, TY - 22, 74, 18, (0.98, 0.98, 1.0)); rect(c, 534, TY - 72, 12, 48, (1.0, 0.95, 0.84)); blob(c, [(540, TY - 108 - 5 * fl), (550, TY - 86), (540, TY - 74), (530, TY - 86)], (1.0, 0.76, 0.24)); [ell(c, 540 + sd * 38, TY - 24, 14, 5, (0.80, 0.84, 0.94)) for sd in (-1, 1)]
    for k in range(5): v = (lt * 0.55 + k / 5) % 1; heart(c, 540 + 74 * math.sin(k * 2.1 + v * 3), TY - 130 - 210 * v, 15 + 9 * v, a=(1 - v) * (1 - o), rot=0.3 * math.sin(v * 8 + k))
    c.restore()


# ================================================================== 11  THE TOILET QUESTION
def dusk(c, t):
    sky3(c, (0.24, 0.20, 0.52), (0.74, 0.40, 0.56), (1.0, 0.74, 0.52), 1350); starfield(c, t, 0.5, 40, 3); [blit(c, layer(f"dk{k}", 700, 1500, lambda q: hairtrunk(q, 300, 1420, 1600, w_, ln, mix(BROWH, (0.80, 0.46, 0.56), hz), 40 + k)), X - 300, Y - 1420) for k, (X, Y, w_, ln, hz) in enumerate(((70, 1290, 84, 160, 0.35), (1000, 1270, 76, 120, 0.45), (820, 1230, 50, 90, 0.62)))]; blit(c, layer("flk", 2200, 1100, flake), -420, 1180)


def s_loo(c, t, lt, d):
    u = lt / d; c.save(); cam(c, 540, 1010, lerp(1.02, 1.12, eio(u))); dusk(c, t); outhouse(c, 700, 1560, 1.16, t, never=True); cobweb(c, 486, 1010, 0.86, 0.85); c.save(); c.translate(700, 1000); c.rotate(-0.05); sign(c, 0, 0, 330, 92, "NEVER USED", (0.70, 0.18, 0.20), 46); c.restore()
    hop = abs(math.sin(t * 9)); cr = lambda sd, k, an: (2.5 if k == 3 else an) ; mite(c, 262, 1600 - 284 * 1.12 - 26 * hop, 1.12, t, rot=0.07 * math.sin(t * 9), mood="strain", stiff=0.4, bend=0.5, legs=cr); [ell(c, 330 + 26 * k, 1120 - 40 * ((lt * 2 + k * 0.4) % 1), 8, 12, (0.60, 0.86, 1.0), 0.9 * (1 - (lt * 2 + k * 0.4) % 1)) for k in range(2)]; c.restore()


def s_scope(c, t, lt, d):
    AG = L("scope", 11, "again", 1, 2.4) - 0.10; c.save(); cam(c, 540, 960, lerp(1.0, 1.06, eio(lt / d))); blit(c, layer("lab", 1900, 2100, lambda q: labwall(q, 1900)), -380, -60); rect(c, -100, 1500, 1300, 700, (0.62, 0.42, 0.28)); rect(c, -100, 1500, 1300, 30, (0.80, 0.58, 0.40))
    X, Y, R_ = 610, 810, 398; ell(c, X + 8, Y + 14, R_ + 34, R_ + 34, (0, 0, 0), 0.22); ell(c, X, Y, R_ + 32, R_ + 32, (0.24, 0.28, 0.38)); ell(c, X, Y, R_ + 10, R_ + 10, (0.86, 0.90, 0.95)); c.save(); c.new_path(); c.arc(X, Y, R_, 0, TAU); c.clip(); g = cairo.RadialGradient(X, Y, 40, X, Y, R_); g.add_color_stop_rgb(0, 0.94, 1.0, 0.92); g.add_color_stop_rgb(1, 0.42, 0.74, 0.62); c.set_source(g); c.paint()
    R = random.Random(2); [ell(c, X + R.uniform(-400, 400), Y + R.uniform(-400, 400), R.uniform(8, 34), R.uniform(8, 30), (0.30, 0.62, 0.52), 0.14) for _ in range(26)]; q_ = eio((lt - 0.5) / (AG - 0.5)); mite(c, X + lerp(20, 196, q_), Y + lerp(-10, -252, q_), lerp(1.24, 1.66, q_), t, rot=0.50, walk=0.35, mood="worry" if lt > AG else "happy", look=(-0.2, 0.9) if q_ > 0.5 else (0, 0), bend=0.12)
    c.restore(); a_ = back((lt - AG) / 0.22)
    if a_ > 0: c.new_path(); c.arc(X - 30, Y + 150, 104 * a_, 0, TAU); c.set_line_width(17); c.set_source_rgb(*RED); c.stroke(); arrow(c, X + 300, Y + 372, X + 92, Y + 208, RED, 30, min(1, a_)); txt(c, "?" if lt < AG + 0.42 else "!", X + 352, Y + 440, 170 * a_, RED, stroke=16)
    scopeprop(c, 640, 1800, 1.12); guy(c, 300, 1930, 1.60, t, lean=0.32, jacket=COAT, armF=1.45, elbF=0.35, armB=0.9, elbB=0.6, mood="calm" if lt < AG else "scared"); c.restore()


def s_flush(c, t, lt, d):
    SO = L("flush", 11, "sorry", 1, 1.4) - 0.06; op = back((lt - 0.10) / 0.28); out_ = eio((lt - 0.34) / 0.55); c.save(); x_, y_, z_, r_ = keys(lt, [(0, 600, 1040, 1.10, 0.0), (SO - 0.1, 560, 1060, 1.14, 0.0), (SO + 0.3, 430, 1150, 1.62, 0.0), (d, 420, 1150, 1.70, 0.0)]); cam(c, x_, y_, z_, r_); dusk(c, t); glow(c, 700, 1300, 460 * op, (1.0, 0.86, 0.50), 0.55); outhouse(c, 700, 1560, 1.16, t, open_=min(1, op))
    news = lambda q, hx, hy: (q.save(), q.translate(hx + 6, hy + 10), q.rotate(0.3), rect(q, -44, -58, 92, 112, WHITE), rect(q, -34, -48, 72, 15, INK), [rect(q, -34, -24 + 14 * k, 72, 6, (0.60, 0.63, 0.70)) for k in range(5)], q.restore()) and None
    sy = lt > SO; mx = lerp(690, 372, out_); mite(c, mx, 1604 - 284 * 1.10 - 18 * abs(math.sin(t * 9)) * (out_ < 0.98), 1.10, t, rot=-0.05 * math.sin(t * 9) * (out_ < 0.98), mood="sorry" if sy else "happy", look=(0, 0.1) if sy else (-0.6, 0), stiff=1, hold=news)
    if op > 0.6: line(c, [(700, 1552), (560 + 30 * math.sin(t), 1590), (mx + 30, 1600)], 20, WHITE, 0.95)
    for k in range(4): v = (lt * 0.8 + k / 4) % 1; scurve(c, [(800 + 40 * k + 16 * math.sin(j * 1.2 + t * 5), 1120 - 150 * v - 24 * j) for j in range(5)], 10, (0.56, 0.78, 0.30), 0.7 * math.sin(math.pi * v) * min(1, op))
    c.restore()
