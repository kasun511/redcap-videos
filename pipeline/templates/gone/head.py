"""EVERYONE JUMPS AT ONCE - knowledge reel. Usage: scenes.py still t.. | render a b out"""
import cairo, math, sys, json, random, subprocess
sys.path.insert(0, "/home/claude/sf")
from flat import *
B = "/home/claude/kb/gone/"; FPS = 30
TL = json.load(open(B + "timeline.json")); LINES = TL["lines"]; TOTAL = TL["total"] + 0.4
T0 = lambda i: LINES[i]["t0"]; T1 = lambda i: LINES[i]["t1"]
def WORD(i, w, n=1, d=None):
    hits = [t for x, t in LINES[i]["words"] if x.lower().strip(".,?!:…$") == w]
    return hits[n - 1] if len(hits) >= n else (T0(i) + (d if d is not None else 0))
def tw(t, a, dur=0.3): return clamp((t - a) / dur)
STEEL = (0.62, 0.66, 0.72); STEEL_D = (0.38, 0.42, 0.5); STEEL_L = (0.86, 0.89, 0.93)
GREEN = (0.16, 0.68, 0.38); BLUE = (0.18, 0.46, 0.86); AMBER = (1.0, 0.66, 0.1); DARK = (0.12, 0.14, 0.2)
CARC = (0.9, 0.91, 0.94); CWC = (0.3, 0.33, 0.4)
# ------------------------------------------------------------------ 3D-style primitives
def lgrad(c, x0, y0, x1, y1, c0, c1):
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1); return g
def box3d(c, x, y, w, h, d, col, a=1.0):
    dx, dy = d * 0.6, -d * 0.4
    poly(c, [(x, y), (x + dx, y + dy), (x + w + dx, y + dy), (x + w, y)], mix(col, WHITE, 0.35), a)
    poly(c, [(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)], mix(col, INK, 0.35), a)
    c.new_path(); c.rectangle(x, y, w, h); g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, *mix(col, WHITE, 0.12), a); g.add_color_stop_rgba(1, *mix(col, INK, 0.12), a); c.set_source(g); c.fill()
def mline(c, pts, w, col=STEEL, a=1.0):
    line(c, pts, w, mix(col, INK, 0.25), a, cap=cairo.LINE_CAP_BUTT); line(c, [(x - w * 0.18, y) for x, y in pts], w * 0.3, mix(col, WHITE, 0.6), a, cap=cairo.LINE_CAP_BUTT)
def rope(c, pts, w=7, col=(0.5, 0.52, 0.56), a=1.0):
    line(c, pts, w, mix(col, INK, 0.3), a); line(c, pts, w * 0.35, mix(col, WHITE, 0.5), a)
def wheel(c, x, y, r, ang, col=STEEL, depth=16, spokes=5, a=1.0):
    ell(c, x + depth * 0.6, y - depth * 0.4, r, r, mix(col, INK, 0.45), a)
    c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source(lgrad(c, x - r, y - r, x + r, y + r, mix(col, WHITE, 0.35), mix(col, INK, 0.3))); c.fill()
    ell(c, x, y, r * 0.78, r * 0.78, mix(col, INK, 0.5), a)
    for k in range(spokes):
        an = ang + k * TAU / spokes; line(c, [(x, y), (x + math.cos(an) * r * 0.8, y + math.sin(an) * r * 0.8)], r * 0.14, mix(col, WHITE, 0.15), a)
    ell(c, x, y, r * 0.22, r * 0.22, mix(col, WHITE, 0.4), a); ell(c, x, y, r * 0.09, r * 0.09, INK, a)
def soft_shadow(c, x, y, rx, ry, a=0.25): glow(c, x, y, rx, (0, 0, 0), a) if rx > 0 else None
def lab(c, x, y, s, col=INK, a=1.0, size=34, bg=WHITE):
    if a <= 0: return
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w = c.text_extents(s).x_advance + 40
    k = back(a); c.save(); c.translate(x, y); c.scale(k, k); shadow_rr(c, -w / 2, -size * 0.85, w, size * 1.7, size * 0.55, bg, min(1, a * 2)); txt(c, s, 0, 0, size, col, a=min(1, a * 2)); c.restore()
def chip(c, s, col, y=1330, a=1.0, size=52, x=540):
    if a <= 0: return
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w = c.text_extents(s).x_advance + 80
    k = back(a); c.save(); c.translate(x, y); c.scale(k, k); shadow_rr(c, -w / 2, -size * 0.9, w, size * 1.8, size * 0.6, col, min(1, a * 2)); txt(c, s, 0, 0, size, WHITE, a=min(1, a * 2)); c.restore()
