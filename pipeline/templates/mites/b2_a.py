MICRO = mix(FSK, (1.0, 0.62, 0.54), 0.34)


def srays(c, x, y, t, col, n=16, a=0.12, r=1900, sp=0.05):
    for k in range(n): an = k * TAU / n + t * sp; poly(c, [(x, y), (x + r * math.cos(an), y + r * math.sin(an)), (x + r * math.cos(an + TAU / n / 2), y + r * math.sin(an + TAU / n / 2))], col, a)


def lensedge(c, a=0.85):
    """The rim of the glass, seen from inside: tells the eye that we are looking through a lens."""
    g = cairo.RadialGradient(540, 960, 760, 540, 960, 1130); g.add_color_stop_rgba(0, 0.16, 0.03, 0.10, 0.0); g.add_color_stop_rgba(1, 0.16, 0.03, 0.10, a); c.set_source(g); c.paint()


def lensin(c, t, lt, jump=0.0):
    blit(c, layer("lensk", 700, 700, lambda q: (q.translate(350, 350), skinpoly(q, -350, -350, 350, 350, 82, 5, MICRO), hairtrunk(q, -196, 190, 640, 62, -70, seed=4), hairtrunk(q, 236, 300, 760, 54, 60, seed=6)), 1.8), -350, -350); glow(c, 0, 20, 260, WHITE, 0.40)
    peek(c, 190, -96, 60, 0.40, t, up=0.42 + 0.58 * back((lt - 0.95) / 0.30), mood="happy", wave=1.0, ph=1.0); peek(c, -150, -128, 54, 0.36, t, up=0.40 + 0.60 * back((lt - 1.42) / 0.30), mood="grin", wave=1.0, ph=2.0)
    hole(c, 150, 190, 56, 23); mite(c, 8, 0 - 36 * jump, 0.98 + 0.06 * jump, t, rot=0.10 * math.sin(t * 3), wave=1.0, mood="grin", look=(0.0, 0.2), bend=0.45, ph=0.4)


# ================================================================== 0  THEY ARE ON YOUR FACE
def s_hook(c, t, lt, d):
    A = WORD(0, "animals", 1, 0.5); F_ = WORD(0, "face", 1, 1.8); g = cairo.RadialGradient(540, 860, 60, 540, 860, 1300); g.add_color_stop_rgb(0, 0.60, 0.93, 0.90); g.add_color_stop_rgb(1, 0.05, 0.42, 0.52); c.set_source(g); c.paint(); srays(c, 540, 900, t, WHITE, a=0.12)
    push = eio((lt - (d - 0.50)) / 0.50); wow = tw(t, F_, 0.16); c.save(); cam(c, lerp(540, 586, push), lerp(960, 1282, push), lerp(1.0 + 0.055 * lt / d, 3.9, push ** 1.8), lerp(-0.012 + 0.02 * lt / d, 0.0, push))
    bigface(c, 540, 975, 1.12, t, look=(0.22, 0.75), cross=0.72, mouth="o" if wow > 0 else "wavy", mk=back(wow), brow=0.25 + 0.75 * wow, browin=-0.55, pup=1.0 - 0.42 * wow, blink=False)
    sw = (lt * 0.34) % 1; ell(c, 868, 760 + 170 * sw, 13, 19, (0.62, 0.88, 1.0), 0.9 * (1 - sw)); ell(c, 864, 754 + 170 * sw, 4, 6, WHITE, 0.9 * (1 - sw))
    j = math.sin(math.pi * clamp((t - A) / 0.34)); lens(c, 586 + 7 * math.sin(t * 1.9), 1282 + 6 * math.cos(t * 1.6), 300, 0.96, lambda q: lensin(q, t, lt, j)); c.restore()


