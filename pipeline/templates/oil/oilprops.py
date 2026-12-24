# ================================================================== WHERE OIL AND GAS COME FROM
# Props for this reel. Same rules as the dinosaur kit: smooth shapes, light from the top left.
PETROL = (0.98, 0.70, 0.16); PETROL2 = (0.86, 0.46, 0.06); OIL = (0.10, 0.07, 0.06); OILHI = (0.46, 0.33, 0.24); GASC = (0.55, 0.86, 1.0)
PLK = (0.42, 0.78, 0.36); PLK2 = (0.20, 0.55, 0.34); STEELB = (0.55, 0.62, 0.72)


def rowpts(x0, x1, n, f): return [(lerp(x0, x1, i / (n - 1)), f(lerp(x0, x1, i / (n - 1)))) for i in range(n)]


def slab(c, top, col, x0=-1400, x1=2600, base=5200, step=70):
    """Everything under a curve: one layer of the ground."""
    n = int((x1 - x0) / step) + 1; c.new_path(); c.move_to(x0, base)
    for i in range(n): x = x0 + i * step; c.line_to(x, top(x))
    c.line_to(x1, base); c.close_path(); c.set_source_rgb(*col); c.fill()


# ------------------------------------------------------------------ petrol station
def nozzle(c, x, y, s, rot=0.0, col=(0.86, 0.18, 0.16), squeeze=0.0):
    """Fuel nozzle; the spout's open end is at the origin, pointing to -x when rot = 0."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    line(c, [(6, 0), (150, 0), (230, -34)], 66, (0.44, 0.48, 0.54)); line(c, [(8, -12), (150, -12), (226, -44)], 16, (0.80, 0.84, 0.90))
    for k in range(4): line(c, [(52 + k * 24, -30), (52 + k * 24, 30)], 5, (0.34, 0.37, 0.44))
    blob(c, [(196, -92), (300, -104), (440, -70), (470, 0), (440, 60), (330, 66), (230, 44), (196, 0)], mix(col, INK, 0.18)); blob(c, [(206, -84), (300, -94), (424, -64), (446, -18), (330, -22), (220, -26)], mix(col, WHITE, 0.16))
    line(c, [(436, 26), (520, 150), (560, 300)], 74, mix(col, INK, 0.12)); line(c, [(300, 60), (330 + 10 * squeeze, 170 - 20 * squeeze), (470, 236 - 40 * squeeze)], 20, (0.22, 0.23, 0.28)); scurve(c, [(552, 290), (580, 420), (560, 620), (640, 900), (900, 1100)], 52, (0.13, 0.13, 0.17)); scurve(c, [(540, 290), (566, 420), (546, 620), (626, 890)], 10, (0.36, 0.37, 0.44))
    c.restore()


def pump(c, x, y, s, t, col=(0.86, 0.18, 0.16), label="PETROL"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -170, -760, 340, 760, 30, mix(col, INK, 0.12)); rr(c, -170, -760, 306, 760, 30, col); rr(c, -132, -720, 230, 150, 18, (0.10, 0.13, 0.18)); rr(c, -120, -708, 206, 126, 12, (0.62, 0.90, 0.72))
    txt(c, f"{(t * 0.65) % 90 + 21.4:05.2f}", -17, -664, 58, (0.08, 0.20, 0.14)); txt(c, "LITRES", -17, -610, 24, (0.08, 0.20, 0.14))
    rr(c, -132, -540, 230, 92, 14, WHITE); txt(c, label, -17, -492, 48, mix(col, INK, 0.15)); rr(c, -132, -420, 230, 340, 18, mix(col, INK, 0.28)); rr(c, -196, -30, 392, 40, 12, (0.62, 0.64, 0.68)); rr(c, 104, -600, 60, 170, 16, (0.24, 0.25, 0.30)); c.restore()


def car(c, x, y, s, t, face=1, roll=0.0, col=(0.18, 0.62, 0.72), tank=None, cap=True, driver=True, hot=0.0, squash=0.0, slosh=0.0, mood="happy"):
    """Side view, y = the road under the tyres. tank 0..1 opens a cutaway of the fuel tank."""
    c.save(); c.translate(x, y); c.scale(s * face, s); by = 3 * math.sin(t * 17) * min(1, abs(roll)); c.translate(0, by); c.scale(1 + 0.10 * squash, 1 - 0.20 * squash); dk = mix(col, INK, 0.28)
    ell(c, 0, 4 - by, 400, 26, (0, 0, 0), 0.24)
    if driver:
        c.save(); c.new_path(); c.rectangle(-190, -420, 420, 230); c.clip(); guy(c, 42, 16, 0.80, t, face=1, armF=1.25, elbF=0.25, armB=1.1, elbB=0.25, mood=mood, scarf=False, sit=0.0, cap=cap); c.restore()
    blob(c, [(-190, -206), (-150, -330), (-90, -366), (60, -372), (150, -350), (232, -212), (196, -206), (126, -326), (54, -342), (-84, -336), (-124, -312), (-152, -206)], col)          # roof and pillars, open windows
    poly(c, [(-6, -350), (22, -350), (22, -206), (-6, -206)], col); poly(c, [(-148, -208), (-120, -312), (-84, -334), (-6, -340), (-6, -208)], (0.70, 0.90, 0.98), 0.26); poly(c, [(22, -208), (22, -340), (54, -340), (124, -324), (194, -208)], (0.70, 0.90, 0.98), 0.26)
    blob(c, [(-386, -86), (-392, -170), (-340, -214), (-190, -222), (0, -226), (232, -220), (346, -190), (392, -146), (396, -80), (330, -58), (-330, -58)], col); blob(c, [(-380, -168), (-330, -206), (-190, -214), (230, -212), (340, -184), (372, -158), (220, -186), (-200, -188)], mix(col, WHITE, 0.32), 0.9)
    rr(c, -396, -104, 790, 46, 22, dk); rr(c, 356, -168, 34, 44, 14, (1.0, 0.95, 0.70)); rr(c, -392, -172, 24, 50, 10, (0.92, 0.20, 0.18)); rr(c, 40, -178, 60, 14, 7, dk); line(c, [(6, -204), (-4, -92)], 5, dk, 0.8); line(c, [(-160, -204), (-150, -112)], 5, dk, 0.5)
    if hot > 0: glow(c, 372, -146, 190, (1.0, 0.94, 0.62), 0.5 * hot)
    if tank is not None:
        rr(c, -334, -196, 170, 118, 26, (0.14, 0.16, 0.20)); c.save(); c.new_path(); r = 20; c.arc(-184, -168, r, -math.pi / 2, 0); c.arc(-184, -106, r, 0, math.pi / 2); c.arc(-314, -106, r, math.pi / 2, math.pi); c.arc(-314, -168, r, math.pi, 1.5 * math.pi); c.close_path(); c.clip()
        rect(c, -340, -200, 190, 130, (0.27, 0.30, 0.36)); lv = lerp(-84, -184, tank); w = 6 * math.sin(t * 9) * (0.3 + slosh); poly(c, [(-340, lv + w), (-150, lv - w), (-150, -70), (-340, -70)], PETROL); poly(c, [(-340, lv + w), (-150, lv - w), (-150, lv - w + 9), (-340, lv + w + 9)], (1.0, 0.90, 0.52)); c.restore()
    for wx in (-232, 236):
        ell(c, wx, -52, 78, 76, dk); ell(c, wx, -50, 62, 62, (0.12, 0.12, 0.15)); ell(c, wx, -50, 36, 36, (0.78, 0.81, 0.86)); a = -t * 9 * roll if roll else 0.4
        for k in range(5): an = a * -1 + k * TAU / 5; line(c, [(wx, -50), (wx + math.cos(an) * 32, -50 + math.sin(an) * 32)], 7, (0.44, 0.47, 0.54))
        ell(c, wx, -50, 9, 9, (0.30, 0.32, 0.38))
    c.restore()


def bottle(c, x, y, s, t, lvl=1.0, label=True, a=1.0, shine=0.0, cap=True):
    """A clear one litre bottle, foot at y. Full height 300 units = 30 cm."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if shine > 0: glow(c, 0, -150, 330, (1.0, 0.80, 0.30), 0.55 * shine)
    out = [(-56, 0), (-62, -26), (-62, -176), (-50, -214), (-24, -238), (-22, -276), (22, -276), (24, -238), (50, -214), (62, -176), (62, -26), (56, 0)]
    def path(): c.new_path(); c.move_to(*out[0]); [c.line_to(*p) for p in out[1:]]; c.close_path()
    path(); c.set_source_rgba(0.86, 0.94, 0.98, 0.34 * a); c.fill(); c.save(); path(); c.clip(); top = lerp(-6, -222, lvl); w = 3 * math.sin(t * 5)
    g = cairo.LinearGradient(-60, 0, 60, 0); g.add_color_stop_rgba(0, *PETROL2, a); g.add_color_stop_rgba(0.4, *PETROL, a); g.add_color_stop_rgba(1, *mix(PETROL2, INK, 0.1), a); c.new_path(); c.move_to(-70, top + w); c.line_to(70, top - w); c.line_to(70, 10); c.line_to(-70, 10); c.close_path(); c.set_source(g); c.fill()
    if lvl > 0.02: poly(c, [(-70, top + w), (70, top - w), (70, top - w + 7), (-70, top + w + 7)], (1.0, 0.92, 0.60), a)
    c.restore(); path(); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(0.93, 0.97, 1.0, 0.9 * a); c.stroke(); line(c, [(-42, -40), (-42, -170)], 9, WHITE, 0.55 * a)
    if cap: rr(c, -27, -304, 54, 34, 8, (0.86, 0.18, 0.16), a)
    if label: rr(c, -58, -150, 116, 74, 6, WHITE, 0.95 * a); txt(c, "1 LITRE", 0, -126, 25, INK, a=a); txt(c, "PETROL", 0, -98, 22, (0.80, 0.18, 0.12), a=a)
    c.restore()


