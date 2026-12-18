# ================================================================== GOLD / TRANSMUTATION WORLD
GOLD    = (1.00, 0.78, 0.25)
GOLD_L  = (1.00, 0.93, 0.66)
GOLD_D  = (0.66, 0.44, 0.07)
LEAD    = (0.54, 0.57, 0.64)
LEAD_L  = (0.74, 0.77, 0.83)
LEAD_D  = (0.30, 0.32, 0.39)
MERC    = (0.84, 0.87, 0.91)
BISM    = (0.76, 0.66, 0.86)
BISM_L  = (0.90, 0.84, 0.96)
EMBER   = (1.00, 0.55, 0.12)
RAD     = (0.56, 0.95, 0.34)
PROTON  = (0.95, 0.36, 0.26)
NEUTRON = (0.60, 0.65, 0.74)
WARM0   = (0.165, 0.085, 0.035)
WARM1   = (0.42, 0.21, 0.075)
COOL0   = (0.055, 0.085, 0.145)
COOL1   = (0.125, 0.225, 0.345)
STONE   = (0.34, 0.21, 0.11)


def goldbg(c, t=0.0, tone=0.0, lamp=1.0):
    """Full-bleed background, ALWAYS in screen space, before the camera, so a
       zoomed-out shot never shows bars at the canvas edge.
       tone 0 = forge/alchemy (warm), tone 1 = accelerator hall (cool steel).
       Deliberately saturated and textured edge to edge: the 18 Dec build failed
       because the art sat in a near-empty frame (33% ink vs the 80% standard)."""
    # Tone is a SELECTOR, not a blend. Cross-fading the warm and cool palettes
    # runs the background through desaturated grey, which reads as an empty frame
    # (harvard/berkeley/tally measured 20-57% ink at mid tones). Snap to one look.
    tone = 1.0 if tone >= 0.5 else 0.0
    c0, c1 = (COOL0, COOL1) if tone else (WARM0, WARM1)
    vgrad(c, 0, H, c0, c1)
    # --- masonry courses (forge) / rib frames (hall): structure across the WHOLE frame
    R = random.Random(7)
    if tone < 0.5:
        yy = -40
        row = 0
        while yy < H + 60:
            hgt = 118 + (row % 3) * 16
            off = (row % 2) * 150
            for i in range(-1, 9):
                bx = off + i * 150 - 20
                sh = R.uniform(-0.035, 0.045)
                rect(c, bx + 5, yy + 5, 140, hgt - 10,
                     mix(STONE, WHITE if sh > 0 else INK, abs(sh) * 4), 0.30)
            yy += hgt; row += 1
    else:
        for i in range(9):
            x = -60 + i * 150
            rect(c, x, 0, 56, H, mix(COOL1, WHITE, 0.10), 0.26)
            line(c, [(x + 56, 0), (x + 56, H)], 4, mix(COOL1, WHITE, 0.3), 0.22)
        for j in range(7):
            y = -30 + j * 330
            rect(c, 0, y, W, 34, mix(COOL1, INK, 0.25), 0.34)
    # --- pool of light: flat stacked rings, never a radial gradient (it banded on 18 Dec)
    for i in range(18):
        r = 1060 - i * 54
        ell(c, W * 0.5, H * 0.36, r, r * 0.86,
            mix(EMBER, (0.42, 0.66, 1.0), tone), 0.013 * lamp)
    # --- airborne dust / motes
    for i in range(52):
        bx = R.uniform(-60, W + 60); by = R.uniform(-40, H + 40)
        sp = R.uniform(5, 19); ph = R.uniform(0, TAU)
        x = bx + math.sin(t * 0.3 + ph) * 38
        y = (by - t * sp) % (H + 120) - 60
        ell(c, x, y, R.uniform(1.8, 4.0), R.uniform(1.8, 4.0),
            mix(GOLD_L, WHITE, tone), 0.09 + 0.06 * math.sin(t * 1.3 + ph))
    vignette(c, 0.34)


