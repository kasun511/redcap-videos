"""Opening, how it starts, the first hours (lines 0-14)."""
import props; globals().update({k: v for k, v in vars(props).items() if not k.startswith("__")})
SCN = []
def S(t0):
    def d(f): SCN.append((t0, f.__name__, f)); return f
    return d
LB = (0.42, 0.74, 1.0); LR = (0.96, 0.32, 0.28); LG = (0.35, 0.82, 0.52); LAND2 = (0.70, 0.70, 0.60); SEA2 = ((0.13, 0.36, 0.62), (0.04, 0.13, 0.30))
def fork_(c, x, y, s, rot=0.0): c.save(); at(c, x, y, s, rot); line(c, [(0, 0), (0, 150)], 16, (0.80, 0.84, 0.90)); rr(c, -30, -60, 60, 66, 22, (0.80, 0.84, 0.90)); [line(c, [(q, -40), (q, -118)], 11, (0.80, 0.84, 0.90)) for q in (-24, 0, 24)]; c.restore()
def knife_(c, x, y, s, rot=0.0): c.save(); at(c, x, y, s, rot); line(c, [(0, 0), (0, 150)], 20, (0.36, 0.24, 0.18)); blob(c, [(-14, 0), (-14, -110), (4, -130), (20, -90), (16, 0)], (0.86, 0.89, 0.94)); c.restore()
def plate(c, x, y, r, crumbs=0): ell(c, x, y + 18, r * 1.02, r * 0.24, INK, 0.30); ell(c, x, y, r, r * 0.23, (0.90, 0.92, 0.96)); ell(c, x, y - 3, r * 0.95, r * 0.212, WHITE); ell(c, x, y + 3, r * 0.66, r * 0.135, (0.84, 0.87, 0.92)); ell(c, x, y + 6, r * 0.63, r * 0.120, (0.95, 0.96, 0.98)); [ell(c, x + q * r, y + 4 + v * r, 7, 4, (0.80, 0.62, 0.36)) for q, v in ((-0.3, 0.03), (0.12, -0.04), (0.35, 0.05))[:crumbs]]
def kitchen(c, t, snow_=0.0, dark=0.0, lamp=1.0):
    def f(q):
        g = cairo.LinearGradient(0, -1000, 0, 400); g.add_color_stop_rgb(0, 0.18, 0.13, 0.24); g.add_color_stop_rgb(1, 0.44, 0.26, 0.28); q.set_source(g); q.paint(); [rect(q, X, -1200, 60, 1700, WHITE, 0.03) for X in range(-1400, 1400, 120)]
        for X in P((-400, 400), (-720, 720)): rr(q, X - 200, -480, 400, 460, 16, (0.62, 0.42, 0.28)); rr(q, X - 176, -456, 352, 412, 8, (0.09, 0.13, 0.28)); [rect(q, X - 6, -456, 12, 412, (0.62, 0.42, 0.28)), rect(q, X - 176, -260, 352, 12, (0.62, 0.42, 0.28))]; rr(q, X - 220, -34, 440, 30, 8, (0.72, 0.50, 0.34))
    tile("kitchen", -1400, -1200, 2800, 1700, f)(c)
    for X in P((-400, 400), (-720, 720)):
        c.save(); clipr(c, X - 176, -456, 352, 412); R = rnd(int(X))
        for k in range(26): v = R.uniform(60, 130); ell(c, X - 176 + (R.uniform(0, 352) + 14 * wig(t, 1, k)) % 352, -456 + (R.uniform(0, 412) + t * v) % 412, 4.5, 4.5, WHITE, 0.85 * snow_)
        c.restore()
    line(c, [(0, Y0 - 60), (0, P(-600, -470))], 8, (0.16, 0.12, 0.16)); poly(c, [(-90, P(-560, -430)), (90, P(-560, -430)), (46, P(-620, -490)), (-46, P(-620, -490))], (0.86, 0.60, 0.20)); glow(c, 0, P(-540, -410), 760, (1.0, 0.80, 0.42), 0.42 * lamp)
def table(c, y=240): vband(c, [(-1500, y), (1500, y), (1500, y + 1000), (-1500, y + 1000)], (0.66, 0.42, 0.26), (0.34, 0.19, 0.14), y, y + 700); rect(c, -1500, y, 3000, 14, (0.82, 0.56, 0.36)); [line(c, [(X, y + 60 + (X * 7) % 160), (X + 260, y + 56 + (X * 7) % 160)], 5, (0.30, 0.16, 0.12), 0.35) for X in range(-1300, 1300, 330)]
WARS = [((-100, 45), (45, 58), 0.0), ((60, 60), (-90, 42), 0.35), ((110, 40), (140, 36), 0.6), ((30, 56), (5, 50), 0.15), ((0, 52), (38, 56), 0.75), ((125, 40), (121, 25), 0.45), ((-60, 30), (100, 60), 0.9), ((80, 58), (-75, 40), 1.1), ((140, 30), (116, 40), 0.2)]
def warglobe(c, x, y, r, lon, lat, t, ta, per=1.5, hits=True, w=5, **kw):
    """Earth with missiles crossing it; ta = seconds since the start of the exchange"""
    earth(c, x, y, r, lon, lat, t, **kw)
    if hits:
        for A, Q, o in WARS:
            u = (ta - o) / per
            if u > 1: ghit(c, *Q, x, y, r, lon, lat, (u - 1) * 0.9, 1.1)
    for A, Q, o in WARS: u = (ta - o) / per; garc(c, x, y, r, lon, lat, A, Q, min(u, 1.0), w=w, a=1 - clamp((u - 1.05) / 0.5)) if 0 < u < 1.55 else None
# -------------------------------------------------------------------------------------------- 0 the world on a plate
@S(0.0)
def plate_world(c, t, lt, d):
    cam(c, 0, lerp(P(-40, -10), P(-130, -90), eio(lt / d)), lerp(P(1.0, 1.0), P(1.10, 1.12), eio(lt / d)), 0, 0, t); kitchen(c, t, 1.0)
    red(c, 0, 330, P(1.62, 1.50), t, phase=1.2, mood="scared" if t > 2.6 else "worried", armF=0.95, elbF=0.75, armB=-0.95, elbB=-0.75); table(c, 250); plate(c, 0, 268, 430)
    Y = 20 + 5 * wig(t, 2); ell(c, 0, 262, 190, 30, INK, 0.35); warglobe(c, 0, Y, 246, 40 + 9 * t, 38, t, 1.25 + t * 0.9, per=1.45, cols=None, land=(0.56, 0.68, 0.46), night=0.35, lights=0.8, w=4)
    for sx in (-1, 1): ell(c, sx * 372, 150, 44, 40, (0.25, 0.25, 0.3)); fork_(c, sx * 372, 90, 1.25, sx * 0.10) if sx < 0 else knife_(c, sx * 372, 90, 1.25, sx * 0.10)
