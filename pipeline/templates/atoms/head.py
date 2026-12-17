"""EVERYONE JUMPS AT ONCE - knowledge reel. Usage: scenes.py still t.. | render a b out"""
import cairo, math, sys, json, random, subprocess
sys.path.insert(0, "/home/claude/sf")
from flat import *
B = "/home/claude/kb/atoms/"; FPS = 30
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

# ================================================================== NOT ONE ATOM STARTED HERE
VOID0  = (0.025, 0.03, 0.075)
VOID1  = (0.005, 0.008, 0.022)
HYD    = (0.38, 0.86, 1.00)     # hydrogen - cyan
OXY    = (0.36, 0.60, 1.00)     # oxygen   - blue
CAR    = (0.72, 0.76, 0.84)     # carbon   - graphite
CAL    = (0.94, 0.95, 0.99)     # calcium  - bone white
IRON   = (1.00, 0.42, 0.26)     # iron     - red-orange
STARC  = (1.00, 0.84, 0.36)
STARH  = (1.00, 0.97, 0.86)
ROCKC  = (0.30, 0.28, 0.30)
ROCKL  = (0.46, 0.44, 0.46)
BLOOD  = (0.78, 0.14, 0.18)
BLOODD = (0.44, 0.07, 0.11)


def voidbg(c, t, a=1.0, n=110, seed=11):
    """deep space. painted in SCREEN space, before the camera, so a zoom<1 never shows bars."""
    c.save(); c.identity_matrix()
    vgrad(c, 0, H, VOID0, VOID1)
    R = random.Random(seed)
    for k in range(n):
        x = R.uniform(0, W); y = R.uniform(0, H); r = R.uniform(1.4, 3.8)
        tw_ = 0.5 + 0.5 * math.sin(t * R.uniform(0.8, 2.6) + k)
        ell(c, x, y, r, r, WHITE, a * tw_ * 0.9)
    c.restore()


# ---------------------------------------------------------------- the body, drawn as atoms
# primitives shared by the point sampler and the ghost silhouette, so they can never drift apart
FIG_PARTS = [("c", 0.0, -0.430, 0.088),                      # head
             ("r", -0.034, -0.345, 0.034, -0.300),           # neck
             ("p", [(-0.132, -0.300), (0.132, -0.300), (0.100, -0.040),
                    (0.112, 0.060), (-0.112, 0.060), (-0.100, -0.040)]),   # torso
             ("l", -0.126, -0.282, -0.188, 0.030, 0.036),    # arm L
             ("l", 0.126, -0.282, 0.188, 0.030, 0.036),      # arm R
             ("l", -0.058, 0.050, -0.076, 0.470, 0.046),     # leg L
             ("l", 0.058, 0.050, 0.076, 0.470, 0.046)]


def _fig_inside(px, py):
    for p in FIG_PARTS:
        if p[0] == "c":
            if (px - p[1]) ** 2 + (py - p[2]) ** 2 <= p[3] ** 2: return True
        elif p[0] == "r":
            if p[1] <= px <= p[3] and p[2] <= py <= p[4]: return True
        elif p[0] == "p":
            pts = p[1]; n = len(pts); ins = False
            for i in range(n):
                x0, y0 = pts[i]; x1, y1 = pts[(i + 1) % n]
                if (y0 > py) != (y1 > py) and px < (x1 - x0) * (py - y0) / (y1 - y0 + 1e-9) + x0: ins = not ins
            if ins: return True
        else:
            _, x0, y0, x1, y1, r = p
            dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy
            u = 0 if L2 == 0 else clamp(((px - x0) * dx + (py - y0) * dy) / L2)
            if (px - (x0 + u * dx)) ** 2 + (py - (y0 + u * dy)) ** 2 <= r * r: return True
    return False


def _figure_pts(n=380, seed=5):
    R = random.Random(seed); pts = []; guard = 0
    while len(pts) < n and guard < n * 400:
        guard += 1
        px = R.uniform(-0.23, 0.23); py = R.uniform(-0.53, 0.53)
        if _fig_inside(px, py): pts.append((px, py, R.random(), R.uniform(0, TAU)))
    return pts

FIGP = _figure_pts(380, 5)