def bench(c, t, y=1480, tone=0.0):
    """Work surface, in WORLD space. goldbg is painted separately, in screen space."""
    tone = 1.0 if tone >= 0.5 else 0.0
    top = (0.14, 0.20, 0.30) if tone else (0.30, 0.17, 0.08)
    rect(c, -1600, y, W + 3200, 1500, top, 1)
    line(c, [(-600, y), (W + 1000, y)], 7, mix(EMBER, (0.45, 0.68, 1.0), tone), 0.75)
    for i in range(9):
        sx = ((t * 24 + i * 165) % (W + 700)) - 340
        line(c, [(sx - 320, y + 10), (sx - 170, y + 10)], 4, WHITE, 0.06)
    for i in range(6):
        rect(c, -600 + i * 340, y + 120, 300, 16, mix(top, INK, 0.35), 0.5)
    if tone:
        # accelerator-hall gantry: girders and pylons, so the lower third of the
        # frame carries structure instead of reading as dead space
        for i in range(7):
            px = -500 + i * 300
            rect(c, px, y + 60, 64, 420, mix(top, WHITE, 0.14), 0.55)
            rect(c, px - 14, y + 60, 92, 26, mix(top, WHITE, 0.22), 0.6)
            for k in range(4):
                line(c, [(px + 6, y + 110 + k * 90), (px + 58, y + 155 + k * 90)],
                     7, mix(top, WHITE, 0.18), 0.5)
        rect(c, -600, y + 300, W + 1200, 22, mix(top, WHITE, 0.20), 0.5)
        rect(c, -600, y + 470, W + 1200, 30, mix(top, INK, 0.3), 0.6)


def sigil(c, x, y, r, t, a=1.0, glowk=0.0):
    """Alchemist's circle: two rings, a triangle, and rune ticks. Drawn LARGE."""
    if a <= 0: return
    for k, rr_ in ((1.0, r), (0.86, r * 0.86), (0.60, r * 0.60)):
        c.new_path(); c.arc(x, y, rr_, 0, TAU)
        c.set_source_rgba(*mix(GOLD_D, GOLD, 0.3 + glowk * 0.6), a * 0.85)
        c.set_line_width(r * (0.022 if k == 1.0 else 0.014)); c.stroke()
    # rune ticks around the rim
    for i in range(36):
        an = i * TAU / 36 + t * 0.06
        r0, r1 = r * 0.88, r * 0.99
        line(c, [(x + math.cos(an) * r0, y + math.sin(an) * r0),
                 (x + math.cos(an) * r1, y + math.sin(an) * r1)],
             r * 0.016, mix(GOLD_D, GOLD_L, 0.4 + glowk * 0.5), a * 0.8)
    # inscribed triangle (fire)
    pts = [(x + math.cos(-TAU / 4 + i * TAU / 3) * r * 0.60,
            y + math.sin(-TAU / 4 + i * TAU / 3) * r * 0.60) for i in range(3)]
    line(c, pts + [pts[0]], r * 0.018, mix(GOLD_D, GOLD, 0.4 + glowk * 0.5), a * 0.8)
    if glowk > 0.02:
        glow(c, x, y, r * 1.1, GOLD, 0.30 * glowk * a)


def ingot(c, x, y, s, t, goldk=0.0, a=1.0, lift=0.0):
    """Trapezoid bar, metal -> gold as goldk goes 0..1. Big and chunky."""
    if a <= 0: return
    col  = mix(LEAD,   GOLD,   goldk)
    colL = mix(LEAD_L, GOLD_L, goldk)
    colD = mix(LEAD_D, GOLD_D, goldk)
    c.save(); c.translate(x, y - lift); SS(c, s)
    w, h, d = 440, 150, 110
    ell(c, 18, h * 0.62 + lift * 0.5, w * 0.52, 34, INK, 0.30 * a)
    # top face
    poly(c, [(-w / 2 + 44, -h / 2), (w / 2 - 44, -h / 2),
             (w / 2 - 44 + d * 0.55, -h / 2 - d * 0.52), (-w / 2 + 44 + d * 0.55, -h / 2 - d * 0.52)],
         mix(colL, WHITE, 0.18), a)
    # right face
    poly(c, [(w / 2 - 44, -h / 2), (w / 2, h / 2),
             (w / 2 + d * 0.55, h / 2 - d * 0.52), (w / 2 - 44 + d * 0.55, -h / 2 - d * 0.52)], colD, a)
    # front face
    c.new_path()
    c.move_to(-w / 2, h / 2); c.line_to(w / 2, h / 2)
    c.line_to(w / 2 - 44, -h / 2); c.line_to(-w / 2 + 44, -h / 2); c.close_path()
    g = cairo.LinearGradient(0, -h / 2, 0, h / 2)
    g.add_color_stop_rgba(0, *mix(colL, WHITE, 0.30), a)
    g.add_color_stop_rgba(0.45, *col, a)
    g.add_color_stop_rgba(1, *colD, a)
    c.set_source(g); c.fill()
    # specular streak + stamp
    poly(c, [(-w / 2 + 70, -h / 2 + 16), (w / 2 - 110, -h / 2 + 16),
             (w / 2 - 125, -h / 2 + 40), (-w / 2 + 85, -h / 2 + 40)], WHITE, 0.30 * a)
    txt(c, "999.9" if goldk > 0.5 else "Pb", 0, 22, 46, mix(colD, INK, 0.4), a=a * 0.8)
    c.restore()
    if goldk > 0.55:
        glow(c, x, y - lift - 20 * s, 300 * s, GOLD, 0.26 * a * (goldk - 0.55) / 0.45)