def tipper(c, x, y, s, t, tip=0.0, load=1.0, col=(0.95, 0.62, 0.14), roll=0.0):
    """A four axle tipper, nose to the left, tail to the right. That class of lorry really does carry 20 to 25 tonnes."""
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 40, 4, 760, 34, (0, 0, 0), 0.25)
    rr(c, -640, -190, 1290, 62, 14, (0.24, 0.26, 0.32)); hx, hy = 620, -172; an = 0.80 * tip
    if tip > 0.02: line(c, [(-150, -190), (hx - math.cos(an) * 640, hy - math.sin(an) * 640 + 30)], 40, (0.62, 0.66, 0.72)); line(c, [(-150, -190), (hx - math.cos(an) * 640, hy - math.sin(an) * 640 + 30)], 18, (0.90, 0.92, 0.95))
    c.save(); c.translate(hx, hy); c.rotate(an)
    if load > 0.02:
        pts = [(-956, -300)] + [(-956 + k * 96, -318 - load * (84 + 34 * math.sin(k * 1.7) + 70 * math.sin(math.pi * k / 10))) for k in range(1, 10)] + [(4, -300)]
        c.save(); c.new_path(); c.rectangle(-956, -900, 960, 610); c.clip(); blob(c, pts + [(4, -200), (-956, -200)], PLK2); blob(c, [(px + 6, py + 22) for px, py in pts] + [(4, -190), (-956, -190)], PLK); [ell(c, pts[1 + k % 9][0] + (k * 37) % 80 - 40, pts[1 + k % 9][1] + 50 + (k * 23) % 60, 9, 7, mix(PLK, WHITE if k % 2 else INK, 0.3)) for k in range(26)]; c.restore()
    poly(c, [(-960, -340), (10, -340), (40, -20), (-930, -20)], mix(col, INK, 0.10)); poly(c, [(-960, -340), (10, -340), (14, -296), (-956, -296)], mix(col, WHITE, 0.30)); [poly(c, [(-880 + k * 150, -296), (-852 + k * 150, -296), (-846 + k * 150, -20), (-874 + k * 150, -20)], mix(col, INK, 0.26)) for k in range(6)]
    c.restore()
    blob(c, [(-1010, -170), (-1016, -420), (-980, -560), (-860, -590), (-700, -590), (-690, -170)], (0.88, 0.24, 0.20)); poly(c, [(-985, -540), (-820, -556), (-820, -400), (-1000, -392)], (0.70, 0.88, 0.96)); rr(c, -790, -548, 72, 150, 10, (0.70, 0.88, 0.96)); rr(c, -1030, -210, 350, 60, 14, (0.24, 0.26, 0.32)); rr(c, -1022, -290, 34, 44, 10, (1.0, 0.95, 0.70)); line(c, [(-700, -350), (-766, -350)], 12, (0.60, 0.14, 0.12))
    for wx in (-880, -640, 250, 430, 610): ell(c, wx, -84, 88, 88, (0.11, 0.11, 0.14)); ell(c, wx, -84, 46, 46, (0.74, 0.77, 0.82)); [ell(c, wx + math.cos(k * TAU / 6 + t * 6 * roll) * 28, -84 + math.sin(k * TAU / 6 + t * 6 * roll) * 28, 7, 7, (0.36, 0.38, 0.45)) for k in range(6)]
    c.restore()