# ================================================================== 1  NOT GERMS. ANIMALS. EIGHT LEGS
def s_legs(c, t, lt, d):
    G, AN, EI = L("legs", 1, "germs", 1, 0.4), L("legs", 1, "animals", 1, 1.4), L("legs", 1, "eight", 1, 2.5) - 0.10; c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 960, 1.10, 0.0), (AN - 0.1, 540, 960, 1.0, 0.0), (AN + 0.5, 540, 930, 1.05, 0.0), (d, 540, 900, 1.13, 0.0)]); cam(c, x_, y_, z_, r_)
    blit(c, layer("legsk", 1500, 2300, lambda q: (skinpoly(q, 0, 0, 1500, 2300, 168, 11, MICRO, lw=8), hairtrunk(q, 250, 1560, 1700, 118, -170, seed=8), hairtrunk(q, 1290, 2140, 2300, 132, 130, seed=9), glow(q, 750, 1130, 760, (1.0, 0.90, 0.74), 0.60))), -210, -190)
    pop = eio((lt - G - 0.20) / 0.22)
    for k, (gx, gy, s) in enumerate(((222, 640, 1.10), (862, 610, 1.05), (196, 1380, 1.0), (892, 1360, 1.15))):
        if pop < 1: germ(c, gx + (gx - 540) * 0.9 * pop, gy + (gy - 960) * 0.5 * pop, s * (1 + 0.25 * pop), t, k, 1 - pop, ph=k * 1.3); cross(c, gx + (gx - 540) * 0.9 * pop, gy + (gy - 960) * 0.5 * pop, 92 * back(clamp((lt - G + 0.03 - 0.03 * k) / 0.14)), RED, 24, (1 - pop) if lt > G - 0.03 + 0.03 * k else 0)
    jp = math.sin(math.pi * clamp((lt - AN) / 0.36)); eg = clamp((lt - EI) / 0.18); mite(c, 540, 960 - 60 * jp, 1.96 + 0.10 * jp, t, mood="grin" if lt > AN else "happy", wave=1.0 if lt < EI - 0.1 else 0.0, look=(0, 0.15) if lt > EI else (0.6 * math.sin(lt * 5), 0), bend=0.32 * (1 - 0.8 * eg), legs=(lambda sd, k, an: lerp(an, 1.12 + 0.24 * k, eg)))
    for i in range(8):
        a = clamp((lt - EI - 0.085 * i) / 0.13)
        if a <= 0: continue
        sd, k = (-1 if i < 4 else 1), i % 4; an = 1.12 + 0.24 * k; X, Y = 540 + sd * 1.96 * (42 + 48 * math.sin(an) + 74 * math.sin(an + 0.30)), 960 + 1.96 * (-92 + 34 * k - 48 * math.cos(an) - 74 * math.cos(an + 0.30)); X += sd * 34; Y += (k - 1.2) * 34; b_ = back(a)
        ell(c, X, Y + 5, 45 * b_, 45 * b_, (0, 0, 0), 0.20); ell(c, X, Y, 44 * b_, 44 * b_, INK); ell(c, X, Y, 37 * b_, 37 * b_, GOLD); txt(c, str(i + 1), X, Y, 50 * b_, INK)
    sp = back((lt - AN - 0.10) / 0.40); c.restore()
    if lt > AN + 0.05: spiderlet(c, 912, lerp(-160, 470, sp), 0.95, t, thread=1100); lab(c, 660, 462, "MY COUSIN", INK, clamp((lt - AN - 0.42) / 0.18), 42)
    lensedge(c)


# ================================================================== 2  THE QUEUE
def labwall(q, w):
    rect(q, 0, 0, w, 1500, (0.80, 0.93, 0.92)); [rect(q, 0, y, w, 4, (0.68, 0.84, 0.85)) for y in range(60, 1440, 108)]; [rect(q, x + (54 if j % 2 else 0), 60 + 108 * j, 4, 108, (0.68, 0.84, 0.85)) for j in range(13) for x in range(0, w, 216)]
    q.set_source(lgrad(q, 0, 1400, 0, H, (0.40, 0.66, 0.70), (0.20, 0.42, 0.50))); q.rectangle(0, 1440, w, 700); q.fill(); rect(q, 0, 1418, w, 26, (0.30, 0.54, 0.60)); [poly(q, [(x, 1444), (x + 6, 1444), (w / 2 + (x + 3 - w / 2) * 1.8 + 6, 2100), (w / 2 + (x + 3 - w / 2) * 1.8 - 6, 2100)], WHITE, 0.12) for x in range(0, w, 180)]; [rect(q, 0, y, w, 4, WHITE, 0.12) for y in (1500, 1580, 1690, 1830)]


def s_queue(c, t, lt, d):
    c.save(); x_, y_, z_, r_ = keys(lt, [(0, 520, 1010, 1.12, 0.0), (d, 590, 1000, 1.0, 0.0)]); cam(c, x_, y_, z_, r_); blit(c, layer("lab", 1900, 2100, lambda q: labwall(q, 1900)), -380, -60)
    AX, FY = 560, 1500; [rr(c, AX + sd * 172 - 34, 640, 68, 870, 20, (0.50, 0.57, 0.68)) for sd in (-1, 1)]; [rr(c, AX + sd * 172 - 20, 668, 18, 820, 9, (0.80, 0.86, 0.94)) for sd in (-1, 1)]
    sp, gap = 330.0, 214; hits = []
    for i in range(16):
        X = 1330 - i * gap + lt * sp
        if not -220 < X < 1320: continue
        past = (X - AX) / sp; folk(c, i, X, FY + 6, 1.05, t, walk=0.85, mood="happy" if past < 0 else "worried", armF=0.35, armB=-0.35); mitebadge(c, X + 6, FY - 640 - 10 * math.sin(t * 5 + i), 62, t, past / 0.16, ph=i)
        if 0 < past < 0.30: hits.append(past)
    fl = max([1 - h / 0.30 for h in hits] + [0]); poly(c, [(AX - 138, 716), (AX + 138, 716), (AX + 138, 1500), (AX - 138, 1500)], (0.40, 1.0, 0.72), 0.12 + 0.30 * fl); rect(c, AX - 138, 760 + 700 * (0.5 + 0.5 * math.sin(t * 7)), 276, 8, (0.30, 1.0, 0.62), 0.9)
    rr(c, AX - 246, 566, 492, 158, 30, (0.36, 0.42, 0.54)); rr(c, AX - 226, 584, 452, 122, 18, (0.05, 0.10, 0.14)); n_ = int(2000 * ease(lt / (d * 0.72))); txt(c, "2,000+" if lt > d * 0.70 else f"{n_:,}", AX, 646, 92, (0.36, 1.0, 0.60)); [ell(c, AX + sd * 210, 548, 22, 22, mix((0.30, 0.20, 0.20), (1.0, 0.30, 0.26), fl)) for sd in (-1, 1)]
    if fl > 0: glow(c, AX, 560, 320, (1.0, 0.4, 0.3), 0.30 * fl)
    def board(q, x, y): q.save(); q.translate(x, y); q.rotate(-0.5); rr(q, -62, -120, 124, 160, 10, (0.56, 0.36, 0.20)); rect(q, -50, -100, 100, 128, WHITE); [rect(q, -20, -84 + 24 * k, 60, 7, (0.70, 0.74, 0.80)) for k in range(5)]; [line(q, [(-42, -81 + 24 * k), (-36, -74 + 24 * k), (-26, -90 + 24 * k)], 6, GREEN) for k in range(min(5, int(lt * 2.2)))]; q.restore()
    guy(c, 190, 1890, 1.55, t, armF=1.35 + 0.05 * math.sin(t * 6), elbF=0.75, armB=0.9, elbB=1.0, mood="happy", jacket=COAT, holdF=board); c.restore()


