
# ================================================================== BATTERY WORLD
CASE    = (0.17, 0.19, 0.24)
CASE_L  = (0.33, 0.36, 0.44)
CASE_D  = (0.10, 0.11, 0.15)
GLASS   = (0.09, 0.12, 0.18)
POUCH   = (0.74, 0.77, 0.82)
POUCH_D = (0.47, 0.50, 0.56)
ANODE   = (0.24, 0.26, 0.31)
ANODE_L = (0.37, 0.40, 0.46)
CATH    = (0.44, 0.30, 0.56)
CATH_L  = (0.58, 0.42, 0.70)
SEP     = (0.90, 0.93, 0.97)
ELEC    = (0.26, 0.58, 0.84)
LITH    = (0.62, 0.90, 1.00)
CRUSTC  = (0.88, 0.74, 0.40)
CRUST_D = (0.64, 0.50, 0.20)
GASC    = (0.82, 0.88, 0.94)
HOT     = (1.00, 0.44, 0.18)
COOLBG0 = (0.055, 0.065, 0.10)
COOLBG1 = (0.13, 0.15, 0.22)


def labbg(c, t=0.0, k=0.0, heat=0.0):
    """Dark workbench background. ALWAYS drawn in screen space, before the camera,
       so a zoomed-out shot never shows bars at the edges of the canvas."""
    vgrad(c, 0, H, mix(COOLBG0, (0.22, 0.09, 0.06), heat * 0.7),
          mix(COOLBG1, (0.40, 0.14, 0.07), heat * 0.6))
    # soft pool of light, drawn as flat rings rather than a radial gradient
    # (the gradient fringed into visible colour bands at the frame edge)
    for i in range(16):
        r = 980 - i * 52
        ell(c, W * 0.5, H * 0.33, r, r * 0.82,
            mix((0.30, 0.46, 0.76), HOT, heat), (0.012 + 0.010 * heat))
    R = random.Random(11)
    for i in range(46):
        bx = R.uniform(-60, W + 60); by = R.uniform(-40, H + 40)
        sp = R.uniform(6, 20); ph = R.uniform(0, TAU)
        x = bx + math.sin(t * 0.25 + ph) * 34
        y = (by - t * sp) % (H + 120) - 60
        ell(c, x, y, R.uniform(1.6, 3.4), R.uniform(1.6, 3.4), WHITE, 0.07 + 0.05 * math.sin(t + ph))


def meter(c, x, y, w, h, pct, a=1.0, col=None):
    """Phone battery meter, pct 0..1."""
    if a <= 0: return
    col = col or (GREEN if pct > 0.5 else (AMBER if pct > 0.22 else RED))
    rr(c, x, y, w, h, h * 0.34, (0.26, 0.28, 0.34), a)
    rect(c, x + w, y + h * 0.3, w * 0.07, h * 0.4, (0.26, 0.28, 0.34), a)
    if pct > 0.01:
        rr(c, x + h * 0.14, y + h * 0.17, max(h * 0.5, (w - h * 0.28) * pct), h * 0.66, h * 0.22, col, a)