# ------------------------------------------------------------------ plankton (all of these are known from Jurassic seas)
def pface(c, x, y, s, t, ph=0.0, dead=0.0, mood=0):
    if dead > 0.5:
        for sx in (-16, 16): cross(c, x + sx * s, y - 2 * s, 7 * s, INK, 4 * s)
        line(c, [(x - 9 * s, y + 17 * s), (x + 9 * s, y + 17 * s)], 4 * s, INK); return
    bl = (t + ph) % 2.9 < 0.14
    for sx in (-16, 16):
        if mood == 1 or bl: c.new_path(); c.arc(x + sx * s, y + 2 * s, 8 * s, math.pi, TAU); c.set_line_width(4 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.stroke()
        else: ell(c, x + sx * s, y, 6.5 * s, 8.5 * s, INK); ell(c, x + sx * s + 2 * s, y - 3 * s, 2.4 * s, 2.4 * s, WHITE)
    c.new_path(); c.arc(x, y + 9 * s, 9 * s, 0.25, math.pi - 0.25); c.set_line_width(4 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.stroke()


def plank(c, kind, x, y, s, t, ph=0.0, dead=0.0, face=True, mood=1, rot=0.0, a=1.0):
    """0 coccolithophore (ball of plates), 1 dinoflagellate (horned), 2 radiolarian (spiky glass), 3 green chain, 4 round alga."""
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.rotate(rot + 0.10 * math.sin(t * 1.3 + ph)); c.scale(s, s); D = lambda col: mix(col, (0.42, 0.44, 0.36), 0.75 * dead)
    if kind == 0:
        base = D((0.72, 0.90, 0.62)); ell(c, 0, 0, 74, 74, mix(base, INK, 0.30))
        for r_, n in ((56, 8), (28, 5), (0, 1)):
            for k in range(n): an = k * TAU / n + 0.3 + r_; px, py = math.cos(an) * r_, math.sin(an) * r_; ell(c, px, py, 26, 26, mix(base, WHITE, 0.30)); ell(c, px, py, 17, 17, mix(base, INK, 0.16)); ell(c, px, py, 8, 8, mix(base, WHITE, 0.45))
        ell(c, 0, 4, 44, 36, base)
    elif kind == 1:
        base = D((0.98, 0.66, 0.30)); w = 12 * math.sin(t * 6 + ph) * (1 - dead); scurve(c, [(0, 40), (24 + w, 84), (-12 - w, 124), (20 + w, 168)], 6, mix(base, INK, 0.2))
        blob(c, [(0, -128), (-18, -70), (-66, -20), (-62, 14), (-40, 44), (-34, 100), (-6, 52), (26, 58), (46, 96), (46, 40), (64, 12), (66, -20), (18, -70)], mix(base, INK, 0.12)); blob(c, [(-4, -108), (-20, -62), (-56, -18), (0, -6), (50, -20), (14, -66)], mix(base, WHITE, 0.22)); line(c, [(-66, -2), (0, 10), (66, -2)], 9, mix(base, INK, 0.30))
    elif kind == 2:
        base = D((0.62, 0.84, 0.98))
        for k in range(14): an = k * TAU / 14; poly(c, [(math.cos(an - 0.09) * 56, math.sin(an - 0.09) * 56), (math.cos(an) * (104 + 16 * (k % 2)), math.sin(an) * (104 + 16 * (k % 2))), (math.cos(an + 0.09) * 56, math.sin(an + 0.09) * 56)], mix(base, WHITE, 0.35))
        ell(c, 0, 0, 62, 62, base); [ell(c, math.cos(k * TAU / 9) * 44, math.sin(k * TAU / 9) * 44, 9, 9, mix(base, INK, 0.28)) for k in range(9)]; ell(c, 0, 2, 40, 34, mix(base, WHITE, 0.25))
    elif kind == 3:
        base = D((0.40, 0.78, 0.40)); pts = [(-150 + k * 50, 16 * math.sin(t * 1.8 + ph + k * 0.8) * (1 - 0.7 * dead)) for k in range(7)]
        for px, py in pts: ell(c, px, py, 32, 32, mix(base, INK, 0.25)); ell(c, px, py - 3, 27, 26, base); ell(c, px - 8, py - 11, 8, 6, WHITE, 0.55)
        c.translate(*pts[5]); c.scale(0.55, 0.55)
    else:
        base = D((0.34, 0.74, 0.44)); ell(c, 0, 0, 64, 64, mix(base, INK, 0.28)); ell(c, 0, -3, 57, 56, base); [ell(c, math.cos(k * 2.1) * 34, math.sin(k * 2.1) * 34, 13, 10, mix(base, INK, 0.22)) for k in range(5)]; ell(c, -20, -26, 15, 10, WHITE, 0.55)
    if face: pface(c, 0, 2, 1.0, t, ph, dead, mood)
    c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


def plesio(c, x, y, s, t, face=1, col=(0.24, 0.40, 0.50), belly=(0.74, 0.82, 0.80), ph=0.0, a=1.0):
    """Long-necked sea reptile, swimming."""
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.scale(s * face, s); f = math.sin(t * 2.2 + ph)
    for px, py, L_, k in ((120, 40, 190, 1), (-140, 40, 160, -1)): blob(c, [(px - 34, py - 10), (px + 34, py - 10), (px - 50 + 20 * f * k, py + L_ * (0.75 + 0.25 * f * k)), (px - 100, py + L_ * (0.72 + 0.25 * f * k))], mix(col, INK, 0.30))
    sp = [(-470, 10 + 26 * math.sin(t * 2 + ph)), (-330, 8), (-180, 0), (0, -6), (170, -4), (290, -20), (410, -60 + 12 * f), (520, -104 + 20 * f), (620, -126 + 26 * f)]; body(c, sp, [8, 40, 92, 120, 92, 46, 34, 30, 30], col, belly, mix(col, INK, 0.4), 9, int(3 + ph * 3))
    hx, hy = sp[-1]; blob(c, [(hx - 20, hy - 36), (hx + 50, hy - 38), (hx + 120, hy - 8), (hx + 116, hy + 14), (hx + 30, hy + 30), (hx - 22, hy + 28)], col); eye(c, hx + 40, hy - 14, 10, (0.98, 0.82, 0.30), t, ph=ph); [poly(c, [(hx + 64 + k * 14, hy + 8), (hx + 72 + k * 14, hy + 8), (hx + 68 + k * 14, hy + 22)], WHITE) for k in range(4)]
    for px, py, L_, k in ((150, 60, 220, -1), (-120, 56, 180, 1)): blob(c, [(px - 38, py - 14), (px + 38, py - 10), (px - 60 + 24 * f * k, py + L_ * (0.78 + 0.22 * f * k)), (px - 120, py + L_ * (0.74 + 0.22 * f * k))], mix(col, WHITE, 0.08))
    c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


def bubble(c, x, y, r, a=0.8, col=(0.86, 0.97, 1.0)):
    ell(c, x, y, r, r, col, 0.22 * a); c.new_path(); c.arc(x, y, r, 0, TAU); c.set_line_width(max(2, r * 0.14)); c.set_source_rgba(*col, a); c.stroke(); ell(c, x - r * 0.36, y - r * 0.38, r * 0.22, r * 0.16, WHITE, a)


def oildrop(c, x, y, r, t=0.0, a=1.0, face=False, stretch=0.0, ph=0.0, rim=0.0):
    """A drop of crude: black, with a warm sheen. rim lifts it off dark rock."""
    c.save(); c.translate(x, y); c.scale(1 - 0.22 * stretch, 1 + 0.35 * stretch)
    if rim > 0: ell(c, 0, 0, r * 1.10, r * 1.10, (0.98, 0.72, 0.30), 0.75 * rim * a)
    ell(c, 0, 0, r, r, OIL, a); ell(c, -r * 0.06, r * 0.10, r * 0.80, r * 0.78, (0.20, 0.13, 0.10), a); c.new_path(); c.arc(0, 0, r * 0.70, 3.4, 4.7); c.set_line_width(r * 0.16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1.0, 0.86, 0.62, 0.85 * a); c.stroke(); ell(c, r * 0.40, r * 0.42, r * 0.12, r * 0.09, (0.70, 0.52, 0.80), 0.7 * a)
    if face:
        k = r / 46.0
        for sx in (-14, 14): ell(c, sx * k, 2 * k, 8 * k, 10 * k, WHITE, a); ell(c, sx * k + 1.5 * k, -1 * k, 4 * k, 5 * k, INK, a)
        c.new_path(); c.arc(0, 14 * k, 9 * k, 0.2, math.pi - 0.2); c.set_line_width(3.5 * k); c.set_source_rgba(1, 1, 1, a); c.stroke()
    c.restore()


# ------------------------------------------------------------------ rock
STR = [(0.80, 0.66, 0.46), (0.66, 0.50, 0.36), (0.74, 0.60, 0.44), (0.56, 0.44, 0.36), (0.70, 0.52, 0.34), (0.50, 0.40, 0.36), (0.62, 0.50, 0.40)]


def speck(c, x0, y0, x1, y1, n, seed, col, r=(3, 10), a=0.35):
    R = random.Random(seed)
    for _ in range(n): q = R.uniform(*r); ell(c, R.uniform(x0, x1), R.uniform(y0, y1), q, q * R.uniform(0.5, 0.9), mix(col, INK if R.random() > 0.45 else WHITE, R.uniform(0.15, 0.4)), a)


def kettle(c, x, y, s, t, boil=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); jx = math.sin(t * 46) * 3 * boil; c.translate(jx, 0); col = (0.90, 0.30, 0.24)
    c.new_path(); c.arc(0, -210, 118, math.pi * 1.06, math.pi * 1.94); c.set_line_width(28); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(0.18, 0.18, 0.22); c.stroke()
    blob(c, [(104, -150), (170, -190), (222, -270), (252, -262), (222, -170), (160, -80), (112, -70)], mix(col, INK, 0.16)); blob(c, [(-150, 0), (-170, -80), (-130, -180), (-60, -216), (60, -216), (130, -180), (170, -80), (150, 0)], col); blob(c, [(-140, -84), (-108, -166), (-52, -196), (-20, -196), (-84, -120), (-110, -30)], mix(col, WHITE, 0.45), 0.7)
    rr(c, -70, -236, 140, 28, 12, mix(col, INK, 0.2)); ell(c, 0, -250, 22, 20, (0.18, 0.18, 0.22)); rr(c, -160, -14, 320, 22, 10, (0.40, 0.42, 0.48))
    for k in range(6): q = (t * 1.5 + k / 6) % 1.0; ell(c, 250 + 130 * q + 16 * math.sin(t * 5 + k), -280 - 150 * q, 16 + 54 * q, 14 + 46 * q, WHITE, 0.75 * boil * (1 - q))
    c.restore()


def _pack(seed=4, n=300, x0=-420, x1=1500, y0=-1500, y1=2500, rmin=58, rmax=128, gap=13):
    """Sand grains with open pores between them. Fixed seed, so it is the same rock in every frame."""
    R = random.Random(seed); out = []
    for k in range(30000):
        x, y = R.uniform(x0, x1), R.uniform(y0, y1); r = rmax
        for a, b, q in out:
            d_ = math.hypot(a - x, b - y) - q - gap
            if d_ < rmin: r = 0; break
            r = min(r, d_)
        if r: out.append((x, y, r))
        if len(out) >= n: break
    return out


GRAINS = _pack()


def _porepath(xs, ys=2100, ye=-1300, step=14, seed=0):
    """The easiest way up through the pores (Dijkstra on clearance): how a drop of oil really has to travel."""
    import heapq
    gx = np.arange(-60, 1140, step); gy = np.arange(ye, ys + step, step); X, Y = np.meshgrid(gx, gy); D = np.full(X.shape, 1e9)
    for a, b, q in GRAINS: D = np.minimum(D, np.hypot(X - a, Y - b) - q)
    rng_ = np.random.default_rng(seed); cost = np.where(D < 6, 400.0, 60.0 / (D + 4)) * (1 + 0.35 * rng_.random(D.shape)); h, w = D.shape; dist = np.full(D.shape, 1e18); prev = {}
    s0 = (h - 1, int(np.argmin(np.abs(gx - xs)))); dist[s0] = 0; pq = [(0.0, s0)]
    while pq:
        d_, (i, j) = heapq.heappop(pq)
        if d_ > dist[i, j]: continue
        if i == 0: end = (i, j); break
        for di, dj in ((-1, 0), (-1, 1), (-1, -1), (0, 1), (0, -1), (1, 0)):
            a, b = i + di, j + dj
            if 0 <= a < h and 0 <= b < w:
                nd = d_ + cost[a, b] * (1.41 if di and dj else 1)
                if nd < dist[a, b]: dist[a, b] = nd; prev[(a, b)] = (i, j); heapq.heappush(pq, (nd, (a, b)))
    P = [end]
    while P[-1] in prev: P.append(prev[P[-1]])
    P = [(float(gx[j]), float(gy[i]), float(D[i, j])) for i, j in P[::-1]]; k = 5
    return [tuple(sum(p[q] for p in P[max(0, i - k):i + k + 1]) / len(P[max(0, i - k):i + k + 1]) for q in range(3)) for i in range(len(P))]


def grain(c, x, y, r, seed, col=(0.90, 0.76, 0.52)):
    R = random.Random(seed); n = 9; pts = [(x + math.cos(k * TAU / n) * r * R.uniform(0.90, 1.0), y + math.sin(k * TAU / n) * r * R.uniform(0.90, 1.0)) for k in range(n)]; cc = mix(col, [(0.80, 0.56, 0.40), (0.96, 0.90, 0.76), (0.72, 0.62, 0.52)][seed % 3], 0.45)
    blob(c, pts, mix(cc, INK, 0.34)); blob(c, [(x + (px - x) * 0.90 - r * 0.03, y + (py - y) * 0.90 - r * 0.05) for px, py in pts], cc); blob(c, [(x + (px - x) * 0.50 - r * 0.24, y + (py - y) * 0.44 - r * 0.32) for px, py in pts], mix(cc, WHITE, 0.40), 0.8)


# ------------------------------------------------------------------ drilling (rotary rig, cased hole, tricone bit)
def tricone(c, x, y, s, t, spin=1.0):
    """Roller cone bit seen from the side: three legs, toothed cones, mud jets between them."""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-54, -330), (54, -330), (70, -210), (-70, -210)], (0.52, 0.56, 0.64)); poly(c, [(-54, -330), (-20, -330), (-26, -210), (-70, -210)], (0.80, 0.84, 0.90)); [line(c, [(-60, -300 + k * 22), (60, -308 + k * 22)], 7, (0.36, 0.40, 0.48)) for k in range(4)]
    blob(c, [(-72, -220), (72, -220), (128, -120), (150, -40), (96, -20), (-96, -20), (-150, -40), (-128, -120)], (0.44, 0.48, 0.56)); blob(c, [(-70, -210), (-20, -210), (-60, -110), (-86, -40), (-136, -50), (-120, -120)], (0.70, 0.74, 0.82))
    TO, TC = (0.34, 0.37, 0.44), (0.97, 0.88, 0.62)
    for sx in (-1, 1):                                                                   # the two side cones, teeth moving down the near face
        X, Y, RX, RY = sx * 96, 6, 84, 78; w = t * 9 * spin
        for k in range(12): an = k * TAU / 12 + w * sx; poly(c, [(X + sx * 40 + math.cos(an - 0.13) * RX * 0.72, Y + math.sin(an - 0.13) * RY), (X + sx * 40 + math.cos(an) * (RX * 0.72 + 15), Y + math.sin(an) * (RY + 26)), (X + sx * 40 + math.cos(an + 0.13) * RX * 0.72, Y + math.sin(an + 0.13) * RY)], mix(TC, INK, 0.15))
        blob(c, [(X - sx * 96, Y), (X - sx * 40, Y - 52), (X + sx * 40, Y - RY), (X + sx * 86, Y - 60), (X + sx * 98, Y), (X + sx * 86, Y + 60), (X + sx * 40, Y + RY), (X - sx * 40, Y + 52)], TO); blob(c, [(X - sx * 60, Y - 20), (X, Y - 52), (X + sx * 60, Y - 60), (X + sx * 40, Y - 30), (X - sx * 10, Y - 14)], mix(TO, WHITE, 0.30))
        for col_, amp, n in ((56, 66, 9), (14, 52, 7), (-30, 34, 5)):
            for k in range(n):
                an = k * TAU / n + w + col_
                if math.cos(an) > 0.1: z = math.cos(an); rr(c, X + sx * col_ - 10, Y + math.sin(an) * amp - 11 * z, 20, 22 * z, 6, mix(TO, TC, 0.35 + 0.65 * z))
    w = t * 8 * spin; X, Y, R_ = 0, 40, 74                                                # the front cone, end on
    for k in range(13): an = k * TAU / 13 + w; poly(c, [(X + math.cos(an - 0.14) * R_, Y + math.sin(an - 0.14) * R_), (X + math.cos(an - 0.05) * (R_ + 28), Y + math.sin(an - 0.05) * (R_ + 28)), (X + math.cos(an + 0.05) * (R_ + 28), Y + math.sin(an + 0.05) * (R_ + 28)), (X + math.cos(an + 0.14) * R_, Y + math.sin(an + 0.14) * R_)], TC)
    ell(c, X, Y, R_ + 4, R_ + 4, mix(TO, INK, 0.2)); ell(c, X, Y, R_ - 4, R_ - 4, mix(TO, WHITE, 0.12)); [ell(c, X + math.cos(k * TAU / 8 - w) * 46, Y + math.sin(k * TAU / 8 - w) * 46, 11, 11, TC) for k in range(8)]; ell(c, X, Y, 28, 28, mix(TO, WHITE, 0.34)); [ell(c, X + math.cos(k * TAU / 4 + w) * 13, Y + math.sin(k * TAU / 4 + w) * 13, 6, 6, TC) for k in range(4)]
    c.restore()