def cobweb(q, x, y, s, a=0.9):
    q.save(); q.translate(x, y); SS(q, s)
    for k in range(6): an = math.pi / 2 * k / 5; line(q, [(0, 0), (190 * math.cos(an), 190 * math.sin(an))], 3.4, WHITE, a)
    for r in (50, 92, 134, 172): P = [(r * math.cos(math.pi / 2 * k / 5), r * math.sin(math.pi / 2 * k / 5)) for k in range(6)]; [scurve(q, [P[k], ((P[k][0] + P[k + 1][0]) / 2 * 0.90, (P[k][1] + P[k + 1][1]) / 2 * 0.90), P[k + 1]], 3, WHITE, a) for k in range(5)]
    q.restore()


def s_nobody(c, t, lt, d):
    u = eio((lt - 0.62) / 0.62); c.save(); cam(c, lerp(560, 1700, u), 1010, lerp(1.0, 1.04, u) + 0.05 * lt / d); blit(c, layer("lab2", 2500, 2100, lambda q: labwall(q, 2500)), -100, -60)
    for r in range(3):
        for k in range(7): folk(c, r * 3 + k * 7 + r, 96 + 150 * k + 60 * (r % 2), 1330 + 150 * r, 1.02 + 0.06 * r, t, mood="happy" if (k + r) % 3 else "calm", armF=0.2, armB=-0.2, phase=k + r * 2.0)
        for k in range(7): mitebadge(c, 100 + 150 * k + 60 * (r % 2), 1330 + 150 * r - 600 - 20 * r - 8 * math.sin(t * 4 + k + r), 46, t, (lt + 0.6 - 0.05 * k) / 0.2, ph=k + r) if r == 0 else None
    [rr(c, x - 9, 1470, 18, 260, 9, GOLD) or ell(c, x, 1466, 20, 20, GOLD) for x in (60, 420, 780, 1130)]; [scurve(c, [(60 + 360 * k, 1500), (240 + 360 * k, 1580), (420 + 355 * k, 1500)], 20, (0.76, 0.14, 0.20)) for k in range(3)]
    sign(c, 560, 520, 560, 150, "FACE MITES", (0.16, 0.56, 0.44), 78); [line(c, [(560 + sd * 200, 446), (560 + sd * 200, 0)], 6, STEEL_D) for sd in (-1, 1)]
    poly(c, [(1560, 0), (1840, 0), (2090, 1650), (1310, 1650)], (1.0, 0.98, 0.80), 0.34); ell(c, 1700, 1650, 390, 66, (1.0, 0.98, 0.80), 0.40); sign(c, 1700, 520, 620, 150, "NO FACE MITES", (0.70, 0.18, 0.20), 72); [line(c, [(1700 + sd * 230, 446), (1700 + sd * 230, 0)], 6, STEEL_D) for sd in (-1, 1)]
    CH = (0.62, 0.38, 0.22); [rr(c, x, 1330, 26, 320, 8, mix(CH, INK, 0.2 if x in (1590, 1784) else 0)) for x in (1590, 1784, 1560, 1814)]; rr(c, 1540, 1310, 320, 44, 14, CH); [rr(c, x, 980, 30, 350, 10, CH) for x in (1552, 1818)]; [rr(c, 1560, 1000 + 96 * k, 280, 40, 12, mix(CH, WHITE, 0.12)) for k in range(3)]; cobweb(c, 1584, 1356, 1.1, 0.95); cobweb(c, 1560, 1010, 0.9, 0.8); spiderlet(c, 1764, 1196 + 14 * math.sin(t * 2), 0.42, t, thread=430)
    guy(c, 1968 + 20 * (1 - u), 1770, 1.38, t, face=-1, armF=1.0 + 0.1 * math.sin(t * 8), elbF=1.2, armB=-1.0, elbB=-1.2, mood="worried", jacket=COAT); c.restore()