def figghost(c, x, y, s, a=0.1, col=(0.52, 0.60, 0.80)):
    """a faint solid body under the dots, so the silhouette reads instantly."""
    for p in FIG_PARTS:
        if p[0] == "c":   ell(c, x + p[1] * s, y + p[2] * s, p[3] * s, p[3] * s, col, a)
        elif p[0] == "r": rect(c, x + p[1] * s, y + p[2] * s, (p[3] - p[1]) * s, (p[4] - p[2]) * s, col, a)
        elif p[0] == "p": poly(c, [(x + px * s, y + py * s) for px, py in p[1]], col, a)
        else:
            _, x0, y0, x1, y1, r = p
            line(c, [(x + x0 * s, y + y0 * s), (x + x1 * s, y + y1 * s)], r * 2 * s, col, a)


def atomfig(c, x, y, s, t, a=1.0, hyd=0.0, drift=0.0, dotr=1.0, glowk=1.0, ghost=0.11, hcol=None):
    """the human as a cloud of atoms. hyd = fraction lit in hcol (default hydrogen cyan)."""
    if ghost > 0: figghost(c, x, y, s, ghost * a)
    hc = hcol or HYD
    for (px, py, rk, ph) in FIGP:
        dx = math.sin(t * 0.9 + ph) * 2.0 * (1 + drift * 30)
        dy = math.cos(t * 0.7 + ph * 1.3) * 2.0 * (1 + drift * 30)
        lit = rk < hyd
        col = hc if lit else mix(CAR, WHITE, 0.30)
        r = (3.5 + 1.1 * math.sin(t * 2.0 + ph)) * dotr
        X, Y = x + px * s + dx, y + py * s + dy
        if glowk > 0 and lit: glow(c, X, Y, r * 3.0, col, 0.17 * a * glowk)
        ell(c, X, Y, r, r, col, a)


def droplet(c, x, y, s, a=1.0, col=(0.24, 0.52, 0.76), edge=None):
    """a real teardrop: a narrow point at the top opening into a round belly."""
    e = edge or HYD
    glow(c, x, y + s * 0.18, s * 1.45, e, 0.18 * a)
    c.save(); c.translate(x, y); c.new_path()
    c.move_to(0, -s * 1.15)
    c.curve_to(s * 0.30, -s * 0.52, s * 0.80, -s * 0.05, s * 0.80, s * 0.22)
    c.curve_to(s * 0.80, s * 0.86, -s * 0.80, s * 0.86, -s * 0.80, s * 0.22)
    c.curve_to(-s * 0.80, -s * 0.05, -s * 0.30, -s * 0.52, 0, -s * 1.15)
    c.close_path()
    c.set_source_rgba(*col, 0.84 * a); c.fill_preserve()
    c.set_line_width(7); c.set_source_rgba(*e, 0.90 * a); c.stroke(); c.restore()
    ell(c, x - s * 0.30, y + s * 0.18, s * 0.15, s * 0.22, WHITE, 0.38 * a)


def nucleus(c, x, y, r, t, col=HYD, a=1.0, shell=1.0, n=1):
    """a single atom: glowing core plus an electron on a tilted ring."""
    glow(c, x, y, r * 3.2, col, 0.30 * a)
    ell(c, x, y, r, r, mix(col, WHITE, 0.45), a)
    ell(c, x - r * 0.3, y - r * 0.3, r * 0.38, r * 0.38, WHITE, a * 0.8)
    if shell <= 0: return
    c.save(); c.translate(x, y); c.rotate(0.5); c.scale(1, 0.34)
    c.new_path(); c.arc(0, 0, r * 2.9, 0, TAU); c.set_line_width(r * 0.16)
    c.set_source_rgba(*col, a * 0.55 * shell); c.stroke(); c.restore()
    for k in range(n):
        an = t * 2.2 + k * TAU / max(n, 1)
        ex = x + math.cos(an) * r * 2.9; ey = y + math.sin(an) * r * 2.9 * 0.34 + math.sin(0.5) * 0
        ell(c, ex, ey, r * 0.42, r * 0.42, WHITE, a * shell)


def bbflash(c, x, y, t, k, a=1.0):
    """the first light: a core that blooms, then expanding rings."""
    if k <= 0: return
    fade = 1 - clamp((k - 0.30) / 0.45)            # gone by k 0.75, no hard-edged disc left
    cr = (26 + 150 * ease(clamp(k * 1.6))) * (0.25 + 0.75 * fade)
    glow(c, x, y, cr * 4.6, (1, 0.95, 0.82), 0.60 * a * fade)
    if fade > 0.02: ell(c, x, y, cr, cr, STARH, a * fade)
    for i in range(4):
        u = clamp(k * 1.25 - i * 0.16)
        if u <= 0 or u >= 1: continue
        rr_ = 60 + u * 760
        c.new_path(); c.arc(x, y, rr_, 0, TAU); c.set_line_width(26 * (1 - u))
        c.set_source_rgba(*mix(STARH, HYD, u), a * (1 - u) * 0.85); c.stroke()


