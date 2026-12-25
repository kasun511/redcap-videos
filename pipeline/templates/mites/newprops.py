# ================================================================== FACE MITES: the cast
MIT = (0.80, 0.95, 0.89); MITD = (0.22, 0.50, 0.54); MITM = (0.52, 0.78, 0.76)
FSK = (1.0, 0.815, 0.655); FSD = (0.90, 0.60, 0.47); BROWH = (0.30, 0.19, 0.14)


def heart(c, x, y, r, col=(0.96, 0.24, 0.38), a=1.0, rot=0.0):
    if a <= 0 or r <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, r); c.new_path(); c.move_to(0, 0.95); c.curve_to(-1.35, 0.05, -0.95, -0.95, -0.42, -0.88); c.curve_to(-0.18, -0.85, 0, -0.62, 0, -0.45)
    c.curve_to(0, -0.62, 0.18, -0.85, 0.42, -0.88); c.curve_to(0.95, -0.95, 1.35, 0.05, 0, 0.95); c.close_path(); c.set_source_rgba(*col, a); c.fill(); ell(c, -0.45, -0.45, 0.18, 0.13, WHITE, 0.55 * a); c.restore()


def interp(u, ks):
    if u <= ks[0][0]: return ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if u <= b: return lerp(p, q, eio((u - a) / (b - a)))
    return ks[-1][1]


MRAD = [(0.0, 20), (0.05, 37), (0.12, 50), (0.24, 58), (0.36, 58), (0.50, 52), (0.68, 43), (0.84, 32), (0.95, 20), (1.0, 9)]


def mface(c, t, mood, look, ph, y=-104, gap=23, r=18):
    """Two round eyes and a mouth, drawn for a head that points up."""
    lx, ly = look; bl = (t * 0.9 + ph) % 3.1 < 0.10
    for sd in (-1, 1):
        ex = sd * gap
        if mood in ("love",): heart(c, ex, y, r * 1.05); continue
        if mood in ("squint", "strain"):
            line(c, [(ex - 12, y - 9 * 1), (ex + sd * -2 + 2, y), (ex - 12, y + 9)] if sd < 0 else [(ex + 12, y - 9), (ex - 2, y), (ex + 12, y + 9)], 6, INK); continue
        if mood == "asleep" or bl and mood != "shock": c.new_path(); c.arc(ex, y - 3, r * 0.72, 0.15, math.pi - 0.15); c.set_line_width(5.5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*INK, 1); c.stroke(); continue
        k = 1.18 if mood == "shock" else 1.0; ell(c, ex, y, r * k, r * 1.06 * k, WHITE); ell(c, ex + lx * 8, y + ly * 8, 9.5 if mood != "shock" else 7.0, 10 if mood != "shock" else 7.5, INK); ell(c, ex + lx * 8 - 3, y + ly * 8 - 4, 3.2, 3.2, WHITE)
        if mood in ("sleepy", "bored"): c.save(); c.new_path(); c.arc(ex, y, r * 1.12, math.pi, TAU); c.close_path(); c.set_source_rgb(*mix(MIT, MITD, 0.22)); c.fill(); c.restore()
        if mood in ("worry", "sorry"): line(c, [(ex - sd * 13, y - r - 12), (ex + sd * 11, y - r - 4)], 5, INK)
    m = y + 31
    for sd in (-1, 1): ell(c, sd * (gap + 17), y + 22, 9, 6, (1.0, 0.42, 0.46), 0.85 if mood in ("sorry", "love") else 0.55)
    if mood in ("shock", "scream"): ell(c, 0, m + 3, 10, 13, (0.50, 0.10, 0.16))
    elif mood in ("worry", "strain", "bored"): line(c, [(-9, m + 2), (-3, m - 2), (3, m + 2), (9, m - 2)], 4.5, INK)
    elif mood == "sorry": c.new_path(); c.arc(0, m + 8, 9, math.pi + 0.3, TAU - 0.3); c.set_line_width(4.5); c.set_source_rgba(*INK, 1); c.stroke()
    elif mood == "grin": c.new_path(); c.arc(0, m - 5, 14, 0.0, math.pi); c.close_path(); c.set_source_rgba(0.50, 0.10, 0.16, 1); c.fill(); ell(c, 0, m + 4, 7, 4, (1.0, 0.50, 0.52))
    else: c.new_path(); c.arc(0, m - 7, 11, 0.25, math.pi - 0.25); c.set_line_width(4.8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*INK, 1); c.stroke()