@S(T0(1) - 0.10)
def empty_plate(c, t, lt, d):
    cam(c, 0, P(-60, -20), 1.16 + 0.05 * lt / d, 0, 0, t); yr = eup(t, W_(1, "within"), 1.2); kitchen(c, t, 1.0, lamp=1 - 0.7 * yr); red(c, 0, 370, P(1.62, 1.50), t, mood="worried", armF=0.55, elbF=0.9, armB=-0.55, elbB=-0.9, cold=0.8 * yr); table(c, 250); plate(c, 0, 268, 430, 3)
    k = 1 - eup(t, T0(1) - 0.1, 0.35)
    if k > 0.02: earth(c, 0, lerp(250, 20, k), 246 * k, 80, 38, t, night=0.35); 
    fork_(c, -330, 236, 1.1, 1.35); knife_(c, 330, 236, 1.1, -1.35); shade(c, (0.05, 0.08, 0.20), 0.42 * yr)
    if yr > 0: tag(c, P(0, 330), P(-545, -330), "YEAR 2", pop(t, W_(1, "within") + 0.2), (0.80, 0.13, 0.13), size=64)
@S(W_(1, "Many") - 0.08)
def never_fired(c, t, lt, d):
    cam(c, 0, 0, 1.0 + 0.05 * lt / d); space(c, t, 20 * lt); r = P(470, 440); lon = lerp(-38, 62, eio(lt / d)); lat = 8; X, Y = 0, P(20, -40); g_ = {n: mix(LG, (0.20, 0.22, 0.26), eup(t, W_(1, "never") + 0.2, 1.3)) for n in NEUTRAL}
    earth(c, X, Y, r, lon, lat, t, cols=g_, land=(0.52, 0.52, 0.50), sea=SEA2, lights=0.9 * (1 - eup(t, W_(1, "never") + 0.2, 1.3)))
    for i, (lo, la) in enumerate(((-52, -12), (-65, -30), (8, 12), (25, -8), (38, 8), (30, 24), (78, 22), (90, 24), (110, 0), (-100, 22), (18, -30))):
        x, y, z = gxy(lo, la, X, Y, r, lon, lat); k = pop(t, W_(1, "Many") + 0.25 + 0.09 * i)
        if z > 0.15 and k > 0: c.save(); at(c, x, y, 0.24 * k * (0.6 + 0.4 * z)); plate(c, 0, 0, 260, 0); c.restore()
# -------------------------------------------------------------------------------------------- 2 four promises
def nightsea(c, t, y=120, moon=True):
    bg(c, [(0.02, 0.04, 0.12), (0.05, 0.11, 0.26), (0.10, 0.20, 0.38), (0.10, 0.20, 0.38)]); stars(c, t, 110, 0.8, y1=100)
    if moon: glow(c, P(250, 620), P(-470, -330), 330, (0.80, 0.90, 1.0), 0.35); ell(c, P(250, 620), P(-470, -330), 74, 74, (0.93, 0.96, 1.0)); ell(c, P(230, 600), P(-486, -346), 14, 12, (0.80, 0.85, 0.92)); ell(c, P(272, 642), P(-452, -312), 20, 17, (0.80, 0.85, 0.92))
def crash(c, t, u, s=P(0.72, 0.80), hit=0.0, lights=1.0, rn=True):
    """u: 0 far apart .. 1 bows touching"""
    nightsea(c, t); y = 170; x = lerp(P(1020, 1300), 372 * s, u); sea(c, y - 26, t, ((0.08, 0.22, 0.40), (0.02, 0.07, 0.18)), seed=2, a=0.22)
    warship(c, -x, y, s, t, "US", 1, "62", light=lights, lit=1, tilt=-0.10 * hit); warship(c, x, y, s, t, "CN", -1, "173", light=lights, lit=1, ph=2, tilt=-0.10 * hit, col=(0.52, 0.58, 0.62)); sea(c, y + 44, t, ((0.07, 0.19, 0.36), (0.02, 0.06, 0.16)), amp=13, seed=4, a=0.30)
    if rn: rain(c, t, 70, 0.28)
@S(T0(2) - 0.08)
def tease_ships(c, t, lt, d): cam(c, 0, -20, 1.05 + 0.10 * lt / d, 0.01, 0, t); crash(c, t, 0.42 + 0.40 * lt / d)
def lineup(c, t, ks, y, s, gap, moods=None, bob=True, arm=False):
    n = len(ks)
    for i, k in enumerate(ks): x = (i - (n - 1) / 2) * gap; flag(c, k, x, y - 330 * s, 460 * s, t, 1, i); leader(c, k, x, y + (6 * wig(t, 3, i) if bob else 0), s, t, (moods or ["angry"] * n)[i], look=((0.7 if i < n / 2 else -0.7), 0), ph=i)
@S(W_(2, "how", 1) + 1.02)
def tease_fight(c, t, lt, d):
    bg(c, [(0.10, 0.12, 0.24), (0.28, 0.16, 0.26), (0.62, 0.26, 0.20)]); cam(c, lerp(-60, 60, lt / d), 0, 1.0); srays(c, 0, 200, t, (1, 0.7, 0.4), a=0.08)
    if V: lineup(c, t, ["JP", "KR"], -190, 0.80, 430); lineup(c, t, ["US", "CN"], 210, 0.95, 500, ["shout", "angry"]); lineup(c, t, ["GB", "RU"], 720, 1.06, 530, ["angry", "shout"])
    else: lineup(c, t, ["JP", "GB", "FR", "KR"], 120, 0.86, 480); lineup(c, t, ["US", "CN", "RU"], 520, 1.12, 640, ["shout", "angry", "shout"])
@S(W_(2, "who", 1) - 0.08)
def tease_hit(c, t, lt, d): cam(c, 0, 0, 1.0 + 0.10 * lt / d, 0, 3, t); space(c, t); warglobe(c, 0, P(20, -20), P(500, 520), 20 + 16 * lt, 48, t, 0.5 + 1.3 * lt, 1.2, land=LAND2, sea=SEA2, night=0.8, lights=1, w=6)
def isle(c, x, y, s, t, k=0): c.save(); at(c, x, y, s); blob(c, [(-420, 30), (-300, -40), (-120, -76), (120, -80), (300, -44), (420, 30), (200, 60), (-200, 60)], (0.95, 0.84, 0.58)); blob(c, [(-330, 0), (-220, -70), (-60, -120), (120, -112), (260, -60), (330, 0), (120, 20), (-120, 20)], (0.42, 0.70, 0.36)); c.restore()
def palm(c, x, y, s, t, ph=0.0):
    c.save(); at(c, x, y, s); scurve(c, [(0, 0), (12, -120), (40, -230)], 24, (0.56, 0.38, 0.22)); [scurve(c, [(40, -232), (40 + 70 * math.cos(a), -262 + 40 * math.sin(a) + 4 * wig(t, 2, ph)), (40 + 140 * math.cos(a), -220 + 74 * math.sin(a) + 10 * wig(t, 2, ph + a))], 22, (0.22, 0.58, 0.30) if i % 2 else (0.28, 0.66, 0.34)) for i, a in enumerate((-2.9, -2.2, -1.2, -0.4, 0.2, 2.9))]; [ell(c, 40 + q, -218, 13, 13, (0.46, 0.28, 0.16)) for q in (-12, 14)]; c.restore()