def starcut(c, x, y, r, t, a=1.0, heat=1.0, shells=1.0, dead=0.0):
    """a star in cross-section: hot core, burning shells, a soft limb."""
    base = mix(STARC, (0.30, 0.31, 0.38), dead)
    glow(c, x, y, r * 2.0, mix(base, (1, 0.5, 0.2), 0.3), 0.40 * a * (1 - dead * 0.8) * heat)
    ell(c, x, y, r, r, mix(base, (0.86, 0.42, 0.14), 0.35), a)
    if shells > 0:
        for i, (fr, col) in enumerate([(0.84, (0.98, 0.60, 0.20)), (0.66, (1.0, 0.76, 0.28)),
                                       (0.48, (1.0, 0.88, 0.46)), (0.30, (1.0, 0.96, 0.72))]):
            u = clamp((shells - i * 0.14) * 2.2)
            if u <= 0: continue
            ell(c, x, y, r * fr, r * fr, mix(mix(col, (0.3, 0.3, 0.36), dead), WHITE, 0.04 * math.sin(t * 2 + i)), a * u)
    ell(c, x, y, r * 0.17, r * 0.17, mix(STARH, (0.5, 0.5, 0.6), dead), a * heat)
    if heat > 0.3:
        for k in range(10):                       # convection flecks
            an = t * 0.5 + k * TAU / 10; d = r * (0.36 + 0.42 * ((k * 7) % 5) / 5)
            ell(c, x + math.cos(an) * d, y + math.sin(an) * d, r * 0.035, r * 0.035, WHITE, a * 0.35 * heat)


def novaburst(c, x, y, r, t, k, a=1.0):
    """core collapse: a hard flash, a shock ring, and debris thrown outward."""
    if k <= 0: return
    u = clamp(k)
    glow(c, x, y, r * (1.5 + 4.2 * u), (1, 0.82, 0.42), 0.46 * a * (1 - u * 0.86))
    cr_ = r * (1 - 0.86 * u) * 0.46 + 9
    glow(c, x, y, cr_ * 4.0, (1, 0.90, 0.60), 0.60 * a * (1 - u * 0.45))
    for i in range(12):                            # rays, so the flash is not a flat disc
        an = i * TAU / 12 + u * 0.4
        line(c, [(x + math.cos(an) * cr_ * 0.9, y + math.sin(an) * cr_ * 0.9),
                 (x + math.cos(an) * cr_ * (2.1 + 1.4 * math.sin(i * 2.1)), y + math.sin(an) * cr_ * (2.1 + 1.4 * math.sin(i * 2.1)))],
             cr_ * 0.12, mix(STARH, (1, 0.78, 0.36), 0.5), a * (1 - u) * 0.75)
    ell(c, x, y, cr_, cr_, WHITE, a * (1 - u * 0.3))
    ell(c, x, y, cr_ * 0.62, cr_ * 0.62, (1, 1, 0.97), a * (1 - u * 0.2))
    for i in range(3):
        v = clamp(u * 1.3 - i * 0.14)
        if v <= 0 or v >= 1: continue
        c.new_path(); c.arc(x, y, r * (0.9 + v * 3.1), 0, TAU); c.set_line_width(40 * (1 - v * 0.8))
        c.set_source_rgba(*mix(STARH, IRON, v), a * (1 - v * 0.75) * 0.9); c.stroke()
    R = random.Random(21)
    for i in range(26):                            # iron thrown out
        an = R.uniform(0, TAU); sp = R.uniform(0.9, 2.3)
        d = r * (0.8 + u * sp * 1.45)
        if u * sp < 0.1: continue
        ell(c, x + math.cos(an) * d, y + math.sin(an) * d,
            R.uniform(5, 11), R.uniform(5, 11), mix(IRON, WHITE, R.random() * 0.5), a * (1 - u * 0.7))


def remnant(c, x, y, r, t, a=1.0):
    """what a star leaves behind: small, cold, still faintly lit."""
    glow(c, x, y, r * 2.6, (0.55, 0.62, 0.85), 0.22 * a)
    ell(c, x, y, r, r, (0.72, 0.78, 0.92), a)
    ell(c, x - r * 0.25, y - r * 0.25, r * 0.4, r * 0.4, WHITE, a * 0.7)


