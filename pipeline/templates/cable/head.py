"""EVERYONE JUMPS AT ONCE - knowledge reel. Usage: scenes.py still t.. | render a b out"""
import cairo, math, sys, json, random, subprocess
sys.path.insert(0, "/home/claude/sf")
from flat import *
B = "/home/claude/kb/cable/"; FPS = 30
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

# ================================================================== UNDERSEA CABLE PROPS
sys.path.insert(0, "/home/claude/kb")
from coast import COASTS

SEA0 = (0.10, 0.38, 0.62)       # sunlit surface water
SEA1 = (0.04, 0.14, 0.30)       # mid water
SEA2 = (0.01, 0.045, 0.11)      # abyss
MUD  = (0.26, 0.21, 0.16)
MUD_L= (0.36, 0.30, 0.23)
CYAN = (0.30, 0.86, 1.0)
LIME = (0.45, 0.95, 0.55)
SHEATH = (0.10, 0.11, 0.14)
COPP = (0.78, 0.55, 0.26)
GLASS = (0.68, 0.92, 1.0)


def seawater(c, surf=430, floor=1560, t=0.0, a=1.0, dark=0.0):
    """full-frame ocean cross-section: night sky over a graded water column over mud."""
    c.save(); c.identity_matrix()
    vgrad(c, 0, surf, (0.05, 0.07, 0.14), (0.10, 0.17, 0.30))
    # the water column, four stops so the depth reads
    g = cairo.LinearGradient(0, surf, 0, floor)  # stops over surf..floor, but fill to H
    g.add_color_stop_rgba(0.00, *mix(SEA0, SEA2, dark), a)
    g.add_color_stop_rgba(0.22, *mix(mix(SEA0, SEA1, 0.55), SEA2, dark), a)
    g.add_color_stop_rgba(0.55, *mix(SEA1, SEA2, 0.5 + 0.5 * dark), a)
    g.add_color_stop_rgba(1.00, *SEA2, a)
    g.add_color_stop_rgba(1.00, *SEA2, a)
    c.new_path(); c.rectangle(0, surf, W, H + 200 - surf); c.set_source(g); c.fill()
    # surface chop
    pts = [(x, surf + math.sin(x / 95.0 + t * 1.4) * 9 + math.sin(x / 37.0 - t * 2.1) * 4) for x in range(-20, W + 40, 12)]
    line(c, pts, 7, (0.55, 0.78, 0.95), 0.55 * a)
    line(c, [(x, y + 16) for x, y in pts], 3, (0.4, 0.62, 0.82), 0.3 * a)
    # god rays from the surface
    for k in range(6):
        px = 90 + k * 190 + 26 * math.sin(t * 0.3 + k)
        poly(c, [(px - 34, surf), (px + 34, surf), (px + 150, surf + 620), (px + 40, surf + 620)],
             (0.6, 0.85, 1.0), 0.05 * a * (1 - dark))
    c.restore()


def seabed(c, y=1560, t=0.0, a=1.0, lumps=7, seed=4):
    """mud floor with a rolling top edge and scattered pebbles."""
    R = random.Random(seed)
    pts = [(-320, y + 40)]
    for k in range(lumps + 1):
        x = -320 + (W + 640) * k / lumps
        pts.append((x, y + math.sin(k * 1.7 + seed) * 26 + math.cos(k * 0.9) * 14))
    pts += [(W + 320, y + 40), (W + 320, H + 60), (-320, H + 60)]
    poly(c, pts, MUD, a)
    line(c, pts[1:lumps + 2], 6, MUD_L, 0.8 * a)
    for k in range(26):
        px = R.uniform(0, W); py = y + R.uniform(40, 330)
        ell(c, px, py, R.uniform(4, 13), R.uniform(3, 8), mix(MUD, INK, R.uniform(0.1, 0.5)), a * 0.9)