def mite(c, x, y, s, t, rot=0.0, walk=0.0, wave=0.0, mood="happy", look=(0.0, 0.0), bend=0.25, ph=0.0, a=1.0, col=MIT, legs=None, hold=None, holdL=None, cape=False, hat=None, face=True, stiff=0.0, back_=None, over=False):
    """A follicle mite seen from above, head towards -y. Eight stubby legs at the front, a long ringed tail.
       legs(side, k, angle) may override an angle: 0 = forward, 1.57 = straight out."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s)
    if a < 1: c.push_group()
    n = 17; wr = lambda u: bend * 78 * math.sin(u * 3.6 - t * (2.2 + 5.5 * walk) + ph) * max(0.0, u - 0.28) ** 1.15 * (1 - stiff)
    sp = [(wr(i / (n - 1)), -152 + 436 * i / (n - 1)) for i in range(n)]; rad = [interp(i / (n - 1), MRAD) for i in range(n)]
    if cape:
        f = 10 * math.sin(t * 6 + ph); blob(c, [(-40, -84), (-112, 40), (-128 + f, 190), (-60, 168), (0, 200 + f * 0.5), (60, 168), (128 + f, 190), (112, 40), (40, -84)], (0.16, 0.10, 0.22)); blob(c, [(-34, -70), (-86, 50), (-92 + f, 160), (-40, 140), (0, 160), (40, 140), (92 + f, 160), (86, 50), (34, -70)], (0.72, 0.10, 0.20))
    if back_: back_(c)
    tips = {}
    for sd in (-1, 1):
        for k in range(4):
            y0 = -92 + 34 * k; an = 1.12 + 0.24 * k; an += 0.36 * math.sin(t * 10.5 + k * 1.9 + (0 if sd > 0 else math.pi) + ph) * walk + 0.05 * math.sin(t * 2.4 + k + sd + ph)
            if k == 0 and sd == 1 and wave > 0: an = lerp(an, 0.20 + 0.52 * math.sin(t * 12 + ph), wave)
            if legs: an = legs(sd, k, an)
            x0 = sd * 42; x1, y1 = x0 + sd * math.sin(an) * 48, y0 - math.cos(an) * 48; x2, y2 = x1 + sd * math.sin(an + 0.30) * 34, y1 - math.cos(an + 0.30) * 34; lc = mix(col, MITD, 0.38)
            line(c, [(x0, y0), (x1, y1), (x2, y2)], 33, MITD); line(c, [(x0, y0), (x1, y1)], 25, lc); line(c, [(x1, y1), (x2, y2)], 21, mix(lc, col, 0.35))
            for q in (-0.55, 0.0, 0.55): line(c, [(x2 + sd * math.sin(an + 0.3 + q) * 12, y2 - math.cos(an + 0.3 + q) * 12), (x2 + sd * math.sin(an + 0.3 + q) * 24, y2 - math.cos(an + 0.3 + q) * 24)], 5.5, MITD)
            tips[(sd, k)] = (x2 + sd * math.sin(an + 0.3) * 14, y2 - math.cos(an + 0.3) * 14)
    for sd in (-1, 1): line(c, [(sd * 12, -148), (sd * 17, -170)], 17, MITD); line(c, [(sd * 12, -148), (sd * 17, -169)], 10, mix(col, MITD, 0.35))
    out = tube(sp, rad); spath(c, out); c.set_source_rgb(*MITD); c.set_line_width(9); c.stroke_preserve(); c.set_source(lgrad(c, -60, 0, 64, 0, mix(col, WHITE, 0.45), mix(col, MITD, 0.36))); c.fill()
    for i in range(6, 33):
        u = i / 33; 
        if u < 0.44: continue
        xx = wr(u); yy = -152 + 436 * u; r = interp(u, MRAD) * 0.93; scurve(c, [(xx - r, yy - 2), (xx, yy + 5), (xx + r, yy - 2)], 3.2, MITD, 0.42)
    c.new_path(); c.arc(0, -40, 40, 0.35, math.pi - 0.35); c.set_line_width(4); c.set_source_rgba(*MITD, 0.35); c.stroke()
    scurve(c, [(-34, -70), (-40, -10), (-36, 60), (-30 + wr(0.62), 118)], 9, WHITE, 0.55)
    if cape: blob(c, [(-62, -62), (-30, -88), (0, -46), (30, -88), (62, -62), (36, -30), (0, -24), (-36, -30)], (0.72, 0.10, 0.20))
    if face: mface(c, t, mood, look, ph)
    if over:
        for sd in (-1, 1):
            an = legs(sd, 0, 1.12) if legs else 1.12; x0, y0 = sd * 44, -92; x1, y1 = x0 + sd * math.sin(an) * 48, y0 - math.cos(an) * 48; x2, y2 = x1 + sd * math.sin(an + 0.30) * 34, y1 - math.cos(an + 0.30) * 34; lc = mix(col, MITD, 0.38); line(c, [(x0, y0), (x1, y1), (x2, y2)], 33, MITD); line(c, [(x0, y0), (x1, y1)], 25, lc); line(c, [(x1, y1), (x2, y2)], 21, mix(lc, col, 0.35))
    if hat: hat(c)
    if hold: hold(c, *tips[(1, 0)])
    if holdL: holdL(c, *tips[(-1, 0)])
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def mitew(c, x, y, s, t, face=1, walk=0.0, mood="happy", look=(0.3, 0.0), ph=0.0, a=1.0, col=MIT, rear=0.0, hold=None, hat=None, wave=0.0, back_=None, tail=0.0):
    """The same mite from the side, standing on the ground line y. Head towards +x. rear = lifts the front half."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s); c.scale(face, 1)
    if a < 1: c.push_group()
    bob = abs(math.sin(t * 9 + ph)) * 6 * walk; n = 17; sp = []
    for i in range(n):
        u = i / (n - 1); xx = 150 - 430 * u; lift = 62 + 58 * max(0, 1 - u / 0.42) ** 1.2 * (0.55 + rear * 1.6); yy = -lift * (1 - max(0, u - 0.42) * 0.86) - bob * (1 - u) + 7 * math.sin(u * 9 - t * 7 + ph) * max(0, u - 0.4) * (0.6 + walk) - tail * max(0, u - 0.45) * 130; sp.append((xx - rear * 46 * max(0, 1 - u / 0.42), yy))
    rad = [interp(i / (n - 1), [(0.0, 26), (0.05, 44), (0.12, 54), (0.24, 57), (0.36, 56), (0.50, 50), (0.68, 41), (0.84, 30), (0.95, 18), (1.0, 8)]) for i in range(n)]
    def leg(k, far):
        u = 0.12 + 0.085 * k; i = u * (n - 1); j = int(i); bx = lerp(sp[j][0], sp[j + 1][0], i - j); by = lerp(sp[j][1], sp[j + 1][1], i - j) + 26
        phs = t * 10.5 + k * 1.7 + (math.pi if far else 0) + ph; st = math.sin(phs) * 24 * walk; up = max(0, math.cos(phs)) * 18 * walk; fx, fy = bx + 13 - 3 * k + st + (12 if far else 0), -4 - up
        lc = mix(mix(col, MITD, 0.38), INK, 0.22 if far else 0.0)
        if k == 0 and not far and (hold or wave > 0): an = 0.7 + 0.45 * math.sin(t * 12) * wave; fx, fy = bx + 62 * math.sin(an + 0.9), by - 62 * math.cos(an + 0.9)
        kx, ky = (bx + fx) / 2 + 12, (by + fy) / 2 - 2; line(c, [(bx, by), (kx, ky), (fx, fy)], 31, MITD); line(c, [(bx, by), (kx, ky), (fx, fy)], 22, lc)
        for q in (-6, 4): line(c, [(fx + q, fy + 6), (fx + q + 9, fy + 9)], 5, MITD)
        return fx, fy
    if back_: back_(c)
    for k in (3, 2, 1, 0): leg(k, True)
    out = tube(sp, rad); spath(c, out); c.set_source_rgb(*MITD); c.set_line_width(9); c.stroke_preserve(); c.set_source(lgrad(c, 0, -150, 0, 0, mix(col, WHITE, 0.45), mix(col, MITD, 0.40))); c.fill()
    for i in range(14, 32):
        u = i / 32; q = u * (n - 1); j = min(n - 2, int(q)); xx = lerp(sp[j][0], sp[j + 1][0], q - j); yy = lerp(sp[j][1], sp[j + 1][1], q - j); r = interp(u, MRAD) * 0.9; scurve(c, [(xx + 3, yy - r), (xx - 5, yy), (xx + 3, yy + r)], 3.2, MITD, 0.42)
    hx, hy = sp[0]; line(c, [(hx + 18, hy + 8), (hx + 38, hy + 14)], 16, MITD); line(c, [(hx + 18, hy + 8), (hx + 37, hy + 14)], 9, mix(col, MITD, 0.35))
    tip = None
    for k in (3, 2, 1, 0): q = leg(k, False); tip = q if k == 0 else tip
    c.save(); c.translate(hx - 24, hy + 2); mface(c, t, mood, look, ph, y=-6, gap=20, r=17); c.restore()
    if hat: c.save(); c.translate(hx - 26, hy - 34); hat(c); c.restore()
    if hold: hold(c, *tip)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


# ------------------------------------------------------------------ Red Cap, enormous
def _browhairs(q, sd, seed=3):
    R = random.Random(seed)
    for k in range(170):
        u = R.random(); x = sd * (62 + 210 * u); y = -168 - 34 * math.sin(math.pi * min(1, u * 1.15)) * 0.9 + 30 * u ** 2 + R.uniform(-17, 17) * (1 - 0.45 * u); an = sd * (0.75 + 0.55 * u + R.uniform(-0.25, 0.25)); L_ = R.uniform(28, 48); col = mix(BROWH, (0.52, 0.34, 0.24), R.random() * 0.55)
        scurve(q, [(x, y), (x + math.sin(an) * L_ * 0.6, y - math.cos(an) * L_ * 0.55), (x + math.sin(an + sd * 0.35) * L_, y - math.cos(an + sd * 0.35) * L_ * 0.8)], R.uniform(4.5, 7.5), col)


