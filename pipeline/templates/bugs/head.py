"""EVERYONE JUMPS AT ONCE - knowledge reel. Usage: scenes.py still t.. | render a b out"""
import cairo, math, sys, json, random, subprocess
sys.path.insert(0, "/home/claude/sf")
from flat import *
B = "/home/claude/kb/bugs/"; FPS = 30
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

# ================================================================== A WORLD WITH NO BUGS
GRASS  = (0.32, 0.60, 0.26)
GRASS_D= (0.21, 0.44, 0.19)
GRASS_L= (0.48, 0.74, 0.34)
SKY0   = (0.42, 0.70, 0.95)
SKY1   = (0.84, 0.92, 0.99)
PETAL  = [(1.0, 0.78, 0.25), (0.96, 0.44, 0.52), (0.72, 0.56, 0.92), (1.0, 0.56, 0.28)]
BEEY   = (1.0, 0.80, 0.18)
WING   = (0.86, 0.94, 1.0)
DUNG   = (0.36, 0.26, 0.16)
DUNG_L = (0.46, 0.34, 0.22)
BREADC = (0.84, 0.64, 0.36)
SOILB  = (0.34, 0.25, 0.17)


def meadowsky(c, k=0.0, t=0.0, sx=880, sy=300):
    """k 0 bright summer -> 1 washed out and grey."""
    c.save(); c.identity_matrix()
    vgrad(c, 0, H, mix(SKY0, (0.55, 0.58, 0.62), k), mix(SKY1, (0.80, 0.80, 0.80), k))
    ell(c, sx, sy, 110, 110, mix((1, 0.93, 0.6), (0.86, 0.86, 0.84), k), 0.95)
    glow(c, sx, sy, 320, mix((1, 0.9, 0.5), (0.9, 0.9, 0.9), k), 0.22)
    c.restore()


def meadow(c, base=1340, t=0.0, k=0.0, a=1.0, seed=4, blades=70):
    """grass bank with blades that sway. k wilts it."""
    rect(c, -40, base, W + 80, H - base + 80, mix(GRASS, (0.44, 0.44, 0.30), k), a)
    rect(c, -40, base, W + 80, 26, mix(GRASS_L, (0.56, 0.56, 0.40), k), a)
    R = random.Random(seed)
    for q in range(blades):
        bx = R.uniform(-30, W + 30); bh = R.uniform(28, 88) * (1 - 0.35 * k)
        sway = math.sin(t * 1.3 + bx * 0.01) * 9 * (1 - k)
        line(c, [(bx, base + 16), (bx + sway, base + 16 - bh)], 5,
             mix(mix(GRASS_D, GRASS_L, R.random()), (0.52, 0.50, 0.34), k), a)


def flowerhead(c, x, y, s, t, col=None, a=1.0, dead=0.0, stem=1.0):
    """a simple daisy-ish flower with a stem."""
    col = col or PETAL[0]
    c.save(); c.translate(x, y); SS(c, s)
    sway = math.sin(t * 1.1 + x * 0.013) * 0.06 * (1 - dead)
    c.rotate(sway + dead * 0.5)
    if stem > 0:
        line(c, [(0, 0), (0, -120 * stem)], 8, mix((0.24, 0.50, 0.22), (0.46, 0.42, 0.26), dead), a)
        ell(c, 22, -56, 24, 11, mix((0.28, 0.56, 0.26), (0.48, 0.44, 0.28), dead), a)
    c.translate(0, -120 * stem)
    for k in range(8):
        an = k * TAU / 8 + 0.2
        ell(c, math.cos(an) * 34, math.sin(an) * 34, 26, 19,
            mix(col, (0.56, 0.52, 0.42), dead), a)
    ell(c, 0, 0, 22, 22, mix((0.96, 0.78, 0.22), (0.5, 0.46, 0.34), dead), a)
    ell(c, 0, 0, 13, 13, mix((0.78, 0.54, 0.14), (0.42, 0.38, 0.28), dead), a)
    c.restore()