def siltdrift(c, t, y0=1500, y1=1880, a=1.0, n=26, seed=2):
    """slow motes drifting right — secondary motion for every seabed frame."""
    R = random.Random(seed)
    for k in range(n):
        sp = R.uniform(9, 30); px = (R.uniform(0, W) + t * sp) % (W + 80) - 40
        py = y0 + R.uniform(0, y1 - y0) + math.sin(t * R.uniform(0.4, 1.1) + k) * 9
        ell(c, px, py, R.uniform(1.6, 4.4), R.uniform(1.4, 3.6), (0.62, 0.7, 0.72), a * R.uniform(0.12, 0.35))


def cablerun(c, y, t, a=1.0, w=18, pulse=1.0, cut=None, sag=26, col=None, glowc=None):
    """the cable itself, running left to right with a gentle sag and data pulses.
       cut = x position where it is severed (None = intact). returns the path points."""
    col = col or SHEATH
    glowc = glowc or CYAN
    pts = [(x, y + math.sin(x / 260.0 + 1.1) * sag * 0.35 + math.sin(x / 90.0) * 4) for x in range(-320, W + 330, 10)]
    if cut is None:
        line(c, pts, w + 10, (0.46, 0.52, 0.60), a * 0.55)       # rim, so it reads over water too
        line(c, pts, w, col, a)
        line(c, [(x, yy - w * 0.26) for x, yy in pts], w * 0.30, (0.44, 0.48, 0.56), a * 0.95)
    else:
        lft = [p for p in pts if p[0] < cut - 26]
        rgt = [p for p in pts if p[0] > cut + 26]
        for seg, dr in ((lft, -1), (rgt, 1)):
            if len(seg) < 2: continue
            # frayed end lifts off the mud
            seg = seg[:] 
            ex, ey = seg[-1] if dr < 0 else seg[0]
            tip = (ex + dr * 40, ey - 34)
            seg = seg + [tip] if dr < 0 else [tip] + seg
            line(c, seg, w + 10, (0.46, 0.52, 0.60), a * 0.55)
            line(c, seg, w, col, a)
            line(c, [(px_, py_ - w * 0.26) for px_, py_ in seg], w * 0.30, (0.44, 0.48, 0.56), a * 0.95)
            for q in range(4):                                    # frayed fibres
                an = -0.9 + q * 0.42
                line(c, [tip, (tip[0] + dr * math.cos(an) * 34, tip[1] + math.sin(an) * 30)], 3, GLASS, a * 0.8)
            glow(c, tip[0], tip[1], 54, (0.5, 0.75, 1.0), 0.3 * a)
    if pulse > 0:
        span = cut - 60 if cut is not None else W + 320
        for k in range(5):
            f = ((t * 0.48 + k / 5.0) % 1.0)
            px = -320 + (span + 320) * f
            if cut is not None and px > span: continue
            idx = max(0, min(len(pts) - 1, int((px + 320) / 10)))
            py = pts[idx][1]
            glow(c, px, py, 56, glowc, 0.42 * pulse * a)
            ell(c, px, py, 12, 9, mix(glowc, WHITE, 0.5), pulse * a)
    return pts