def _facebase(q, cap=True):
    """Drawn once: origin = the bridge of the nose, face about 880 wide."""
    rect(q, -170, 380, 340, 200, FSD); ell(q, 0, 580, 170, 60, FSD); rect(q, -170, 380, 340, 110, mix(FSD, INK, 0.22), 0.6)
    for sd in (-1, 1): blob(q, [(sd * 424, -90), (sd * 500, -100), (sd * 524, -10), (sd * 498, 90), (sd * 440, 128), (sd * 410, 60)], mix(FSK, FSD, 0.45)); blob(q, [(sd * 440, -56), (sd * 486, -58), (sd * 498, 0), (sd * 480, 62), (sd * 446, 84)], mix(FSD, (0.80, 0.42, 0.36), 0.35))
    P = [(0, -520), (250, -480), (404, -330), (446, -90), (438, 130), (376, 318), (228, 440), (0, 480)]; P = P + [(-x, y) for x, y in P[1:-1]][::-1]
    spath(q, P); g = cairo.RadialGradient(-90, -60, 60, 0, 0, 620); g.add_color_stop_rgb(0, *mix(FSK, WHITE, 0.26)); g.add_color_stop_rgb(0.55, *FSK); g.add_color_stop_rgb(1, *mix(FSK, FSD, 0.92)); q.set_source(g); q.fill()
    spath(q, P); q.save(); q.clip()
    for sd in (-1, 1): glow(q, sd * 272, 150, 190, (1.0, 0.36, 0.34), 0.36)
    glow(q, 0, 560, 330, (0.80, 0.42, 0.34), 0.30)
    R = random.Random(8)
    for k in range(560):                                                                    # pores
        a_ = R.uniform(0, TAU); r_ = math.sqrt(R.random()); x, y = r_ * 430 * math.cos(a_), 60 + r_ * 440 * math.sin(a_)
        if (abs(abs(x) - 160) < 118 and -190 < y < 74) or (abs(x) < 170 and 200 < y < 330): continue
        rr_ = R.uniform(1.8, 4.2); ell(q, x, y, rr_ * 1.25, rr_, (0.78, 0.46, 0.38), 0.30); ell(q, x + 0.6, y + rr_ * 1.2, rr_, rr_ * 0.4, WHITE, 0.20)
    q.restore()
    # nose
    blob(q, [(-46, -60), (-54, 20), (-96, 82), (-92, 132), (-46, 150), (0, 160), (46, 150), (92, 132), (96, 82), (54, 20), (46, -60), (0, -92)], mix(FSK, FSD, 0.22), 0.55)
    spath(q, [(-34, -30), (-50, 40), (-92, 88), (-84, 134), (-40, 144), (0, 154), (40, 144), (84, 134), (92, 88), (50, 40), (34, -30), (0, -50)]); g = cairo.RadialGradient(-22, 60, 6, 0, 80, 120); g.add_color_stop_rgb(0, *mix(FSK, WHITE, 0.60)); g.add_color_stop_rgb(0.6, *mix(FSK, (1.0, 0.62, 0.52), 0.30)); g.add_color_stop_rgb(1, *mix(FSK, FSD, 0.70)); q.set_source(g); q.fill()
    for sd in (-1, 1): ell(q, sd * 38, 128, 20, 11, (0.52, 0.24, 0.20), 0.85); scurve(q, [(sd * 88, 86), (sd * 100, 112), (sd * 84, 138)], 7, (0.80, 0.46, 0.38), 0.7)
    for k in range(46): x, y = R.uniform(-66, 66), R.uniform(46, 112); ell(q, x, y, 2.6, 2.1, (0.72, 0.36, 0.30), 0.45)
    ell(q, -26, 52, 22, 14, WHITE, 0.62)
    if cap:
        for sd in (-1, 1): blob(q, [(sd * 392, -330), (sd * 446, -210), (sd * 452, -60), (sd * 424, -20), (sd * 410, -120), (sd * 372, -230)], (0.34, 0.22, 0.16))
        blob(q, [(-452, -260), (-470, -420), (-400, -640), (-220, -760), (0, -790), (220, -760), (400, -640), (470, -420), (452, -260), (0, -300)], CAP); blob(q, [(452, -262), (470, -420), (400, -640), (220, -760), (120, -778), (270, -640), (330, -440), (320, -280)], CAP2, 0.75); blob(q, [(-300, -650), (-180, -720), (-150, -640), (-260, -520), (-330, -470)], mix(CAP, WHITE, 0.45), 0.55)
        ell(q, 0, -786, 44, 20, CAP2); scurve(q, [(-10, -780), (-60, -560), (-70, -300)], 5, CAP2, 0.6); scurve(q, [(10, -780), (80, -560), (96, -300)], 5, CAP2, 0.5)
        spath(q, [(-470, -262), (-300, -330), (0, -350), (300, -330), (470, -262), (400, -204), (220, -238), (0, -250), (-220, -238), (-400, -204)]); q.set_source(lgrad(q, 0, -350, 0, -200, mix(CAP, WHITE, 0.16), CAP2)); q.fill(); scurve(q, [(-440, -262), (-300, -312), (0, -330), (300, -312), (440, -262)], 6, mix(CAP, WHITE, 0.45), 0.6)
        blob(q, [(-398, -206), (-220, -240), (0, -252), (220, -240), (398, -206), (380, -150), (200, -196), (0, -208), (-200, -196), (-380, -150)], (0.62, 0.30, 0.24), 0.30)
    else:
        HB, HL = (0.13, 0.10, 0.14), (0.34, 0.28, 0.40)
        blob(q, [(-452, -20), (-486, -220), (-452, -440), (-320, -610), (-120, -690), (60, -700), (260, -650), (420, -500), (484, -260), (452, -20), (424, -150), (396, -300), (250, -372), (60, -330), (-120, -372), (-300, -320), (-404, -250), (-424, -130)], HB)
        for k in range(9): x_ = -380 + 92 * k; scurve(q, [(x_ * 0.72 + 30, -640 + abs(k - 4) * 22), (x_ * 0.92 + 10, -520 + abs(k - 4) * 18), (x_, -400 + abs(k - 4) * 26)], 10, HL, 0.55)