def arrow(c, x0, y0, x1, y1, col, w=12, a=1.0):
    an = math.atan2(y1 - y0, x1 - x0); hl = w * 2.6
    line(c, [(x0, y0), (x1 - math.cos(an) * hl * 0.6, y1 - math.sin(an) * hl * 0.6)], w, col, a)
    poly(c, [(x1, y1), (x1 - math.cos(an - 0.5) * hl, y1 - math.sin(an - 0.5) * hl), (x1 - math.cos(an + 0.5) * hl, y1 - math.sin(an + 0.5) * hl)], col, a)
def sparks(c, x, y, t, n=14, r=90, seed=1, a=1.0):
    R = random.Random(seed + int(t * 24))
    for _ in range(n):
        an = R.uniform(0, TAU); l0 = R.uniform(8, r * 0.4); l1 = l0 + R.uniform(15, r * 0.6)
        line(c, [(x + math.cos(an) * l0, y + math.sin(an) * l0), (x + math.cos(an) * l1, y + math.sin(an) * l1)], R.uniform(3, 6), mix(AMBER, WHITE, R.random() * 0.6), a)
    glow(c, x, y, r * 0.8, (1, 0.8, 0.3), 0.5 * a)
def cross(c, x, y, r, col=RED, w=14, a=1.0): line(c, [(x - r, y - r), (x + r, y + r)], w, col, a); line(c, [(x + r, y - r), (x - r, y + r)], w, col, a)
def check(c, x, y, r, a=1.0): ell(c, x, y, r, r, GREEN, a); line(c, [(x - r * 0.45, y), (x - r * 0.1, y + r * 0.35), (x + r * 0.5, y - r * 0.35)], r * 0.24, WHITE, a)
CHY = 1660

# ================================================================== A WORLD WITHOUT US
CONC  = (0.42, 0.43, 0.46)      # concrete
CONC_D= (0.26, 0.27, 0.30)
CONC_L= (0.58, 0.59, 0.62)
GLASSB= (0.24, 0.36, 0.46)      # curtain wall
WARM  = (1.0, 0.82, 0.45)       # window light
IVY   = (0.22, 0.46, 0.24)
IVY_L = (0.36, 0.62, 0.30)
RUST  = (0.56, 0.31, 0.16)
SOIL  = (0.30, 0.24, 0.18)
SOIL_D= (0.20, 0.16, 0.12)
WATERB= (0.14, 0.30, 0.44)
BONE  = (0.80, 0.78, 0.72)
BRONZE= (0.56, 0.42, 0.18)


def deadsky(c, k=0.0, t=0.0, stars=True):
    """k 0 = the night we vanish, 1 = a clean daylight sky centuries later."""
    c.save(); c.identity_matrix()
    vgrad(c, 0, H, mix((0.04, 0.05, 0.11), (0.44, 0.62, 0.82), k),
                    mix((0.10, 0.12, 0.20), (0.80, 0.88, 0.95), k))
    if stars and k < 0.5: starfield(c, t, (1 - k * 2) * 0.8, 70, 21)
    c.restore()


# ------------------------------------------------------------------ the skyline, aged
_SKY_SEED = 31


def _blocks(n=11, seed=_SKY_SEED):
    R = random.Random(seed); out = []; x = -40
    while x < W + 60 and len(out) < n:
        bw = R.uniform(84, 158); bh = R.uniform(260, 780)
        out.append((x, bw, bh, R.random(), R.randint(0, 9999)))
        x += bw + R.uniform(14, 40)
    return out