def cablexs(c, x, y, s, t, a=1.0, peel=0.0, labels=1.0):
    """CLOSE-UP cross-section of a deep-sea cable. peel 0..1 opens the layers out."""
    c.save(); c.translate(x, y); SS(c, s)
    R0 = 150
    ell(c, 10, 14, R0 + 8, R0 + 8, (0, 0, 0), 0.35 * a)                    # drop shadow
    ell(c, 0, 0, R0, R0, SHEATH, a)                                        # polyethylene
    ell(c, -R0 * 0.3, -R0 * 0.32, R0 * 0.5, R0 * 0.42, (0.3, 0.32, 0.38), 0.3 * a)
    ell(c, 0, 0, R0 * 0.80, R0 * 0.80, (0.17, 0.19, 0.24), a)              # mylar
    # steel armour wires, drawn as a ring of discs
    for k in range(22):
        an = k * TAU / 22 + t * 0.12
        ell(c, math.cos(an) * R0 * 0.66, math.sin(an) * R0 * 0.66, R0 * 0.085, R0 * 0.085, (0.58, 0.62, 0.70), a)
        ell(c, math.cos(an) * R0 * 0.66 - 3, math.sin(an) * R0 * 0.66 - 3, R0 * 0.035, R0 * 0.035, (0.84, 0.87, 0.92), a)
    ell(c, 0, 0, R0 * 0.50, R0 * 0.50, COPP, a)                            # copper conductor
    ell(c, 0, 0, R0 * 0.42, R0 * 0.42, mix(COPP, INK, 0.35), a)
    ell(c, 0, 0, R0 * 0.26, R0 * 0.26, (0.05, 0.06, 0.09), a)              # steel tube
    # the fibres — the whole point
    for k in range(8):
        an = k * TAU / 8 + t * 0.5
        fx, fy = math.cos(an) * R0 * 0.13, math.sin(an) * R0 * 0.13
        ell(c, fx, fy, R0 * 0.042, R0 * 0.042, GLASS, a)
        glow(c, fx, fy, R0 * 0.16, (0.5, 0.85, 1.0), 0.5 * a)
    glow(c, 0, 0, R0 * 0.52, (0.4, 0.8, 1.0), 0.45 * a)
    c.restore()
    if labels > 0:
        lab(c, x - s * 250, y - s * 150, "OPTICAL FIBRES", INK, labels * a, 30, GLASS)
        lab(c, x + s * 262, y + s * 40, "STEEL ARMOUR", INK, labels * a, 30, (0.72, 0.76, 0.82))
        lab(c, x - s * 236, y + s * 182, "PLASTIC SKIN", WHITE, labels * a, 30, (0.2, 0.22, 0.28))


def hoseprop(c, x, y, s, t, a=1.0):
    """a coiled garden hose, for the thickness comparison."""
    c.save(); c.translate(x, y); SS(c, s)
    for k in range(3):
        rr_ = 150 - k * 34
        c.new_path(); c.arc(0, 0, rr_, 0.2, TAU - 0.2)
        c.set_source_rgba(*(0.16, 0.48, 0.28), a); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.new_path(); c.arc(0, -4, rr_, 0.35, TAU - 0.5)
        c.set_source_rgba(*(0.28, 0.66, 0.4), a * 0.8); c.set_line_width(9); c.stroke()
    ell(c, 150, 44, 26, 20, (0.68, 0.70, 0.74), a)      # brass end
    c.restore()


# ------------------------------------------------------------------ world map
MX0, MX1 = 40, 1040
MY0, MY1 = 560, 1310


def mpt(lat, lon):
    """equirectangular, whole world, into the map window"""
    x = MX0 + (lon + 180.0) / 360.0 * (MX1 - MX0)
    y = MY1 - (lat + 90.0) / 180.0 * (MY1 - MY0)
    return x, y


def coastmap(c, t, a=1.0, land=(0.18, 0.26, 0.22), edge=(0.34, 0.52, 0.42), sea=(0.045, 0.09, 0.16), box=True):
    if box:
        rr(c, MX0 - 14, MY0 - 14, MX1 - MX0 + 28, MY1 - MY0 + 28, 22, sea, a)
    for ring in COASTS:
        pts = [mpt(la, lo) for lo, la in ring]
        poly(c, pts, land, a)
    for ring in COASTS:
        if len(ring) < 14: continue
        pts = [mpt(la, lo) for lo, la in ring]
        line(c, pts + [pts[0]], 2.4, edge, a * 0.85)