def beebug(c, x, y, s, t, a=1.0, phase=0.0):
    """a bee: striped abdomen, two wings beating, legs, antennae."""
    c.save(); c.translate(x, y + math.sin(t * 3.1 + phase) * 7); SS(c, s)
    c.rotate(math.sin(t * 2.0 + phase) * 0.12)
    wf = math.sin(t * 44 + phase)
    for sd in (-1, 1):                                            # wings
        c.save(); c.translate(-6, -22); c.rotate(sd * (0.5 + 0.4 * wf))
        ell(c, 0, -26, 17, 32, WING, a * 0.65); c.restore()
    for lx in (-26, -6, 14):                                      # legs
        line(c, [(lx, 16), (lx - 8, 36)], 4, (0.18, 0.15, 0.10), a)
    ell(c, 0, 0, 40, 28, BEEY, a)                                 # abdomen
    for k in range(3):
        rect(c, -26 + k * 20, -26, 11, 52, (0.16, 0.13, 0.09), a)
    ell(c, 0, 0, 40, 28, (0, 0, 0), 0.0)
    ell(c, 36, -4, 20, 20, (0.22, 0.18, 0.12), a)                 # head
    ell(c, 44, -9, 7, 8, (0.95, 0.95, 0.95), a); ell(c, 46, -9, 4, 5, INK, a)
    for sd in (-1, 1):
        line(c, [(44, -14), (60, -30 + sd * 8)], 3.4, (0.22, 0.18, 0.12), a)
    c.restore()


def butterflybug(c, x, y, s, t, a=1.0, col=None, phase=0.0):
    col = col or (0.95, 0.46, 0.22)
    c.save(); c.translate(x, y + math.sin(t * 1.6 + phase) * 22); SS(c, s)
    c.rotate(math.sin(t * 1.1 + phase) * 0.18)
    f = 0.35 + 0.65 * abs(math.sin(t * 7 + phase))
    for sd in (-1, 1):
        c.save(); c.scale(1, 1); c.translate(0, 0)
        ell(c, sd * 34 * f, -18, 32 * f, 30, col, a)
        ell(c, sd * 28 * f, 18, 24 * f, 22, mix(col, (0.9, 0.2, 0.3), 0.4), a)
        ell(c, sd * 36 * f, -22, 10 * f, 9, WHITE, a * 0.7)
        c.restore()
    rr(c, -5, -34, 10, 66, 5, (0.2, 0.16, 0.12), a)
    ell(c, 0, -38, 9, 9, (0.2, 0.16, 0.12), a)
    for sd in (-1, 1): line(c, [(0, -42), (sd * 16, -62)], 3, (0.2, 0.16, 0.12), a)
    c.restore()


def beetlebug(c, x, y, s, t, a=1.0, phase=0.0, col=(0.20, 0.18, 0.22)):
    c.save(); c.translate(x, y); SS(c, s); c.rotate(math.sin(t * 2 + phase) * 0.05)
    for sd in (-1, 1):
        for k in range(3):
            lx = -18 + k * 18
            line(c, [(lx, sd * 16), (lx - 8, sd * 34 + sd * 6 * math.sin(t * 9 + k + phase))], 4.4,
                 mix(col, INK, 0.3), a)
    ell(c, 0, 0, 38, 26, col, a)
    line(c, [(-34, 0), (32, 0)], 3, mix(col, INK, 0.6), a)
    ell(c, -20, -9, 16, 9, mix(col, WHITE, 0.25), a * 0.6)
    ell(c, 34, 0, 15, 14, mix(col, INK, 0.25), a)
    for sd in (-1, 1): line(c, [(42, sd * 4), (60, sd * 16)], 3.2, mix(col, INK, 0.3), a)
    c.restore()


def swarm(c, t, a=1.0, n=9, seed=3, y0=500, y1=1300, k=0.0):
    """a scatter of insects over the meadow. k fades them out of existence."""
    R = random.Random(seed)
    for i in range(n):
        px = R.uniform(40, W - 40) + 70 * math.sin(t * 0.5 + i)
        py = R.uniform(y0, y1) + 30 * math.sin(t * 0.8 + i * 2)
        aa = a * clamp((1 - k) * 1.6 - i * 0.06)
        if aa <= 0: continue
        kind = i % 3
        if kind == 0: beebug(c, px, py, 0.60 + 0.2 * R.random(), t, aa, i * 1.7)
        elif kind == 1: butterflybug(c, px, py, 0.62 + 0.2 * R.random(), t, aa,
                                     PETAL[i % len(PETAL)], i * 2.3)
        else: beetlebug(c, px, py, 0.55 + 0.18 * R.random(), t, aa, i * 0.9)


