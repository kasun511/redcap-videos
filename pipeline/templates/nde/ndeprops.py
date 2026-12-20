# ================================================================== THE NEAR-DEATH WORLD
CLIN0  = (0.040, 0.095, 0.135)      # clinical, cool — the hospital half
CLIN1  = (0.105, 0.265, 0.345)
MIND0  = (0.120, 0.050, 0.165)      # the inside of a head — the brain half
MIND1  = (0.345, 0.120, 0.420)
TEAL   = (0.35, 0.80, 0.82)
LIME   = (0.55, 0.95, 0.45)
AMBER  = (1.00, 0.72, 0.25)
ROSE   = (0.98, 0.38, 0.45)
VIOLET = (0.72, 0.48, 1.00)
BLUEH  = (0.26, 0.45, 0.88)         # the man in the blue hat
STEEL2 = (0.62, 0.68, 0.76)
BONE   = (0.92, 0.93, 0.95)


def ndebg(c, t=0.0, tone=0.0, lamp=1.0):
    """Full-bleed background, ALWAYS screen space, drawn before the camera.
       tone is a SELECTOR, not a blend — cross-fading two palettes runs the frame
       through desaturated grey and the shot reads as empty (the 18 Dec defect).
       0 = hospital, 1 = inside the head."""
    tone = 1.0 if tone >= 0.5 else 0.0
    c0, c1 = (MIND0, MIND1) if tone else (CLIN0, CLIN1)
    vgrad(c, 0, H, c0, c1)
    R = random.Random(11)
    if not tone:
        # suspended ceiling grid + wall tiling: structure edge to edge
        for i in range(8):
            x = -40 + i * 160
            line(c, [(x, 0), (x, H)], 3, mix(c1, WHITE, 0.26), 0.22)
        for j in range(13):
            y = -30 + j * 170
            line(c, [(0, y), (W, y)], 3, mix(c1, WHITE, 0.20), 0.18)
            if j % 3 == 0:
                rect(c, 0, y, W, 26, mix(c1, WHITE, 0.12), 0.30)
        for i in range(4):          # ceiling light panels
            rr(c, 120 + i * 230, -20, 150, 92, 12, mix(TEAL, WHITE, 0.55), 0.17)
    else:
        # neural weave: long soft filaments, dense enough to carry the frame
        for i in range(26):
            y0 = R.uniform(-80, H + 80)
            amp = R.uniform(40, 150)
            ph = R.uniform(0, TAU)
            c.new_path()
            for k in range(0, W + 60, 60):
                yy = y0 + math.sin(k * 0.004 + ph + t * 0.4) * amp
                c.line_to(k, yy) if k else c.move_to(k, yy)
            c.set_source_rgba(*mix(VIOLET, WHITE, 0.25), 0.11)
            c.set_line_width(R.uniform(3, 9)); c.stroke()
        for i in range(34):
            nx, ny = R.uniform(0, W), R.uniform(0, H)
            pr = 4 + 7 * abs(math.sin(t * 1.4 + i))
            ell(c, nx, ny, pr, pr, mix(VIOLET, WHITE, 0.5), 0.22)
    for i in range(16):
        r = 1020 - i * 56
        ell(c, W * 0.5, H * 0.38, r, r * 0.88,
            mix(TEAL, VIOLET, tone), 0.012 * lamp)
    vignette(c, 0.36)


def floor(c, t, y=1440, tone=0.0):
    """Ward floor / plinth, in WORLD space."""
    tone = 1.0 if tone >= 0.5 else 0.0
    top = mix((0.08, 0.20, 0.27), (0.24, 0.10, 0.31), tone)
    rect(c, -1600, y, W + 3200, 1400, top, 1)
    line(c, [(-600, y), (W + 1100, y)], 6, mix(TEAL, VIOLET, tone), 0.65)
    for i in range(9):
        rect(c, -700 + i * 290, y + 60, 230, 10, mix(top, WHITE, 0.14), 0.5)