def cityage(c, base, t, age=0.0, lit=1.0, a=1.0):
    """One skyline, aged. age 0 intact · 0.5 cracked · 1 stumps under forest.
       lit 1 every window on, 0 fully dark."""
    R0 = random.Random(7)
    for (x, bw, bh0, r, sd) in _blocks():
        R = random.Random(sd)
        fall = clamp((age - 0.25 - r * 0.45) / 0.5)        # staggered collapse
        bh = bh0 * (1 - 0.72 * fall)
        top = base - bh
        col = mix(mix(CONC, GLASSB, r * 0.6), CONC_D, age * 0.45)
        rect(c, x, top, bw, bh + 40, col, a)
        rect(c, x, top, bw * 0.22, bh + 40, mix(col, WHITE, 0.10), a)   # light side
        if fall > 0.05:                                     # broken crown
            for q in range(5):
                rect(c, x + q * bw / 5, top, bw / 5, R.uniform(6, 40) * fall * 3, 
                     mix((0.05, 0.06, 0.09), col, 0.3), a)
        # windows
        rows = int(bh // 54)
        for ry in range(rows):
            for cx_ in range(max(1, int(bw // 34))):
                wx = x + 12 + cx_ * 34; wy = top + 20 + ry * 54
                if wx + 16 > x + bw - 6: continue
                on = (R.random() < 0.42) and lit > 0
                wc = mix((0.08, 0.10, 0.14), WARM, lit if on else 0.0)
                rect(c, wx, wy, 16, 26, mix(wc, (0.05, 0.06, 0.08), age * 0.6), a)
                if on: glow(c, wx + 8, wy + 13, 34, WARM, 0.22 * lit * a)
        if age > 0.3:                                       # ivy climbing the face
            g = clamp((age - 0.3) / 0.7)
            for q in range(int(10 * g)):
                vx = x + R.uniform(4, bw - 10); vy = base + 40 - R.uniform(0, bh * 0.9 * g)
                ell(c, vx, vy, R.uniform(14, 34), R.uniform(10, 24), mix(IVY, IVY_L, R.random()), a * 0.9)
    if age > 0.45:                                          # trees take the street
        g = clamp((age - 0.45) / 0.55)
        for k in range(14):
            tx = 30 + k * 78 + R0.uniform(-18, 18)
            th = (120 + R0.uniform(0, 190)) * g
            if th < 20: continue
            rect(c, tx - 9, base + 40 - th * 0.42, 18, th * 0.42, (0.28, 0.21, 0.14), a)
            for q in range(3):
                ell(c, tx + R0.uniform(-26, 26), base + 40 - th * (0.5 + q * 0.17),
                    R0.uniform(44, 76), R0.uniform(34, 56), mix(IVY, IVY_L, R0.random()), a)


# ------------------------------------------------------------------ street in section
def streetxs(c, road=900, t=0.0, age=0.0, water=0.0, a=1.0, collapse=0.0):
    """Cut through a street: tarmac, soil, pipes, and the subway box beneath."""
    rect(c, -40, road, W + 80, 54, mix((0.17, 0.18, 0.20), (0.13, 0.14, 0.15), age), a)  # tarmac
    for k in range(6):                                           # centre line
        rect(c, 60 + k * 190, road + 22, 96, 10, mix((0.86, 0.80, 0.3), (0.5, 0.5, 0.4), age), a * (1 - age * 0.6))
    rect(c, -40, road + 54, W + 80, 380, SOIL, a)                # soil
    rect(c, -40, road + 54, W + 80, 18, SOIL_D, a)
    R = random.Random(5)
    for k in range(40):
        ell(c, R.uniform(0, W), road + 70 + R.uniform(0, 390), R.uniform(3, 11), R.uniform(3, 8),
            mix(SOIL, INK, R.uniform(0.1, 0.5)), a)
    # pipes
    for py, pc in ((road + 150, (0.45, 0.46, 0.5)), (road + 250, (0.55, 0.40, 0.2))):
        rect(c, -40, py, W + 80, 34, pc, a)
        rect(c, -40, py, W + 80, 9, mix(pc, WHITE, 0.3), a)
    if collapse > 0:                                             # the road caves in
        cw = 420 * collapse
        poly(c, [(540 - cw / 2, road - 6), (540 - cw / 2 + 60, road + 150 * collapse),
                 (540 + cw / 2 - 60, road + 150 * collapse), (540 + cw / 2, road - 6)],
             (0.05, 0.06, 0.08), a)
        for k in range(7):                                       # rubble slabs
            rx = 540 - cw / 2 + 24 + k * (cw - 48) / 7
            c.save(); c.translate(rx, road + 60 * collapse + R.uniform(0, 60) * collapse)
            c.rotate(R.uniform(-0.8, 0.8) * collapse)
            rect(c, -34, -12, 68, 24, (0.22, 0.23, 0.25), a); c.restore()
        if water > 0:                                            # it becomes a stream
            rect(c, 540 - cw / 2 + 50, road + 110 * collapse, cw - 100, 60 * water, WATERB, a * 0.9)
            for k in range(5):
                line(c, [(540 - cw / 2 + 70 + k * 40, road + 120 * collapse + 10 * math.sin(t * 2 + k)),
                         (540 - cw / 2 + 120 + k * 40, road + 120 * collapse + 10 * math.sin(t * 2 + k + 1))],
                     5, (0.45, 0.70, 0.88), a * 0.7)
    if age > 0.2:                                                # weeds through the cracks
        g = clamp((age - 0.2) / 0.8)
        for k in range(int(26 * g)):
            wx = R.uniform(0, W)
            for q in range(3):
                line(c, [(wx, road), (wx + R.uniform(-16, 16), road - R.uniform(18, 60) * g)], 4,
                     mix(IVY, IVY_L, R.random()), a)


def subwaybox(c, y=1420, t=0.0, water=0.0, a=1.0, train=1.0):
    """the tunnel under the street, filling up."""
    rect(c, -40, y, W + 80, 340, (0.11, 0.12, 0.14), a)
    rect(c, -40, y, W + 80, 16, (0.22, 0.23, 0.26), a)
    rect(c, -40, y + 324, W + 80, 16, (0.22, 0.23, 0.26), a)
    for k in range(9): rect(c, -40 + k * 140, y + 16, 12, 308, (0.17, 0.18, 0.21), a)  # tiles
    rect(c, -40, y + 300, W + 80, 10, (0.3, 0.31, 0.34), a)                            # rails
    if train > 0:
        c.save(); c.translate(0, 0)
        rr(c, 170, y + 96, 740, 208, 28, mix((0.72, 0.74, 0.78), (0.4, 0.42, 0.46), water), a * train)
        rr(c, 170, y + 96, 740, 44, 22, (0.55, 0.57, 0.62), a * train)
        for k in range(5):
            rr(c, 206 + k * 142, y + 150, 100, 72, 10, mix((0.14, 0.26, 0.36), (0.07, 0.12, 0.18), water), a * train)
        rr(c, 196, y + 118, 56, 30, 8, mix((1, 0.9, 0.6), (0.3, 0.3, 0.3), water), a * train)
        c.restore()
    if water > 0:
        wy = y + 340 - 340 * water
        rect(c, -40, wy, W + 80, 340 * water, WATERB, a * 0.82)
        pts = [(x, wy + math.sin(x / 70.0 + t * 2.2) * 7) for x in range(-40, W + 50, 14)]
        line(c, pts, 6, (0.45, 0.70, 0.88), a * 0.85)
        R = random.Random(3)
        for k in range(10):
            ell(c, (R.uniform(0, W) + t * 26) % W, wy + 30 + R.uniform(0, 240 * water), 4, 4,
                (0.7, 0.85, 0.95), a * 0.3)


# ------------------------------------------------------------------ one-off props
def bridgeprop(c, x, y, s, t, decay=0.0, a=1.0):
    """suspension bridge, side on. decay 0 new -> 1 deck in the water."""
    c.save(); c.translate(x, y); SS(c, s)
    TX = 260.0          # tower half-spacing
    TOP = -300.0        # cable top at the towers
    DECK = 40.0         # deck height
    sag = 150.0 + 70.0 * decay
    rect(c, -760, DECK + 44, 1520, 900, mix((0.18, 0.34, 0.48), (0.13, 0.28, 0.40), decay), a)
    for k in range(5):
        yy = DECK + 130 + k * 118
        pts_ = [(-740 + q * 80, yy + 11 * math.sin(q * 0.7 + t * 1.3 + k)) for q in range(20)]
        line(c, pts_, 7, (0.42, 0.62, 0.78), a * 0.40)
    tcol = mix((0.62, 0.28, 0.20), RUST, decay)
    # main cable: a parabola between the towers, straight back-stays outside them
    main = []
    for k in range(41):
        xx = -TX + 2 * TX * k / 40.0
        main.append((xx, TOP + sag * (1 - (xx / TX) ** 2)))
    line(c, main, 10, tcol, a)
    line(c, [(-TX, TOP), (-700, DECK + 20)], 9, tcol, a)
    line(c, [(TX, TOP), (700, DECK + 20)], 9, tcol, a)
    # hangers
    if decay < 0.85:
        for k in range(1, 20):
            xx = -TX + 2 * TX * k / 20.0
            yy = TOP + sag * (1 - (xx / TX) ** 2)
            line(c, [(xx, yy), (xx, DECK)], 3.6, tcol, a * (1 - decay * 0.6))
    # deck
    if decay > 0.78:
        g = clamp((decay - 0.78) / 0.22)
        line(c, [(-700, DECK), (-TX + 30, DECK)], 26, mix((0.36, 0.38, 0.42), RUST, decay), a)
        line(c, [(TX - 30, DECK), (700, DECK)], 26, mix((0.36, 0.38, 0.42), RUST, decay), a)
        for k in range(7):                                        # fallen deck in the river
            c.save(); c.translate(-200 + k * 66, DECK + 110 + 26 * math.sin(k * 1.7))
            c.rotate(0.35 * math.sin(k * 2.1))
            rect(c, -42, -11, 84, 22, mix((0.32, 0.34, 0.38), RUST, 0.55), a); c.restore()
        for k in range(5):
            ell(c, -160 + k * 86, DECK + 86, 44, 10, (0.55, 0.74, 0.86), a * 0.45 * g)
    else:
        line(c, [(-700, DECK), (700, DECK)], 26, mix((0.36, 0.38, 0.42), RUST, decay), a)
        line(c, [(-700, DECK - 15), (700, DECK - 15)], 5, mix((0.5, 0.52, 0.56), RUST, decay), a)
    # towers last, so they sit in front of the cables
    for sd in (-1, 1):
        rect(c, sd * TX - 30, TOP - 40, 60, DECK - TOP + 60, tcol, a)
        rect(c, sd * TX - 30, TOP - 40, 18, DECK - TOP + 60, mix(tcol, WHITE, 0.18), a)
        rect(c, sd * TX - 64, TOP - 40, 128, 36, tcol, a)
        rect(c, sd * TX - 52, -90, 104, 28, tcol, a)
        if decay > 0.3:
            R = random.Random(int(sd) + 4)
            for q in range(int(9 * decay)):
                ell(c, sd * TX + R.uniform(-26, 26), TOP + R.uniform(0, DECK - TOP),
                    R.uniform(6, 18), R.uniform(10, 26), mix(RUST, (0.30, 0.16, 0.09), R.random()), a * 0.8)
    c.restore()


def survivor(c, x, y, s, kind, t, a=1.0):
    """the three things that outlast the city."""
    c.save(); c.translate(x, y); SS(c, s)
    if kind == "stone":
        for ry in range(5):
            for cx_ in range(3):
                off = 34 if ry % 2 else 0
                rr(c, -150 + cx_ * 104 + off, -230 + ry * 92, 96, 84, 8,
                   mix((0.62, 0.60, 0.55), (0.48, 0.46, 0.42), ((ry * 3 + cx_) % 3) / 3), a)
        for k in range(5):
            ell(c, -140 + k * 72, -238 + (k % 3) * 90, 20, 14, IVY, a * 0.6)
    elif kind == "bronze":
        rr(c, -96, 10, 192, 70, 10, (0.34, 0.30, 0.26), a)                 # plinth
        c.save(); c.translate(0, -16)
        ell(c, 0, -170, 46, 52, BRONZE, a)                                 # head
        rr(c, -56, -120, 112, 136, 34, BRONZE, a)                          # torso
        line(c, [(-52, -92), (-128, -164)], 26, BRONZE, a)                 # raised arm
        line(c, [(52, -92), (96, -6)], 24, BRONZE, a)
        line(c, [(-26, 14), (-34, 10)], 30, mix(BRONZE, INK, 0.2), a)
        rr(c, -42, 6, 36, 10, 5, mix(BRONZE, INK, 0.2), a)
        rr(c, 8, 6, 36, 10, 5, mix(BRONZE, INK, 0.2), a)
        for k in range(7):                                                 # verdigris
            ell(c, random.Random(k).uniform(-60, 60), random.Random(k + 9).uniform(-170, 0),
                random.Random(k + 3).uniform(10, 26), 14, (0.34, 0.62, 0.52), a * 0.5)
        c.restore()
    else:  # plastic
        rr(c, -54, -170, 108, 230, 26, (0.60, 0.80, 0.86), a * 0.85)
        rr(c, -34, -232, 68, 70, 16, (0.60, 0.80, 0.86), a * 0.85)
        rr(c, -40, -256, 80, 30, 10, (0.90, 0.46, 0.22), a)                # cap
        rr(c, -46, -120, 92, 76, 10, (0.95, 0.95, 0.92), a * 0.9)          # label
        for k in range(3): rect(c, -36, -108 + k * 22, 70 - k * 18, 8, (0.6, 0.63, 0.68), a)
        rr(c, -40, -150, 24, 180, 12, WHITE, a * 0.22)                     # highlight
    c.restore()


def granite(c, t, a=1.0, inch=0.0):
    """a granite cliff close up, with the erosion scale. No monument is drawn."""
    c.save(); c.identity_matrix()
    vgrad(c, 0, H, (0.52, 0.64, 0.80), (0.76, 0.84, 0.92)); c.restore()
    R = random.Random(12)
    poly(c, [(-40, 1980), (-40, 980), (120, 860), (330, 940), (520, 760), (760, 880),
             (940, 800), (1120, 900), (1120, 1980)], (0.54, 0.52, 0.50), a)
    poly(c, [(-40, 1980), (-40, 1040), (120, 920), (330, 1000), (520, 820), (760, 940),
             (940, 860), (1120, 960), (1120, 1980)], (0.62, 0.60, 0.57), a)
    for k in range(70):                                                   # crystalline speckle
        ell(c, R.uniform(0, W), R.uniform(900, 1900), R.uniform(3, 10), R.uniform(2, 7),
            mix((0.72, 0.70, 0.66), (0.40, 0.39, 0.37), R.random()), a * 0.8)
    for k in range(9):                                                    # fracture lines
        x0 = R.uniform(0, W); y0 = R.uniform(900, 1500)
        line(c, [(x0, y0), (x0 + R.uniform(-90, 90), y0 + R.uniform(120, 300)),
                 (x0 + R.uniform(-150, 150), y0 + R.uniform(320, 520))], 4, (0.42, 0.41, 0.39), a * 0.7)
    if inch > 0:
        # a caliper showing one inch against the rock
        bx, by = 540, 1320
        line(c, [(bx - 150, by), (bx + 150, by)], 7, (0.95, 0.3, 0.26), a * inch)
        for sd in (-1, 1): line(c, [(bx + sd * 150, by - 34), (bx + sd * 150, by + 34)], 7, (0.95, 0.3, 0.26), a * inch)
        lab(c, bx, by - 96, "ONE INCH", WHITE, inch, 38, (0.74, 0.18, 0.16))


def pyramidprop(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y); SS(c, s)
    poly(c, [(-260, 0), (0, -330), (260, 0)], (0.78, 0.68, 0.46), a)
    poly(c, [(0, -330), (260, 0), (74, 0)], (0.62, 0.53, 0.35), a)
    for k in range(9):
        f = (k + 1) / 10.0
        line(c, [(-260 * (1 - f), -330 * f), (260 * (1 - f), -330 * f)], 2.6, (0.56, 0.48, 0.32), a * 0.5)
    c.restore()


def glassstub(c, x, y, s, t, a=1.0):
    """what is left of a glass tower."""
    c.save(); c.translate(x, y); SS(c, s)
    rect(c, -108, -170, 216, 170, (0.27, 0.33, 0.37), a)
    for q in range(5):
        rect(c, -108 + q * 44, -170, 44, random.Random(q).uniform(10, 56), (0.13, 0.15, 0.17), a)
    for ry in range(3):
        for cx_ in range(5):
            rect(c, -96 + cx_ * 40, -140 + ry * 48, 26, 32, (0.10, 0.14, 0.17), a)
    for k in range(9):                                                     # rubble + glass
        c.save(); c.translate(random.Random(k).uniform(-200, 200), random.Random(k + 5).uniform(-16, 10))
        c.rotate(random.Random(k + 2).uniform(-1, 1))
        rect(c, -26, -7, 52, 14, (0.3, 0.33, 0.36), a); c.restore()
    for k in range(6):
        ell(c, random.Random(k + 7).uniform(-190, 190), random.Random(k + 1).uniform(-8, 8), 16, 7,
            (0.45, 0.70, 0.78), a * 0.6)
    c.restore()


def bignum(c, s, x, y, size, col, a=1.0, sub=None, subsize=34):
    if a <= 0: return
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size); w = c.text_extents(s).x_advance + 90
    if sub:
        c.set_font_size(subsize); w = max(w, c.text_extents(sub).x_advance + 70)
    h = size * 1.35 + (subsize * 1.5 if sub else 0)
    k = back(a)
    c.save(); c.translate(x, y); SS(c, k)
    shadow_rr(c, -w / 2, -h / 2, w, h, 26, (0.06, 0.07, 0.11), min(1, a * 2))
    rr(c, -w / 2, -h / 2, w, 6, 3, col, min(1, a * 2))
    txt(c, s, 0, -h / 2 + size * 0.95, size, col, a=min(1, a * 2))
    if sub: txt(c, sub, 0, h / 2 - subsize * 0.55, subsize, (0.82, 0.85, 0.9), a=min(1, a * 2))
    c.restore()