def pollenpuff(c, x, y, t, a=1.0, r=70, n=12, seed=1):
    R = random.Random(seed)
    for k in range(n):
        an = R.uniform(0, TAU); d = r * (0.3 + 0.7 * ((t * 0.8 + k / n) % 1))
        ell(c, x + math.cos(an) * d, y + math.sin(an) * d, 5, 5, (1, 0.86, 0.3),
            a * (1 - ((t * 0.8 + k / n) % 1)))


# ------------------------------------------------------------------ produce
def produce(c, x, y, s, kind, t, a=1.0, gone=0.0):
    """one crop item, with a red cross when it goes."""
    c.save(); c.translate(x, y); SS(c, s)
    aa = a * (1 - gone * 0.65)
    if kind == "coffee":
        rr(c, -62, -70, 124, 110, 14, (0.96, 0.96, 0.98), aa)          # cup
        ell(c, 0, -70, 62, 18, (0.90, 0.90, 0.94), aa)
        ell(c, 0, -70, 52, 13, (0.30, 0.17, 0.09), aa)
        c.new_path(); c.arc(72, -24, 30, -1.2, 1.2); c.set_source_rgba(0.92, 0.92, 0.95, aa)
        c.set_line_width(13); c.stroke()
        rr(c, -70, 36, 140, 16, 8, (0.78, 0.78, 0.82), aa)
        for k in range(3):
            ell(c, -26 + k * 26, -104 - 14 * math.sin(t * 1.5 + k), 10, 16, (0.9, 0.9, 0.95), aa * 0.5)
    elif kind == "cocoa":
        ell(c, 0, -20, 50, 88, (0.74, 0.34, 0.16), aa)                 # pod
        for k in range(5):
            line(c, [(-38 + k * 19, -100), (-38 + k * 19, 58)], 5, (0.56, 0.24, 0.11), aa)
        ell(c, 0, -112, 12, 18, (0.36, 0.52, 0.24), aa)
        rr(c, -58, 54, 116, 34, 8, (0.32, 0.19, 0.11), aa)             # bar
        for k in range(3): line(c, [(-58 + k * 39 + 19, 54), (-58 + k * 39 + 19, 88)], 4, (0.22, 0.13, 0.08), aa)
    elif kind == "apple":
        ell(c, 0, -10, 62, 66, (0.86, 0.20, 0.18), aa)
        ell(c, -22, -32, 22, 16, (1, 0.55, 0.5), aa * 0.6)
        line(c, [(0, -72), (6, -112)], 8, (0.36, 0.25, 0.14), aa)
        ell(c, 32, -104, 28, 16, (0.34, 0.60, 0.26), aa)
    elif kind == "almond":
        for k, (ox, oy, rot) in enumerate([(-34, 10, -0.4), (28, 22, 0.3), (0, -34, 0.1)]):
            c.save(); c.translate(ox, oy); c.rotate(rot)
            poly(c, [(0, -44), (26, 6), (0, 46), (-26, 6)], (0.80, 0.62, 0.42), aa)
            line(c, [(0, -36), (0, 36)], 3, (0.66, 0.50, 0.33), aa); c.restore()
    else:  # mango
        c.save(); c.rotate(-0.25)
        ell(c, 0, 0, 66, 48, (0.96, 0.70, 0.16), aa)
        ell(c, 22, -14, 30, 22, (0.90, 0.36, 0.20), aa * 0.8)
        line(c, [(-52, -26), (-72, -56)], 7, (0.38, 0.28, 0.16), aa)
        ell(c, -86, -70, 26, 14, (0.32, 0.58, 0.26), aa)
        c.restore()
    c.restore()
    if gone > 0.4:
        u = clamp((gone - 0.4) / 0.4)
        cross(c, x, y - 10 * s, 66 * s, (0.95, 0.20, 0.18), 16 * s, u)


def plateprop(c, x, y, s, t, a=1.0, bread=1.0):
    c.save(); c.translate(x, y); SS(c, s)
    ell(c, 0, 10, 190, 48, (0.86, 0.87, 0.90), a)
    ell(c, 0, 0, 190, 48, (0.96, 0.97, 0.99), a)
    ell(c, 0, 0, 142, 34, (0.90, 0.91, 0.94), a)
    if bread > 0:
        for k in range(3):
            c.save(); c.translate(-62 + k * 62, -22 - k * 6); c.rotate(-0.12 + k * 0.12)
            rr(c, -46, -30, 92, 56, 16, BREADC, a * bread)
            rr(c, -40, -24, 80, 24, 12, mix(BREADC, WHITE, 0.35), a * bread)
            c.restore()
    c.restore()