@S(W_(2, "who", 2) - 0.08)
def tease_isle(c, t, lt, d):
    bg(c, [(0.30, 0.28, 0.34), (0.58, 0.48, 0.44), (0.95, 0.74, 0.50)]); cam(c, 0, 0, 1.0 + 0.06 * lt / d); [cloud(c, X + 20 * lt, Y, 1.5, (0.26, 0.24, 0.29), 0.9, i) for i, (X, Y) in enumerate(((-620, -380), (-120, -450), (420, -400), (860, -330), (-960, -300)))]; glow(c, 0, 60, 640, (1.0, 0.85, 0.55), 0.6); sea(c, 90, t, ((0.24, 0.42, 0.52), (0.08, 0.18, 0.30))); isle(c, 0, 210, 1.28, t); palm(c, -330, 150, 1.0, t); palm(c, 340, 160, 0.85, t, 2)
    for i, (f, x) in enumerate(((lambda *a, **k: folk(c, 1, *a, **k), -210), (lambda *a, **k: red(c, *a, **k), -40), (lambda *a, **k: kid(c, *a, **k), 90), (lambda *a, **k: folk(c, 3, *a, **k), 220))): f(x, 190, 0.74, t, armF=2.6 + 0.3 * wig(t, 9, i), elbF=0.3, mood="happy")
@S(T0(3) - 0.08)
def storybook(c, t, lt, d):
    bg(c, [(0.10, 0.10, 0.20), (0.22, 0.17, 0.28), (0.36, 0.22, 0.24)]); cam(c, 0, P(-30, -30), 1.0 + 0.05 * lt / d); glow(c, 0, -60, 900, (1.0, 0.78, 0.42), 0.34); table(c, P(300, 230)); o = eup(t, T0(3) + 0.05, 0.6); yb = P(330, 250)
    for sx in (-1, 1): poly(c, [(0, yb - 40), (sx * 520, yb - 70), (sx * 560, yb + 110), (0, yb + 150)], (0.62, 0.14, 0.16)); poly(c, [(0, yb - 50), (sx * 496, yb - 84), (sx * 530, yb + 84), (0, yb + 124)], (0.98, 0.95, 0.86)); [line(c, [(sx * 60, yb + 6 + 26 * i), (sx * (440 + 8 * i), yb - 18 + 26 * i)], 5, (0.72, 0.66, 0.56), 0.6) for i in range(4)]
    line(c, [(0, yb - 50), (0, yb + 124)], 8, (0.76, 0.70, 0.60)); c.save(); c.translate(0, yb - 20); c.scale(1, max(0.02, back(o)))
    earth(c, 0, -210, 190, 60 + 10 * lt, 30, t, land=(0.62, 0.74, 0.48), clouds=0); c.restore(); k = back(eup(t, T0(3) + 0.35, 0.5)); c.save(); c.translate(-330, yb - 30); SS(c, 0.40 * k); warship(c, 0, 0, 1.0, t, "US", 1, wk=0); c.restore(); c.save(); c.translate(340, yb - 30); SS(c, 0.34 * k); mushroom(c, 0, 0, 1.0, 1, t, 0.9); c.restore()
    big(c, "WHAT IF", 0, P(-560, -470), P(70, 56), GOLD, pop(t, T0(3) + 0.15)); big(c, "WORLD WAR 3", 0, P(-465, -400), P(128, 92), WHITE, pop(t, T0(3) + 0.30)); big(c, "STARTED TOMORROW?", 0, P(-365, -322), P(74, 58), WHITE, pop(t, T0(3) + 0.45))
    red(c, P(-400, -760), P(700, 560), P(0.95, 1.05), t, mood="calm", armF=0.9, elbF=0.9)
    for i, s_ in enumerate(("CSIS WAR GAME", "PRINCETON", "NATURE FOOD")): tk = W_(3, "real", 1) + 0.25 + 0.42 * i; k = pop(t, tk); x = P(250, 760); y = P(690, 440) - 66 * i; c.save(); at(c, x, y, k if k > 0 else 0.001); rr(c, -180, -30, 360, 60, 6, [(0.96, 0.94, 0.88), (0.88, 0.92, 0.98), (0.92, 0.98, 0.90)][i]); rect(c, -180, 16, 360, 14, INK, 0.14); txt(c, s_, 0, -4, 34, INK); c.restore()
# -------------------------------------------------------------------------------------------- how it starts
@S(T0(4) - 0.10)
def two_wars(c, t, lt, d):
    a, b, j = W_(4, "Asia"), W_(4, "Europe"), W_(4, "Then"); bg(c, [(0.16, 0.11, 0.09), (0.30, 0.21, 0.15), (0.20, 0.14, 0.11)]); lon = lerp(lerp(70, 108, eup(t, a - 0.6, 0.8)), 22, eup(t, b - 0.35, 0.6)); lon = lerp(lon, 66, eup(t, j - 0.2, 0.8)); z = lerp(1.18, 1.0, eup(t, j - 0.2, 0.8)); cam(c, 0, 0, z); X, Y, r = 0, P(10, -30), P(480, 460); SE = dict(land=(0.80, 0.66, 0.44), sea=((0.52, 0.42, 0.30), (0.26, 0.19, 0.13)), halo=(1.0, 0.78, 0.45), clouds=0)
    jj = eup(t, j + 0.35, 1.2); earth(c, X, Y, r, lon, 32, t, cols={n: mix(SE["land"], (0.86, 0.30, 0.14), jj) for n in ["China", "Mongolia", "Kazakhstan", "Russia", "Ukraine", "Poland", "Germany", "India", "Iran", "Belarus", "France", "Italy", "Japan", "Myanmar", "Pakistan", "Afghanistan", "Turkey", "Romania"]} if jj > 0 else None, **SE)
    for nm, lo, la, tm, lb in (("a", 114, 33, a, "ASIA 1937"), ("b", 19, 52, b, "EUROPE 1939")):
        x, y, zz = gxy(lo, la, X, Y, r, lon, 32); k = pop(t, tm - 0.1); k0 = 0.34 * pop(t, T0(4) + (0.2 if nm == "a" else 0.7))
        if zz > 0.05: fire(c, x, y + 20, max(k0, 0.85 * k), t, 4, int(lo)) if k0 > 0.02 else None; tag(c, x, y + 74, lb, k, (0.26, 0.10, 0.06), (1, 0.92, 0.76), 42)
    if jj > 0: [fire(c, *(lambda q: (q[0], q[1] + 12))(gxy(lerp(114, 19, u) + 3 * wig(k, 5), lerp(33, 52, u) + 4 * wig(k, 3), X, Y, r, lon, 32)), 0.42, t, 2, k) for k, u in enumerate([i / 13 for i in range(14)]) if min(u, 1 - u) < jj * 0.55]