# ================================================================== 3  SO LET US SHRINK
def s_shrink(c, t, lt, d):
    S_ = L("shrink", 3, "shrink", 1, 0.5) - 0.04; u = clamp((lt - S_) / (d - S_ - 0.06)); z = math.exp(eio(u) * math.log(26.0)); c.save(); sky3(c, (0.18, 0.56, 0.70), (0.44, 0.82, 0.84), (0.98, 0.90, 0.72), 1700)
    # the world, centred on the eyebrow, grows; Red Cap stays the same size on screen
    fx, fy = lerp(300, 540, eio(u)), lerp(1500, 1560, eio(u)); WX, WY = 640 - 165 * 0.62, 900 - 196 * 0.62; ox, oy = lerp(0, 1, eio(u * 1.4)), lerp(0, 1, eio(u * 1.4)); c.save(); px, py = lerp(540, 540, ox), lerp(960, 1540, oy); qx, qy = lerp(540, WX, ox), lerp(960, WY, oy); c.translate(px, py); SS(c, z); c.translate(-qx, -qy)
    if u < 0.55: [cloudp(c, 120 + 420 * k, 470 + 90 * (k % 2), 1.0, WHITE, 0.6, k) for k in range(3)]
    bigface(c, 640, 900, 0.62, t, cap=False, look=(-0.55, 0.35), mouth="smile", blink=False); c.restore()
    if u < 0.20: sign(c, 640, 416, 230, 104, "YOU", (0.14, 0.40, 0.66), 66, a=1 - u / 0.20); poly(c, [(610, 470), (670, 470), (640, 512)], (0.14, 0.40, 0.66), 1 - u / 0.20)
    rect(c, 0, 0, W, H, MICRO, eio((u - 0.72) / 0.28))
    if 0 < u < 1:
        for k in range(5): r_ = 900 * ((k / 5 - lt * 1.5) % 1); c.new_path(); c.arc(fx, fy - 380, 40 + r_, 0, TAU); c.set_line_width(10); c.set_source_rgba(1, 1, 1, 0.55 * (r_ / 900) * math.sin(math.pi * u)); c.stroke()
    pr = tw(t, S0["shrink"] + S_ - 0.25, 0.15); hop = abs(math.sin(lt * 10)) * 14 * (u < 0.02); explorer(c, fx, fy + 170 - hop, lerp(1.36, 1.62, eio(u)), t, mood="happy" if u < 0.05 or u > 0.9 else "scared", armF=lerp(0.3, 0.75, pr), elbF=lerp(0.2, 1.65, pr), armB=lerp(-0.4, -1.3, math.sin(math.pi * u)), elbB=-0.3, shiver=0.6 * math.sin(math.pi * u), lamp=eio((u - 0.6) / 0.3)); c.restore()


# ================================================================== 4  THE EYEBROW FOREST
def forestrow(q, w, h, n, wid, col, haze, seed, hz):
    R = random.Random(seed)
    for k in range(n): hairtrunk(q, (k + 0.5) * w / n + R.uniform(-0.25, 0.25) * w / n, h - R.uniform(20, 90), h + 200, wid * R.uniform(0.8, 1.25), R.uniform(80, 230), mix(col, hz, haze), seed * 10 + k, scales=wid > 40)


