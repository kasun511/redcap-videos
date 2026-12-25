# ================================================================== THE DEEPEST HOLE: the set
RUST = (0.60, 0.30, 0.15); RUSTL = (0.80, 0.46, 0.22); SNOW = (0.94, 0.97, 1.0); SNOWD = (0.70, 0.82, 0.94)


def dish(c, x, y, r, t=0.0, sq=1.0, a=1.0, rot=0.0, shine=1.0):
    """A dinner plate. sq = how much it is tipped away from us."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, sq)
    if sq < 0.9: ell(c, 0, r * 0.10 / max(sq, 0.2), r * 0.98, r * 0.98, (0.66, 0.72, 0.82), a)
    ell(c, 0, 0, r, r, (0.80, 0.85, 0.93), a); ell(c, 0, -r * 0.012, r * 0.985, r * 0.985, (0.98, 0.99, 1.0), a); c.new_path(); c.arc(0, 0, r * 0.90, 0, TAU); c.set_line_width(r * 0.055); c.set_source_rgba(0.16, 0.42, 0.80, a); c.stroke(); [ell(c, r * 0.80 * math.cos(k * TAU / 16), r * 0.80 * math.sin(k * TAU / 16), r * 0.030, r * 0.030, (0.16, 0.42, 0.80), a) for k in range(16)]
    ell(c, 0, 0, r * 0.68, r * 0.68, (0.84, 0.88, 0.95), a); ell(c, 0, r * 0.015, r * 0.655, r * 0.655, (0.95, 0.97, 1.0), a)
    if shine: c.new_path(); c.arc(0, 0, r * 0.80, math.pi * 1.08, math.pi * 1.36); c.set_line_width(r * 0.07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.9 * a); c.stroke()
    c.restore()


def fork(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); M, D = (0.86, 0.89, 0.95), (0.56, 0.61, 0.70); line(c, [(0, -20), (0, 170)], 22, D); line(c, [(-3, -20), (-3, 168)], 13, M); blob(c, [(-34, -80), (-30, -30), (0, -8), (30, -30), (34, -80), (0, -72)], D); blob(c, [(-29, -80), (-26, -34), (0, -14), (26, -34), (29, -80), (0, -76)], M); [line(c, [(q, -84), (q, -150)], 11, M) for q in (-27, -9, 9, 27)]; c.restore()


def knife(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); M, D = (0.90, 0.93, 0.98), (0.56, 0.61, 0.70); blob(c, [(-16, 10), (-18, -110), (-6, -160), (12, -150), (20, -90), (18, 10)], D); blob(c, [(-12, 6), (-13, -108), (-4, -150), (8, -140), (14, -90), (12, 6)], M); rr(c, -15, 6, 30, 166, 14, D); rr(c, -11, 10, 22, 156, 10, (0.30, 0.34, 0.44)); c.restore()


def rustlid(c, x, y, rx, t=0.0, sq=0.46, snow=0.0, seed=4):
    """The real thing is a bolted steel cap. x, y = its middle."""
    c.save(); c.translate(x, y); c.scale(1, sq); r = rx; H_ = r * 0.24; ell(c, 0, H_ + 10, r * 1.10, r * 1.10, (0.20, 0.28, 0.40), 0.28); ell(c, 0, H_, r, r, mix(RUST, INK, 0.45)); rect(c, -r, 0, 2 * r, H_, mix(RUST, INK, 0.35)); g = cairo.RadialGradient(-r * 0.3, -r * 0.4, r * 0.1, 0, 0, r * 1.05); g.add_color_stop_rgb(0, *mix(RUSTL, WHITE, 0.12)); g.add_color_stop_rgb(0.6, *mix(RUST, RUSTL, 0.55)); g.add_color_stop_rgb(1, *mix(RUST, INK, 0.12)); c.new_path(); c.arc(0, 0, r, 0, TAU); c.set_source(g); c.fill_preserve(); c.save(); c.clip(); R = random.Random(seed)
    for k in range(60): a_, d_ = R.uniform(0, TAU), r * math.sqrt(R.random()); q = r * R.uniform(0.03, 0.15); ell(c, d_ * math.cos(a_), d_ * math.sin(a_), q, q * R.uniform(0.6, 1.0), mix((0.42, 0.18, 0.08), (0.96, 0.62, 0.30), R.random()), R.uniform(0.10, 0.34))
    c.restore(); c.new_path(); c.arc(0, 0, r * 0.66, 0, TAU); c.set_line_width(r * 0.05); c.set_source_rgba(0.34, 0.14, 0.07, 0.8); c.stroke(); c.new_path(); c.arc(0, -r * 0.012, r * 0.66, 0, TAU); c.set_line_width(r * 0.016); c.set_source_rgba(1.0, 0.72, 0.42, 0.7); c.stroke()
    for k in range(12): an = k * TAU / 12 + 0.2; X, Y = r * 0.83 * math.cos(an), r * 0.83 * math.sin(an); ell(c, X, Y + r * 0.04, r * 0.085, r * 0.085, (0.26, 0.11, 0.06)); poly(c, [(X + r * 0.082 * math.cos(q * TAU / 6 + an), Y - r * 0.02 + r * 0.082 * math.sin(q * TAU / 6 + an)) for q in range(6)], mix(RUSTL, (0.74, 0.70, 0.68), 0.35)); ell(c, X - r * 0.01, Y - r * 0.035, r * 0.038, r * 0.038, mix(RUST, INK, 0.2))
    if snow > 0: [ell(c, r * 0.95 * math.cos(q * 0.5 + 0.3), r * 0.95 * math.sin(q * 0.5 + 0.3), r * 0.26 * snow, r * 0.18 * snow, SNOW, 0.95) for q in range(6, 13)]; ell(c, -r * 0.2, -r * 0.1, r * 0.46 * snow, r * 0.34 * snow, SNOW, 0.9)
    c.restore()


def ushanka(c, x, y, s, col=(0.42, 0.30, 0.22), face=1):
    """Fur hat with ear flaps; x, y = the middle of the head."""
    F_ = (0.80, 0.70, 0.58); c.save(); c.translate(x, y); c.scale(s * face, s); [rr(c, q, -34, 38, 92, 18, F_) for q in (-88, 50)]; c.new_path(); c.arc(0, -14, 80, math.pi, TAU); c.close_path(); c.set_source_rgb(*col); c.fill(); rr(c, -84, -62, 168, 50, 24, F_); [ell(c, -72 + 24 * k, -38, 17, 21, mix(F_, WHITE, 0.18 * (k % 2))) for k in range(7)]; ell(c, 0, -94, 14, 11, mix(col, INK, 0.2)); c.restore()


def sovman(c, i, x, y, s, t, face=1, **kw):
    """A driller or a scientist in a fur hat."""
    J = [(0.20, 0.32, 0.46), (0.93, 0.95, 0.98), (0.36, 0.42, 0.26), (0.56, 0.30, 0.20)][i % 4]; kw.setdefault("phase", i * 1.3); guy(c, x, y, s, t, face=face, cap=False, scarf=False, jacket=J, hair=(0.34, 0.24, 0.18), pants=(0.22, 0.24, 0.32), **kw)
    lean = kw.get("lean", 0.0); hx, hy = headxy(x, y, s, face)
    if lean: ph_ = (y - 150 * s); dx, dy = (6 * s), (-270 * s); hx, hy = x + face * (dx * math.cos(lean) - dy * math.sin(lean)), ph_ + dx * math.sin(lean) + dy * math.cos(lean)
    ushanka(c, hx, hy, s, [(0.42, 0.30, 0.22), (0.30, 0.30, 0.36), (0.52, 0.36, 0.22), (0.24, 0.20, 0.20)][i % 4], face)


def snowland(q, w, y, seed=3, far=(0.52, 0.66, 0.84), col=SNOW):
    hills(q, y - 70, mix(far, WHITE, 0.10), seed, 60, -200, w + 200, y + 200, 110); hills(q, y - 26, mix(far, WHITE, 0.40), seed + 3, 36, -200, w + 200, y + 240, 90); g = cairo.LinearGradient(0, y - 20, 0, y + 900); g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, *SNOWD); q.set_source(g); spath(q, [(-100, y + 16), (w * 0.25, y - 10), (w * 0.5, y + 12), (w * 0.75, y - 6), (w + 100, y + 14), (w + 100, y + 1300), (-100, y + 1300)]); q.fill(); R = random.Random(seed); [scurve(q, [(x, yy), (x + 60, yy - 9), (x + 130, yy + 3)], 7, (0.62, 0.76, 0.92), 0.45) for x, yy in ((R.uniform(0, w), R.uniform(y + 50, y + 800)) for _ in range(26))]


def deepwall(c, x, w, y0, y1, seed=2, glow_=0.0, lip=True):
    """The shaft in cross-section: a black slot with broken walls."""
    e = lambda y, sd: x + sd * (w / 2 + 5 * math.sin(y * 0.031 + sd * 2 + seed) + 3 * math.sin(y * 0.083 + sd)); n = max(4, int((y1 - y0) / 34)); ys = [lerp(y0, y1, k / n) for k in range(n + 1)]
    c.new_path(); c.move_to(e(y0, -1) - 9, y0); [c.line_to(e(y, -1) - 9, y) for y in ys[1:]]; [c.line_to(e(y, 1) + 9, y) for y in ys[::-1]]; c.close_path(); c.set_source_rgb(0.30, 0.20, 0.17); c.fill(); c.new_path(); c.move_to(e(y0, -1), y0); [c.line_to(e(y, -1), y) for y in ys[1:]]; [c.line_to(e(y, 1), y) for y in ys[::-1]]; c.close_path(); g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, 0.10, 0.09, 0.14); g.add_color_stop_rgb(0.5, 0.05, 0.03, 0.05); g.add_color_stop_rgb(1, *mix((0.05, 0.03, 0.05), (0.70, 0.18, 0.04), glow_)); c.set_source(g); c.fill()


def strata(q, w, y0, y1, seed=2, cols=None, band=210):
    """Old, hard rock: greys, pinks and rust, folded and speckled."""
    CC = cols or [(0.50, 0.46, 0.50), (0.60, 0.50, 0.48), (0.44, 0.42, 0.50), (0.66, 0.52, 0.44), (0.52, 0.42, 0.44), (0.58, 0.54, 0.56)]; k = 0; y = y0
    while y < y1: blob(q, [(-80, y), (w * 0.2, y + 22 * math.sin(k * 1.9)), (w * 0.5, y - 20 * math.sin(k * 1.3 + 1)), (w * 0.8, y + 24 * math.cos(k)), (w + 80, y), (w + 80, y + band + 60), (w * 0.8, y + band + 70), (w * 0.5, y + band + 50), (w * 0.2, y + band + 74), (-80, y + band + 60)], CC[(k + seed) % len(CC)]); y += band; k += 1
    speck(q, 0, y0 + 20, w, y1, int(w * (y1 - y0) / 11000), seed + 3, (0.52, 0.46, 0.48), r=(4, 13), a=0.45); R = random.Random(seed); [scurve(q, [(x, yy), (x + 46, yy - 12), (x + 100, yy + 6), (x + 150, yy - 8)], 6, WHITE, 0.16) for x, yy in ((R.uniform(0, w), R.uniform(y0 + 40, y1)) for _ in range(int((y1 - y0) / 46)))]


def led(c, s, x, y, size=92, col=(1.0, 0.36, 0.20), w=None, a=1.0):
    if a <= 0: return
    c.save(); c.translate(x, y); k = back(a); c.scale(k, k); c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w = w or c.text_extents(s).x_advance + size; rr(c, -w / 2 - 8, -size * 0.80 - 8, w + 16, size * 1.6 + 16, 26, (0.40, 0.44, 0.54)); rr(c, -w / 2, -size * 0.80, w, size * 1.6, 20, (0.07, 0.06, 0.09)); txt(c, s, 0, 0, size, col); c.restore()


def drilltower(q, x, y, s, broken=False):
    """The tall windowless building the Kola rig stood in. x, y = ground, middle."""
    q.save(); q.translate(x, y); SS(q, s); A, B, C_ = ((0.86, 0.90, 0.95), (0.62, 0.70, 0.80), (0.30, 0.44, 0.62)) if not broken else ((0.42, 0.44, 0.52), (0.28, 0.30, 0.38), (0.34, 0.24, 0.22)); poly(q, [(-150, 0), (-104, -900), (104, -900), (150, 0)], A); poly(q, [(40, 0), (28, -900), (104, -900), (150, 0)], B); [poly(q, [(-150 + 5.1 * k, -100 * k), (150 - 5.1 * k, -100 * k), (150 - 5.1 * k - 0.7, -100 * k - 16), (-150 + 5.1 * k + 0.7, -100 * k - 16)], C_) for k in range(9)]; rr(q, -122, -960, 244, 74, 10, C_); rect(q, -10, -1070, 20, 120, B); ell(q, 0, -1074, 15, 15, RED)
    rect(q, -420, -230, 290, 230, A); poly(q, [(-440, -230), (-275, -300), (-110, -230)], C_); rect(q, 130, -180, 330, 180, B); rect(q, 130, -196, 340, 22, C_); [rr(q, px, -160, 44, 54, 5, (1.0, 0.86, 0.50) if not broken else (0.10, 0.10, 0.16)) for px in (-392, -326, -260, -196, 170, 240, 310, 380)]; rr(q, -40, -128, 80, 128, 6, mix(C_, INK, 0.3))
    if broken: poly(q, [(-60, -900), (-104, -900), (-120, -590), (-70, -640), (-84, -720), (-30, -790)], (0.12, 0.14, 0.22)); poly(q, [(90, -430), (126, -470), (140, -300), (100, -250)], (0.12, 0.14, 0.22)); [line(q, [(-104 + 30 * k, -900), (-118 + 34 * k, -640)], 7, (0.50, 0.32, 0.24)) for k in range(3)]; [ell(q, px, -4, 60, 24, SNOW) for px in (-390, -240, -70, 80, 260, 420)]; ell(q, -275, -286, 120, 22, SNOW, 0.95); ell(q, 300, -200, 170, 20, SNOW, 0.95)
    q.restore()


def everest(q, x, y, w, h):
    """x, y = middle of the foot."""
    P = [(-0.50, 0), (-0.42, 0.18), (-0.33, 0.30), (-0.27, 0.52), (-0.17, 0.66), (-0.10, 0.86), (0.0, 1.0), (0.08, 0.90), (0.15, 0.70), (0.24, 0.60), (0.31, 0.38), (0.41, 0.22), (0.50, 0)]; Q = [(x + a * w, y - b * h) for a, b in P]; poly(q, Q, (0.42, 0.48, 0.62)); poly(q, [Q[6], (x + 0.03 * w, y - 0.66 * h), (x - 0.03 * w, y - 0.40 * h), (x + 0.06 * w, y)] + Q[12:5:-1], (0.28, 0.33, 0.47)); [poly(q, [(x + a * w, y - b * h), (x + (a + 0.05) * w, y - (b - 0.10) * h), (x + (a - 0.02) * w, y - (b - 0.16) * h)], (0.52, 0.58, 0.72)) for a, b in ((-0.30, 0.30), (-0.20, 0.50), (-0.12, 0.34), (-0.36, 0.17), (-0.06, 0.20))]
    SN = [Q[4], Q[5], Q[6], Q[7], Q[8], (x + 0.10 * w, y - 0.62 * h), (x + 0.055 * w, y - 0.71 * h), (x + 0.01 * w, y - 0.60 * h), (x - 0.04 * w, y - 0.70 * h), (x - 0.09 * w, y - 0.58 * h), (x - 0.13 * w, y - 0.65 * h)]; poly(q, SN, WHITE); poly(q, [Q[6], (x + 0.03 * w, y - 0.72 * h), (x + 0.055 * w, y - 0.71 * h), (x + 0.10 * w, y - 0.62 * h), Q[8], Q[7]], (0.80, 0.88, 0.98))


def dimline(c, x, y0, y1, col=GOLD, a=1.0, w=8):
    if a <= 0: return
    line(c, [(x, y0), (x, y1)], w, col, a); [line(c, [(x - 24, y), (x + 24, y)], w, col, a) for y in (y0, y1)]


def pipeseg(c, x, y0, y1, w, twist=0.0, t=0.0, col=(0.62, 0.67, 0.76)):
    c.set_source(lgrad(c, x - w / 2, 0, x + w / 2, 0, mix(col, WHITE, 0.45), mix(col, INK, 0.40))); c.rectangle(x - w / 2, y0, w, y1 - y0); c.fill(); rect(c, x - w * 0.30, y0, w * 0.12, y1 - y0, WHITE, 0.5); [rr(c, x - w * 0.62, yy, w * 1.24, w * 0.44, 7, mix(col, INK, 0.22)) or rect(c, x - w * 0.36, yy + 4, w * 0.13, w * 0.30, WHITE, 0.45) for yy in range(int(y0 // 300) * 300 + 150, int(y1), 300) if yy > y0]


def cat(c, x, y, s, t, col=(0.96, 0.62, 0.26), face=1):
    c.save(); c.translate(x, y); c.scale(s * face, s); scurve(c, [(-60, -20), (-116, -40), (-124, -100), (-96, -126 + 10 * math.sin(t * 3))], 20, col); ell(c, -16, -52, 62, 54, col); ell(c, 34, -106, 46, 42, col); [poly(c, [(q, -130), (q + 6, -168), (q + 30, -138)], col) for q in (0, 42)]; [scurve(c, [(-40 + 24 * k, -98), (-36 + 24 * k, -80)], 8, mix(col, INK, 0.3)) for k in range(3)]; [ell(c, q, -108, 9, 11, WHITE) or ell(c, q + 2, -104, 5, 7, INK) for q in (24, 54)]; ell(c, 40, -92, 5, 4, (0.94, 0.40, 0.48)); [line(c, [(q * 34 + 38, -94), (q * 62 + 38, -98 + 6 * j)], 3, WHITE, 0.8) for q in (-1, 1) for j in (0, 1)]; [rr(c, q, -20, 28, 22, 10, col) for q in (-34, 14)]; c.restore()


def tapedeck(c, x, y, s, t, spin=1.0):
    """A reel-to-reel recorder with one loop of tape going round and round."""
    c.save(); c.translate(x, y); SS(c, s); ell(c, 0, 262, 390, 36, (0, 0, 0), 0.26); rr(c, -350, -260, 700, 520, 40, (0.40, 0.24, 0.16)); rr(c, -330, -240, 660, 480, 30, (0.80, 0.83, 0.88)); rr(c, -330, 90, 660, 150, 24, (0.22, 0.24, 0.30)); a = t * 4.2 * spin
    line(c, [(-170 - 96, -90), (-170 - 96, 60), (170 + 96, 60), (170 + 96, -90)], 7, (0.36, 0.18, 0.12)); line(c, [(-170, -196), (170, -196)], 7, (0.36, 0.18, 0.12))
    for X in (-170, 170):
        ell(c, X, -90, 112, 112, (0.30, 0.16, 0.10)); ell(c, X, -90, 104, 104, (0.52, 0.30, 0.20)); ell(c, X, -90, 78, 78, (0.94, 0.95, 0.98)); [ell(c, X + 48 * math.cos(a + k * TAU / 3), -90 + 48 * math.sin(a + k * TAU / 3), 22, 22, (0.52, 0.30, 0.20)) for k in range(3)]; ell(c, X, -90, 17, 17, (0.22, 0.24, 0.30))
    [rr(c, -296 + 74 * k, 176, 58, 42, 8, [(0.86, 0.22, 0.20), (0.80, 0.83, 0.88), (0.80, 0.83, 0.88), (0.34, 0.80, 0.46)][k]) for k in range(4)]; [ell(c, 90 + 130 * k, 160, 56, 56, (0.95, 0.90, 0.72)) or line(c, [(90 + 130 * k, 190), (90 + 130 * k + 44 * math.sin(math.sin(t * 7 + k) * 0.9), 190 - 60 * math.cos(math.sin(t * 7 + k) * 0.9))], 5, RED) or rect(c, 32 + 130 * k, 190, 118, 30, (0.22, 0.24, 0.30)) for k in range(2)]; c.restore()


def ghosty(c, x, y, s, t, a=1.0, ph=0.0, mood=0):
    if a <= 0: return
    c.save(); c.translate(x + 14 * math.sin(t * 2.4 + ph), y + 10 * math.sin(t * 3.1 + ph)); SS(c, s); n = 7; P = [(-90, 40), (-96, -40), (-70, -110), (0, -146), (70, -110), (96, -40), (90, 40)] + [(90 - 180 * k / n, 120 + (26 if k % 2 else -16) + 10 * math.sin(t * 5 + k)) for k in range(n + 1)]; blob(c, P, (1.0, 0.92, 0.84), 0.92 * a); [ell(c, q, -46, 19, 27, (0.16, 0.05, 0.08), a) for q in (-32, 32)]; ell(c, 0, 20, 24, 34 + 9 * math.sin(t * 14 + ph), (0.16, 0.05, 0.08), a); c.restore()


def spaceman(c, x, y, s, t, armF=0.4, elbF=0.3, armB=-0.4, elbB=-0.3, face=1, mood="happy", **kw):
    """Red Cap in a space suit: guy() in white, with a pack and a bowl over his head."""
    c.save(); c.translate(x, y); c.scale(s * face, s); rr(c, -122, -372, 96, 200, 26, (0.70, 0.74, 0.82)); rr(c, -114, -364, 80, 184, 20, (0.86, 0.89, 0.94)); c.restore(); guy(c, x, y, s, t, face=face, jacket=(0.93, 0.95, 0.99), pants=(0.86, 0.89, 0.95), mood=mood, armF=armF, elbF=elbF, armB=armB, elbB=elbB, scarf=False, **kw); hx, hy = headxy(x, y, s, face); c.save(); c.translate(hx, hy); SS(c, s); ell(c, 0, 4, 112, 112, (0.72, 0.90, 1.0), 0.22); c.new_path(); c.arc(0, 4, 112, 0, TAU); c.set_line_width(13); c.set_source_rgb(0.90, 0.93, 0.98); c.stroke(); c.new_path(); c.arc(0, 4, 90, math.pi * 1.1, math.pi * 1.4); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.65); c.stroke(); rr(c, -74, 96, 148, 26, 12, (0.62, 0.66, 0.76)); c.restore()


def apple(c, x, y, r, t, cut=0.0):
    g = cairo.RadialGradient(x - r * 0.34, y - r * 0.42, r * 0.08, x, y, r * 1.25); g.add_color_stop_rgb(0, 1.0, 0.46, 0.38); g.add_color_stop_rgb(0.45, 0.90, 0.14, 0.14); g.add_color_stop_rgb(1, 0.52, 0.02, 0.08); spath(c, [(x, y - r * 0.80), (x + r * 0.42, y - r * 0.98), (x + r * 0.90, y - r * 0.66), (x + r * 1.02, y - r * 0.02), (x + r * 0.76, y + r * 0.66), (x + r * 0.34, y + r * 0.98), (x, y + r * 0.88), (x - r * 0.34, y + r * 0.98), (x - r * 0.76, y + r * 0.66), (x - r * 1.02, y - r * 0.02), (x - r * 0.90, y - r * 0.66), (x - r * 0.42, y - r * 0.98)]); c.set_source(g); c.fill(); blob(c, [(x - r * 0.72, y - r * 0.34), (x - r * 0.50, y - r * 0.70), (x - r * 0.36, y - r * 0.66), (x - r * 0.60, y - r * 0.24)], WHITE, 0.55)
    ell(c, x, y - r * 0.80, r * 0.20, r * 0.07, (0.42, 0.04, 0.06)); scurve(c, [(x, y - r * 0.78), (x + r * 0.03, y - r * 1.02), (x + r * 0.12, y - r * 1.22)], r * 0.075, (0.40, 0.24, 0.12)); blob(c, [(x + r * 0.08, y - r * 1.06), (x + r * 0.36, y - r * 1.30), (x + r * 0.70, y - r * 1.20), (x + r * 0.42, y - r * 0.98)], (0.40, 0.74, 0.30))


def flame_(c, x, y, s, t, ph=0.0):
    f = 0.85 + 0.15 * math.sin(t * 17 + ph); w = 9 * math.sin(t * 11 + ph); blob(c, [(x - 40 * s, y), (x - 34 * s, y - 50 * s), (x - 12 * s, y - 84 * s), (x + w * s, y - 150 * s * f), (x + 16 * s, y - 80 * s), (x + 36 * s, y - 48 * s), (x + 40 * s, y)], (1.0, 0.44, 0.08)); blob(c, [(x - 22 * s, y), (x - 16 * s, y - 36 * s), (x + w * 0.5 * s, y - 88 * s * f), (x + 18 * s, y - 34 * s), (x + 22 * s, y)], (1.0, 0.86, 0.36))