@S(T0(5) - 0.10)
def three_fires(c, t, lt, d):
    T3 = [("UKRAINE", 31, 49, W_(5, "Ukraine")), ("THE GULF", 52, 27, W_(5, "Gulf")), ("TAIWAN", 121, 24, W_(5, "Taiwan"))]; cam(c, 0, 0, lerp(1.0, 1.05, lt / d)); space(c, t, -14 * lt); X, Y, r = 0, P(10, -30), P(490, 470); lon = lerp(40, 78, eup(t, T3[0][3] - 0.6, 2.6)); earth(c, X, Y, r, lon, 28, t, land=LAND2, sea=SEA2, night=0.45, lights=0.6); f0 = T1(5) - 0.9; q = [gxy(lo, la, X, Y, r, lon, 28) for _, lo, la, _ in T3]
    for (a, b) in ((0, 1), (1, 2)): u = eup(t, f0 + 0.3 * a, 0.8); garc(c, X, Y, r, lon, 28, T3[a][1:3], T3[b][1:3], u, (1.0, 0.55, 0.15), 0.10, 7) if u > 0 else None
    for i, (nm, lo, la, tm) in enumerate(T3):
        k = pop(t, tm - 0.05); x, y, zz = q[i]
        if k > 0: fire(c, x, y + 16, 0.80 * k, t, 4, i); tag(c, x + P((-40, -110, -30), (0, -150, 60))[i], y + (-150 if i == 0 else 78), nm, k, (0.72, 0.12, 0.10), size=46)
@S(T0(6) - 0.12)
def night_ships(c, t, lt, d): u = eio(clamp((t - T0(6) - 0.2) / (T0(7) - T0(6)))) ; cam(c, 0, lerp(-60, 10, u), lerp(0.98, 1.14, u), 0.012 * wig(t, 0.8), 2 * u, t); crash(c, t, P(0.36, 0.30) + (0.90 - P(0.36, 0.30)) * u)
@S(T0(7) - 0.02)
def they_hit(c, t, lt, d):
    h = min(1, lt * 5); cam(c, 0, 20, 1.18, 0.02 * wig(t, 9) * (1 - clamp(lt / 1.0)), 26 * (1 - clamp(lt / 0.8)), t); crash(c, t, 0.95, hit=h); [sparks(c, 0, 70, t, 26, 260, i, 1 - clamp((lt - 0.7) / 0.4)) for i in range(2)]; boom(c, 0, 80, 170, lt / 0.9, 3)
    if lt < 0.10: shade(c, WHITE, 0.8 * (1 - lt / 0.1))
@S(W_(7, "each") - 0.10)
def you_did(c, t, lt, d):
    k = back(min(1, lt / 0.28)); m = wig(t, 7) * 5; c.identity_matrix()
    if V: rect(c, 0, 0, FW, FH / 2 + 60, (0.16, 0.30, 0.62)); rect(c, 0, FH / 2 + 60, FW, FH, (0.66, 0.14, 0.14))
    else: rect(c, 0, 0, FW / 2, FH, (0.16, 0.30, 0.62)); rect(c, FW / 2, 0, FW / 2, FH, (0.66, 0.14, 0.14))
    cam(c, 0, 0, 1.0, 0, 5, t)
    if V:
        flag(c, "US", -230, -380, 520, t); flag(c, "CN", 230, 440, 520, t, ph=1); c.save(); c.new_path(); c.rectangle(-600, -1100, 1200, 1150); c.clip(); leader(c, "US", lerp(-900, -190, k), 60 + m, 1.22, t, "shout", (0.8, 0.5), arm=(1.45 + 0.05 * wig(t, 8), 0.05)); c.restore(); leader(c, "CN", lerp(900, 190, k), 860 - m, 1.22, t, "shout", (0.8, -0.5), arm=(1.55 + 0.05 * wig(t, 8, 1), 0.05), face=-1); rect(c, -700, 46, 1400, 12, WHITE)
    else: flag(c, "US", -800, -180, 520, t); flag(c, "CN", 800, -180, 520, t, ph=1); leader(c, "US", lerp(-1500, -815, k), 470 + m, 1.42, t, "shout", (1, 0), arm=(1.45 + 0.05 * wig(t, 8), 0.05)); leader(c, "CN", lerp(1500, 815, k), 470 - m, 1.42, t, "shout", (1, 0), arm=(1.45 + 0.05 * wig(t, 8, 1), 0.05), face=-1); rect(c, -6, -700, 12, 1500, WHITE)
def opsroom(c, t, tint=(0.05, 0.14, 0.16)):
    def f(q):
        g = cairo.LinearGradient(0, -1000, 0, 900); g.add_color_stop_rgb(0, *mix(tint, INK, 0.4)); g.add_color_stop_rgb(0.6, *mix(tint, (0.12, 0.30, 0.30), 0.5)); g.add_color_stop_rgb(1, *mix(tint, INK, 0.5)); q.set_source(g); q.paint(); [rect(q, X, -1200, 10, 2200, INK, 0.35) for X in range(-1400, 1400, 200)]; [rect(q, -1400, Y, 2800, 12, INK, 0.3) for Y in (-640, -240)]; [line(q, [(-1400, Y), (1400, Y + 20)], 22, mix(tint, WHITE, 0.10)) for Y in (-900, -860, -520)]; [ell(q, X, -880, 26, 26, mix(tint, WHITE, 0.2)) for X in range(-1300, 1400, 260)]
    tile("ops", -1400, -1200, 2800, 2200, f)(c)