def bigface(c, x, y, s, t, look=(0.0, 0.0), cross=0.0, lid=0.0, lidR=None, mouth="flat", mk=0.0, brow=0.0, browin=0.0, pup=1.0, cap=True, scarf=True, breathe=0.0, blink=True, coat=True):
    """look = where the eyes point (-1..1); cross = 0..1 both eyes on the nose; lid = 0 open .. 1 shut; mouth = flat smile wavy o yawn grin sleep."""
    c.save(); c.translate(x, y); SS(c, s); c.scale(1 + 0.006 * breathe * math.sin(t * 2), 1 + 0.010 * breathe * math.sin(t * 2))
    if coat:
        J_ = JACK_ if cap else (0.96, 0.62, 0.20); blob(c, [(-170, 470), (-420, 560), (-640, 700), (-740, 1000), (-760, 1500), (0, 1560), (760, 1500), (740, 1000), (640, 700), (420, 560), (170, 470), (0, 520)], mix(J_, INK, 0.10)); blob(c, [(-150, 500), (-410, 590), (-600, 720), (-690, 1000), (-690, 1500), (0, 1530), (690, 1500), (690, 1000), (600, 720), (410, 590), (150, 500), (0, 560)], J_)
        for k in range(4): scurve(c, [(-640 + 10 * k, 800 + 170 * k), (0, 850 + 170 * k), (640 - 10 * k, 800 + 170 * k)], 11, mix(J_, INK, 0.22), 0.55 if cap else 0.0)
        line(c, [(0, 560), (0, 1500)], 12, mix(J_, INK, 0.30), 0.6 if cap else 0.0)
    blit(c, layer(f"face{cap}", 1160, 1700, lambda q: (q.translate(580, 830), _facebase(q, cap)), 1.5), -580, -830)
    if scarf and cap: blob(c, [(-260, 470), (-120, 520), (0, 534), (120, 520), (260, 470), (330, 560), (300, 660), (0, 710), (-300, 660), (-330, 560)], SCARF)
    if scarf and cap: scurve(c, [(-290, 590), (-120, 632), (0, 640), (120, 632), (290, 590)], 8, mix(SCARF, INK, 0.30), 0.7); scurve(c, [(-240, 510), (-100, 556), (0, 566), (100, 556), (240, 510)], 6, mix(SCARF, WHITE, 0.35), 0.6)
    bl = blink and (t % 3.7) < 0.13
    for sd in (-1, 1):
        ex, ey = sd * 160, -44; L_ = (lid if sd < 0 or lidR is None else lidR); L_ = 1.0 if bl else L_; lx = look[0] * 26 - sd * cross * 40; ly = look[1] * 26 + cross * 26
        c.save(); c.new_path(); c.save(); c.translate(ex, ey); c.scale(92, 78); c.arc(0, 0, 1, 0, TAU); c.restore(); c.clip()
        rect(c, ex - 110, ey - 100, 220, 200, (1.0, 0.995, 0.98)); vg = cairo.LinearGradient(0, ey - 80, 0, ey - 10); vg.add_color_stop_rgba(0, 0.50, 0.40, 0.46, 0.50); vg.add_color_stop_rgba(1, 0.5, 0.4, 0.46, 0.0); c.set_source(vg); c.paint()
        ell(c, ex + lx, ey + ly, 45, 46, (0.26, 0.15, 0.10)); ell(c, ex + lx, ey + ly, 38, 39, (0.52, 0.31, 0.17)); ell(c, ex + lx, ey + ly + 12, 26, 20, (0.74, 0.48, 0.26), 0.55); ell(c, ex + lx, ey + ly, 21 * pup, 22 * pup, (0.05, 0.03, 0.05)); ell(c, ex + lx - 15, ey + ly - 16, 11, 12, WHITE); ell(c, ex + lx + 14, ey + ly + 14, 5, 5, WHITE, 0.8)
        if L_ > 0: yy = ey - 82 + 164 * L_; c.new_path(); c.move_to(ex - 120, ey - 120); c.line_to(ex + 120, ey - 120); c.line_to(ex + 120, yy - 16); c.curve_to(ex + 50, yy + 14, ex - 50, yy + 14, ex - 120, yy - 16); c.close_path(); c.set_source_rgb(*mix(FSK, FSD, 0.40)); c.fill(); scurve(c, [(ex - 110, yy - 14), (ex, yy + 6), (ex + 110, yy - 14)], 9, (0.34, 0.20, 0.16))
        c.restore()
        if L_ < 0.98: c.new_path(); c.save(); c.translate(ex, ey); c.scale(92, 78); c.arc(0, 0, 1, math.pi * 1.04, math.pi * 1.96); c.restore(); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(0.30, 0.18, 0.15); c.stroke()
        else: scurve(c, [(ex - 92, ey + 26), (ex - 46, ey + 58), (ex, ey + 68), (ex + 46, ey + 58), (ex + 92, ey + 26)], 13, (0.30, 0.18, 0.15)); [line(c, [(ex + q * 40, ey + 62 - 6 * abs(q)), (ex + q * 50, ey + 84 - 6 * abs(q))], 7, (0.30, 0.18, 0.15)) for q in (-1.6, -0.8, 0, 0.8, 1.6)]
        c.save(); c.translate(sd * 165, -170 - brow * 34); c.rotate(sd * browin * 0.26); c.translate(-sd * 165, 170); blit(c, layer(f"brow{sd}", 420, 180, lambda q: (q.translate(210 - sd * 165, 260), _browhairs(q, sd, 3 + sd)), 1.6), sd * 165 - 210, -260); c.restore()
    LIP = (0.80, 0.38, 0.34); MO = (0.40, 0.09, 0.12)
    if mouth == "flat": scurve(c, [(-84, 262), (0, 268), (84, 262)], 13, LIP)
    elif mouth == "smile": scurve(c, [(-104, 236), (-54, 276), (0, 288), (54, 276), (104, 236)], 14, LIP)
    elif mouth == "wavy": scurve(c, [(-110 + 36.7 * k, 262 + (13 if k % 2 else -13) + 3 * math.sin(t * 9 + k)) for k in range(7)], 14, LIP)
    elif mouth == "sleep": ell(c, 0, 268, 30 + 8 * math.sin(t * 2), 18 + 9 * math.sin(t * 2), MO); c.new_path(); c.save(); c.translate(0, 268); c.scale(30 + 8 * math.sin(t * 2), 18 + 9 * math.sin(t * 2)); c.arc(0, 0, 1, 0, TAU); c.restore(); c.set_line_width(10); c.set_source_rgb(*LIP); c.stroke()
    elif mouth in ("o", "yawn", "grin"):
        w_, h_ = {"o": (52, 58), "yawn": (96, 120), "grin": (140, 62)}[mouth]; w_, h_ = lerp(40, w_, mk), lerp(8, h_, mk); cy_ = 270 + h_ * 0.25
        if mouth == "grin": P = [(-w_, 232), (0, 262), (w_, 232), (w_ * 0.62, 232 + h_ * 1.4), (0, 238 + h_ * 1.9), (-w_ * 0.62, 232 + h_ * 1.4)]
        else: P = [(w_ * math.cos(k * TAU / 14), cy_ + h_ * math.sin(k * TAU / 14)) for k in range(14)]
        spath(c, P); c.save(); c.clip(); rect(c, -200, 150, 400, 400, MO); ell(c, 0, cy_ + h_ * 0.80, w_ * 0.70, h_ * 0.55, (0.92, 0.42, 0.44)); rect(c, -200, cy_ - h_ - 14, 400, 14 + 20 * mk, WHITE); c.restore(); spath(c, P); c.set_line_width(13); c.set_source_rgb(*LIP); c.stroke()
    c.restore()


def zzz(c, x, y, s, t, col=WHITE):
    for k in range(3): u = (t * 0.42 + k / 3) % 1; txt(c, "Z", x + 60 * u * s + 14 * math.sin(u * 7), y - 190 * u * s, 30 * s * (0.6 + u), col, a=min(1, 4 * u) * (1 - u) ** 0.6)


# ------------------------------------------------------------------ the micro world
def skinpoly(q, x0, y0, x1, y1, r, seed, col=FSK, lcol=(0.86, 0.55, 0.44), lw=5.0, va=0.10):
    """Skin seen from very close: a crazy paving of dry cells."""
    rect(q, x0, y0, x1 - x0, y1 - y0, col); dx, dy = r * 1.7320508, r * 1.5; j = 0; y = y0 - r
    while y < y1 + 2 * r:
        x = x0 - dx + (dx / 2 if j % 2 else 0)
        while x < x1 + dx:
            P = []
            for k in range(6):
                an = math.radians(30 + 60 * k); vx, vy = x + r * math.cos(an), y + r * math.sin(an); Q = random.Random(int(round(vx * 20 / r)) * 73856093 ^ int(round(vy * 20 / r)) * 19349663 ^ seed); P.append((vx + Q.uniform(-0.30, 0.30) * r, vy + Q.uniform(-0.30, 0.30) * r))
            Q = random.Random(int(x * 3) * 31 + int(y * 3) * 17 + seed); poly(q, P, mix(col, WHITE if Q.random() < 0.5 else FSD, Q.random() * va * 2)); line(q, P + [P[0]], lw, lcol, 0.55); m = (sum(p[0] for p in P) / 6, sum(p[1] for p in P) / 6)
            line(q, [(lerp(px, m[0], 0.13), lerp(py, m[1], 0.13) + lw * 0.6) for px, py in P[2:5]], lw * 0.7, WHITE, 0.35); x += dx
        y += dy; j += 1


def hole(c, x, y, rx, ry, a=1.0, oil=True):
    ell(c, x, y, rx * 1.26, ry * 1.32, mix(FSK, WHITE, 0.35), a); ell(c, x, y + ry * 0.10, rx * 1.14, ry * 1.18, FSD, a); ell(c, x, y, rx, ry, (0.36, 0.12, 0.14), a); ell(c, x, y + ry * 0.22, rx * 0.86, ry * 0.72, (0.20, 0.05, 0.09), a)
    if oil: c.save(); c.new_path(); c.save(); c.translate(x, y); c.scale(rx * 0.94, ry * 0.94); c.arc(0, 0, 1, 0, TAU); c.restore(); c.clip(); scurve(c, [(x - rx * 0.86, y + ry * 0.30), (x - rx * 0.3, y + ry * 0.84), (x + rx * 0.5, y + ry * 0.76)], ry * 0.20, (1.0, 0.80, 0.34), 0.85 * a); c.restore()


def peek(c, x, y, rx, s, t, up=1.0, ry=None, draw=None, **kw):
    """A mite standing in a pore: the hole, then the animal clipped behind the front lip."""
    ry = ry or rx * 0.42; hole(c, x, y, rx, ry); c.save(); c.new_path(); c.rectangle(x - 900, y - 1600, 1800, 1600); c.save(); c.translate(x, y); c.scale(rx * 0.95, ry * 0.92); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.clip()
    if draw: draw(c)
    kw.setdefault("stiff", 1.0); mite(c, x, y - 34 * s + (1 - up) * 330 * s, s, t, **kw); c.restore()