def croprow(c, base, t, a=1.0, n=13, k=0.0, seed=6):
    """a field of wheat heads."""
    R = random.Random(seed)
    for q in range(n):
        bx = 30 + q * (W - 60) / (n - 1) + R.uniform(-14, 14)
        bh = R.uniform(190, 260)
        sway = math.sin(t * 1.2 + q * 0.6) * 14
        line(c, [(bx, base), (bx + sway, base - bh)], 7, mix((0.76, 0.66, 0.30), (0.56, 0.52, 0.34), k), a)
        hx, hy = bx + sway, base - bh
        for r_ in range(7):
            ell(c, hx + (6 if r_ % 2 else -6), hy + r_ * 13, 9, 13,
                mix((0.92, 0.80, 0.34), (0.62, 0.58, 0.38), k), a)
        line(c, [(hx, hy), (hx + 8, hy - 36)], 3, mix((0.88, 0.78, 0.36), (0.6, 0.56, 0.36), k), a)


# ------------------------------------------------------------------ birds
def nestprop(c, x, y, s, t, a=1.0, chicks=3, fed=1.0, open_=1.0):
    c.save(); c.translate(x, y); SS(c, s)
    # the bowl
    c.new_path(); c.arc(0, 6, 150, 0, math.pi); c.close_path()
    c.set_source_rgba(0.38, 0.27, 0.17, a); c.fill()
    c.new_path(); c.arc(0, 6, 150, 0.25, math.pi - 0.25); c.close_path()
    c.set_source_rgba(0.30, 0.21, 0.13, a); c.fill()
    # chicks, before the front twigs so they sit inside the nest
    for i in range(chicks):
        cx = -74 + i * 74
        bob = math.sin(t * 2.4 + i) * 9 * open_
        ell(c, cx, -34 + bob, 36, 42, mix((0.62, 0.52, 0.40), (0.52, 0.46, 0.40), 1 - fed), a)
        ell(c, cx, -76 + bob, 26, 24, mix((0.66, 0.56, 0.44), (0.54, 0.48, 0.42), 1 - fed), a)
        ell(c, cx - 8, -80 + bob, 5, 6, INK, a)
        if open_ > 0.3:
            poly(c, [(cx + 18, -82 + bob), (cx + 52, -96 + bob), (cx + 20, -70 + bob)], (0.95, 0.72, 0.22), a)
            poly(c, [(cx + 18, -76 + bob), (cx + 52, -62 + bob), (cx + 20, -62 + bob)], (0.86, 0.58, 0.18), a)
        for q in range(4):
            line(c, [(cx - 16 + q * 10, -100 + bob), (cx - 20 + q * 12, -120 + bob)], 3, (0.5, 0.42, 0.34), a)
    # twigs around the rim and across the front, so it reads as a nest
    R = random.Random(2)
    for k in range(30):
        an = R.uniform(-0.15, math.pi + 0.15); rr_ = R.uniform(132, 168)
        x0 = math.cos(an) * rr_; y0 = 6 + math.sin(an) * rr_ * 0.55
        an2 = an + R.uniform(-0.45, 0.45)
        x1 = math.cos(an2) * (rr_ + R.uniform(10, 40)); y1 = 6 + math.sin(an2) * rr_ * 0.55 + R.uniform(-8, 14)
        line(c, [(x0, y0), (x1, y1)], R.uniform(5, 9),
             mix((0.44, 0.32, 0.20), (0.64, 0.50, 0.32), R.random()), a)
    for k in range(9):
        yy = 14 + k * 11
        line(c, [(-148 + R.uniform(0, 30), yy), (148 - R.uniform(0, 30), yy + R.uniform(-6, 6))],
             R.uniform(6, 10), mix((0.40, 0.29, 0.18), (0.58, 0.45, 0.28), R.random()), a)
    c.restore()