def derrick(c, x, y, s, t, spin=1.0):
    """Land rig: mast, crown block, travelling block and top drive on the drill string."""
    c.save(); c.translate(x, y); c.scale(s, s); ST_, DK = (0.90, 0.36, 0.20), (0.58, 0.20, 0.14)
    rect(c, -330, -130, 660, 34, (0.36, 0.40, 0.48)); [rect(c, -300 + k * 190, -100, 30, 100, (0.30, 0.33, 0.40)) for k in range(4)]; [line(c, [(-285 + k * 190, -96), (-95 + k * 190, -6)], 9, (0.30, 0.33, 0.40)) for k in range(3)]
    W0, W1, T = 150, 46, -1180
    for sx in (-1, 1): line(c, [(sx * W0, -130), (sx * W1, T)], 24, ST_ if sx < 0 else DK)
    for k in range(9):
        f0, f1 = k / 9, (k + 1) / 9; y0, y1 = lerp(-130, T, f0), lerp(-130, T, f1); w0, w1 = lerp(W0, W1, f0), lerp(W0, W1, f1); line(c, [(-w0, y0), (w1, y1)], 9, ST_); line(c, [(w0, y0), (-w1, y1)], 9, DK); line(c, [(-w1, y1), (w1, y1)], 11, ST_)
    rr(c, -70, T - 44, 140, 50, 10, (0.98, 0.80, 0.24)); by = -760 + 60 * math.sin(t * 0.6); [line(c, [(dx, T), (dx * 0.8, by)], 5, (0.82, 0.84, 0.88)) for dx in (-26, -9, 9, 26)]; rr(c, -44, by, 88, 84, 14, (0.98, 0.80, 0.24)); rr(c, -36, by + 88, 72, 110, 12, (0.24, 0.44, 0.70))
    rect(c, -11, by + 196, 22, -130 - by - 190, (0.72, 0.76, 0.82)); q = (t * 3 * spin) % 1; [line(c, [(-10, by + 220 + (k + q) * 74), (10, by + 206 + (k + q) * 74)], 4, (0.42, 0.46, 0.54)) for k in range(5) if by + 220 + (k + q) * 74 < -140]
    rr(c, 190, -260, 150, 130, 10, (0.88, 0.90, 0.94)); rr(c, 214, -236, 56, 50, 6, (0.40, 0.66, 0.84)); rr(c, 284, -236, 40, 104, 6, (0.44, 0.50, 0.60)); line(c, [(-W0, -130), (-430, 0)], 7, (0.80, 0.82, 0.86)); [rect(c, -330 + k * 60, -168, 5, 40, (0.98, 0.80, 0.24)) for k in range(4)]; line(c, [(-330, -166), (-150, -166)], 6, (0.98, 0.80, 0.24)); c.restore()