def hairtrunk(q, x, y, h, w, lean=0.0, col=BROWH, seed=1, collar=True, taper_=0.72, scales=True):
    """One hair, big enough to be a tree. Foot at x, y."""
    R = random.Random(seed); n = 14; sp = [(x + lean * (k / (n - 1)) ** 1.6, y - h * k / (n - 1)) for k in range(n)]; ww = [w * lerp(1.0, taper_, k / (n - 1)) for k in range(n)]
    if collar: ell(q, x, y + w * 0.05, w * 1.05, w * 0.40, mix(FSK, WHITE, 0.30)); ell(q, x, y + w * 0.08, w * 0.92, w * 0.32, mix(FSD, INK, 0.12)); ell(q, x, y + w * 0.02, w * 0.76, w * 0.25, (0.32, 0.12, 0.12))
    L_ = [(a - b / 2, yy) for (a, yy), b in zip(sp, ww)]; R_ = [(a + b / 2, yy) for (a, yy), b in zip(sp, ww)]; q.new_path(); q.move_to(*L_[0]); [q.line_to(*p) for p in L_[1:]]; [q.line_to(*p) for p in R_[::-1]]
    q.curve_to(x + w * 0.5, y + w * 0.20, x - w * 0.5, y + w * 0.20, *L_[0]); q.close_path(); q.save(); q.clip(); q.set_source(lgrad(q, x - w * 0.5, 0, x + w * 0.55 + lean * 0.5, 0, mix(col, WHITE, 0.26), mix(col, INK, 0.42))); q.paint()
    if scales:
        yy = y + w * 0.2
        while yy > y - h - w:
            u = clamp((y - yy) / h); cx_ = x + lean * u ** 1.6; b = w * lerp(1.0, taper_, u); P = [(cx_ - b * 0.55 + b * 1.1 * j / 7, yy + (w * 0.10 if j % 2 else -w * 0.05) + R.uniform(-1, 1) * w * 0.05) for j in range(8)]; line(q, P, max(2.0, w * 0.035), mix(col, INK, 0.45), 0.75); line(q, [(px, py + w * 0.05) for px, py in P], max(1.5, w * 0.020), mix(col, WHITE, 0.45), 0.35); yy -= w * R.uniform(0.34, 0.48)
    q.restore(); line(q, [(a - b * 0.28, yy) for (a, yy), b in zip(sp, ww)], w * 0.09, WHITE, 0.16)


def germ(c, x, y, s, t, kind=0, a=1.0, ph=0.0, mood="cross"):
    if a <= 0 or s <= 0: return
    c.save(); c.translate(x + 6 * math.sin(t * 3 + ph), y + 6 * math.cos(t * 2.6 + ph)); c.rotate(0.12 * math.sin(t * 2.2 + ph)); SS(c, s); col = [(0.55, 0.78, 0.20), (0.62, 0.36, 0.78), (0.96, 0.44, 0.30)][kind % 3]; dk = mix(col, INK, 0.36)
    if kind % 3 == 0:
        for k in range(5): scurve(c, [(-86 + 8 * k, 30 - 14 * k), (-130 + 6 * k, 44 - 18 * k + 14 * math.sin(t * 8 + k)), (-176 + 8 * k, 30 - 18 * k + 18 * math.sin(t * 8 + k + 1))], 7, dk, a)
        rr(c, -104, -56, 208, 112, 56, dk, a); rr(c, -96, -49, 192, 98, 49, col, a); ell(c, -40, -26, 34, 11, WHITE, 0.35 * a)
    elif kind % 3 == 1:
        for px, py, r in ((-52, 26, 50), (50, 30, 46), (4, -44, 54), (-8, 24, 58)): ell(c, px, py, r + 7, r + 7, dk, a); ell(c, px, py, r, r, col, a); ell(c, px - r * 0.3, py - r * 0.4, r * 0.3, r * 0.18, WHITE, 0.35 * a)
    else:
        for k in range(12): an = k * TAU / 12 + 0.1 * math.sin(t * 2); line(c, [(0, 0), (96 * math.cos(an), 96 * math.sin(an))], 11, dk, a); ell(c, 100 * math.cos(an), 100 * math.sin(an), 12, 12, dk, a)
        ell(c, 0, 0, 72, 72, dk, a); ell(c, 0, 0, 65, 65, col, a); ell(c, -22, -30, 20, 12, WHITE, 0.35 * a)
    for sd in (-1, 1): ell(c, sd * 21, -2, 12, 13, WHITE, a); ell(c, sd * 21 + 2, 1, 5.5, 6, INK, a); line(c, [(sd * 36, -22), (sd * 9, -12)], 6, INK, a)
    c.new_path(); c.arc(0, 34, 11, math.pi + 0.3, TAU - 0.3); c.set_line_width(5); c.set_source_rgba(*INK, a); c.stroke(); c.restore()


def spiderlet(c, x, y, s, t, a=1.0, thread=900):
    if a <= 0: return
    line(c, [(x, y - thread * s), (x, y - 20 * s)], 3.4 * s, WHITE, 0.9 * a); c.save(); c.translate(x, y); c.rotate(0.06 * math.sin(t * 2.4)); SS(c, s); K = (0.30, 0.20, 0.42)
    for sd in (-1, 1):
        for k in range(4): an = -0.95 + 0.52 * k + 0.07 * math.sin(t * 7 + k + sd); kx, ky = sd * 74 * math.cos(an), 74 * math.sin(an) - 12; line(c, [(sd * 18, 2), (kx, ky), (kx + sd * 26, ky + 52)], 11, mix(K, INK, 0.3), a)
    ell(c, 0, -34, 44, 42, K, a); ell(c, -14, -48, 14, 9, WHITE, 0.3 * a); ell(c, 0, 24, 40, 36, mix(K, WHITE, 0.10), a)
    for sd in (-1, 1): ell(c, sd * 15, 22, 13, 13, WHITE, a); ell(c, sd * 15, 25, 6, 6, INK, a)
    c.new_path(); c.arc(0, 38, 9, 0.25, math.pi - 0.25); c.set_line_width(4); c.set_source_rgba(*WHITE, a); c.stroke(); c.restore()


def lens(c, x, y, r, ang, inner, a=1.0, hand=True):
    """Magnifying glass: inner(c) is drawn with the origin at the middle of the glass."""
    dx, dy = math.cos(ang), math.sin(ang)
    line(c, [(x + dx * r, y + dy * r), (x + dx * (r + 60), y + dy * (r + 60))], 40, (0.60, 0.64, 0.72)); line(c, [(x + dx * (r + 54), y + dy * (r + 54)), (x + dx * (r + 430), y + dy * (r + 430))], 74, (0.24, 0.14, 0.12)); line(c, [(x + dx * (r + 60) - 12 * dy * -1, y + dy * (r + 60) - 12 * dx), (x + dx * (r + 420) + 12 * dy, y + dy * (r + 420) - 12 * dx)], 14, (0.62, 0.40, 0.30))
    if hand:
        hx, hy = x + dx * (r + 230), y + dy * (r + 230); c.save(); c.translate(hx, hy); c.rotate(ang); line(c, [(30, 70), (420, 330)], 210, JACK_); line(c, [(60, 40), (300, 200)], 20, mix(JACK_, WHITE, 0.25), 0.6); rr(c, -80, -64, 190, 160, 64, GLOVE); [rr(c, -96 + 46 * k, -78, 52, 130, 26, mix(GLOVE, WHITE, 0.09 + 0.03 * k)) for k in range(4)]; c.restore()
    c.save(); c.new_path(); c.arc(x, y, r, 0, TAU); c.clip(); c.translate(x, y); inner(c); c.restore()
    g = cairo.RadialGradient(x, y, r * 0.72, x, y, r); g.add_color_stop_rgba(0, 0.2, 0.05, 0.1, 0.0); g.add_color_stop_rgba(1, 0.2, 0.05, 0.1, 0.42); c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source(g); c.fill()
    for w_, cc in ((46, (0.34, 0.37, 0.45)), (36, (0.80, 0.84, 0.90)), (12, (0.98, 0.99, 1.0))): c.new_path(); c.arc(x, y, r + (0 if w_ > 12 else -5), 0, TAU); c.set_line_width(w_); c.set_source_rgb(*cc); c.stroke()
    c.new_path(); c.arc(x, y, r * 0.84, math.pi * 1.08, math.pi * 1.42); c.set_line_width(r * 0.07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.55); c.stroke(); c.new_path(); c.arc(x, y, r * 0.84, math.pi * 1.47, math.pi * 1.53); c.stroke()


JACK_ = (0.16, 0.36, 0.55); GLOVE = (0.24, 0.24, 0.31); COAT = (0.94, 0.96, 0.99)


def headxy(x, y, s, face=1): return x + 6 * s * face, y - 420 * s