def s_forest(c, t, lt, d):
    HZ = (1.0, 0.80, 0.58); u = lt / d; sky3(c, (0.96, 0.62, 0.42), (1.0, 0.80, 0.56), (1.0, 0.90, 0.74), 1500); glow(c, 720, 640, 760, (1.0, 0.96, 0.76), 0.85); z = lerp(1.06, 1.14, u); dx = -210 * u; c.save(); cam(c, 540, 960, z)
    blit(c, layer("fr3", 1700, 1320, lambda q: forestrow(q, 1700, 1320, 11, 44, BROWH, 0.62, 3, HZ)), -200 + dx * 0.3, 0); beams(c, t, 5, 0.16, (1.0, 0.98, 0.80), 1500, 250, 240)
    blit(c, layer("fr2", 1900, 1440, lambda q: forestrow(q, 1900, 1440, 7, 84, BROWH, 0.34, 5, HZ)), -260 + dx * 0.6, 0)
    def flo(q):
        q.set_source(lgrad(q, 0, 0, 0, 760, mix(FSK, HZ, 0.4), (0.90, 0.54, 0.42))); spath(q, [(-60, 90), (300, 40), (700, 80), (1100, 30), (1500, 76), (2000, 40), (2260, 90), (2260, 900), (-60, 900)]); q.fill(); R = random.Random(2)
        for r in range(9):
            yy = 90 + 74 * r ** 1.12; s_ = 60 + 20 * r
            for k in range(int(2300 / s_ / 1.7) + 1): xx = k * s_ * 1.7 + (s_ if r % 2 else 0) - 50; P = [(xx + s_ * math.cos(a_) * R.uniform(0.82, 1.12), yy + s_ * 0.33 * math.sin(a_) * R.uniform(0.8, 1.15)) for a_ in [q_ * TAU / 7 for q_ in range(7)]]; blob(q, [(px, py + 9) for px, py in P], (0.78, 0.44, 0.36), 0.45); blob(q, P, mix(FSK, (1.0, 0.66, 0.52), R.uniform(0.05, 0.55)))
    blit(c, layer("fflo", 2200, 860, flo), -300 + dx, 1290)
    def big(q): hairtrunk(q, 330, 1500, 1700, 170, 190, BROWH, 21); hairtrunk(q, 1130, 1560, 1760, 190, 260, BROWH, 22); hairtrunk(q, 1700, 1500, 1700, 170, 170, BROWH, 23)
    blit(c, layer("fr1", 2200, 1640, big), -240 + dx, -20); explorer(c, 380 + 110 * u, 1720, 1.40, t, walk=0.8, mood="happy", armF=0.5, armB=-0.5, lean=0.06); motes(c, t, 26, (1.0, 0.98, 0.86), 3, vy=-22, vx=26, a=0.8)
    for k in range(3): v = (lt * 0.22 + k * 0.37) % 1; c.save(); c.translate(160 + 360 * k + 60 * math.sin(v * 9 + k), 300 + 1300 * v); c.rotate(v * 7 + k); poly(c, [(-34, -8), (-10, -22), (30, -14), (36, 8), (4, 20), (-30, 12)], mix(FSK, WHITE, 0.45), 0.92); c.restore()
    c.save(); c.translate(1130 - 200 * u, 1990); blit(c, layer("frF", 420, 2100, lambda q: hairtrunk(q, 200, 2060, 2100, 250, -90, mix(BROWH, INK, 0.45), 31, collar=False)), -200, -2060); c.restore(); c.restore()


def s_pit(c, t, lt, d):
    O_ = L("pit", 4, "little", 1, 1.7) - 0.1; x_, y_, z_, r_ = keys(lt, [(0, 540, 940, 1.0, 0.0), (O_, 560, 1010, 1.10, 0.0), (d - 0.22, 580, 1170, 1.55, 0.0), (d, 590, 1290, 5.2, 0.0)]); c.save(); cam(c, x_, y_, z_, r_)
    blit(c, layer("pitbg", 1700, 2500, lambda q: skinpoly(q, 0, 0, 1700, 2500, 150, 21, MICRO, lw=8)), -300, -260); g = cairo.LinearGradient(0, -100, 0, 1000); g.add_color_stop_rgba(0, 1.0, 0.72, 0.48, 0.95); g.add_color_stop_rgba(1, 1.0, 0.72, 0.48, 0.0); c.set_source(g); c.rectangle(-400, -300, 1900, 1400); c.fill()
    [blit(c, layer(f"pith{k}", 700, 1500, lambda q: hairtrunk(q, 300, 1420, 1600, w_, ln, mix(BROWH, (1.0, 0.78, 0.56), hz), 40 + k)), X - 300, Y - 1420) for k, (X, Y, w_, ln, hz) in enumerate(((60, 860, 84, 160, 0.40), (1010, 800, 78, 150, 0.46), (400, 700, 60, 120, 0.56)))]
    gl = 0.6 + 0.4 * math.sin(t * 4); hole(c, 590, 1290, 300, 128); wob = 18 * math.sin(t * 6); pk = back((lt - 0.30) / 0.5)
    c.save(); c.new_path(); c.rectangle(-300, -900, 1900, 2190); c.save(); c.translate(590, 1290); c.scale(286, 118); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.clip()
    [mite(c, 590 + sd * 178, 1290 + lerp(330, 104, pk) + 8 * math.sin(t * 5 + sd), 0.90, t, rot=math.pi + 0.10 * math.sin(t * 7 + sd), face=False, bend=0.0, legs=lambda q_, k_, an_: 0.1) for sd in (-1, 1)]
    blit(c, layer("pitH", 760, 2000, lambda q: hairtrunk(q, 300, 1900, 2100, 236, 180, BROWH, 51, collar=False)), 590 - 300, 1340 - 1900); c.restore()
    explorer(c, 190, 1500, 1.44, t, lean=0.30 + 0.05 * math.sin(t * 2), mood="scared" if lt > 0.8 else "calm", armF=0.9, elbF=0.4, armB=-0.5); rect(c, -400, -400, 2000, 2800, (0.20, 0.05, 0.09), eio((lt - (d - 0.20)) / 0.20)); c.restore()


# ================================================================== 5  HEAD DOWN IN THE OIL
OILC = (1.0, 0.76, 0.24)


def _canal(y):                                                                            # half width of the follicle at depth y
    return interp(y, [(560, 246), (640, 214), (760, 196), (1200, 200), (1700, 214), (2100, 240), (2360, 300), (2560, 270), (2700, 60)])