def xmastree(c, x, y, s, t, flow=1.0):
    """Production tree: the stack of valves that sits on a finished well. No gushers; a gusher is an accident."""
    c.save(); c.translate(x, y); c.scale(s, s); G, GD = (0.20, 0.62, 0.40), (0.12, 0.42, 0.28); R_ = (0.90, 0.26, 0.22)
    rect(c, -40, -520, 80, 520, G); rect(c, 12, -520, 28, 520, GD)
    for yy in (-20, -170, -330, -500): rr(c, -74, yy - 16, 148, 32, 8, mix(G, WHITE, 0.18)); [ell(c, -54 + k * 36, yy, 7, 7, GD) for k in range(4)]
    for yy, sx in ((-95, 1), (-250, -1)): rr(c, -62, yy - 40, 124, 80, 14, G); line(c, [(sx * 60, yy), (sx * 120, yy)], 16, (0.62, 0.66, 0.72)); wheel(c, sx * 132, yy, 40, 0.3 + 0.2 * math.sin(t * 2), R_, 4, 4)
    rr(c, -76, -456, 152, 88, 14, G); line(c, [(70, -412), (230, -412)], 44, G); rr(c, 200, -444, 26, 64, 6, mix(G, WHITE, 0.2)); wheel(c, 150, -470, 34, t * 0.6, R_, 4, 4); line(c, [(226, -412), (420, -412), (470, -380), (470, 40)], 38, (0.62, 0.66, 0.74)); line(c, [(226, -420), (416, -420)], 9, (0.88, 0.92, 0.96)); line(c, [(0, -520), (0, -580)], 26, G); ell(c, 0, -604, 38, 38, WHITE); c.new_path(); c.arc(0, -604, 38, 0, TAU); c.set_line_width(8); c.set_source_rgb(*GD); c.stroke(); an = -2.4 + 1.6 * flow + 0.06 * math.sin(t * 9); line(c, [(0, -604), (math.cos(an) * 26, -604 + math.sin(an) * 26)], 6, R_); c.restore()