# landing points used by the cable web (lat, lon)
LAND_PTS = {
    "ny": (40.7, -74.0), "lon": (51.5, -1.5), "lis": (38.7, -9.1), "mars": (43.3, 5.4),
    "lagos": (6.4, 3.4), "cape": (-33.9, 18.4), "mum": (19.0, 72.8), "sing": (1.3, 103.8),
    "tok": (35.7, 139.7), "syd": (-33.9, 151.2), "la": (34.0, -118.2), "rio": (-23.0, -43.2),
    "pan": (9.0, -79.5), "dub": (25.3, 55.3), "hk": (22.3, 114.2), "jed": (21.5, 39.2),
    "mia": (25.8, -80.2), "per": (-32.0, 115.9), "auk": (-36.8, 174.8), "alex": (31.2, 29.9),
}
ROUTES = [("ny", "lon"), ("ny", "lis"), ("mia", "rio"), ("la", "tok"), ("la", "syd"),
          ("lon", "ny"), ("lis", "lagos"), ("lagos", "cape"), ("cape", "mum"), ("mars", "alex"),
          ("alex", "jed"), ("jed", "mum"), ("mum", "sing"), ("sing", "hk"), ("hk", "tok"),
          ("sing", "per"), ("per", "syd"), ("syd", "auk"), ("dub", "mum"), ("pan", "mia"),
          ("rio", "cape"), ("tok", "la"), ("lon", "mars")]


def arc_pts(a_, b_, n=26, bow=0.16):
    """a bowed line between two landing points, in map pixels"""
    x0, y0 = mpt(*LAND_PTS[a_]); x1, y1 = mpt(*LAND_PTS[b_])
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    mx -= dy * bow; my += dx * bow
    return [((1 - f) ** 2 * x0 + 2 * (1 - f) * f * mx + f * f * x1,
             (1 - f) ** 2 * y0 + 2 * (1 - f) * f * my + f * f * y1)
            for f in [k / (n - 1) for k in range(n)]]