def etile(c, x, y, s, sym, name, col, a=1.0, t=0.0, dim=0.0):
    """a periodic-table style tile. name sits UNDER the symbol, both inside the plate."""
    if a <= 0: return
    w = 150 * s; h = 168 * s
    k = back(a); c.save(); c.translate(x, y); SS(c, k)
    shadow_rr(c, -w / 2, -h / 2, w, h, 22 * s, mix((0.09, 0.10, 0.15), col, 0.18 * (1 - dim)), min(1, a * 2))
    rr(c, -w / 2, -h / 2, w, 8 * s, 4 * s, mix(col, (0.3, 0.3, 0.36), dim), min(1, a * 2))
    txt(c, sym, 0, 14 * s, 82 * s, mix(col, (0.55, 0.57, 0.64), dim), a=min(1, a * 2))
    txt(c, name, 0, 62 * s, 27 * s, (0.80, 0.83, 0.90), a=min(1, a * 2))
    c.restore()


def ladder(c, x, y, t, upto, a=1.0, wall=0.0):
    """fusion ladder H -> He -> C -> O -> Si -> Fe, with a wall past iron."""
    steps = [("H", HYD), ("He", (0.62, 0.86, 0.98)), ("C", CAR), ("O", OXY), ("Si", (0.86, 0.78, 0.52)), ("Fe", IRON)]
    n = len(steps); dx = 142
    x0 = x - dx * (n - 1) / 2
    for i, (sym, col) in enumerate(steps):
        u = clamp((upto - i) * 1.4)
        if u <= 0: continue
        yy = y - i * 13
        if i > 0 and u > 0.3:
            arrow(c, x0 + dx * (i - 1) + 50, yy + 7, x0 + dx * i - 50, yy, (0.55, 0.60, 0.72), 8, a * u)
        ell(c, x0 + dx * i, yy, 47, 47, mix(col, (0.10, 0.11, 0.16), 0.55), a * u)
        c.new_path(); c.arc(x0 + dx * i, yy, 47, 0, TAU); c.set_line_width(6)
        c.set_source_rgba(*col, a * u); c.stroke()
        txt(c, sym, x0 + dx * i, yy + 14, 38, mix(col, WHITE, 0.3), a=a * u)
    if wall > 0:                                   # the wall past iron
        wx = x0 + dx * (n - 1) + 74
        for i in range(7):
            rr(c, wx, y - 86 + i * 25, 46 * wall, 20, 5, mix(IRON, (0.4, 0.2, 0.16), 0.5), a * wall)
        cross(c, wx + 74 * wall, y - 10, 26, (0.95, 0.3, 0.26), 13, a * wall * clamp(wall * 2 - 0.6))


def rbc(c, x, y, s, t, a=1.0, fe=0.0, phase=0.0):
    """a red blood cell, biconcave, seen at a slight tilt."""
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 0.6 + phase) * 0.25); SS(c, s)
    glow(c, 0, 0, 92, BLOOD, 0.20 * a)
    ell(c, 0, 0, 78, 62, BLOOD, a)
    ell(c, 0, 0, 44, 33, BLOODD, a * 0.85)
    ell(c, -22, -20, 20, 13, mix(BLOOD, WHITE, 0.45), a * 0.6)
    if fe > 0:
        ell(c, 0, 0, 17, 17, IRON, a * fe); txt(c, "Fe", 0, 7, 22, WHITE, a=a * fe)
    c.restore()


def vessel(c, t, a=1.0):
    """inside a vessel: warm dark walls top and bottom, flow streaks between."""
    c.save(); c.identity_matrix()
    vgrad(c, 0, H, (0.20, 0.04, 0.07), (0.08, 0.02, 0.04))
    for yy, hh in ((0, 330), (H - 330, 330)):
        c.new_path(); c.rectangle(0, yy, W, hh)
        g = cairo.LinearGradient(0, yy, 0, yy + hh)
        g.add_color_stop_rgba(0 if yy == 0 else 1, *(0.42, 0.10, 0.14), a * 0.9)
        g.add_color_stop_rgba(1 if yy == 0 else 0, *(0.16, 0.03, 0.06), 0)
        c.set_source(g); c.fill()
    R = random.Random(9)
    for k in range(16):
        yy = R.uniform(380, H - 380); sp = R.uniform(90, 260)
        xx = (R.uniform(0, W) + t * sp) % (W + 400) - 200
        line(c, [(xx, yy), (xx + 120, yy)], R.uniform(3, 7), (1, 0.55, 0.55), a * 0.18)
    c.restore()