def explorer(c, x, y, s, t, face=1, lamp=1.0, **kw):
    """Red Cap with a rucksack, a rope and a head torch."""
    c.save(); c.translate(x, y); c.scale(s * face, s); rr(c, -118, -352, 92, 178, 34, (0.42, 0.50, 0.24)); rr(c, -126, -262, 50, 78, 18, (0.34, 0.41, 0.19)); rr(c, -112, -386, 80, 44, 22, (0.86, 0.60, 0.28)); [line(c, [(-112 + 26 * k, -386), (-112 + 26 * k, -342)], 5, (0.62, 0.40, 0.18)) for k in (1, 2)]; c.restore()
    r_ = guy(c, x, y, s, t, face=face, **kw); hx, hy = headxy(x, y, s, face); c.save(); c.translate(hx, hy); c.scale(s * face, s); ell(c, 62, -42, 19, 19, (0.30, 0.32, 0.38)); ell(c, 66, -42, 13, 14, mix((0.8, 0.8, 0.7), (1.0, 0.96, 0.62), lamp))
    if lamp > 0:
        g = cairo.LinearGradient(70, 0, 560, 0); g.add_color_stop_rgba(0, 1, 0.96, 0.66, 0.42 * lamp); g.add_color_stop_rgba(1, 1, 0.96, 0.66, 0); c.new_path(); c.move_to(68, -54); c.line_to(560, -190); c.line_to(560, 130); c.line_to(68, -30); c.close_path(); c.set_source(g); c.fill()
    c.restore(); return r_


def sign(c, x, y, w, h, s, col, size=64, a=1.0, post=0, tc=WHITE):
    if post: rect(c, x - 11, y, 22, post, (0.46, 0.30, 0.20))
    shadow_rr(c, x - w / 2, y - h / 2, w, h, 18, col, a); rr(c, x - w / 2 + 9, y - h / 2 + 9, w - 18, h - 18, 12, mix(col, WHITE, 0.14), a); rr(c, x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 28, 9, col, a); txt(c, s, x, y, size, tc, a=a)


def hatfor(c, kind, x, y, s):
    """Little hats that make a queue look like the whole world came."""
    c.save(); c.translate(x, y); SS(c, s)
    if kind == "crown": poly(c, [(-66, -40), (-74, -128), (-36, -88), (0, -142), (36, -88), (74, -128), (66, -40)], GOLD); rr(c, -70, -58, 140, 26, 8, (0.86, 0.56, 0.14)); [ell(c, p, -45, 8, 8, q) for p, q in ((-38, RED), (0, (0.24, 0.62, 0.86)), (38, RED))]
    elif kind == "chef": [ell(c, p, -118, 46, 44, WHITE) for p in (-44, 0, 44)]; rr(c, -60, -110, 120, 74, 10, (0.93, 0.95, 0.98))
    elif kind == "top": rr(c, -92, -58, 184, 22, 11, (0.14, 0.14, 0.20)); rr(c, -56, -170, 112, 120, 10, (0.18, 0.18, 0.26)); rect(c, -56, -84, 112, 22, (0.66, 0.16, 0.24))
    elif kind == "bun": ell(c, 0, -94, 40, 38, (0.82, 0.84, 0.88)); [c.new_path() or c.arc(p, 12, 22, 0, TAU) or c.set_line_width(6) or c.set_source_rgb(0.40, 0.26, 0.40) or c.stroke() for p in (-6, 40)]
    elif kind == "punk": [poly(c, [(-50 + 22 * k, -58), (-46 + 24 * k, -170 + abs(k - 2) * 14), (-26 + 22 * k, -58)], (0.98, 0.24, 0.62)) for k in range(5)]
    elif kind == "hard": c.new_path(); c.arc(0, -14, 80, math.pi, TAU); c.close_path(); c.set_source_rgb(1.0, 0.78, 0.16); c.fill(); rr(c, -94, -26, 196, 20, 10, (0.90, 0.64, 0.10)); rect(c, -11, -94, 22, 72, (1.0, 0.90, 0.46))
    elif kind == "cow": ell(c, 0, -44, 128, 22, (0.56, 0.34, 0.18)); blob(c, [(-62, -46), (-54, -130), (-18, -116), (18, -116), (54, -130), (62, -46)], (0.66, 0.42, 0.22)); rect(c, -60, -66, 120, 16, (0.34, 0.18, 0.10))
    elif kind == "bow": blob(c, [(0, -84), (-58, -118), (-62, -58)], (0.98, 0.36, 0.56)); blob(c, [(0, -84), (58, -118), (62, -58)], (0.98, 0.36, 0.56)); ell(c, 0, -86, 15, 15, (0.86, 0.22, 0.44))
    c.restore()


FOLK = [((0.24, 0.62, 0.46), "crown", (0.34, 0.22, 0.14)), ((0.92, 0.56, 0.20), "bun", (0.82, 0.84, 0.88)), ((0.93, 0.95, 0.98), "chef", (0.20, 0.14, 0.12)), ((0.20, 0.20, 0.28), "punk", (0.30, 0.18, 0.12)), ((0.98, 0.66, 0.14), "hard", (0.44, 0.26, 0.14)), ((0.30, 0.30, 0.42), "top", (0.12, 0.10, 0.12)), ((0.78, 0.34, 0.54), "bow", (0.90, 0.66, 0.30)), ((0.62, 0.30, 0.22), "cow", (0.52, 0.32, 0.18)), ((0.34, 0.52, 0.82), None, (0.16, 0.12, 0.12)), ((0.52, 0.40, 0.76), None, (0.86, 0.50, 0.22))]


def folk(c, i, x, y, s, t, face=1, **kw):
    jk, hat, hr = FOLK[i % len(FOLK)]; kw.setdefault("phase", i * 1.7); guy(c, x, y, s, t, face=face, cap=False, scarf=False, jacket=jk, hair=hr, pants=[(0.24, 0.26, 0.36), (0.36, 0.28, 0.26), (0.20, 0.34, 0.40)][i % 3], **kw)
    if hat: hx, hy = headxy(x, y, s, face); hatfor(c, hat, hx, hy - (abs(math.sin(t * 6.5 + kw["phase"])) * 10 * kw.get("walk", 0) * s), s)


def mitebadge(c, x, y, r, t, k, ph=0.0):
    if k <= 0: return
    q = back(clamp(k)); ell(c, x, y + 5, r * q * 1.08, r * q * 1.08, (0, 0, 0), 0.16); ell(c, x, y, r * q, r * q, WHITE); ell(c, x, y, r * q * 0.90, r * q * 0.90, (0.99, 0.78, 0.66)); mite(c, x - 2, y - 10 * r / 46 * q, r * q * 0.0038, t, rot=0.45 * math.sin(t * 3 + ph) * 0.5, wave=1.0, ph=ph, face=True)


# ------------------------------------------------------------------ night, sleep, love, plumbing
def melo(c, x, y, r, t, ph=0.0, a=1.0, face=False):
    """A drop of melatonin: violet, with a little moon inside."""
    if a <= 0 or r <= 0: return
    glow(c, x, y, r * 2.3, (0.62, 0.52, 1.0), 0.42 * a); c.save(); c.translate(x, y); c.rotate(0.10 * math.sin(t * 2.4 + ph)); SS(c, r / 50); c.new_path(); c.move_to(0, -74); c.curve_to(22, -38, 50, -18, 50, 14); c.curve_to(50, 44, 26, 62, 0, 62); c.curve_to(-26, 62, -50, 44, -50, 14); c.curve_to(-50, -18, -22, -38, 0, -74); c.close_path()
    g = cairo.LinearGradient(-40, -60, 40, 60); g.add_color_stop_rgba(0, 0.80, 0.74, 1.0, a); g.add_color_stop_rgba(1, 0.38, 0.28, 0.86, a); c.set_source(g); c.fill()
    c.new_path(); c.arc(-2, 16, 25, 0.9, TAU - 0.9 + 0.35); c.curve_to(2, -8, 0, 34, 14, 36); c.close_path(); c.set_source_rgba(1.0, 0.93, 0.62, a); c.fill(); ell(c, -24, -18, 8, 13, WHITE, 0.7 * a); c.restore()


def nightfx(c, k=1.0, col=(0.36, 0.40, 0.82)):
    if k <= 0: return
    c.save(); c.identity_matrix(); c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgb(*mix(WHITE, col, k)); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.restore()