# ------------------------------------------------------------------ refinery, road, house
def refinery(q, w, h):
    """Skyline, drawn once: columns, tanks, spheres, pipe racks and lights."""
    R = random.Random(9); M = (0.42, 0.42, 0.58)
    for k in range(9):
        x = 60 + k * (w - 120) / 8; hh = (h * 0.30, h * 0.62, h * 0.44, h * 0.90, h * 0.36, h * 0.70, h * 0.52, h * 0.80, h * 0.34)[k]; ww = 46 + 22 * (k % 3); cc = mix(M, (0.62, 0.52, 0.62), R.random() * 0.6)
        rr(q, x - ww / 2, h - hh, ww, hh, ww * 0.45, mix(cc, INK, 0.22)); rr(q, x - ww / 2, h - hh, ww * 0.62, hh, ww * 0.34, cc); [rect(q, x - ww * 0.62, h - hh + 40 + j * 74, ww * 1.24, 9, mix(cc, WHITE, 0.24)) for j in range(int(hh / 74))]; [ell(q, x - ww * 0.62, h - hh + 36 + j * 74, 7, 7, (1.0, 0.92, 0.62)) for j in range(int(hh / 74))]
    for k in range(4): x = 130 + k * w / 4; ell(q, x, h - 92, 84, 84, mix(M, WHITE, 0.32)); ell(q, x + 14, h - 80, 70, 70, mix(M, WHITE, 0.10)); [line(q, [(x + dx, h - 40), (x + dx * 1.3, h)], 9, mix(M, INK, 0.2)) for dx in (-52, 0, 52)]
    for j in range(3): rect(q, 0, h - 210 - j * 40, w, 12, mix(M, WHITE, 0.14 + 0.1 * j))
    for k in range(int(w / 120)): rect(q, 30 + k * 120, h - 300, 10, 300, mix(M, INK, 0.2))


def flare(c, x, y, s, t):
    rect(c, x - 9 * s, y, 18 * s, 700 * s, (0.40, 0.38, 0.50)); glow(c, x, y - 60 * s, 210 * s, (1.0, 0.62, 0.20), 0.55)
    for col, k in (((1.0, 0.46, 0.12), 1.0), ((1.0, 0.80, 0.30), 0.62), ((1.0, 0.97, 0.80), 0.30)): f = 1 + 0.12 * math.sin(t * 19 + k * 5); blob(c, [(x - 30 * s * k, y - 6 * s), (x - 36 * s * k + 10 * math.sin(t * 9), y - 70 * s * k), (x + 12 * s * math.sin(t * 7), y - 170 * s * k * f), (x + 40 * s * k + 10 * math.sin(t * 8), y - 76 * s * k), (x + 28 * s * k, y - 6 * s)], col)


def roller(c, x, y, s, t, roll=1.0, col=(0.98, 0.76, 0.16)):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 4, 330, 20, (0, 0, 0), 0.22)
    rr(c, -230, -220, 440, 110, 24, mix(col, INK, 0.12)); rr(c, -230, -220, 440, 44, 22, mix(col, WHITE, 0.2)); rect(c, -110, -470, 14, 260, INK, 0.85); rect(c, 118, -470, 14, 260, INK, 0.85); rr(c, -150, -500, 330, 40, 14, col); guy(c, 10, -86, 0.72, t, face=1, armF=1.2, elbF=0.3, armB=0.6, mood="happy", sit=1.0, scarf=False); rr(c, -230, -200, 440, 100, 20, col); line(c, [(150, -230), (110, -300)], 12, INK)
    for wx, r in ((-190, 104), (200, 104)): ell(c, wx, -r, r, r, (0.30, 0.32, 0.38)); ell(c, wx, -r, r * 0.84, r * 0.84, (0.62, 0.65, 0.72)); [line(c, [(wx, -r), (wx + math.cos(t * 2.4 * roll + k * TAU / 6) * r * 0.78, -r + math.sin(t * 2.4 * roll + k * TAU / 6) * r * 0.78)], 11, (0.44, 0.47, 0.55)) for k in range(6)]; ell(c, wx, -r, 18, 18, (0.24, 0.25, 0.30))
    c.restore()