def follbase(q):
    rect(q, 0, 0, 1300, 2800, (0.93, 0.52, 0.48)); q.set_source(lgrad(q, 0, 560, 0, 2700, (0.96, 0.60, 0.52), (0.66, 0.22, 0.32))); q.rectangle(0, 0, 1300, 2800); q.fill(); R = random.Random(6)
    for k in range(120): x, y = R.uniform(0, 1300), R.uniform(980, 2760); scurve(q, [(x, y), (x + 50, y - 16), (x + 100, y + 8), (x + 160, y - 8)], R.uniform(5, 11), (1.0, 0.74, 0.66), 0.20)
    for sd, x0 in ((-1, 60), (1, 1230)): scurve(q, [(x0, 2800), (x0 - sd * 60, 2300), (x0 + sd * 20, 1800), (x0 - sd * 40, 1300), (x0 + sd * 10, 1000)], 26, (0.80, 0.14, 0.22), 0.70); scurve(q, [(x0 - sd * 40, 2800), (x0 - sd * 100, 2300), (x0 - sd * 24, 1800), (x0 - sd * 84, 1300)], 18, (0.30, 0.34, 0.72), 0.55)
    rows = [((1.0, 0.86, 0.74), 560, 640), ((1.0, 0.76, 0.66), 640, 760), ((0.98, 0.66, 0.60), 760, 900)]
    for j, (cc, y0, y1) in enumerate(rows):
        spath(q, [(-40, y0 + 10), (300, y0 - 8), (650, y0 + 12), (1000, y0 - 6), (1340, y0 + 10), (1340, y1 + 60), (1000, y1 + 40), (650, y1 + 62), (300, y1 + 36), (-40, y1 + 56)]); q.set_source_rgb(*cc); q.fill()
        for k in range(16): ell(q, k * 88 + (44 if j % 2 else 0), (y0 + y1) / 2 + 14, 38, 24, mix(cc, WHITE, 0.30), 0.8); ell(q, k * 88 + (44 if j % 2 else 0), (y0 + y1) / 2 + 14, 11, 9, (0.86, 0.42, 0.46), 0.7)
    LW_, RW_ = [(650 - _canal(y) - 34, y) for y in range(560, 2701, 60)], [(650 + _canal(y) + 34, y) for y in range(2700, 559, -60)]
    q.new_path(); q.move_to(*LW_[0]); [q.line_to(*p) for p in LW_[1:] + RW_ + [(650 + _canal(556) + 34, 556), (650 - _canal(556) - 34, 556)]]; q.close_path(); q.set_source_rgb(1.0, 0.82, 0.72); q.fill(); LI, RI = [(650 - _canal(y), y) for y in range(556, 2701, 40)], [(650 + _canal(y), y) for y in range(2700, 555, -40)]
    q.new_path(); q.move_to(*LI[0]); [q.line_to(*p) for p in LI[1:] + RI + [(650 + _canal(556), 556)]]; q.close_path(); q.set_source(lgrad(q, 0, 560, 0, 2700, (0.60, 0.26, 0.26), (0.26, 0.08, 0.14))); q.fill()
    # oil gland: a bunch of golden grapes with a pipe into the canal
    for r_, col in ((1.10, (0.84, 0.48, 0.22)), (1.0, OILC)):
        for gx, gy, r in ((1046, 1230, 96), (1150, 1310, 92), (1040, 1390, 100), (1160, 1440, 84), (1090, 1300, 104), (980, 1310, 84), (1100, 1506, 74)): ell(q, gx, gy, r * r_, r * r_ * 0.94, col)
        line(q, [(960, 1290), (880, 1250), (820, 1236)], 74 * r_ + (12 if r_ > 1 else 0), col)
    for gx, gy, r in ((1046, 1230, 96), (1150, 1310, 92), (1040, 1390, 100), (1160, 1440, 84), (980, 1310, 84)): ell(q, gx - r * 0.3, gy - r * 0.4, r * 0.34, r * 0.2, WHITE, 0.55)