def bed(c, x, y, s, t, a=1.0, body=1.0):
    """Resuscitation trolley with a figure under a sheet. The subject of the ward shots."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    for sx in (-1, 1):                                   # legs + castors
        rect(c, sx * 270 - 16, 60, 32, 180, mix(STEEL2, INK, 0.45), a)
        ell(c, sx * 270, 258, 34, 24, mix(STEEL2, INK, 0.6), a)
    rr(c, -340, -36, 680, 96, 22, mix(STEEL2, INK, 0.22), a)   # mattress base
    rr(c, -330, -60, 660, 54, 18, mix(BONE, TEAL, 0.10), a)    # mattress
    if body > 0.02:
        # sheeted figure: one long soft mound, head end raised
        c.new_path()
        c.move_to(-300, -60)
        c.curve_to(-250, -150, -160, -168, -96, -150)
        c.curve_to(-20, -128, 120, -112, 300, -104)
        c.line_to(300, -60); c.close_path()
        c.set_source_rgba(*mix(BONE, TEAL, 0.18), a * body); c.fill()
        ell(c, -220, -176, 58, 54, mix(SKIN, BONE, 0.35), a * body)   # head
        line(c, [(-300, -60), (300, -60)], 5, mix(BONE, INK, 0.25), a * body * 0.5)
    rr(c, -360, -120, 26, 150, 10, mix(STEEL2, WHITE, 0.1), a)  # rail
    c.restore()


def monitor(c, x, y, s, t, a=1.0, alive=1.0, label="ECG"):
    """Bedside monitor. alive 1 = rhythm, 0 = flatline."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    rect(c, -18, 150, 36, 300, mix(STEEL2, INK, 0.55), a)        # stand
    shadow_rr(c, -210, -160, 420, 310, 20, mix(STEEL2, INK, 0.40), a)
    rr(c, -186, -136, 372, 250, 12, (0.03, 0.09, 0.11), a)
    c.save(); c.rectangle(-186, -136, 372, 250); c.clip()
    for gx in range(-180, 190, 46):
        line(c, [(gx, -136), (gx, 114)], 2, TEAL, a * 0.13)
    pts = []
    for k in range(0, 380, 4):
        px = -186 + k
        ph = (k / 380.0 * 3 - t * 0.9) % 1.0
        if alive > 0.02:
            v = 0.0
            if 0.30 < ph < 0.34: v = -0.22
            elif 0.34 < ph < 0.38: v = 1.0
            elif 0.38 < ph < 0.42: v = -0.40
            elif 0.60 < ph < 0.70: v = 0.22
            py = -10 - v * 88 * alive
        else:
            py = -10 + math.sin(k * 0.6 + t * 9) * 1.6
        pts.append((px, py))
    line(c, pts, 5, mix(LIME, WHITE, 0.15), a)
    c.restore()
    txt(c, label, -150, 92, 30, mix(LIME, WHITE, 0.3), anchor="l", a=a * 0.85)
    c.restore()