def bicycle(c, x, y, s, t, v=1.0):
    """Red Cap riding: wheels on y."""
    c.save(); c.translate(x, y); c.scale(s, s); a = t * 6.2 * v; r = 104; BW, FW, BB = (-170, -r), (190, -r), (-10, -r + 6); ell(c, 10, 4, 330, 16, (0, 0, 0), 0.2)
    for wx, wy in (BW, FW): c.new_path(); c.arc(wx, wy, r, 0, TAU); c.set_line_width(15); c.set_source_rgb(0.14, 0.14, 0.18); c.stroke(); [line(c, [(wx, wy), (wx + math.cos(a + k * TAU / 9) * r, wy + math.sin(a + k * TAU / 9) * r)], 3, (0.80, 0.82, 0.86)) for k in range(9)]; ell(c, wx, wy, 11, 11, (0.5, 0.52, 0.6))
    seat, head = (-84, -290), (148, -310); FR = (0.96, 0.78, 0.18)
    for a_, b_ in ((BW, BB), (BW, seat), (BB, seat), (BB, (140, -270)), (seat, (140, -280)), (FW, head)): line(c, [a_, b_], 16, FR)
    line(c, [head, (120, -346), (176, -352)], 12, (0.2, 0.2, 0.25)); rr(c, seat[0] - 50, seat[1] - 22, 92, 24, 12, (0.2, 0.2, 0.25))
    def leg(an, col):
        px, py = BB[0] + math.cos(an) * 48, BB[1] + math.sin(an) * 48; hx, hy = -66, -312; mx, my = (hx + px) / 2 + 62, (hy + py) / 2 - 26; line(c, [(hx, hy), (mx, my), (px, py - 12)], 40, col); rr(c, px - 26, py - 22, 72, 26, 12, BOOT); line(c, [BB, (px, py)], 9, (0.5, 0.52, 0.6)); line(c, [(px - 22, py + 4), (px + 24, py + 4)], 9, (0.3, 0.3, 0.36))
    leg(a + math.pi, mix(PANT, INK, 0.2)); c.save(); c.translate(-40, -150); guyup(c, t); c.restore(); leg(a, PANT); ell(c, *BB, 22, 22, (0.5, 0.52, 0.6)); c.restore()


def guyup(c, t, lean=0.36, mood="happy"):
    """Upper half of Red Cap only (for the bike): clip away the legs."""
    c.save(); c.new_path(); c.rectangle(-300, -520, 760, 392); c.clip(); guy(c, 0, 0, 0.94, t, face=1, lean=lean, armF=1.05, elbF=0.30, armB=1.0, elbB=0.30, mood=mood); c.restore()


def lngship(c, x, y, s, t):
    """LNG carrier with spherical tanks."""
    c.save(); c.translate(x, y + 5 * math.sin(t * 1.1)); c.scale(s, s); [ell(c, -330 + k * 190, -118, 92, 92, mix((0.95, 0.86, 0.66), INK, 0.12)) or ell(c, -342 + k * 190, -130, 76, 74, (0.98, 0.92, 0.76)) for k in range(4)]
    poly(c, [(-520, -110), (560, -110), (500, 20), (-450, 20)], (0.16, 0.30, 0.48)); poly(c, [(-520, -110), (560, -110), (552, -88), (-510, -88)], (0.88, 0.30, 0.24)); rr(c, 372, -290, 130, 184, 8, WHITE); [rect(c, 388, -268 + k * 44, 98, 16, (0.34, 0.52, 0.68)) for k in range(3)]; rr(c, 410, -350, 40, 66, 6, (0.88, 0.30, 0.24)); c.restore()


def cottage(c, x, y, s, t, lit=1.0, cut=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -300, -330, 600, 330, (0.96, 0.88, 0.74)); rect(c, 180, -330, 120, 330, (0.86, 0.76, 0.62)); poly(c, [(-360, -320), (0, -590), (360, -320)], (0.76, 0.30, 0.26)); poly(c, [(-360, -320), (0, -590), (40, -560), (-270, -320)], (0.88, 0.42, 0.34)); rect(c, 150, -590, 70, 150, (0.60, 0.34, 0.30))
    for k in range(3): q = (t * 0.35 + k / 3) % 1; ell(c, 186 + 40 * q, -610 - 130 * q, 20 + 34 * q, 18 + 26 * q, WHITE, 0.5 * (1 - q))
    for wx in (-190, 90): rr(c, wx - 66, -262, 132, 118, 10, mix((0.36, 0.46, 0.58), (1.0, 0.88, 0.46), lit)); line(c, [(wx, -262), (wx, -144)], 8, WHITE); line(c, [(wx - 66, -203), (wx + 66, -203)], 8, WHITE)
    rr(c, -92, -180, 104, 180, 12, (0.30, 0.46, 0.52)); ell(c, -6, -88, 8, 8, GOLD); c.restore()


def gasflame(c, x, y, s, t, n=9, w=190, a=1.0):
    """Blue ring flame on a hob."""
    glow(c, x, y - 30 * s, 210 * s, (0.30, 0.60, 1.0), 0.45 * a)
    for k in range(n):
        fx = x + (k - (n - 1) / 2) * w * s / (n - 1) * 1.0; h_ = (62 + 12 * math.sin(t * 13 + k * 1.9)) * s
        for col, q in (((0.16, 0.42, 0.98), 1.0), ((0.44, 0.78, 1.0), 0.62), ((0.92, 0.98, 1.0), 0.28)): blob(c, [(fx - 12 * s * q, y), (fx - 13 * s * q, y - h_ * 0.42 * q), (fx, y - h_ * q), (fx + 13 * s * q, y - h_ * 0.42 * q), (fx + 12 * s * q, y)], col, a)


# ------------------------------------------------------------------ the swamp and the power line
def scaletree(q, x, y, h, seed=1, col=(0.36, 0.46, 0.34)):
    """Lepidodendron: a bare, scaly trunk with a small forked crown. 300 million year old coal forest."""
    R = random.Random(seed); w = h * 0.045; taper(q, x, y, x + R.uniform(-14, 14), y - h * 0.80, w, w * 0.62, col); taper(q, x, y, x, y - h * 0.10, w * 1.7, w, col)
    for k in range(int(h / 22)):
        yy = y - k * 22; ww = w * lerp(1, 0.62, k * 22 / (h * 0.8)) if k * 22 < h * 0.8 else 0
        if ww: [poly(q, [(x + dx * ww * 0.9, yy - 8), (x + dx * ww * 0.9 + 6, yy), (x + dx * ww * 0.9, yy + 8), (x + dx * ww * 0.9 - 6, yy)], mix(col, INK, 0.36), 0.8) for dx in ((-0.6, 0.0, 0.6) if k % 2 else (-0.3, 0.3))]
    def fork(x0, y0, an, L_, d_):
        x1, y1 = x0 + math.cos(an) * L_, y0 + math.sin(an) * L_; taper(q, x0, y0, x1, y1, 5 + d_ * 3.2, 4 + d_ * 2.4, col)
        if d_ == 0:
            for j in range(11): a2 = an + R.uniform(-1.3, 1.3); line(q, [(x1, y1), (x1 + math.cos(a2) * h * 0.075, y1 + math.sin(a2) * h * 0.075 + 8)], 6, mix((0.34, 0.60, 0.30), (0.20, 0.44, 0.28), R.random()))
            return
        fork(x1, y1, an - R.uniform(0.28, 0.5), L_ * 0.78, d_ - 1); fork(x1, y1, an + R.uniform(0.28, 0.5), L_ * 0.78, d_ - 1)
    fork(x, y - h * 0.78, -math.pi / 2, h * 0.10, 3)