def officer(c, x, y, s, t, mood="worried", look=(0, 0), **kw):
    leader(c, "OF", x, y, s, t, mood, look, **kw); 
    c.save(); at(c, x, y, s); scurve(c, [(-104, -380), (-98, -520), (0, -574), (98, -520), (104, -380)], 14, (0.14, 0.15, 0.20)); [rr(c, sx * 108 - 22, -406, 44, 84, 18, (0.20, 0.22, 0.28)) for sx in (-1, 1)]; scurve(c, [(104, -340), (80, -282), (26, -274)], 8, (0.14, 0.15, 0.20)); ell(c, 24, -274, 13, 10, (0.10, 0.10, 0.14)); c.restore()
DOT = lambda u: (lerp(0.86, 0.26, u), lerp(-0.62, -0.16, u))
@S(T0(8) - 0.12)
def the_dot(c, t, lt, d):
    a = W_(8, "Is", 1); cam(c, 0, 0, 1.0 + 0.06 * lt / d); opsroom(c, t); k = eup(t, a - 0.35, 0.5); u = clamp(lt / 7.0); px, py = DOT(u)
    rx, ry, rr_ = P((0, -270, 330), (-470, -60, 310)); radar(c, rx, ry, rr_, t, [(px, py, 1.4)]); glow(c, *P((0, 250), (420, 100)), 620, (0.25, 1.0, 0.6), 0.16); ox, oy, os_ = P((0, 830, 1.30), (430, 560, 1.36)); officer(c, ox, oy, os_, t, "shock" if t > a else "worried", P((0.1, -1.0), (-1.0, -0.2)))
    if k > 0:
        for i, (w, tm) in enumerate((("m", a), ("b", W_(8, "Is", 2)))):
            q = pop(t, tm - 0.05); x, y = P(((-340, 330), (340, 330)), ((130, -360), (720, -360)))[i]
            if q > 0: c.save(); at(c, x, y, q); ell(c, 0, 0, 158, 124, (0.66, 0.84, 0.98)); ell(c, P((60, -60), (60, 60))[i], 136, 24, 20, (0.66, 0.84, 0.98)); c.restore(); (missile(c, x, y, 0.62 * q, -0.5, t, burn=0.7) if w == "m" else bird(c, x - 8, y + 8, 0.78 * q, t))
    f = clamp((T1(8) - t) / (T1(8) - W_(8, "few"))) if t > W_(8, "He") else None
    if f is not None: bx, by, bw = P((-330, 676, 660), (-800, 296, 660)); rr(c, bx, by, bw, 34, 17, INK); rr(c, bx + 6, by + 6, max(22, (bw - 12) * f), 22, 11, mix(RED, GOLD, f))
@S(T0(9) - 0.50)
def he_fires(c, t, lt, d):
    p_ = eup(t, T0(9) + 0.02, 0.12); cam(c, 0, 40, 1.3 + 0.08 * lt / d, 0, 14 * bump(t, T0(9) + 0.05, 0.5), t); opsroom(c, t, (0.16, 0.06, 0.07)); console(c, 0, 640, 1500, 420, t, (0.24, 0.27, 0.34)); glow(c, 0, 160, 700, (1, 0.2, 0.12), 0.25 + 0.3 * p_); button(c, 0, 190, 2.1, p_, p_); bighand(c, 6, lerp(60, 172, p_), 1.45)
    if p_ > 0.9 and t < T0(9) + 0.24: shade(c, WHITE, 0.7 * (1 - (t - T0(9) - 0.12) / 0.12))
def dawn(c, t, y=250): bg(c, [(0.16, 0.20, 0.42), (0.50, 0.36, 0.52), (0.98, 0.58, 0.36), (1.0, 0.80, 0.48)], Y0, y + 40); glow(c, P(-190, -520), y - 10, 520, (1.0, 0.90, 0.60), 0.8); ell(c, P(-190, -520), y - 8, 96, 96, (1.0, 0.95, 0.76)); [cloud(c, X + 9 * t % 60, Y, s, (1.0, 0.72, 0.60), 0.55, i) for i, (X, Y, s) in enumerate(((-520, -300, 1.2), (300, -420, 1.5), (820, -200, 1.1), (-900, -120, 1.0), (60, -660, 1.4)))]
def feather(c, x, y, s, rot): c.save(); at(c, x, y, s, rot); blob(c, [(0, -90), (34, -30), (30, 50), (6, 92), (-20, 46), (-26, -30)], WHITE); line(c, [(0, -80), (6, 122)], 5, (0.72, 0.78, 0.88)); [line(c, [(3, Y), (24, Y - 18)], 4, (0.78, 0.84, 0.92)) for Y in (-30, 0, 30, 60)]; c.restore()
@S(T1(9) - 0.02)
def missile_away(c, t, lt, d):
    u = lt / 1.5; y = 250; my = lerp(-40, -900, min(1.6, u) ** 1.7); cam(c, 0, lerp(40, P(-190, -90), eio(min(1, lt / 1.6))), 1.0, 0, 8 * (1 - clamp(lt / 1.2)), t); dawn(c, t, y); sea(c, y - 30, t, ((0.70, 0.44, 0.46), (0.14, 0.14, 0.32)), crest=(1.0, 0.86, 0.66)); warship(c, 60, y, P(0.92, 1.0), t, "US", 1, "62", tilt=-0.02)
    for k in range(18): q = k / 17; yy = lerp(100, my + 150, q) if my < 0 else 100; r = (54 + 40 * (1 - q)) * (0.6 + 0.4 * min(1, lt)); ell(c, -110 + 18 * wig(k, 2.3) + 14 * wig(t, 1.4, k), yy, r, r * 0.9, mix(WHITE, (1.0, 0.76, 0.56), 0.4 * (1 - q)), 0.75 * clamp(1.6 - lt * 0.42)) if yy < 130 else None
    missile(c, -110, my, 0.95, -math.pi / 2, t) if my > -1000 else None; glow(c, -110, 90, 360, (1, 0.8, 0.4), 0.8 * (1 - clamp(lt / 0.8)))
@S(W_(10, "Not") - 0.05)
def only_a_bird(c, t, lt, d):
    cam(c, 0, -60, 1.12 - 0.06 * lt / d); dawn(c, t, 330); sea(c, 330, t, ((0.70, 0.44, 0.46), (0.14, 0.14, 0.32)), crest=(1.0, 0.86, 0.66)); boom(c, 160, -330, 150, lt / 0.7 + 0.12, 5)
    for i, (x, y, v, s) in enumerate(((60, -300, 118, 1.25), (270, -390, 92, 0.72), (-130, -380, 104, 0.60))): feather(c, x + 90 * wig(lt, 2.0, i), y + v * lt, s, 0.7 * wig(lt, 2.0, i + 0.6))