def denbase(q):
    q.set_source(lgrad(q, 0, 430, 0, 1900, (0.98, 0.66, 0.58), (0.72, 0.28, 0.36))); q.rectangle(0, 418, 1400, 1700); q.fill()
    for j, (cc, y0, y1) in enumerate((((1.0, 0.86, 0.74), 418, 500), ((1.0, 0.76, 0.66), 500, 610))): rect(q, 0, y0, 1400, y1 - y0 + 4, cc); [ell(q, k * 88 + (44 if j % 2 else 0), (y0 + y1) / 2, 37, 23, mix(cc, WHITE, 0.32), 0.85) or ell(q, k * 88 + (44 if j % 2 else 0), (y0 + y1) / 2, 11, 9, (0.86, 0.42, 0.46), 0.7) for k in range(17)]
    R = random.Random(5); [scurve(q, [(x, y), (x + 50, y - 16), (x + 100, y + 8), (x + 160, y - 8)], R.uniform(5, 11), (1.0, 0.78, 0.70), 0.22) for x, y in ((R.uniform(0, 1400), R.uniform(700, 2000)) for _ in range(70))]
    P = [(556, 300), (556, 560), (500, 690), (330, 800), (220, 1010), (200, 1260), (270, 1480), (420, 1570), (700, 1590), (980, 1570), (1130, 1480), (1200, 1260), (1180, 1010), (1070, 800), (900, 690), (844, 560), (844, 300)]
    q.save(); q.rectangle(-10, 424, 1500, 2000); q.clip()
    for gr, cc in ((44, (1.0, 0.84, 0.74)), (0, None)):
        spath(q, P)
        if cc: q.set_source_rgb(*cc); q.set_line_width(gr * 2); q.stroke_preserve(); q.fill()
        else: g = cairo.LinearGradient(0, 420, 0, 1600); g.add_color_stop_rgb(0, 0.62, 0.28, 0.30); g.add_color_stop_rgb(1, 0.24, 0.08, 0.16); q.set_source(g); q.fill()
    q.restore(); HT_ = lambda: hairtrunk(q, 1010, 1700, 1750, 120, -330, BROWH, 71, collar=False, taper_=0.80); q.save(); q.rectangle(-100, -300, 1700, 725); q.clip(); HT_(); q.restore(); q.save(); q.rectangle(-100, 424, 1700, 1800); q.clip(); spath(q, P); q.clip(); HT_(); q.set_source(lgrad(q, 0, 1440, 0, 1600, (1.0, 0.80, 0.32), (0.80, 0.46, 0.12))); spath(q, [(200, 1500), (400, 1476), (700, 1488), (1000, 1474), (1200, 1500), (1200, 1700), (200, 1700)]); q.fill(); q.restore()


def den(c, t, light, hole_=1.0):
    """The room at the bottom of a pore, with the sky showing through the top."""
    sky3(c, mix(light, INK, 0.25), light, mix(light, WHITE, 0.45), 900); blit(c, layer("den", 1400, 2100, denbase), -160, 0); g = cairo.LinearGradient(0, 420, 0, 1500); g.add_color_stop_rgba(0, *mix(light, WHITE, 0.55), 0.62 * hole_); g.add_color_stop_rgba(1, *mix(light, WHITE, 0.55), 0.04)
    c.new_path(); c.move_to(404, 420); c.line_to(676, 420); c.line_to(860, 1490); c.line_to(210, 1490); c.close_path(); c.set_source(g); c.fill()


def wallclock(c, x, y, r, t, sp=2.4):
    ell(c, x + 4, y + 8, r * 1.06, r * 1.06, (0, 0, 0), 0.25); ell(c, x, y, r, r, (0.96, 0.62, 0.20)); ell(c, x, y, r * 0.84, r * 0.84, (1.0, 0.97, 0.90)); [line(c, [(x + r * 0.66 * math.cos(k * TAU / 12), y + r * 0.66 * math.sin(k * TAU / 12)), (x + r * 0.76 * math.cos(k * TAU / 12), y + r * 0.76 * math.sin(k * TAU / 12))], r * 0.06, INK) for k in range(12)]
    a1, a2 = t * sp * 3, t * sp / 2 + 2.4; line(c, [(x, y), (x + r * 0.62 * math.sin(a1), y - r * 0.62 * math.cos(a1))], r * 0.07, INK); line(c, [(x, y), (x + r * 0.42 * math.sin(a2), y - r * 0.42 * math.cos(a2))], r * 0.10, INK); ell(c, x, y, r * 0.09, r * 0.09, RED)


def rose(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); scurve(c, [(0, 34), (4, 0), (0, -42)], 7, (0.18, 0.56, 0.26)); poly(c, [(2, 6), (30, -8), (22, 14)], (0.22, 0.66, 0.30)); [ell(c, px, py, r, r, col) for px, py, r, col in ((0, -58, 24, (0.76, 0.08, 0.18)), (-9, -62, 15, (0.92, 0.18, 0.28)), (9, -56, 14, (0.98, 0.30, 0.38)), (0, -66, 9, (0.76, 0.08, 0.18)))]; c.restore()


def suitcase(c, x, y, s, col=(0.78, 0.44, 0.20)):
    c.save(); c.translate(x, y); SS(c, s); c.new_path(); c.arc(0, -40, 17, math.pi, TAU); c.set_line_width(8); c.set_source_rgb(*mix(col, INK, 0.45)); c.stroke(); rr(c, -52, -40, 104, 74, 12, mix(col, INK, 0.25)); rr(c, -48, -37, 96, 66, 10, col); [rect(c, p, -37, 12, 66, mix(col, INK, 0.35)) for p in (-34, 22)]; rr(c, -14, -22, 26, 18, 4, (0.94, 0.86, 0.40)); c.restore()


def outhouse(c, x, y, s, t, open_=0.0, never=False):
    """x, y = middle of the threshold."""
    WD, WL = (0.62, 0.40, 0.24), (0.78, 0.54, 0.34); c.save(); c.translate(x, y); SS(c, s); ell(c, 0, 4, 250, 30, (0, 0, 0), 0.22); poly(c, [(-190, 0), (-190, -520), (190, -590), (190, 0)], mix(WD, INK, 0.12)); [rect(c, -190 + 76 * k, -560 + 0 * k, 70, 560, mix(WD, WL, 0.30 + 0.25 * (k % 2))) for k in range(5)]
    poly(c, [(-240, -500), (240, -600), (240, -640), (-240, -544)], (0.86, 0.26, 0.24)); poly(c, [(-240, -500), (240, -600), (240, -586), (-240, -486)], (0.60, 0.14, 0.16)); rect(c, -190, -560, 380, 0, WD); rr(c, -124, -440, 248, 440, 8, (0.20, 0.10, 0.12))
    if open_ > 0: rr(c, -118, -434, 236, 434, 6, (1.0, 0.86, 0.50), open_); rr(c, -58, -150, 116, 90, 26, WHITE, open_); rr(c, -44, -70, 88, 70, 14, (0.90, 0.93, 0.97), open_); ell(c, 0, -146, 62, 18, (0.86, 0.90, 0.95), open_); rr(c, -52, -300, 104, 120, 12, (0.95, 0.97, 1.0), open_)
    w_ = 248 * (1 - 0.86 * open_); c.save(); c.translate(-124, 0); poly(c, [(0, 0), (0, -440), (w_, -440 - 34 * open_), (w_, 26 * open_)], WL); [line(c, [(w_ * q, -436 - 30 * open_ * q), (w_ * q, 22 * open_ * q)], 5, WD) for q in (0.25, 0.5, 0.75)]
    if open_ < 0.5: ell(c, w_ * 0.5, -330, 40 * (1 - open_), 42, (0.20, 0.10, 0.12)); ell(c, w_ * 0.5 + 18, -338, 32 * (1 - open_), 36, WL); ell(c, w_ - 26, -200, 10, 10, (0.92, 0.80, 0.34))
    c.restore()
    if never:
        for y0, r_ in ((-300, -0.14), (-150, 0.12)): c.save(); c.translate(0, y0); c.rotate(r_); rr(c, -176, -24, 352, 48, 6, (0.88, 0.68, 0.44)); [ell(c, p, 0, 7, 7, (0.40, 0.42, 0.50)) for p in (-150, 150)]; c.restore()
    c.restore()