def s_oil(c, t, lt, d):
    HD, E_, OI = L("oil", 5, "head", 1, 1.6), L("oil", 5, "eating", 1, 3.2), L("oil", 5, "oil", 1, 3.6); x_, y_, z_, r_ = keys(lt, [(0, 650, 676, 1.06, 0.0), (HD - 0.28, 650, 712, 1.03, 0.0), (HD + 0.55, 650, 1220, 1.12, 0.0), (E_ - 0.1, 660, 1240, 1.16, 0.0), (E_ + 0.7, 760, 1300, 1.30, 0.0), (d, 740, 1420, 1.36, 0.0)]); c.save(); sky3(c, (0.98, 0.66, 0.46), (1.0, 0.82, 0.62), (1.0, 0.90, 0.76), 900); cam(c, x_, y_, z_, r_)
    [blit(c, layer(f"pith{k}", 700, 1500, lambda q: hairtrunk(q, 300, 1420, 1600, w_, ln, mix(BROWH, (1.0, 0.78, 0.56), hz), 40 + k)), X - 300, 600 - 1420) for k, (X, w_, ln, hz) in enumerate(((140, 84, 160, 0.40), (1180, 78, 150, 0.46)))]
    blit(c, layer("foll", 1300, 2800, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1300, 2800, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), q.rectangle(0, 548, 1300, 2300), q.clip(), follbase(q))), 0, 0)
    c.save(); c.new_path(); c.move_to(650 - _canal(560), -900); [c.line_to(650 - _canal(y), y) for y in range(560, 2701, 60)]; [c.line_to(650 + _canal(y), y) for y in range(2700, 559, -60)]; c.line_to(650 + _canal(560), -900); c.close_path(); c.clip()
    lev = 1330 + 10 * math.sin(t * 1.7); c.set_source_rgba(*OILC, 0.46); c.new_path(); c.move_to(300, lev); [c.line_to(300 + 50 * k, lev + 7 * math.sin(t * 2.4 + k * 0.9)) for k in range(16)]; c.line_to(1100, 2800); c.line_to(300, 2800); c.close_path(); c.fill()
    blit(c, layer("follH", 700, 3200, lambda q: hairtrunk(q, 350, 3100, 3200, 150, 40, BROWH, 61, collar=False, taper_=0.86)), 300, -540)
    bib = lambda q: (blob(q, [(-40, -58), (40, -58), (46, 0), (0, 30), (-46, 0)], WHITE), [line(q, [(-41, -44 + 24 * j), (41, -44 + 24 * j)], 9, (0.92, 0.30, 0.30)) for j in range(3)]) and None
    for k, (mx, my, s, ph) in enumerate(((512, 1010, 0.66, 0.0), (792, 1060, 0.70, 1.4), (508, 1430, 0.72, 2.6), (794, 1500, 0.70, 3.9), (512, 1900, 0.72, 5.0))):
        ch = 0.5 + 0.5 * math.sin(t * 9 + ph); mite(c, mx, my + 8 * math.sin(t * 2.2 + ph), s, t, rot=math.pi + 0.05 * math.sin(t * 3 + ph), walk=0.25, bend=0.40, ph=ph, mood="grin" if (lt > E_ and ch > 0.5) else "happy", look=(0, -0.4), back_=None, hat=bib)
    for k in range(9):
        v = (lt * 0.42 + k / 9) % 1
        if lt < E_ - 0.6 and k % 3: continue
        X = lerp(850, 794 if k % 2 else 512, eio(v * 1.6)); Y = lerp(1240, 1600 + 40 * (k % 3), v); r = 21 * math.sin(math.pi * min(1, v * 1.02)) ** 0.5; ell(c, X, Y, r, r * 1.12, mix(OILC, (0.86, 0.46, 0.10), 0.35)); ell(c, X, Y - 1, r * 0.84, r * 0.95, OILC); ell(c, X - r * 0.3, Y - r * 0.4, r * 0.28, r * 0.18, WHITE, 0.85)
    c.restore(); [ell(c, 900 + 16 * math.sin(t * 3 + k), 1262 - 4 * k, 12, 10, WHITE, 0.4) for k in range(2)]; explorer(c, 268, 556, 0.86, t, lean=0.34, mood="scared", armF=0.8, elbF=0.3, armB=-0.6); c.restore()


# ================================================================== 6  FIVE ON THE HEAD OF A PIN
def pinhead(q):
    q.translate(700, 520); q.set_source(lgrad(q, -70, 0, 74, 0, (0.92, 0.94, 0.98), (0.36, 0.40, 0.50))); q.rectangle(-66, 200, 132, 1500); q.fill(); rect(q, -40, 260, 16, 1400, WHITE, 0.55); rim = cairo.LinearGradient(-520, 0, 520, 0); [rim.add_color_stop_rgb(p, *k) for p, k in ((0, (0.40, 0.44, 0.55)), (0.28, (0.80, 0.84, 0.91)), (0.55, (0.46, 0.50, 0.62)), (1, (0.26, 0.29, 0.40)))]; q.save(); q.translate(0, 70); q.scale(520, 292); q.new_path(); q.arc(0, 0, 1, 0, TAU); q.restore(); q.set_source(rim); q.fill(); q.rectangle(-520, 0, 1040, 70); q.set_source(rim); q.fill()
    q.save(); q.scale(520, 292); g = cairo.RadialGradient(-0.35, -0.5, 0.05, 0, 0, 1.05); g.add_color_stop_rgb(0, 0.99, 1.0, 1.0); g.add_color_stop_rgb(0.45, 0.82, 0.86, 0.92); g.add_color_stop_rgb(1, 0.54, 0.58, 0.69); q.new_path(); q.arc(0, 0, 1, 0, TAU); q.set_source(g); q.fill(); q.restore()
    for k in range(5): q.save(); q.scale(1, 292 / 520); q.new_path(); q.arc(0, 0, 500 - k * 86, 0, TAU); q.restore(); q.set_line_width(3); q.set_source_rgba(1, 1, 1, 0.35); q.stroke()