# -------------------------------------------------------------------------------------------- the first hours
def screenshake(t, t0): return 16 * (1 - clamp((t - t0) / 0.5))
@S(T0(11) - 0.12)
def phone_hit(c, t, lt, d):
    h = W_(11, "phone") - 0.12; cam(c, 0, P(20, 0), 1.0 + 0.08 * lt / d, 0, 20 * bump(t, h, 0.7), t); bg(c, [(0.05, 0.05, 0.14), (0.10, 0.10, 0.26), (0.08, 0.08, 0.20)])
    def rm(q): rr(q, P(-470, -900), -560, 380, 430, 14, (0.30, 0.24, 0.40)); rr(q, P(-450, -880), -540, 340, 390, 8, (0.05, 0.08, 0.20)); rect(q, P(-290, -720), -540, 10, 390, (0.30, 0.24, 0.40)); [ell(q, P(-450, -880) + rnd(k).uniform(10, 330), -540 + rnd(k + 50).uniform(10, 370), 3, 3, WHITE) for k in range(26)]; rr(q, -620, 40, 1250, 210, 40, (0.36, 0.22, 0.20)); rr(q, P(-520, -640), 150, P(1040, 1280), 760, 60, (0.24, 0.34, 0.58)); rr(q, -200, 60, 400, 190, 60, (0.90, 0.92, 0.98))
    tile("bedroom", -1400, -900, 2800, 1900, rm)(c); red(c, 0, 640, 1.70, t, mood="scared" if t > h else "calm", armF=1.0, elbF=1.25, armB=-0.4); rr(c, -640, 330, 1280, 700, 90, (0.28, 0.40, 0.68)); [line(c, [(-600 + 200 * i, 350), (-600 + 200 * i, 1000)], 7, (0.22, 0.32, 0.58), 0.7) for i in range(7)]
    b_ = 1 if t > h else 0.35; glow(c, 210, 70, 560, (0.45, 0.70, 1.0), 0.30 + 0.35 * b_); c.save(); at(c, 214, 110 + 5 * wig(t, 50) * (t > h), 0.95, 0.10 + 0.05 * wig(t, 43) * (t > h)); rr(c, -92, -170, 184, 340, 26, (0.09, 0.10, 0.13)); rr(c, -80, -156, 160, 312, 16, (0.30, 0.56, 0.95) if t > h else (0.14, 0.20, 0.34)); [rr(c, -68, -140 + 56 * i, 136, 44, 10, WHITE if i % 2 else (1.0, 0.36, 0.30), 0.95) for i in range(5)] if t > h else txt(c, "02:58", 0, -80, 44, WHITE); c.restore(); ell(c, 160, 240, 40, 36, (0.25, 0.25, 0.3))
    for i in range(12):
        tt = h - 0.55 + 0.10 * i; u = (t - tt) / 0.55
        if 0 < u < 1: an = -2.6 + 0.42 * i; R_ = lerp(900, 120, u); x, y = 214 + math.cos(an) * R_, 100 + math.sin(an) * R_; c.save(); at(c, x, y, 0.9, an + math.pi); rr(c, -80, -22, 120, 44, 12, (1.0, 0.36, 0.30) if i % 2 else WHITE); poly(c, [(40, -24), (86, 0), (40, 24)], RED); poly(c, [(-80, -14), (-140 - 20 * wig(t, 30, i), 0), (-80, 14)], (1.0, 0.62, 0.2)); c.restore()
    boom(c, 214, 60, 190, (t - h) / 0.55, 4) if t > h else None; [(lambda u, i: (tag(c, 214 + (-1) ** i * (90 + 70 * i % 160) - 60, lerp(-60, P(-520, -430), u), ("!", "ALERT", "!!", "BREAKING?", "!!!")[i], 1.0 if u < 0.85 else (1 - u) / 0.15, (0.86, 0.18, 0.16), size=44)) if 0 < u < 1 else None)((t - h - 0.18 * i) / 1.5, i) for i in range(5)]
def phonebig(c, t, fn, x=0, y=0, s=1.0):
    """a phone as big as the frame allows; fn paints 420 x 840"""
    handphone(c, x, y, s, t, fn, 0.012 * wig(t, 1.3))
def clip_ui(c, n, t, likes): rect(c, 0, 0, 420, 840, INK, 0.0); [ell(c, 380, 520 + 74 * i, 24, 24, WHITE, 0.9) for i in range(3)]; heart(c, 380, 522, 14); txt(c, likes, 380, 556, 17, WHITE); rr(c, 20, 770, 250, 14, 7, WHITE, 0.6); rr(c, 20, 796, 170, 12, 6, WHITE, 0.4); poly(c, [(368, 588), (398, 596), (372, 612)], (0.2, 0.3, 0.5)); 
def fk_city(c, t):
    def f(q): vgrad(q, 0, 840, (0.20, 0.10, 0.16), (0.98, 0.46, 0.18), 0, 420); [building(q, X, 720, w, h, (0.16, 0.12, 0.18), k * 7 + 1, 0.4) for k, (X, w, h) in enumerate(((-20, 100, 330), (76, 80, 440), (150, 110, 300), (256, 84, 480), (336, 100, 360)))]; ell(q, 208, 430, 60, 58, (0.30, 0.22, 0.26)); rect(q, 148, 430, 120, 300, (0.34, 0.26, 0.30)); [rect(q, 156 + 26 * i, 450, 12, 270, (0.22, 0.16, 0.20)) for i in range(5)]; rect(q, 0, 716, 420, 130, (0.10, 0.07, 0.10))
    tile("fkcity", 0, 0, 420, 840, f)(c); [fire(c, X, 700, 1.0, t, 3, k) for k, X in enumerate((60, 200, 330))]; [smoke(c, X, 420, 0.7, t, seed=k) for k, X in enumerate((110, 300))]
def hand6(c, x, y, s, t, col, n):
    c.save(); at(c, x, y, s); rr(c, -78, 0, 156, 200, 40, mix(col, INK, 0.05)); ell(c, 0, 20, 84, 78, col)
    for i in range(6): an = lerp(-1.0, 1.0, i / 5) ; L_ = [96, 140, 156, 158, 144, 100][i]; X, Y = 72 * math.sin(an * 0.95), 6 - 50 * math.cos(an); x1, y1 = X + L_ * math.sin(an * 0.62), Y - L_ * math.cos(an * 0.62); line(c, [(X, Y), (x1, y1)], 34, col); ell(c, x1, y1 - 4, 11, 12, mix(col, WHITE, 0.45)); (tag(c, x1, y1 - 46, str(i + 1), pop(t, n + 0.10 * i), RED if i == 5 else (0.10, 0.12, 0.2), size=36 if i < 5 else 52) if t > n + 0.10 * i else None)
    c.restore()