def scopeprop(c, x, y, s):
    c.save(); c.translate(x, y); SS(c, s); K, KL = (0.24, 0.28, 0.38), (0.86, 0.89, 0.94); ell(c, 20, 6, 220, 26, (0, 0, 0), 0.22); rr(c, -160, -50, 360, 54, 24, K); rr(c, -30, -190, 250, 34, 12, K); rect(c, 60, -160, 50, 116, KL); scurve(c, [(150, -30), (218, -150), (206, -330), (110, -450)], 58, KL); scurve(c, [(150, -30), (218, -150), (206, -330), (110, -450)], 14, WHITE, 0.6)
    c.save(); c.translate(46, -420); c.rotate(-0.36); rr(c, -42, -210, 84, 280, 18, KL); rr(c, -30, -262, 60, 66, 12, K); rr(c, -30, 64, 60, 60, 10, K); rr(c, -18, 118, 36, 50, 8, KL); rect(c, -42, -90, 84, 20, (0.86, 0.22, 0.24)); c.restore(); ell(c, 176, -240, 34, 34, K); ell(c, 176, -240, 20, 20, KL); c.restore()


def nightcap(c, x, y, s, t):
    c.save(); c.translate(x, y); SS(c, s); B1, B2 = (0.22, 0.34, 0.72), (0.40, 0.54, 0.92); blob(c, [(-440, -40), (-400, -300), (-160, -500), (120, -520), (360, -420), (520, -220), (560 + 12 * math.sin(t * 2), 40), (470, 0), (400, -120), (436, -30)], B1); [blob(c, [(p, q), (p + 26, q - 12), (p + 14, q + 24)], (1.0, 0.92, 0.56)) for p, q in ((-200, -300), (30, -400), (200, -260), (-40, -190))]
    ell(c, 540 + 12 * math.sin(t * 2), 70, 62, 60, WHITE); spath(c, [(-480, -50), (-250, -110), (0, -126), (250, -110), (480, -50), (470, 40), (240, -20), (0, -34), (-240, -20), (-470, 40)]); c.set_source_rgb(0.95, 0.97, 1.0); c.fill(); c.restore()


PROF = [(-900, 1500), (-620, 1420), (-420, 1270), (-240, 1160), (-60, 1090), (110, 1056), (260, 1064), (372, 1100), (470, 1044), (590, 934), (690, 856), (752, 836), (806, 872), (838, 960), (862, 1028), (912, 1036), (958, 1018), (998, 1046), (1026, 1062), (1058, 1044), (1098, 1050), (1138, 1096), (1196, 1088), (1262, 1062), (1340, 1096), (1420, 1220), (1520, 1390), (1800, 1480), (2300, 1500)]


def prof(x):
    """The skyline of a face lying on its back: forehead, nose, lips, chin."""
    n = len(PROF)
    for i in range(n - 1):
        if x <= PROF[i + 1][0] or i == n - 2:
            p0, p1, p2, p3 = PROF[max(0, i - 1)], PROF[i], PROF[i + 1], PROF[min(n - 1, i + 2)]; u = clamp((x - p1[0]) / (p2[0] - p1[0])); h = p2[0] - p1[0]; m1 = (p2[1] - p0[1]) / max(1, p2[0] - p0[0]) * h; m2 = (p3[1] - p1[1]) / max(1, p3[0] - p1[0]) * h
            return (2 * u ** 3 - 3 * u * u + 1) * p1[1] + (u ** 3 - 2 * u * u + u) * m1 + (-2 * u ** 3 + 3 * u * u) * p2[1] + (u ** 3 - u * u) * m2


def onprof(c, x, s, t, dy=6, **kw):
    y = prof(x); an = math.atan2(prof(x + 26) - prof(x - 26), 52); c.save(); c.translate(x, y + dy * s); c.rotate(an * 0.85); mitew(c, 0, 0, s, t, **kw); c.restore(); return y


def umbrella(c, x, y, s, col=(0.96, 0.34, 0.40), rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); line(c, [(0, -10), (0, 190)], 9, (0.40, 0.28, 0.24)); c.new_path(); c.arc(-14, 190, 14, 0, math.pi); c.set_line_width(9); c.set_source_rgb(0.40, 0.28, 0.24); c.stroke()
    c.new_path(); c.arc(0, 0, 170, math.pi, TAU); [c.curve_to(170 - 85 * k - 14, -34, 170 - 85 * k - 71, -34, 85 - 85 * k, 0) for k in range(4)]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.save(); c.clip(); [ell(c, px, py, 17, 17, WHITE, 0.85) for px, py in ((-110, -50), (-40, -110), (20, -40), (70, -110), (120, -40), (-50, -20))]; c.restore(); ell(c, 0, -172, 9, 12, INK); c.restore()


def mop(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); SS(c, s); line(c, [(0, -170), (0, 120)], 13, (0.86, 0.62, 0.34)); rr(c, -40, 112, 80, 24, 8, (0.30, 0.56, 0.84)); [scurve(c, [(-34 + 17 * k, 130), (-42 + 20 * k, 170), (-40 + 21 * k + 6 * (k % 2), 206)], 17, mix(WHITE, (0.74, 0.86, 0.96), 0.4 * (k % 2))) for k in range(5)]; c.restore()


def bucket(c, x, y, s, t):
    c.save(); c.translate(x, y); SS(c, s); c.new_path(); c.arc(0, -96, 62, math.pi, TAU); c.set_line_width(7); c.set_source_rgb(0.50, 0.55, 0.64); c.stroke(); poly(c, [(-70, -96), (70, -96), (52, 0), (-52, 0)], (0.24, 0.62, 0.86)); poly(c, [(30, -96), (70, -96), (52, 0), (24, 0)], (0.14, 0.46, 0.70)); ell(c, 0, -96, 70, 17, (0.16, 0.46, 0.70)); [ell(c, -44 + 18 * k, -100 - 9 * abs(math.sin(k * 1.9 + t)), 15 + 4 * (k % 3), 14 + 4 * (k % 3), WHITE, 0.95) for k in range(6)]; c.restore()


def sparkle(c, x, y, r, a=1.0, col=WHITE):
    if a <= 0 or r <= 0: return
    c.new_path(); c.move_to(x, y - r); [c.curve_to(x + r * 0.12 * p, y + r * 0.12 * q, x + r * 0.12 * p, y + r * 0.12 * q, x + r * u, y + r * v) for p, q, u, v in ((1, -1, 1, 0), (1, 1, 0, 1), (-1, 1, -1, 0), (-1, -1, 0, -1))]; c.close_path(); c.set_source_rgba(*col, a); c.fill()


def hardhat(c, y=-138, s=1.0, col=(1.0, 0.78, 0.16)):
    c.save(); c.translate(0, y); SS(c, s); c.new_path(); c.arc(0, 0, 56, math.pi, TAU); c.close_path(); c.set_source_rgb(*col); c.fill(); rr(c, -68, -8, 136, 17, 8, mix(col, INK, 0.12)); rect(c, -9, -56, 18, 50, mix(col, WHITE, 0.5)); c.restore()


def bulbpull(c, x, y, s, on, pull=0.0):
    line(c, [(x, -60), (x, y - 120 * s)], 7, (0.24, 0.22, 0.30)); c.save(); c.translate(x, y); SS(c, s)
    if on: glow(c, 0, 40, 620, (1.0, 0.88, 0.55), 0.70)
    poly(c, [(-34, -120), (34, -120), (150, 20), (-150, 20)], (0.93, 0.44, 0.24)); poly(c, [(34, -120), (150, 20), (70, 20), (12, -120)], (0.74, 0.28, 0.14)); ell(c, 0, 20, 150, 26, (1.0, 0.95, 0.74) if on else (0.30, 0.18, 0.14)); ell(c, 0, 34, 40, 38, (1.0, 0.99, 0.86) if on else (0.62, 0.60, 0.66)); line(c, [(96, 20), (96, 250 + pull)], 5, (0.90, 0.88, 0.82)); ell(c, 96, 262 + pull, 15, 17, GOLD); c.restore()