def rock(c, x, y, s, t, a=1.0, cut=0.0, seed=4, glowk=0.0):
    """a meteorite. cut>0 opens a pale sawn face with dark inclusions."""
    R = random.Random(seed)
    pts = []
    for i in range(13):
        an = i * TAU / 13; rr_ = s * (0.82 + R.uniform(-0.17, 0.17))
        pts.append((x + math.cos(an) * rr_, y + math.sin(an) * rr_ * 0.86))
    if glowk > 0: glow(c, x, y, s * 2.2, (1, 0.6, 0.25), 0.4 * a * glowk)
    poly(c, pts, ROCKC, a)
    line(c, pts + [pts[0]], 7, mix(ROCKC, INK, 0.5), a)
    for i in range(7):                             # regmaglypt pits
        an = R.uniform(0, TAU); d = R.uniform(0.1, 0.56) * s
        ell(c, x + math.cos(an) * d, y + math.sin(an) * d * 0.86, s * R.uniform(0.07, 0.15), s * R.uniform(0.06, 0.12), mix(ROCKC, INK, 0.4), a * 0.8)
    if cut > 0:
        c.save(); c.new_path()
        c.rectangle(x - s, y - s, s * (0.30 + 0.80 * cut), s * 2); c.clip()
        poly(c, pts, (0.70, 0.68, 0.70), a)
        for i in range(16):
            an = R.uniform(0, TAU); d = R.uniform(0.05, 0.62) * s
            ell(c, x + math.cos(an) * d, y + math.sin(an) * d * 0.86, s * R.uniform(0.04, 0.09), s * R.uniform(0.04, 0.08), (0.34, 0.33, 0.36), a * 0.9)
        c.restore()


def streak(c, x0, y0, x1, y1, t, a=1.0, w=10):
    an = math.atan2(y1 - y0, x1 - x0)
    for i in range(7):
        u = i / 7.0
        line(c, [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u), (x0 + (x1 - x0) * (u + 0.16), y0 + (y1 - y0) * (u + 0.16))],
             w * (1 - u) + 2, mix(STARH, IRON, u), a * (1 - u * 0.75))
    glow(c, x1, y1, 70, (1, 0.8, 0.4), 0.5 * a)


def molec(c, x, y, s, t, hand=1, a=1.0, spin=0.0):
    """one amino acid as a stick model. hand=+1 left-handed, -1 its mirror."""
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 0.5 + spin) * 0.14); c.scale(hand, 1); SS(c, s)
    arms = [(-96, -66, (0.42, 0.78, 1.0), "N"), (104, -40, (0.95, 0.42, 0.38), "O"),
            (-54, 92, (0.78, 0.80, 0.88), "C"), (92, 78, (0.55, 0.86, 0.55), "R")]
    for (ax, ay, col, sym) in arms:
        line(c, [(0, 0), (ax, ay)], 13, (0.58, 0.62, 0.74), a)
    ell(c, 0, 0, 34, 34, (0.30, 0.32, 0.40), a)
    c.new_path(); c.arc(0, 0, 34, 0, TAU); c.set_line_width(5); c.set_source_rgba(*CAR, a); c.stroke()
    for (ax, ay, col, sym) in arms:
        ell(c, ax, ay, 30, 30, col, a)
        c.save(); c.scale(hand, 1); txt(c, sym, ax * hand, ay + 11, 30, WHITE, a=a); c.restore()
    c.restore()


def mirrorplane(c, x, y0, y1, t, a=1.0):
    for k in range(int((y1 - y0) / 34)):
        yy = y0 + k * 34
        line(c, [(x, yy), (x, yy + 18)], 5, (0.70, 0.86, 1.0), a * 0.75)


def pctbar(c, x, y, w, h, frac, col, a=1.0, t=0.0):
    """horizontal proportion bar. label drawn by the caller so nothing collides."""
    rr(c, x, y, w, h, h / 2, (0.15, 0.16, 0.22), a)
    ww = max(w * clamp(frac), h)
    rr(c, x, y, ww, h, h / 2, col, a)
    glow(c, x + ww, y + h / 2, h * 1.1, col, 0.30 * a)


def bignum(c, s, x, y, size, col, a=1.0, sub=None, subsize=34, plate=(0.06, 0.07, 0.11)):
    if a <= 0: return
    k = back(a); c.save(); c.translate(x, y); SS(c, k)
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s).x_advance + 96
    hh = size * 1.5 + (subsize * 1.7 if sub else 0)
    shadow_rr(c, -w / 2, -size * 0.78, w, hh, 30, plate, min(1, a * 2))
    txt(c, s, 0, size * 0.34, size, col, a=min(1, a * 2))
    if sub: txt(c, sub, 0, size * 0.34 + subsize * 1.5, subsize, (0.80, 0.83, 0.90), a=min(1, a * 2))
    c.restore()