def phone(c, x, y, s, t, swell=0.0, pct=None, lit=1.0, a=1.0, open_=0.0):
    """Phone, near front-on with a little side. swell lifts the SCREEN off the body,
       opening a bright wedge with the bulging cell showing inside it."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    w, h = 310, 620
    lift = swell * 86
    # --- body: a light metal frame so it is not a black slab
    rr(c, -w/2 - 9, -h/2 - 9, w + 18, h + 18, 42, mix(CASE_L, WHITE, 0.18), a)
    rr(c, -w/2 - 2, -h/2 - 2, w + 4, h + 4, 38, CASE_D, a)
    # the swollen cell seen through the opened body
    if swell > 0.02:
        rr(c, -w/2 + 6, -h/2 + 40, w - 12, h - 110, 24, mix(POUCH, CASE, 0.25), a)
        for i in range(5):
            ell(c, 0, -h/2 + 120 + i * 92, (w/2 - 30) * (0.55 + 0.45 * swell),
                26 + 14 * swell, mix(POUCH, WHITE, 0.30), a * 0.5)
    # --- the bright wedge gap, hinged at the bottom
    if swell > 0.03:
        poly(c, [(-w/2 - 6, -h/2 - lift), (w/2 + 6, -h/2 - lift * 0.72),
                 (w/2 + 6, -h/2 + 26), (-w/2 - 6, -h/2 + 26)],
             mix(AMBER, WHITE, 0.45), a * clamp(swell * 2.4))
    # --- screen plate, tilted up off the frame as the cell swells
    c.save()
    c.translate(0, h/2)
    c.rotate(-swell * 0.055)
    c.translate(0, -h/2 - lift * 0.55)
    rr(c, -w/2, -h/2, w, h, 36, (0.04, 0.05, 0.07), a)
    sc = mix((0.10, 0.12, 0.17), (0.30, 0.58, 0.86), lit)
    rr(c, -w/2 + 10, -h/2 + 10, w - 20, h - 20, 28, sc, a)
    if lit > 0.25:
        # status bar + a few content rows so it reads as a running phone
        meter(c, w/2 - 118, -h/2 + 34, 76, 32, pct if pct is not None else 0.8, a * lit)
        if pct is not None:
            txt(c, f"{int(round(pct*100))}%", w/2 - 140, -h/2 + 58, 30, WHITE,
                anchor="r", a=a * lit)
        for i in range(4):
            rr(c, -w/2 + 36, -h/2 + 112 + i * 104, w - 72, 62, 18,
               mix(sc, WHITE, 0.16 + 0.05 * math.sin(t * 1.4 + i)), a * lit)
        ell(c, 0, h/2 - 54, 30, 30, mix(sc, WHITE, 0.30), a * lit)
    # glass sheen
    poly(c, [(-w/2 + 10, h/2 - 10), (-w/2 + 10, -h/2 + 10), (-w/2 + 120, -h/2 + 10)],
         WHITE, a * 0.05)
    c.restore()
    c.restore()


def pouch(c, x, y, w, h, t, swell=0.0, heat=0.0, a=1.0, tabs=1.0):
    """The flat pouch cell itself, silver foil, swelling in the middle."""
    if a <= 0: return
    bulge = swell * h * 0.42
    c.new_path()
    c.move_to(x - w/2, y - h/2)
    c.curve_to(x - w*0.18, y - h/2 - bulge, x + w*0.18, y - h/2 - bulge, x + w/2, y - h/2)
    c.line_to(x + w/2, y + h/2)
    c.curve_to(x + w*0.18, y + h/2 + bulge, x - w*0.18, y + h/2 + bulge, x - w/2, y + h/2)
    c.close_path()
    g = cairo.LinearGradient(x - w/2, y - h/2, x + w/2, y + h/2)
    g.add_color_stop_rgba(0, *mix(POUCH, WHITE, 0.40), a)
    g.add_color_stop_rgba(0.45, *mix(POUCH, HOT, heat * 0.75), a)
    g.add_color_stop_rgba(1, *mix(POUCH_D, HOT, heat * 0.5), a)
    c.set_source(g); c.fill()
    # crimped seam
    line(c, [(x - w/2, y - h/2), (x - w/2, y + h/2)], 7, mix(POUCH_D, INK, 0.3), a)
    line(c, [(x + w/2, y - h/2), (x + w/2, y + h/2)], 7, mix(POUCH_D, INK, 0.3), a)
    if tabs > 0:
        rect(c, x - w*0.26, y - h/2 - bulge - 26, 54, 30, mix(STEEL, WHITE, 0.3), a * tabs)
        rect(c, x + w*0.10, y - h/2 - bulge - 26, 54, 30, (0.72, 0.52, 0.22), a * tabs)
    if heat > 0.04:
        glow(c, x, y, w * 0.72, HOT, 0.42 * heat)


def stack(c, x, y, w, h, t, crust=0.0, ions=0.0, gas=0.0, melt=0.0,
          short=0.0, a=1.0, heat=0.0, labels=0.0):
    """Cross-section of the sandwich: cathode | separator | anode."""
    if a <= 0: return
    hy = h / 2
    band = h * 0.30
    ytop = y - hy
    # the foil walls of the pouch, so a macro shot reads as "inside the cell"
    rect(c, x - w/2 - 26, ytop - 54, w + 52, 54, mix(POUCH_D, HOT, heat * 0.5), a)
    rect(c, x - w/2 - 26, y + hy, w + 52, 54, mix(POUCH_D, HOT, heat * 0.5), a)
    line(c, [(x - w/2 - 26, ytop - 4), (x + w/2 + 26, ytop - 4)], 6, mix(POUCH, WHITE, 0.3), a)
    line(c, [(x - w/2 - 26, y + hy + 4), (x + w/2 + 26, y + hy + 4)], 6, mix(POUCH, WHITE, 0.3), a)
    # cathode (top)
    rect(c, x - w/2, ytop, w, band, mix(CATH, HOT, heat * 0.6), a)
    for i in range(16):
        ell(c, x - w/2 + 22 + i * (w - 44) / 15, ytop + band * (0.3 + 0.4 * ((i * 7) % 5) / 5),
            7, 7, mix(CATH_L, WHITE, 0.25), a * 0.8)
    # separator (middle)
    sy = ytop + band
    sh = h * 0.40 * (1 - melt * 0.86)
    if melt < 0.98:
        rect(c, x - w/2, sy, w, sh, mix(SEP, HOT, melt * 0.5), a)
        R = random.Random(5)
        for i in range(30):
            px = x - w/2 + R.uniform(10, w - 10); py = sy + R.uniform(4, max(5, sh - 4))
            ell(c, px, py, 3.0, 3.0, mix((0.70, 0.74, 0.80), HOT, melt), a * 0.85)
    # electrolyte shimmer inside the separator gap
    if melt < 0.9 and gas < 0.9:
        for i in range(9):
            px = x - w/2 + 30 + i * (w - 60) / 8
            ell(c, px, sy + sh * 0.5 + math.sin(t * 2 + i) * sh * 0.18, 5, 5, ELEC, a * 0.5)
    # anode (bottom)
    ay = sy + sh
    ah = y + hy - ay
    rect(c, x - w/2, ay, w, ah, mix(ANODE, HOT, heat * 0.5), a)
    for i in range(11):
        line(c, [(x - w/2 + 16 + i * (w - 32) / 10, ay + 8),
                 (x - w/2 + 16 + i * (w - 32) / 10, y + hy - 8)], 3, ANODE_L, a * 0.55)
    # the SEI crust on the anode face — the thing that never leaves
    if crust > 0.01:
        ch = 6 + crust * 30
        rect(c, x - w/2, ay, w, ch, mix(CRUSTC, CRUST_D, 0.25), a)
        R = random.Random(9)
        for i in range(24):
            px = x - w/2 + R.uniform(6, w - 6)
            ell(c, px, ay + ch * R.uniform(0.15, 0.9), R.uniform(3, 7), R.uniform(2, 5),
                mix(CRUSTC, WHITE, 0.35), a * 0.9)
        line(c, [(x - w/2, ay + ch), (x + w/2, ay + ch)], 3, CRUST_D, a * 0.8)
    # lithium ions crossing toward the anode
    if ions > 0.01:
        R = random.Random(3)
        for i in range(14):
            ph = R.uniform(0, 1)
            u = (t * 0.45 + ph) % 1.0
            px = x - w/2 + 24 + R.uniform(0, w - 48)
            py = lerp(ytop + band * 0.7, ay - 10, ease(u))
            ell(c, px, py, 9, 9, LITH, a * ions * (0.35 + 0.65 * math.sin(math.pi * u)))
            glow(c, px, py, 20, LITH, 0.25 * a * ions * math.sin(math.pi * u))
    # gas bubbles pushing the layers apart
    if gas > 0.01:
        R = random.Random(17)
        for i in range(13):
            ph = R.uniform(0, 1)
            u = (t * 0.30 + ph) % 1.0
            px = x - w/2 + 30 + R.uniform(0, w - 60)
            py = lerp(ay - 6, ytop + 14, u)
            r = (7 + 13 * u) * gas
            ell(c, px, py, r, r, GASC, a * gas * 0.75 * (1 - u * 0.4))
            ell(c, px - r*0.3, py - r*0.3, r*0.3, r*0.3, WHITE, a * gas * 0.6)
    # internal short: the two sides touch
    if short > 0.01:
        bx = x - w * 0.05
        R2 = random.Random(int(t * 18))
        pts = [(bx, ytop + band * 0.5)]
        for k in range(1, 7):
            pts.append((bx + R2.uniform(-46, 46), ytop + band * 0.5 +
                        (ay + ah * 0.55 - ytop - band * 0.5) * k / 6))
        line(c, pts, 26 * short, mix(AMBER, WHITE, 0.55), a * short * 0.35)
        line(c, pts, 11 * short, WHITE, a * short)
        glow(c, bx, y, 230 * short, (1, 0.85, 0.45), 0.45 * a * short)
        sparks(c, bx, y, t, n=20, r=240 * short, seed=4, a=a * short)
    # (no part labels: they clipped at the frame edge and the narration already
    #  names the anode -- VISUAL-STANDARD says the shot should carry it)


def tempgauge(c, x, y, h, temp, t, a=1.0, maxt=320.0):
    """Vertical temperature scale with the three thresholds that matter."""
    if a <= 0: return
    w = 46
    rr(c, x - w/2, y - h/2, w, h, w/2, (0.16, 0.18, 0.23), a)
    u = clamp(temp / maxt)
    fh = h * u
    if fh > 4:
        col = mix(mix(GREEN, AMBER, clamp(u * 2.2)), HOT, clamp((u - 0.35) * 1.8))
        rr(c, x - w/2 + 6, y + h/2 - fh, w - 12, fh - 6, (w - 12)/2, col, a)
        glow(c, x, y + h/2 - fh, 48, col, 0.35 * a)
    for mark, name in ((70, "CRUST BREAKS DOWN"), (130, "SEPARATOR MELTS"), (300, "")):
        my = y + h/2 - h * (mark / maxt)
        line(c, [(x - w/2 - 16, my), (x + w/2 + 16, my)], 4,
             mix(WHITE, HOT, clamp(mark / 300)), a * 0.85)
        txt(c, f"{mark}°", x + w/2 + 34, my + 11, 32, WHITE, anchor="l", a=a * 0.95)
        if name:
            txt(c, name, x + w/2 + 34, my + 48, 25, (0.72, 0.76, 0.84), anchor="l", a=a * 0.8)
    ell(c, x, y + h/2 + 4, w * 0.62, w * 0.62, mix(GREEN, HOT, u), a)


def feedbackloop(c, x, y, r, t, a=1.0):
    """heat -> crust breaks down -> more heat. A circle that keeps going round."""
    if a <= 0: return
    n = 54
    for i in range(n):
        an0 = TAU * i / n - math.pi/2
        an1 = TAU * (i + 0.55) / n - math.pi/2
        u = (i / n - t * 0.35) % 1.0
        line(c, [(x + math.cos(an0) * r, y + math.sin(an0) * r),
                 (x + math.cos(an1) * r, y + math.sin(an1) * r)],
             13, mix(HOT, AMBER, u), a * (0.35 + 0.65 * (1 - u)))
    an = -math.pi/2 + TAU * ((t * 0.35) % 1.0)
    arrow(c, x + math.cos(an - 0.14) * r, y + math.sin(an - 0.14) * r,
          x + math.cos(an + 0.10) * r, y + math.sin(an + 0.10) * r, mix(HOT, WHITE, 0.3), 14, a)


def o2burst(c, x, y, t, a=1.0, n=10, r=150, seed=2):
    """Oxygen coming out of the cathode itself — the cell is its own air supply."""
    if a <= 0: return
    R = random.Random(seed)
    for i in range(n):
        ph = R.uniform(0, 1); u = (t * 0.5 + ph) % 1.0
        an = R.uniform(0, TAU)
        d = r * ease(u)
        px, py = x + math.cos(an) * d, y + math.sin(an) * d * 0.75
        al = a * (1 - u) * 0.9
        ell(c, px, py, 15, 15, mix((0.55, 0.80, 1.0), WHITE, 0.25), al * 0.55)
        txt(c, "O₂", px, py + 9, 26, (0.14, 0.20, 0.32), a=al)


def lockedbar(c, x, y, w, h, frac, t, a=1.0):
    """How much of the lithium is still there but locked up."""
    if a <= 0: return
    rr(c, x, y, w, h, 18, (0.20, 0.22, 0.28), a)
    rr(c, x, y, w * frac, h, 18, mix(LITH, (0.30, 0.52, 0.72), 0.35), a)
    rect(c, x + w * frac - 16, y, 16, h, mix(LITH, (0.30, 0.52, 0.72), 0.35), a)
    # the locked remainder, hatched
    R = random.Random(8)
    k = 0
    while True:
        px = x + w * frac + 26 + k * 34
        if px > x + w - 12: break
        line(c, [(px, y + h - 10), (px + 22, y + 10)], 7, mix(CRUSTC, (0.4, 0.34, 0.2), 0.3), a * 0.75)
        k += 1
    line(c, [(x + w * frac, y - 10), (x + w * frac, y + h + 10)], 5, WHITE, a * 0.8)