def nucleus(c, x, y, r, t, npro=79, nneu=0, a=1.0, shake=0.0, hl=0.0, show=1.0):
    """Packed cluster of nucleons filling a disc of radius r. show 0..1 reveals them
       in order, so the count can be built on screen."""
    if a <= 0: return
    R = random.Random(42)
    pts = []
    n = npro + nneu
    for i in range(n):
        # sunflower packing keeps the ball evenly dense at any count
        k = (i + 0.5) / n
        rad = r * 0.90 * math.sqrt(k)
        an = i * 2.39996 + t * 0.25
        pts.append((rad, an, i < npro))
    glow(c, x, y, r * 1.35, mix(PROTON, GOLD, hl), (0.22 + 0.30 * hl) * a)
    vis = int(n * clamp(show))
    for i, (rad, an, is_p) in enumerate(pts):
        if i >= vis: break
        jx = math.sin(t * 5 + i) * shake * 9
        jy = math.cos(t * 4.4 + i * 1.7) * shake * 9
        px = x + math.cos(an) * rad + jx
        py = y + math.sin(an) * rad * 0.94 + jy
        pr = r * 0.112
        base = mix(PROTON, GOLD, hl * 0.55) if is_p else NEUTRON
        ell(c, px + pr * 0.18, py + pr * 0.18, pr, pr, mix(base, INK, 0.45), a)
        ell(c, px, py, pr, pr, base, a)
        ell(c, px - pr * 0.3, py - pr * 0.34, pr * 0.40, pr * 0.40, WHITE, 0.55 * a)


def shells(c, x, y, s, t, a=1.0, edim=0.0, nhl=0.0):
    """Atom: electron shells around a nucleus. edim fades the electrons out,
       nhl lights the nucleus up — 'chemistry only moves electrons'."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    for si, (rx, ry, cnt) in enumerate(((330, 150, 2), (470, 215, 8), (610, 275, 18))):
        c.new_path(); c.save(); c.rotate(si * 0.5)
        c.scale(1, ry / rx); c.arc(0, 0, rx, 0, TAU); c.restore()
        c.set_source_rgba(*mix(STEEL, WHITE, 0.3), a * (1 - edim) * 0.55)
        c.set_line_width(7); c.stroke()
        for k in range(cnt):
            an = t * (1.5 - si * 0.35) + k * TAU / cnt
            ex = math.cos(an) * rx; ey = math.sin(an) * ry
            cs, sn = math.cos(si * 0.5), math.sin(si * 0.5)
            px, py = ex * cs - ey * sn, ex * sn + ey * cs
            ell(c, px, py, 20, 20, mix(BLUE, WHITE, 0.25), a * (1 - edim))
            ell(c, px - 6, py - 7, 8, 8, WHITE, a * (1 - edim) * 0.7)
    c.restore()
    nucleus(c, x, y, 130 * s, t, 12, 14, a, hl=nhl)


def elemtile(c, x, y, s, num, sym, name, col, a=1.0, flash=0.0, dead=0.0):
    """Periodic-table tile, scaled big enough to read as a subject, not a label."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    w, h = 300, 350
    shadow_rr(c, -w / 2, -h / 2, w, h, 26, mix(col, WHITE, 0.10 + flash * 0.5), a)
    rr(c, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 18, mix(col, INK, 0.30), a * 0.5)
    txt(c, str(num), -w / 2 + 40, -h / 2 + 64, 46, mix(col, INK, 0.55), anchor="l", a=a)
    txt(c, sym, 0, 26, 148, mix(col, INK, 0.62), a=a)
    txt(c, name.upper(), 0, h / 2 - 48, 36, mix(col, INK, 0.5), a=a)
    if dead > 0.02:
        bx, by = w / 2 - 66, -h / 2 + 66          # corner badge: never cover the symbol
        ell(c, bx, by, 56, 56, mix(RAD, WHITE, 0.15), a * dead)
        for i in range(3):
            an = -TAU / 4 + i * TAU / 3
            poly(c, [(bx, by), (bx + math.cos(an - 0.42) * 46, by + math.sin(an - 0.42) * 46),
                     (bx + math.cos(an + 0.42) * 46, by + math.sin(an + 0.42) * 46)],
                 mix(RAD, INK, 0.55), a * dead)
        ell(c, bx, by, 13, 13, mix(RAD, INK, 0.55), a * dead)
    c.restore()