def parentbird(c, x, y, s, t, a=1.0, carry=1.0):
    c.save(); c.translate(x, y + math.sin(t * 2.2) * 16); SS(c, s); c.scale(-1, 1)
    f = math.sin(t * 9)
    c.save(); c.translate(-6, -22); c.rotate(-0.5 - 0.6 * f)
    ell(c, -40, -10, 56, 22, (0.40, 0.46, 0.58), a); c.restore()
    ell(c, 0, 0, 56, 36, (0.46, 0.52, 0.64), a)
    poly(c, [(-44, -6), (-98, -22), (-56, 14)], (0.36, 0.42, 0.54), a)
    ell(c, 44, -16, 24, 22, (0.50, 0.56, 0.68), a)
    ell(c, 52, -20, 5, 6, INK, a)
    poly(c, [(62, -16), (92, -10), (62, -4)], (0.95, 0.72, 0.22), a)
    if carry > 0:
        beetlebug(c, 92, -4, 0.34, t, a * carry, 0.0, (0.22, 0.30, 0.18))
    c.restore()


# ------------------------------------------------------------------ dung
def cowpat(c, x, y, s, t, a=1.0, old=0.0, flies=0.0):
    c.save(); c.translate(x, y); SS(c, s)
    ell(c, 0, 0, 86, 32, mix(DUNG, (0.50, 0.44, 0.34), old), a)
    ell(c, -16, -12, 54, 22, mix(DUNG_L, (0.56, 0.50, 0.40), old), a)
    ell(c, 24, -18, 32, 15, mix(DUNG_L, (0.58, 0.52, 0.42), old), a)
    c.restore()
    if flies > 0:
        for k in range(5):
            fx = x + math.sin(t * 3 + k * 1.7) * 60 * s
            fy = y - 50 * s + math.cos(t * 4 + k) * 26 * s
            ell(c, fx, fy, 5 * s, 4 * s, (0.15, 0.15, 0.18), a * flies)


def dungbeetle(c, x, y, s, t, a=1.0, ball=1.0, phase=0.0):
    c.save(); c.translate(x, y); SS(c, s)
    if ball > 0:
        ell(c, 54, -34, 40, 40, DUNG, a * ball)
        ell(c, 44, -44, 15, 12, DUNG_L, a * ball)
    c.save(); c.rotate(-0.35)
    beetlebug(c, 0, 0, 1.0, t, a, phase, (0.17, 0.15, 0.19))
    c.restore()
    c.restore()


# ------------------------------------------------------------------ the share bar
def sharebar(c, x, y, w, h, frac, t, a=1.0):
    """insects as a share of all named animal species."""
    rr(c, x, y, w, h, 20, (0.90, 0.91, 0.94), a)
    rr(c, x, y, w, h * frac, 20, (0.95, 0.72, 0.16), a)
    rect(c, x, y + h * frac - 20, w, 20, (0.95, 0.72, 0.16), a)
    line(c, [(x, y + h * frac), (x + w, y + h * frac)], 5, (0.70, 0.50, 0.10), a)
    for k in range(7):
        beetlebug(c, x + 46 + (k % 3) * 74, y + 60 + (k // 3) * 86, 0.42, t, a * 0.85, k * 1.3,
                  (0.30, 0.22, 0.10))
    txt(c, "INSECTS", x + w / 2, y + h * frac - 44, 38, (0.35, 0.24, 0.05), a=a)
    txt(c, "EVERYTHING ELSE", x + w / 2, y + h - 36, 30, (0.42, 0.44, 0.50), a=a)


def bignum(c, s, x, y, size, col, a=1.0, sub=None, subsize=34, plate=(0.06, 0.07, 0.11)):
    if a <= 0: return
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size); w = c.text_extents(s).x_advance + 90
    if sub:
        c.set_font_size(subsize); w = max(w, c.text_extents(sub).x_advance + 70)
    h = size * 1.35 + (subsize * 1.5 if sub else 0)
    k = back(a)
    c.save(); c.translate(x, y); SS(c, k)
    shadow_rr(c, -w / 2, -h / 2, w, h, 26, plate, min(1, a * 2))
    rr(c, -w / 2, -h / 2, w, 6, 3, col, min(1, a * 2))
    txt(c, s, 0, -h / 2 + size * 0.95, size, col, a=min(1, a * 2))
    if sub: txt(c, sub, 0, h / 2 - subsize * 0.55, subsize, (0.82, 0.85, 0.9), a=min(1, a * 2))
    c.restore()