def wallshelf(c, x, y, s, t, a=1.0, reveal=0.0, tilt=0.0):
    """The test itself: a high shelf with a picture lying FACE UP, so it can only be
       read from above. reveal 0 = seen from below (blank edge), 1 = seen from the
       ceiling (the image). The whole reel turns on this object."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    for sx in (-1, 1):                                   # brackets
        poly(c, [(sx * 150, 0), (sx * 150, 60), (sx * 96, 0)], mix(STEEL2, INK, 0.4), a)
    rr(c, -190, -16, 380, 22, 6, mix(STEEL2, WHITE, 0.14), a)     # the shelf board
    rect(c, -190, 6, 380, 10, mix(STEEL2, INK, 0.5), a)
    k = clamp(reveal)
    if k < 0.5:
        # from below: you see only the card's edge, a sliver
        rect(c, -112, -24, 224, 9, mix(AMBER, INK, 0.35), a * (1 - k * 2))
    if k > 0.02:
        # from above: the card face, squashed by the viewing angle
        c.save(); c.translate(0, -30); c.scale(1.0, 0.30 + 0.70 * k)
        shadow_rr(c, -112, -74, 224, 148, 8, mix(AMBER, WHITE, 0.14), a * k)
        rr(c, -100, -62, 200, 124, 6, mix(ROSE, WHITE, 0.10), a * k)
        ell(c, -40, -18, 26, 26, mix(AMBER, WHITE, 0.5), a * k)       # a simple motif
        poly(c, [(-6, 34), (46, -30), (96, 34)], mix(LIME, WHITE, 0.2), a * k)
        c.restore()
    c.restore()


def roomgrid(c, x, y, s, t, a=1.0, lit=0.0):
    """A grid of hospital rooms; only a fraction ever had a shelf in them.
       lit 0..1 fades up the few that did."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    has = {3, 9, 14, 22, 27}                     # 5 of 30 — the shelf was rarely there
    for i in range(30):
        cx = (i % 6) * 168 - 420
        cy = (i // 6) * 168 - 336
        on = i in has
        rr(c, cx - 72, cy - 72, 144, 144, 16,
           mix(CLIN1, WHITE, 0.16 if on else 0.05), a)
        rr(c, cx - 58, cy - 58, 116, 116, 10, mix(CLIN0, WHITE, 0.07), a)
        rect(c, cx - 36, cy + 18, 72, 26, mix(STEEL2, INK, 0.3), a * 0.8)   # a bed
        if on:
            rect(c, cx - 30, cy - 36, 60, 9, mix(AMBER, WHITE, 0.2), a * lit)
            if lit > 0.3: glow(c, cx, cy, 108, AMBER, 0.22 * a * lit)
    c.restore()


def people(c, x, y, s, t, a=1.0, frac=0.0, n=20, col=None):
    """A row of figures, a fraction of them lit. Used for the 39%."""
    if a <= 0: return
    col = col or TEAL
    c.save(); c.translate(x, y); SS(c, s)
    per = 10
    for i in range(n):
        cx = (i % per) * 104 - (per - 1) * 52
        cy = (i // per) * 190 - 95
        on = i < round(n * clamp(frac))
        cc = mix(mix(CLIN1, WHITE, 0.18), col, 1.0 if on else 0.0)
        ell(c, cx, cy - 46, 27, 27, cc, a)
        c.new_path()
        c.move_to(cx - 32, cy + 60)
        c.curve_to(cx - 32, cy - 14, cx + 32, cy - 14, cx + 32, cy + 60)
        c.close_path(); c.set_source_rgba(*cc, a); c.fill()
        if on: glow(c, cx, cy, 86, col, 0.20 * a)
    c.restore()


def aed(c, x, y, s, t, a=1.0, fire=0.0, speak=0.0):
    """Defibrillator. Its automated voice is the thing the one verified patient heard."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    shadow_rr(c, -150, -110, 300, 230, 22, mix(AMBER, INK, 0.22), a)
    rr(c, -126, -86, 252, 150, 12, (0.05, 0.11, 0.14), a)
    for k in range(9):
        bx = -112 + k * 26
        hh = 16 + 54 * abs(math.sin(t * 6 + k)) * max(speak, 0.12)
        rect(c, bx, -12 - hh / 2, 15, hh, mix(LIME, WHITE, 0.2), a * 0.9)
    ell(c, 0, 86, 26, 26, mix(ROSE, WHITE, 0.2 + 0.5 * fire), a)
    if fire > 0.3: glow(c, 0, 86, 150, ROSE, 0.4 * fire * a)
    c.restore()
    if speak > 0.05:
        for k in range(3):
            rr_ = (60 + k * 54) * (0.6 + 0.4 * math.sin(t * 3 - k))
            c.new_path(); c.arc(x + 150 * s, y - 40 * s, rr_ * s, -0.9, 0.9)
            c.set_source_rgba(*LIME, a * speak * (0.40 - k * 0.11))
            c.set_line_width(7 * s); c.stroke()


def medic(c, x, y, s, t, a=1.0, hat=False, lean=0.0):
    """A member of the resuscitation team. hat=True gives the blue cap."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s); c.rotate(lean)
    scrub = mix((0.17, 0.42, 0.46), BLUEH, 0.15)
    c.new_path()
    c.move_to(-64, 190); c.curve_to(-70, 24, -46, -12, 0, -12)
    c.curve_to(46, -12, 70, 24, 64, 190); c.close_path()
    c.set_source_rgba(*scrub, a); c.fill()
    for sx in (-1, 1):                                     # arms down to the chest
        c.new_path()
        c.move_to(sx * 54, 16)
        c.curve_to(sx * 96, 60, sx * 86, 128, sx * 40, 150)
        c.set_source_rgba(*scrub, a); c.set_line_width(30); c.stroke()
    ell(c, 0, -66, 48, 50, mix(SKIN, BONE, 0.1), a)        # head
    if hat:
        c.new_path(); c.arc(0, -78, 52, math.pi, TAU); c.close_path()
        c.set_source_rgba(*BLUEH, a); c.fill()
        rect(c, -52, -80, 104, 14, mix(BLUEH, WHITE, 0.22), a)
    else:
        c.new_path(); c.arc(0, -78, 52, math.pi, TAU); c.close_path()
        c.set_source_rgba(*mix(scrub, WHITE, 0.3), a); c.fill()
    rr(c, -34, -46, 68, 30, 12, mix(BONE, WHITE, 0.4), a * 0.9)   # mask
    c.restore()


def eegstrip(c, x, y, w, h, t, a=1.0, live=1.0, rows=4, col=None):
    """Multi-channel EEG. live 1 = rhythm present, 0 = suppressed."""
    if a <= 0: return
    col = col or TEAL
    shadow_rr(c, x - w / 2, y - h / 2, w, h, 18, mix(col, INK, 0.55), a)
    rr(c, x - w / 2 + 12, y - h / 2 + 12, w - 24, h - 24, 10, (0.03, 0.08, 0.11), a)
    R = random.Random(3)
    for r in range(rows):
        yy = y - h / 2 + 46 + r * (h - 72) / max(rows - 1, 1)
        pts = []
        for k in range(0, int(w) - 40, 5):
            px = x - w / 2 + 20 + k
            v = 0.0
            if live > 0.02:
                for f, amp in ((0.055, 16), (0.13, 9), (0.31, 5)):
                    v += math.sin(k * f + t * 2.4 + r * 1.7) * amp
                v *= live
            v += R.uniform(-1.4, 1.4)
            pts.append((px, yy + v))
        line(c, pts, 4, mix(col, WHITE, 0.2), a)
    txt(c, "EEG", x - w / 2 + 34, y + h / 2 - 22, 26, mix(col, WHITE, 0.3), anchor="l", a=a * 0.8)


def brain(c, x, y, s, t, a=1.0, burst=0.0):
    """A brain in profile; burst lights the gamma surge through it."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    base = mix(VIOLET, (0.42, 0.22, 0.55), 0.5)
    c.new_path()
    c.move_to(-230, 40)
    c.curve_to(-250, -120, -140, -230, 10, -230)
    c.curve_to(160, -230, 260, -140, 250, -20)
    c.curve_to(244, 70, 170, 130, 90, 134)
    c.curve_to(96, 190, 50, 214, 10, 206)
    c.curve_to(-40, 232, -120, 206, -140, 150)
    c.curve_to(-210, 140, -228, 96, -230, 40)
    c.close_path()
    g = cairo.LinearGradient(0, -230, 0, 210)
    g.add_color_stop_rgba(0, *mix(base, WHITE, 0.30 + 0.35 * burst), a)
    g.add_color_stop_rgba(1, *mix(base, INK, 0.52), a)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(*mix(base, INK, 0.70), a); c.set_line_width(14); c.stroke()
    R = random.Random(8)                                   # sulci
    for i in range(16):
        sx0, sy0 = R.uniform(-200, 210), R.uniform(-200, 150)
        c.new_path(); c.move_to(sx0, sy0)
        c.curve_to(sx0 + 56, sy0 - 40, sx0 + 104, sy0 + 38, sx0 + 150, sy0 - 8)
        c.set_source_rgba(*mix(base, INK, 0.72), a * 0.85)
        c.set_line_width(15); c.stroke()
        c.new_path(); c.move_to(sx0, sy0 + 7)
        c.curve_to(sx0 + 56, sy0 - 33, sx0 + 104, sy0 + 45, sx0 + 150, sy0 - 1)
        c.set_source_rgba(*mix(base, WHITE, 0.45), a * 0.40)
        c.set_line_width(7); c.stroke()
    if burst > 0.02:                                       # gamma: fast fine ripples
        for i in range(10):
            an = i * TAU / 10 + t * 1.1
            rr_ = 150 + 70 * math.sin(t * 7 + i)
            ell(c, math.cos(an) * rr_ * 0.9, math.sin(an) * rr_ * 0.55 - 30,
                22, 22, mix(AMBER, WHITE, 0.4), a * burst)
    c.restore()
    if burst > 0.02:
        glow(c, x, y - 20 * s, 420 * s, AMBER, 0.34 * burst * a)


def centrifuge(c, x, y, s, t, a=1.0, spin=0.0):
    """The G-LOC rig: a long arm swinging a pod round a hub."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s)
    # the chamber: a drum the rig turns inside, so the arm is not floating
    for k in range(10):
        rr_ = 620 - k * 20
        c.new_path(); c.save(); c.scale(1, 0.58); c.arc(0, 0, rr_, 0, TAU); c.restore()
        c.set_source_rgba(*mix(CLIN1, WHITE, 0.10 + k * 0.02), a * 0.16)
        c.set_line_width(22); c.stroke()
    ell(c, 0, 340, 560, 80, mix(CLIN1, INK, 0.55), a * 0.45)
    an = t * (1.2 + 3.4 * spin)
    ARM = 470
    cs, sn = math.cos(an), math.sin(an) * 0.58
    for k in range(3):                                              # motion arcs
        aa = an - (k + 1) * 0.30
        ell(c, math.cos(aa) * ARM, math.sin(aa) * 0.58 * ARM, 72, 48,
            mix(TEAL, WHITE, 0.3), a * spin * (0.22 - k * 0.06))
    line(c, [(0, 0), (cs * ARM, sn * ARM)], 46, mix(STEEL2, WHITE, 0.10), a)
    line(c, [(0, 0), (cs * ARM, sn * ARM)], 18, mix(STEEL2, WHITE, 0.30), a * 0.7)
    line(c, [(0, 0), (-cs * 215, -sn * 215)], 34, mix(STEEL2, INK, 0.3), a)
    ell(c, -cs * 215, -sn * 215, 58, 44, mix(STEEL2, INK, 0.45), a)   # counterweight
    c.save(); c.translate(cs * ARM, sn * ARM); c.rotate(sn * 0.5)     # the pod
    shadow_rr(c, -140, -104, 280, 208, 44, mix(BONE, TEAL, 0.25), a)
    rr(c, -94, -64, 132, 108, 30, (0.05, 0.12, 0.16), a)
    ell(c, -26, -10, 32, 32, mix(SKIN, BONE, 0.2), a)
    rect(c, -140, 70, 280, 24, mix(STEEL2, INK, 0.3), a)
    c.restore()
    ell(c, 0, 0, 148, 96, mix(STEEL2, INK, 0.2), a)                   # hub
    ell(c, 0, -12, 94, 60, mix(STEEL2, WHITE, 0.18), a)
    for k in range(8):
        ha = k * TAU / 8 + t * 0.8
        line(c, [(0, -6), (math.cos(ha) * 86, -6 + math.sin(ha) * 52)],
             7, mix(STEEL2, WHITE, 0.35), a * 0.6)
    c.restore()


def tunnel(c, k, col=None):
    """Tunnel vision, in SCREEN space: the frame closes to a bright centre.
       Flat stacked rings, never a radial gradient — that banded badly on 18 Dec."""
    if k <= 0.02: return
    col = col or (0.02, 0.03, 0.05)
    cx, cy = W * 0.5, H * 0.42
    outer = 1500
    inner = lerp(1250, 210, clamp(k))
    steps = 26
    for i in range(steps):
        r0 = outer - (outer - inner) * i / steps
        c.new_path(); c.arc(cx, cy, r0, 0, TAU)
        c.set_source_rgba(*col, 0.11 * clamp(k))
        c.set_line_width((outer - inner) / steps + 3); c.stroke()
    for i in range(7):
        ell(c, cx, cy, inner * (1 + i * 0.05), inner * (1 + i * 0.05),
            mix(AMBER, WHITE, 0.55), 0.05 * clamp(k))