def cyclotron(c, x, y, s, t, fire=0.0, a=1.0):
    """1941 Harvard machine: magnet yoke, two dees, a neutron beam out of the side."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    rr(c, -420, -330, 840, 700, 40, mix(LEAD_D, INK, 0.25), a)
    rr(c, -390, -300, 780, 640, 32, LEAD_D, a)
    for sx in (-1, 1):
        rr(c, sx * 250 - 70, -250, 140, 540, 22, mix(LEAD, WHITE, 0.10), a)
        for k in range(9):
            rect(c, sx * 250 - 70, -240 + k * 60, 140, 24, mix(LEAD_D, INK, 0.3), a * 0.8)
    ell(c, 0, 20, 220, 210, mix(LEAD_D, INK, 0.45), a)
    ell(c, 0, 20, 196, 188, mix((0.10, 0.12, 0.17), EMBER, fire * 0.35), a)
    for sx in (-1, 1):
        c.new_path(); c.arc(0, 20, 178, -TAU / 4 if sx > 0 else TAU / 4, TAU / 4 if sx > 0 else TAU * 0.75)
        c.set_source_rgba(*mix(LEAD, GOLD, fire * 0.4), a * 0.9); c.fill()
    if fire > 0.02:
        for k in range(26):
            an = t * 7 + k * TAU / 26
            rad = 60 + (k % 5) * 26
            ell(c, math.cos(an) * rad, 20 + math.sin(an) * rad, 9, 9,
                mix(EMBER, WHITE, 0.4), a * fire)
        glow(c, 0, 20, 250, EMBER, 0.4 * fire * a)
    rect(c, -60, 350, 120, 160, mix(LEAD_D, INK, 0.2), a)
    c.restore()


def beampipe(c, x, y, w, t, a=1.0, flow=0.0, col=None):
    """Horizontal beam pipe with a bright beam inside it."""
    if a <= 0: return
    col = col or (0.45, 0.78, 1.0)
    rr(c, x - w / 2, y - 62, w, 124, 30, mix(LEAD_D, INK, 0.2), a)
    rr(c, x - w / 2 + 8, y - 50, w - 16, 100, 24, mix(LEAD, INK, 0.25), a)
    for k in range(int(w // 150) + 1):
        bx = x - w / 2 + 40 + k * 150
        rr(c, bx, y - 74, 34, 148, 14, mix(LEAD, WHITE, 0.12), a * 0.9)
    if flow > 0.02:
        line(c, [(x - w / 2 + 20, y), (x + w / 2 - 20, y)], 20, mix(col, WHITE, 0.3), a * flow * 0.55)
        for k in range(16):
            px = x - w / 2 + ((t * 760 + k * 170) % w)
            ell(c, px, y, 26, 13, mix(col, WHITE, 0.55), a * flow)
        glow(c, x, y, w * 0.3, col, 0.18 * flow * a)


def collider(c, x, y, r, t, a=1.0, spark=0.0):
    """LHC ring seen at a tilt: tunnel torus, detector nodes, counter-rotating beams."""
    if a <= 0: return
    sq = 0.40
    for i in range(9):
        rr_ = r + 70 - i * 17
        c.new_path(); c.save(); c.translate(x, y); c.scale(1, sq); c.arc(0, 0, rr_, 0, TAU); c.restore()
        c.set_source_rgba(*mix(LEAD_D, LEAD, i / 9), a * 0.5); c.set_line_width(26); c.stroke()
    c.new_path(); c.save(); c.translate(x, y); c.scale(1, sq); c.arc(0, 0, r, 0, TAU); c.restore()
    c.set_source_rgba(*mix(LEAD, WHITE, 0.2), a); c.set_line_width(16); c.stroke()
    for d in range(2):
        for k in range(22):
            an = t * (2.1 if d == 0 else -2.1) + k * TAU / 22
            px = x + math.cos(an) * r; py = y + math.sin(an) * r * sq
            ell(c, px, py, 15, 15, mix((0.40, 0.80, 1.0) if d == 0 else (1.0, 0.62, 0.30), WHITE, 0.3), a)
    for k in range(4):
        an = k * TAU / 4 + 0.6
        px = x + math.cos(an) * r; py = y + math.sin(an) * r * sq
        rr(c, px - 62, py - 62, 124, 124, 20, mix(LEAD, WHITE, 0.15), a)
        ell(c, px, py, 34, 34, mix(EMBER, WHITE, 0.3), a * (0.5 + 0.5 * spark))
        if spark > 0.02: glow(c, px, py, 130, EMBER, 0.35 * spark * a)


def nearmiss(c, x, y, s, t, u, a=1.0):
    """Two lead nuclei passing close without touching; the field strips 3 protons.
       u 0..1 drives the pass. Fills the frame at macro scale."""
    if a <= 0: return
    # Each nucleus has radius 190*s, so the centres must stay more than 380*s
    # apart or they visibly merge -- which would contradict the narration,
    # "pass close WITHOUT touching". 560 is the floor, not a look choice.
    gap = lerp(980, 560, eio(clamp(u * 1.6)))
    # we are inside the beam pipe: wall it top and bottom so the shot is framed
    for sy in (-1, 1):
        wy = y + sy * 620
        rect(c, x - 1400, wy - (0 if sy > 0 else 420), 2800, 420, mix(LEAD_D, INK, 0.25), a * 0.9)
        line(c, [(x - 1400, wy), (x + 1400, wy)], 10, mix(LEAD, WHITE, 0.25), a * 0.8)
        for k in range(13):
            bx = x - 1300 + k * 215
            rect(c, bx, wy - (34 if sy > 0 else -0) , 70, 34, mix(LEAD, WHITE, 0.10), a * 0.55)
    nucleus(c, x - gap / 2, y, 190 * s, t, 36, 46, a)
    nucleus(c, x + gap / 2, y, 190 * s, t, 36, 46, a)
    # field lines bridging the gap
    fk = clamp((u - 0.32) / 0.3)
    if fk > 0.02:
        for k in range(9):
            off = (k - 4) * 46
            c.new_path()
            c.move_to(x - gap / 2 + 170 * s, y + off)
            c.curve_to(x - 90, y + off * 1.9, x + 90, y + off * 1.9, x + gap / 2 - 170 * s, y + off)
            c.set_source_rgba(*mix((0.45, 0.80, 1.0), WHITE, 0.3), a * fk * 0.55)
            c.set_line_width(7); c.stroke()
    # three protons flung clear
    pk = clamp((u - 0.52) / 0.42)
    if pk > 0.02:
        for k in range(3):
            an = -TAU / 4 + (k - 1) * 0.55
            d = 120 + pk * 520
            px = x + gap / 2 + math.cos(an) * d
            py = y + math.sin(an) * d
            ell(c, px, py, 32, 32, PROTON, a * pk)
            ell(c, px - 10, py - 11, 12, 12, WHITE, a * pk * 0.7)
            line(c, [(x + gap / 2 + math.cos(an) * 120, y + math.sin(an) * 120), (px, py)],
                 8, PROTON, a * pk * 0.4)


def pricecard(c, x, y, w, h, big, sub, col, a=1.0, pop=1.0):
    """Big money card. Sized to carry weight in frame, not to sit as a caption."""
    if a <= 0: return
    k = back(clamp(pop)); c.save(); c.translate(x, y); SS(c, k)
    shadow_rr(c, -w / 2, -h / 2, w, h, 34, col, a)
    rr(c, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 22, mix(col, INK, 0.28), a * 0.45)
    txt(c, big, 0, -h * 0.04, min(118, int(w / max(len(big), 1) * 1.65)), WHITE, a=a)
    txt(c, sub.upper(), 0, h / 2 - 54, 38, mix(WHITE, col, 0.35), a=a * 0.95)
    c.restore()


def speck(c, x, y, s, t, a=1.0, shatter=0.0):
    """A fingertip with the entire four-year haul on it: one grain, then it breaks up.
       A sight ring marks the grain, which is otherwise too small to read on a phone."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    c.save(); c.rotate(-0.30)
    # the digit: a long capsule running off the lower left, tip at the upper right,
    # so it reads as a finger rather than the oval blob the first pass produced
    L, Wd = 1150, 290
    c.new_path()
    c.move_to(-L, -Wd / 2 - 40)
    c.line_to(60, -Wd / 2)
    c.curve_to(190, -Wd / 2, 250, -70, 250, 0)
    c.curve_to(250, 70, 190, Wd / 2, 60, Wd / 2)
    c.line_to(-L, Wd / 2 + 60)
    c.close_path()
    g2 = cairo.LinearGradient(0, -Wd / 2, 0, Wd / 2)
    g2.add_color_stop_rgba(0, *mix(SKIN, WHITE, 0.34), a)
    g2.add_color_stop_rgba(0.55, *SKIN, a)
    g2.add_color_stop_rgba(1, *mix(SKIN, INK, 0.26), a)
    c.set_source(g2); c.fill()
    # top edge catches the light
    c.new_path()
    c.move_to(-L, -Wd / 2 - 40); c.line_to(60, -Wd / 2)
    c.curve_to(190, -Wd / 2, 250, -70, 250, 0)
    c.set_source_rgba(*mix(SKIN, WHITE, 0.55), a * 0.6); c.set_line_width(12); c.stroke()
    # nail
    c.save(); c.translate(120, -10); c.rotate(0.12)
    rr(c, -95, -88, 190, 176, 80, mix(SKIN, WHITE, 0.40), a)
    rr(c, -95, -88, 190, 54, 46, mix(SKIN, WHITE, 0.62), a * 0.85)
    c.restore()
    # knuckle creases
    for kx in (-330, -390):
        line(c, [(kx, -Wd / 2 + 30), (kx + 26, Wd / 2 - 20)], 9, mix(SKIN, INK, 0.28), a * 0.38)
    c.restore()
    c.restore()
    gx, gy = x + 232 * s, y - 150 * s
    if shatter < 0.02:
        glow(c, gx, gy, 190 * s, GOLD, 0.42 * a)
        ell(c, gx, gy, 26 * s, 26 * s, GOLD, a)
        ell(c, gx - 8 * s, gy - 9 * s, 10 * s, 10 * s, WHITE, a * 0.85)
        # sight ring: the grain is the point of the shot, so mark it
        c.new_path(); c.arc(gx, gy, 150 * s, 0, TAU)
        c.set_source_rgba(*GOLD, a * 0.55); c.set_line_width(5); c.stroke()
        for k in range(4):
            an = k * TAU / 4 + TAU / 8
            line(c, [(gx + math.cos(an) * 150 * s, gy + math.sin(an) * 150 * s),
                     (gx + math.cos(an) * 196 * s, gy + math.sin(an) * 196 * s)],
                 6, GOLD, a * 0.6)
    else:
        R = random.Random(5)
        for k in range(26):
            an = R.uniform(0, TAU); d = shatter * R.uniform(70, 470) * s
            ell(c, gx + math.cos(an) * d, gy + math.sin(an) * d - shatter * 50,
                R.uniform(5, 11) * s, R.uniform(5, 11) * s, mix(GOLD, GOLD_L, R.random()),
                a * (1 - shatter * 0.5))
        glow(c, gx, gy, 180 * s, GOLD, 0.24 * a * (1 - shatter))