def s_pin(c, t, lt, d):
    F5 = L("pin", 6, "five", 1, 2.0) - 0.12; CR = L("pin", 6, "cross", 1, 4.2); x_, y_, z_, r_ = keys(lt, [(0, 196, 960, 2.7, -0.03), (F5 - 0.35, 210, 960, 2.45, 0.0), (CR, 540, 1000, 1.0, 0.0), (d, 540, 1010, 0.95, 0.0)]); g = cairo.RadialGradient(540, 940, 100, 540, 940, 1300); g.add_color_stop_rgb(0, 0.46, 0.36, 0.78); g.add_color_stop_rgb(1, 0.12, 0.08, 0.30); c.set_source(g); c.paint()
    R = random.Random(3); [ell(c, R.uniform(0, W), (R.uniform(0, H) - 12 * t) % H, R.uniform(18, 70), R.uniform(18, 70), WHITE, 0.045) for _ in range(16)]; c.save(); cam(c, x_, y_, z_, r_)
    def cushion(q):
        for px, py, L_, an, cc in ((190, 470, 420, -0.30, (0.24, 0.72, 0.86)), (1110, 480, 380, 0.26, (1.0, 0.80, 0.22)), (330, 400, 300, -0.10, (0.52, 0.82, 0.36))): x1, y1 = px + math.sin(an) * L_, py - math.cos(an) * L_; line(q, [(px, py + 60), (x1, y1)], 13, (0.70, 0.74, 0.82)); ell(q, x1, y1, 40, 40, cc); ell(q, x1 - 12, y1 - 14, 12, 9, WHITE, 0.8)
        spath(q, [(-60, 700), (60, 470), (330, 360), (650, 326), (970, 360), (1240, 470), (1360, 700), (1300, 1000), (0, 1000)]); g = cairo.RadialGradient(480, 420, 60, 650, 640, 820); g.add_color_stop_rgb(0, 0.98, 0.40, 0.40); g.add_color_stop_rgb(1, 0.66, 0.08, 0.16); q.set_source(g); q.fill()
        for k in range(-3, 4): scurve(q, [(650 + 20 * k, 330), (650 + 130 * k, 470), (650 + 210 * k, 760)], 7, (0.54, 0.05, 0.12), 0.55); [line(q, [(650 + (20 + 110 * u_) * k - 9, 330 + 170 * u_), (650 + (20 + 110 * u_) * k + 9, 338 + 170 * u_)], 4, WHITE, 0.45) for u_ in (0.3, 0.55, 0.8, 1.05, 1.3)]
    blit(c, layer("cush", 1300, 1000, cushion), 540 - 650, 1290)
    blit(c, layer("pin", 1400, 2300, pinhead, 1.5), 540 - 700, 990 - 520)
    ell(c, 540, 1636, 104, 26, (0.46, 0.04, 0.10), 0.75); ell(c, 540, 1650, 120, 30, (0.86, 0.22, 0.26))
    ln = 1000 / 5; sc = ln / 462
    for k in range(5):
        X = 40 + ln * (k + 0.5); a = 1.0 if k == 0 else back((lt - F5 - 0.30 * k - 0.05) / 0.24); ml = "happy" if lt < CR + 0.6 else "grin"
        if a > 0: ell(c, X, 1000, ln * 0.46, 17, (0.20, 0.22, 0.34), 0.28 * min(1, a)); mite(c, X + ln * 0.166, lerp(700, 985, a), sc, t, rot=math.pi / 2, walk=0.0, mood=ml, wave=1.0 if k == 0 and lt < F5 else 0.0, look=(0.0, 0.0), bend=0.0, ph=k * 1.1)
    b_ = clamp((lt - 0.55) / 0.25) * (1 - clamp((lt - F5 + 0.12) / 0.2))
    if b_ > 0: line(c, [(44, 1072), (44, 1096)], 5, WHITE, b_); line(c, [(236, 1072), (236, 1096)], 5, WHITE, b_); line(c, [(44, 1084), (236, 1084)], 4, WHITE, b_); txt(c, "0.3 MM", 140, 1122, 34, WHITE, stroke=8, a=b_)
    q_ = clamp((lt - CR - 0.02) / 0.25)
    if q_ > 0:
        yy, u = 600, eio(q_)
        for xx in (44, 1036): [line(c, [(xx, 950 - 30 * j), (xx, 936 - 30 * j)], 6, GOLD, q_) for j in range(12)]
        line(c, [(540 - 496 * u, yy), (540 + 496 * u, yy)], 8, GOLD, q_); [line(c, [(540 + sd * 496 * u, yy - 24), (540 + sd * 496 * u, yy + 24)], 8, GOLD, q_) for sd in (-1, 1)]; lab(c, 540, yy, "5 X 0.3 MM", INK, clamp((lt - CR - 0.22) / 0.2), 56, GOLD)
    c.restore(); nm = clamp((lt - L("pin", 6, "face", 1, 0.5)) / 0.18) * (1 - clamp((lt - F5 + 0.10) / 0.2)); lab(c, 560, 560, "DEMODEX", INK, nm, 66)