@S(T0(12) - 0.10)
def fake_clips(c, t, lt, d):
    a, b, h, r_, m = W_(12, "You", 1), W_(12, "You", 2), W_(12, "He"), W_(12, "Some"), W_(12, "lot"); cam(c, 0, 0, 1.0); bg(c, [(0.10, 0.08, 0.22), (0.24, 0.14, 0.36), (0.12, 0.10, 0.26)]); srays(c, 0, 60, t, (0.7, 0.5, 1.0), a=0.05)
    sc = eup(t, b - 0.22, 0.32)
    def pres(q):
        rect(q, 0, 0, 420, 840, (0.30, 0.40, 0.62)); [rect(q, 20 + 100 * i, 60, 60, 600, (0.38, 0.48, 0.70)) for i in range(4)]; gl = 8 * (wig(t, 40) > 0.86); q.save(); q.translate(gl, 0); leader(q, "X", 200, 800, 0.86, t, "worried", talk=0.8, look=(0.2 * wig(t, 2), 0)); line(q, [(352, 640), (300 + 10 * wig(t, 3), 380)], 10, (0.7, 0.5, 0.3)); poly(q, [(300 + 10 * wig(t, 3), 372), (190 + 14 * wig(t, 4), 360), (206, 470), (312, 482)], WHITE); q.restore(); (rect(q, 0, 300 + 200 * wig(t, 3), 420, 26, (0.4, 1.0, 0.9), 0.35)) if gl else None
    def scr(q): q.save(); q.translate(0, -840 * sc); fk_city(q, t); clip_ui(q, 0, t, "2.4M"); q.translate(0, 840); pres(q); clip_ui(q, 1, t, "9.1M"); q.restore()
    zz = eup(t, h - 0.15, 0.35) * (1 - eup(t, r_ - 0.15, 0.3)); out = eup(t, r_ - 0.15, 0.35)
    if out < 1: c.save(); at(c, P(0, -260) * (1 - 0) + 0, P(40, 10), P(1.22, 0.98) * lerp(1, 0.9, out)); phonebig(c, t, scr); c.restore()
    if V: red(c, -390, 830, 0.92, t, mood="scared", armF=0.8, elbF=1.2) if out < 1 else None
    else: red(c, 330, 520, 1.25, t, face=-1, mood="scared", armF=0.8, elbF=1.2); grandma(c, 640, 520, 1.25, t, face=-1, mood="scared", armF=0.6, elbF=1.6)
    if zz > 0.02: shade(c, (0.05, 0.04, 0.12), 0.80 * zz); c.save(); at(c, 0, P(130, 60), P(2.35, 1.85) * back(zz)); hand6(c, 0, 0, 1.0, t, LEAD["X"]["sk"], h + 0.15); c.restore()
@S(W_(12, "Some") - 0.10)
def fake_factory(c, t, lt, d):
    m = W_(12, "made"); s_ = W_(12, "scare"); cam(c, 0, 0, 1.0 + 0.05 * lt / d); bg(c, [(0.08, 0.07, 0.16), (0.16, 0.12, 0.28), (0.10, 0.08, 0.18)])
    def frame(x, y, fake, k): 
        c.save(); at(c, x, y, k); rr(c, -196, -150, 392, 300, 20, (0.12, 0.12, 0.18)); c.save(); clipr(c, -180, -134, 360, 268, 12)
        if fake: vgrad(c, -134, 134, (0.30, 0.10, 0.12), (1.0, 0.5, 0.2), -180, 180); [building(c, X, 110, 70, h, (0.18, 0.12, 0.16), 3 + i, 0.4) for i, (X, h) in enumerate(((-170, 150), (-90, 200), (0, 130), (80, 210)))]; [fire(c, X, 100, 0.7, t, 3, i) for i, X in enumerate((-110, 20, 130))]
        else: vgrad(c, -134, 134, (0.62, 0.72, 0.84), (0.86, 0.88, 0.90), -180, 180); [building(c, X, 110, 80, h, (0.46, 0.50, 0.60), 13 + i, 0.2) for i, (X, h) in enumerate(((-170, 120), (-80, 190), (20, 150), (110, 200)))]; [folk(c, i + 4, X, 126, 0.24, t, walk=0.8, mood="worried") for i, X in enumerate((-120, -40, 50, 120))]
        c.restore(); stamp(c, "FAKE" if fake else "REAL", 0, 4, 88, RED if fake else (0.12, 0.66, 0.34), up(t, (m + 0.05 if fake else W_(12, "real") + 0.05), 0.22)); c.restore()
    X = P(0, -560); mv = eup(t, W_(12, "lot") - 0.30, 0.4); frame(P(0, lerp(0, -600, mv)), P(lerp(-100, -390, mv), -170), False, pop(t, W_(12, "Some") - 0.05) * P(1.75, 1.35)); k = pop(t, W_(12, "lot") - 0.05)
    if k > 0:
        x, y = P((20, 330), (400, 60)); c.save(); at(c, x, y, k * P(1.34, 1.12)); glow(c, 0, 0, 560, (0.5, 0.4, 1.0), 0.28); an = 4 * wig(t, 11)
        c.save(); at(c, P(-230, -260), P(-160, -60), 0.94); rr(c, -196, -150, 392, 300, 20, (0.12, 0.12, 0.18)); c.save(); clipr(c, -180, -134, 360, 268, 12); vgrad(c, -134, 134, (0.30, 0.10, 0.12), (1.0, 0.5, 0.2), -180, 180); [building(c, X_, 110, 70, h, (0.18, 0.12, 0.16), 3 + i, 0.4) for i, (X_, h) in enumerate(((-170, 150), (-90, 200), (0, 130), (80, 210)))]; [fire(c, X_, 100, 0.7, t, 3, i) for i, X_ in enumerate((-110, 20, 130))]; c.restore(); stamp(c, "FAKE", 0, 4, 92, RED, up(t, m + 0.05, 0.22)); c.restore()
        hx, hy = 190, -60; rr(c, hx - 130, hy + 130, 260, 260, 50, (0.62, 0.66, 0.76)); rr(c, hx - 60, hy + 190, 120, 90, 14, (0.18, 0.20, 0.28)); txt(c, "A.I.", hx, hy + 236, 50, (0.4, 0.95, 1.0)); rr(c, hx - 150, hy - 130 + an, 300, 240, 56, (0.72, 0.76, 0.85)); rr(c, hx - 122, hy - 96 + an, 244, 150, 36, (0.10, 0.12, 0.18)); [ell(c, hx + sx * 58, hy - 30 + an, 27, 27 if t % 2.4 > 0.1 else 4, (0.4, 0.95, 1.0)) for sx in (-1, 1)]; scurve(c, [(hx - 40, hy + 18 + an), (hx, hy + 34 + an), (hx + 40, hy + 18 + an)], 8, (0.4, 0.95, 1.0)); line(c, [(hx, hy - 130 + an), (hx, hy - 186 + an)], 9, (0.62, 0.66, 0.76)); ell(c, hx, hy - 194 + an, 16, 16, RED, 0.6 + 0.4 * wig(t, 9)); bx, by = hx - 250 + 46 * wig(t, 9), hy + 60 + 40 * wig(t, 13); line(c, [(hx - 120, hy + 180), (hx - 210, hy + 200), (bx + 40, by + 20)], 30, (0.52, 0.56, 0.66)); line(c, [(bx + 40, by + 20), (bx - 40, by - 34)], 13, (0.70, 0.48, 0.24)); ell(c, bx - 48, by - 40, 22, 15, (1.0, 0.5, 0.2)); line(c, [(hx + 120, hy + 180), (hx + 176, hy + 280 + 10 * wig(t, 6))], 30, (0.52, 0.56, 0.66)); c.restore()