def bigfly(c, x, y, s, t, face=1):
    """Griffinfly, the giant dragonfly relative of the coal swamps."""
    c.save(); c.translate(x, y); c.scale(s * face, s); f = math.sin(t * 40) * 0.35
    for sx, rot in ((-1, -0.25), (1, 0.18)):
        for sy in (-1, 1): c.save(); c.translate(sx * 12, 0); c.rotate(rot * 0.4 + sy * (0.5 + f) * sx); blob(c, [(0, -8), (sx * 90, -26), (sx * 210, -10), (sx * 214, 10), (sx * 90, 18), (0, 8)], (0.86, 0.96, 1.0), 0.55); c.restore()
    taper(c, 30, 0, -190, 14, 15, 7, (0.22, 0.42, 0.36)); [line(c, [(-20 - k * 28, -12 + k * 2), (-20 - k * 28, 14)], 5, (0.12, 0.26, 0.22)) for k in range(6)]; ell(c, 40, -2, 24, 20, (0.30, 0.54, 0.44)); ell(c, 54, -8, 13, 13, (0.80, 0.24, 0.20)); c.restore()


def coaltower(c, x, y, s, t):
    """Power station cooling tower, breathing out steam."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(6): q = (t * 0.22 + k / 6) % 1; ell(c, 30 * math.sin(k * 2 + t * 0.6) + 120 * q, -640 - 330 * q, 90 + 130 * q, 70 + 90 * q, WHITE, 0.62 * (1 - q))
    L = [(-230, 0), (-170, -220), (-138, -400), (-150, -600)]; blob_ = L + [(150, -600), (138, -400), (170, -220), (230, 0)]; spath(c, L, False); c.line_to(150, -600); c.curve_to(136, -470, 130, -380, 170, -220); c.curve_to(190, -140, 210, -70, 230, 0); c.close_path(); g = cairo.LinearGradient(-230, 0, 230, 0); g.add_color_stop_rgb(0, 0.90, 0.88, 0.88); g.add_color_stop_rgb(0.45, 0.78, 0.76, 0.80); g.add_color_stop_rgb(1, 0.50, 0.48, 0.58); c.set_source(g); c.fill()
    ell(c, 0, -600, 150, 22, (0.40, 0.38, 0.46)); [line(c, [(-224 + k * 50, -4), (-200 + k * 50, -50)], 8, (0.42, 0.40, 0.48)) for k in range(9)]; c.restore()


def pylon(c, x, y, s, col=(0.34, 0.36, 0.46)):
    c.save(); c.translate(x, y); c.scale(s, s); [line(c, [(sx * 80, 0), (sx * 24, -380), (sx * 14, -620)], 11, col) for sx in (-1, 1)]
    for k in range(6): f0, f1 = k / 6, (k + 1) / 6; w0, w1 = lerp(80, 20, f0), lerp(80, 20, f1); line(c, [(-w0, -560 * f0), (w1, -560 * f1)], 6, col); line(c, [(w0, -560 * f0), (-w1, -560 * f1)], 6, col)
    for yy, w in ((-440, 170), (-540, 130)): line(c, [(-w, yy), (0, yy - 40), (w, yy)], 9, col); line(c, [(-w, yy), (w, yy)], 9, col); [rect(c, sx * w - 5, yy, 10, 34, (0.70, 0.86, 0.94)) for sx in (-1, 1)]
    c.restore()


def handphone(c, x, y, s, t, screen=None, rot=0.0, charge=1.0):
    """Your phone, in your hand, showing whatever screen() paints into a 420 x 840 window."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); SK = SKIN; SKD = mix(SKIN, (0.80, 0.46, 0.34), 0.35)
    blob(c, [(-250, 250), (-300, 480), (-280, 900), (240, 940), (330, 520), (262, 260), (120, 420), (-120, 420)], SKD); blob(c, [(226, 60), (300, 120), (318, 280), (262, 420), (206, 380), (212, 180)], SK)
    rr(c, -232, -450, 464, 900, 62, (0.10, 0.11, 0.14)); rr(c, -238, -230, 10, 90, 5, (0.30, 0.31, 0.36)); c.save(); c.new_path(); R_ = 44; c.arc(210 - R_, -420 + R_, R_, -math.pi / 2, 0); c.arc(210 - R_, 420 - R_, R_, 0, math.pi / 2); c.arc(-210 + R_, 420 - R_, R_, math.pi / 2, math.pi); c.arc(-210 + R_, -420 + R_, R_, math.pi, 1.5 * math.pi); c.close_path(); c.clip()
    if screen: c.translate(-210, -420); screen(c)
    else: rect(c, -210, -420, 420, 840, (0.16, 0.24, 0.36))
    c.restore(); rr(c, -58, -436, 116, 20, 10, (0.10, 0.11, 0.14))
    for k in range(4): blob(c, [(-262 - 8 * (k % 2), 20 + k * 104), (-226, 0 + k * 104), (-166 + 10 * (k % 2), 24 + k * 104), (-160 + 10 * (k % 2), 74 + k * 104), (-222, 92 + k * 104), (-266, 80 + k * 104)], SK)
    c.restore()


def stopwatch(c, x, y, s, frac, t):
    c.save(); c.translate(x, y); c.scale(s, s); rr(c, -26, -196, 52, 50, 10, (0.72, 0.75, 0.82)); rr(c, -40, -210, 80, 24, 10, (0.86, 0.24, 0.20)); ell(c, 0, 0, 156, 156, (0.72, 0.75, 0.82)); ell(c, 0, 0, 132, 132, WHITE)
    if frac > 0: c.new_path(); c.move_to(0, 0); c.arc(0, 0, 118, -math.pi / 2, -math.pi / 2 + TAU * frac); c.close_path(); c.set_source_rgba(*RED, 0.28); c.fill()
    for k in range(10): an = -math.pi / 2 + k * TAU / 10; line(c, [(math.cos(an) * 104, math.sin(an) * 104), (math.cos(an) * 122, math.sin(an) * 122)], 9, INK)
    an = -math.pi / 2 + TAU * frac; line(c, [(0, 0), (math.cos(an) * 100, math.sin(an) * 100)], 11, RED); ell(c, 0, 0, 14, 14, INK); txt(c, "MIN", 0, 58, 30, (0.45, 0.46, 0.52)); c.restore()