def cableweb(c, t, a=1.0, grow=1.0, dead=None, reroute=0.0):
    """the global cable web. grow 0..1 draws them in. dead = index of a cut route."""
    n = len(ROUTES)
    for i, (p, q) in enumerate(ROUTES):
        f = clamp((grow * n - i * 0.45) / 1.4)
        if f <= 0: continue
        pts = arc_pts(p, q)
        k = max(2, int(len(pts) * f))
        seg = pts[:k]
        isdead = (dead is not None and i == dead)
        col = (0.95, 0.26, 0.22) if isdead else CYAN
        line(c, seg, 4.5, col, a * (0.9 if isdead else 0.62))
        if isdead:
            mx, my = pts[len(pts) // 2]
            line(c, [(mx - 16, my - 16), (mx + 16, my + 16)], 6, (1, 0.35, 0.3), a)
            line(c, [(mx + 16, my - 16), (mx - 16, my + 16)], 6, (1, 0.35, 0.3), a)
        elif f >= 1:
            sp = 0.33 + (0.55 if reroute > 0 else 0.0)
            ph = (t * sp + i * 0.19) % 1.0
            idx = int(ph * (len(pts) - 1))
            px, py = pts[idx]
            gcol = LIME if reroute > 0 else CYAN
            glow(c, px, py, 20, gcol, (0.5 + 0.4 * reroute) * a)
            ell(c, px, py, 4.0, 4.0, WHITE, a)
    for key, (la, lo) in LAND_PTS.items():
        x, y = mpt(la, lo)
        ell(c, x, y, 6.0, 6.0, (1, 0.82, 0.3), a * clamp(grow * 2))


# ------------------------------------------------------------------ surface / sky things
def shiphull(c, x, y, s, t, a=1.0, cable=0.0):
    """cable ship seen from the side, sitting on the surface line."""
    c.save(); c.translate(x, y + math.sin(t * 0.9) * 7); SS(c, s)
    c.rotate(math.sin(t * 0.7) * 0.025)
    poly(c, [(-180, 0), (190, 0), (160, 52), (-150, 52)], (0.20, 0.23, 0.30), a)
    rr(c, -110, -62, 150, 64, 10, (0.86, 0.88, 0.92), a)
    rr(c, -86, -104, 74, 46, 8, (0.92, 0.94, 0.97), a)
    for k in range(4): rect(c, -78 + k * 18, -94, 10, 14, (0.3, 0.45, 0.6), a)
    rect(c, 48, -46, 14, 46, (0.5, 0.53, 0.58), a)
    ell(c, 120, -14, 34, 34, (0.3, 0.33, 0.4), a)            # the cable drum
    ell(c, 120, -14, 12, 12, (0.6, 0.63, 0.7), a)
    if cable > 0:
        line(c, [(120, -14), (150, 30), (172, 120)], 7, SHEATH, a * cable)
    c.restore()


def satsky(c, t, a=1.0, n=4, x_off=0.0):
    """a few satellites tracking across the night sky."""
    for k in range(n):
        f = ((t * 0.07 + k / n + x_off) % 1.0)
        x = -80 + (W + 160) * f
        y = 230 + 110 * math.sin(k * 2.1) + 18 * math.sin(t * 0.6 + k)
        c.save(); c.translate(x, y); SS(c, 1.15 + 0.25 * math.sin(k))
        rr(c, -26, -18, 52, 36, 8, (0.78, 0.80, 0.86), a)
        for sd in (-1, 1):
            rr(c, sd * 34 - 28, -14, 56, 28, 4, (0.18, 0.34, 0.66), a)
            for q in range(3): line(c, [(sd * 34 - 22 + q * 18, -14), (sd * 34 - 22 + q * 18, 14)], 2, (0.35, 0.55, 0.9), a)
        ell(c, 0, 0, 7, 7, (1, 0.8, 0.3), a)
        c.restore()
        glow(c, x, y, 96, (0.5, 0.7, 1.0), 0.16 * a)


def skyline(c, y, t, a=1.0, lit=1.0, seed=11, col=(0.07, 0.08, 0.13)):
    """city silhouette along the bottom of a sky shot."""
    R = random.Random(seed)
    x = -30
    while x < W + 30:
        bw = R.uniform(56, 118); bh = R.uniform(120, 420)
        rect(c, x, y - bh, bw, bh + 60, col, a)
        if lit > 0:
            for ry in range(int(bh // 46)):
                for cx_ in range(int(bw // 34)):
                    if R.random() < 0.45:
                        rect(c, x + 12 + cx_ * 34, y - bh + 18 + ry * 46, 14, 20,
                             (1, 0.85, 0.5), a * lit * (0.5 + 0.5 * R.random()))
        x += bw + R.uniform(10, 26)


def phonecard(c, x, y, s, t, a=1.0, loading=0.0, ok=1.0):
    """phone in the hand, page loading fine."""
    c.save(); c.translate(x, y); SS(c, s)
    rr(c, -172, -340, 344, 680, 44, (0.06, 0.07, 0.10), a)
    rr(c, -156, -322, 312, 644, 32, (0.96, 0.97, 0.99), a)
    rr(c, -40, -332, 80, 18, 9, (0.15, 0.16, 0.2), a)
    rr(c, -132, -278, 264, 44, 20, (0.88, 0.90, 0.94), a)           # url bar
    txt(c, "reels", 0, -248, 28, (0.35, 0.38, 0.45))
    if loading > 0:
        an = t * 5
        for k in range(8):
            aa = an + k * TAU / 8
            ell(c, math.cos(aa) * 60, -60 + math.sin(aa) * 60, 11, 11, (0.4, 0.55, 0.8), a * (0.2 + 0.8 * (k / 8)))
    if ok > 0:
        rr(c, -128, -200, 256, 150, 16, (0.80, 0.85, 0.92), a * ok)
        for k in range(5): rr(c, -128, -28 + k * 42, 256 - (k % 2) * 60, 24, 12, (0.84, 0.87, 0.92), a * ok)
        ell(c, 0, -125, 34, 34, (0.30, 0.68, 0.45), a * ok)
        line(c, [(-14, -125), (-4, -112), (18, -140)], 7, WHITE, a * ok)
    c.restore()


def anchorprop(c, x, y, s, t, a=1.0, rot=0.0):
    """ship's anchor, hanging / dragging."""
    c.save(); c.translate(x, y); SS(c, s); c.rotate(rot)
    line(c, [(0, -300), (0, -120)], 11, (0.42, 0.45, 0.52), a)       # chain line
    for k in range(5):
        ell(c, 0, -290 + k * 36, 13, 19, (0.52, 0.56, 0.63), a)
        ell(c, 0, -290 + k * 36, 7, 12, (0.2, 0.22, 0.27), a)
    line(c, [(0, -130), (0, 92)], 20, (0.36, 0.39, 0.46), a)         # shank
    line(c, [(-78, -118), (78, -118)], 17, (0.36, 0.39, 0.46), a)    # stock
    c.new_path(); c.move_to(-104, 18)
    c.curve_to(-88, 104, 88, 104, 104, 18)
    c.set_source_rgba(*(0.36, 0.39, 0.46), a); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for sd in (-1, 1):
        poly(c, [(sd * 104, 26), (sd * 150, -8), (sd * 112, 52)], (0.44, 0.47, 0.54), a)
    ell(c, 0, -140, 18, 18, (0.3, 0.33, 0.4), a)
    c.restore()


def fishy(c, x, y, s, t, a=1.0, face=1, col=(0.45, 0.62, 0.78)):
    """small fish with a wagging tail — seabed secondary motion."""
    c.save(); c.translate(x, y); SS(c, s); c.scale(face, 1)
    wag = math.sin(t * 7) * 0.3
    c.save(); c.translate(-52, 0); c.rotate(wag)
    poly(c, [(0, 0), (-44, -26), (-44, 26)], mix(col, INK, 0.25), a); c.restore()
    ell(c, 0, 0, 56, 30, col, a)
    ell(c, 6, 6, 40, 18, mix(col, WHITE, 0.45), a)
    poly(c, [(-6, -28), (14, -58), (26, -26)], mix(col, INK, 0.15), a)
    ell(c, 34, -7, 7, 7, INK, a)
    c.restore()


def bignum(c, s, x, y, size, col, a=1.0, sub=None, subsize=34):
    """a headline figure on a dark plate — always above the chip zone."""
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


def hosexs(c, x, y, s, t, a=1.0):
    """garden hose in CROSS-SECTION, so the thickness comparison is literal."""
    c.save(); c.translate(x, y); SS(c, s)
    R0 = 150
    ell(c, 10, 14, R0 + 8, R0 + 8, (0, 0, 0), 0.35 * a)
    ell(c, 0, 0, R0, R0, (0.13, 0.42, 0.24), a)
    ell(c, -R0 * 0.3, -R0 * 0.32, R0 * 0.5, R0 * 0.42, (0.3, 0.6, 0.4), 0.25 * a)
    ell(c, 0, 0, R0 * 0.80, R0 * 0.80, (0.20, 0.55, 0.32), a)
    for k in range(40):                                   # the woven reinforcement layer
        an = k * TAU / 40
        line(c, [(math.cos(an) * R0 * 0.63, math.sin(an) * R0 * 0.63),
                 (math.cos(an) * R0 * 0.74, math.sin(an) * R0 * 0.74)], 5, (0.72, 0.78, 0.68), a * 0.8)
    ell(c, 0, 0, R0 * 0.58, R0 * 0.58, (0.10, 0.34, 0.20), a)
    ell(c, 0, 0, R0 * 0.50, R0 * 0.50, (0.04, 0.10, 0.07), a)       # the bore
    ell(c, -R0 * 0.16, -R0 * 0.18, R0 * 0.16, R0 * 0.12, (0.4, 0.7, 0.9), 0.18 * a)
    c.restore()