@S(T0(13) - 0.10)
def fake_2022(c, t, lt, d):
    dn = W_(13, "put") ; bg(c, [(0.40, 0.46, 0.52), (0.62, 0.64, 0.62), (0.72, 0.68, 0.58)]); cam(c, 0, 20, 1.02 + 0.06 * lt / d); [cloud(c, X - 9 * lt, Y, 1.5, (0.52, 0.56, 0.60), 0.8, i) for i, (X, Y) in enumerate(((-500, -330), (260, -420), (820, -300), (-960, -420)))]
    hills(c, 120, (0.50, 0.50, 0.38), 4, 60, -1500, 1500, 1200, 150); vband(c, [(-1500, 260), (1500, 240), (1500, 1300), (-1500, 1300)], (0.46, 0.36, 0.24), (0.24, 0.18, 0.13), 240, 900); [rr(c, X, 216 + (i % 2) * 6, 150, 60, 28, (0.68, 0.60, 0.42) if i % 2 else (0.62, 0.54, 0.38)) for i, X in enumerate(range(-1300, 1300, 138))]; tag(c, P(-330, 0), P(-520, -412), "2022", pop(t, W_(13, "2022") - 0.05), (0.80, 0.13, 0.13), size=64)
    x, y = P((0, -260), (0, -130)); gl = wig(t, 37) > 0.7; c.save(); at(c, x, y, P(1.05, 0.90)); rr(c, -330, -210, 660, 420, 30, (0.10, 0.11, 0.15)); c.save(); clipr(c, -306, -186, 612, 372, 14); rect(c, -310, -190, 620, 380, (0.24, 0.34, 0.44)); c.save(); c.translate(14 if gl else 0, 0); rr(c, -120, 60, 240, 200, 60, (0.30, 0.34, 0.30)); rr(c, -36, 20, 72, 60, 20, SKIN); R = rnd(int(t * 12)); [rect(c, -80 + 32 * i, -130 + 32 * j, 33, 33, mix(SKIN if 0 < j else (0.30, 0.22, 0.18), INK, R.uniform(0, 0.35))) for i in range(5) for j in range(6)]; c.restore(); [rect(c, -310, -190 + (t * 160 + 95 * i) % 380, 620, 8, WHITE, 0.10) for i in range(4)]; rect(c, -310, -40, 620, 22, (0.3, 1, 0.9), 0.5) if gl else None; c.restore(); stamp(c, "FAKE", 190, 110, 96, RED, up(t, W_(13, "fake") + 0.1, 0.22)); c.restore()
    for i, (X, f) in enumerate(P(((-330, 1), (0, 1), (330, -1)), ((-620, 1), (-330, 1), (360, -1), (650, -1)))): nod = up(t, dn, 0.4); soldier(c, "UA", X, P(790, 500), P(1.28, 1.06), t + i, face=f, armF=0.5 + 0.5 * nod, elbF=0.9 * nod, armB=-0.4, mood="happy" if t > dn + 0.7 else "calm", lean=0.05 * wig(t, 8, i) * nod)
@S(T0(14) - 0.10)
def nobody_knows(c, t, lt, d):
    cam(c, 0, 0, 1.0 + 0.05 * lt / d); bg(c, [(0.10, 0.10, 0.24), (0.20, 0.20, 0.42), (0.12, 0.12, 0.28)]); w2 = W_(14, "Not", 1); y = P(620, 470); s = P(1.25, 1.12)
    red(c, P(-60, -90), y, s, t, mood="worried", armF=2.4, elbF=0.9, armB=-0.5); grandma(c, P(-360, -480), y, s, t, mood="worried"); brother(c, P(250, 280), y, s, t, face=-1, mood="worried", armF=0.8, elbF=1.2); kid(c, P(440, 600), y, s, t, face=-1, mood="worried"); [qmark(c, X, Y, z * pop(t, T0(14) + 0.3 + 0.16 * i), t, i) for i, (X, Y, z) in enumerate(P(((-360, -80, 1.2), (-60, -190, 1.6), (240, -80, 1.1), (440, 60, 0.8), (-210, -400, 1.0), (170, -430, 1.3), (0, -620, 1.0)), ((-480, -210, 1.1), (-90, -250, 1.5), (290, -200, 1.1), (600, -60, 0.9), (-760, -330, 0.9), (820, -320, 1.0), (90, -430, 0.8))))]
@S(W_(14, "And") - 0.08)
def nobody_knows2(c, t, lt, d):
    cam(c, 0, 0, 1.0 + 0.05 * lt / d); opsroom(c, t, (0.14, 0.06, 0.08)); x, y, w, h = P((0, -330, 920, 520), (0, -200, 1500, 470)); screen(c, x, y, w, h, (0.06, 0.09, 0.16), gl=(1, 0.3, 0.2), a=0.2); c.save(); clipr(c, x - w / 2, y - h / 2, w, h, 14); earth(c, x, y + 30, P(300, 330), 80 + 8 * lt, 40, t, land=(0.34, 0.42, 0.52), sea=((0.10, 0.17, 0.30), (0.05, 0.08, 0.16)), clouds=0); [qmark(c, X, Y, 0.75, t, i, (1, 0.4, 0.3)) for i, (X, Y) in enumerate(((x - 170, y - 60), (x + 60, y - 110), (x + 200, y + 40), (x - 60, y + 90)))]; c.restore()
    for i, (k, X) in enumerate(P((("RU", -290), ("GB", 290)), (("KP", -660), ("RU", -220), ("GB", 230), ("KR", 670)))): leader(c, k, X, P(800, 540), P(1.0, 0.92), t, "worried", look=(0.6 * wig(t, 3, i), -0.8), ph=i, arm=(0.4, -2.3) if i % 2 else None); qmark(c, X + 120, P(240, 30), 0.9 * pop(t, W_(14, "And") + 0.2 + 0.15 * i), t, i)
