"""War machines and big props. Everything faces +x; y = waterline, ground or centre as noted."""
import people; globals().update({k: v for k, v in vars(people).items() if not k.startswith("__")})
GREY = (0.56, 0.61, 0.67); NAVYG = (0.44, 0.50, 0.57)
def vband(c, pts, top, bot, y0, y1): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.fill()
def wake(c, x0, x1, y, t, a=0.9, s=1.0):
    R = rnd(int(x0) % 97); n = int(abs(x1 - x0) / (34 * s)) + 2
    for k in range(n): x = lerp(x0, x1, k / (n - 1)); r = (15 + 9 * wig(t, 5, k * 1.9)) * s; ell(c, x, y + 4 * s * wig(t, 3, k), r * 1.7, r * 0.62, WHITE, a * 0.75)
def warship(c, x, y, s, t, k="US", face=1, num=None, col=GREY, tilt=0.0, light=0.0, lit=0.0, fire_=0.0, coast=False, wk=1.0, ph=0.0, flagw=74):
    """destroyer, about 860 long at s = 1; y = waterline"""
    col = (0.94, 0.95, 0.97) if coast else col; dk = mix(col, INK, 0.30); lt_ = mix(col, WHITE, 0.30); c.save(); c.translate(x, y + 5 * s * wig(t, 1.7, ph)); c.scale(s * face, s); c.rotate(tilt + 0.012 * wig(t, 1.3, ph))
    vband(c, [(-430, -78), (-300, -84), (250, -92), (452, -128), (384, 34), (-404, 34)], lt_, dk, -128, 34); poly(c, [(-430, -78), (-300, -84), (250, -92), (452, -128), (448, -116), (250, -80), (-300, -72), (-428, -66)], WHITE, 0.40); poly(c, [(-408, 14), (390, 14), (380, 44), (-400, 44)], (0.62, 0.16, 0.16))
    if coast: poly(c, [(170, -88), (226, -92), (180, 14), (124, 14)], (0.10, 0.30, 0.72)); poly(c, [(240, -94), (262, -96), (216, 14), (194, 14)], (0.84, 0.14, 0.16))
    vband(c, [(-250, -80), (-250, -132), (-120, -138), (-120, -84)], mix(col, WHITE, 0.1), mix(col, INK, 0.12), -138, -80); vband(c, [(-96, -84), (-86, -176), (96, -186), (132, -90)], lt_, mix(col, INK, 0.10), -186, -84); vband(c, [(-40, -176), (-30, -236), (64, -240), (86, -184)], lt_, mix(col, INK, 0.06), -240, -176)
    for i in range(6): rr(c, -22 + 17 * i, -224, 12, 18, 3, mix((0.10, 0.14, 0.22), (1.0, 0.86, 0.45), lit))
    [rr(c, -70 + 28 * i, -156, 16, 12, 3, mix((0.14, 0.18, 0.26), (1.0, 0.86, 0.45), lit * (i % 3 > 0))) for i in range(6)]
    poly(c, [(-196, -132), (-188, -190), (-134, -190), (-128, -136)], dk); rect(c, -190, -196, 60, 12, INK); line(c, [(8, -238), (14, -350)], 11, dk); line(c, [(-26, -300), (52, -304)], 7, dk); c.save(); c.translate(12, -318); c.scale(math.cos(t * 2.4 + ph), 1); rr(c, -36, -12, 72, 20, 6, mix(col, WHITE, 0.2)); c.restore(); ell(c, 14, -356, 7, 7, (1, 0.25, 0.2), 0.5 + 0.5 * wig(t, 6, ph))
    ell(c, 208, -104, 40, 26, mix(col, WHITE, 0.12)); rect(c, 168, -106, 80, 16, mix(col, INK, 0.05)); line(c, [(232, -118), (334, -138)], 11, dk); [rr(c, 120 + 0 * i, -98, 34, 8, 3, dk) for i in range(1)]
    if num: txt(c, num, 300, -62, 44, WHITE if not coast else (0.12, 0.18, 0.32), a=0.9) if face > 0 else (c.save(), c.translate(300, -62), c.scale(-1, 1), txt(c, num, 0, 0, 44, WHITE if not coast else (0.12, 0.18, 0.32), a=0.9), c.restore())
    line(c, [(-404, -78), (-404, -176)], 6, dk)
    if fire_ > 0: glow(c, 344, -140, 120 * fire_, (1, 0.8, 0.4), 0.9); ell(c, 350, -141, 36 * fire_, 22 * fire_, (1, 0.95, 0.7))
    if light > 0:
        g = cairo.LinearGradient(100, 0, 1050, 0); g.add_color_stop_rgba(0, 1, 0.97, 0.80, 0.55 * light); g.add_color_stop_rgba(1, 1, 0.97, 0.80, 0); poly_ = [(92, -214), (1050, -330 + 60 * wig(t, 0.9, ph)), (1050, -20 + 60 * wig(t, 0.9, ph))]; c.new_path(); c.move_to(*poly_[0]); c.line_to(*poly_[1]); c.line_to(*poly_[2]); c.close_path(); c.set_source(g); c.fill(); ell(c, 92, -212, 15, 15, (1, 0.97, 0.82))
    c.restore()
    if k: flag(c, k, x - (404 - (0.5 * flagw + 4) * (1 if face > 0 else 1)) * s * face, y - 152 * s + 5 * s * wig(t, 1.7, ph), flagw * s, t, 1.0, ph)
    if wk: wake(c, x - 440 * s, x + 400 * s, y + 38 * s, t, wk, s)
def jet(c, x, y, s, t, face=1, rot=0.0, col=(0.58, 0.63, 0.70), burn=1.0, k=None, gear=0.0, ph=0.0, stealth=False):
    """fighter from the side, 420 long, centre"""
    if stealth: col = (0.20, 0.22, 0.28)
    dk = mix(col, INK, 0.30); lt_ = mix(col, WHITE, 0.28); c.save(); at(c, x, y, s); c.scale(face, 1); c.rotate(rot)
    if burn > 0: L_ = (90 + 40 * wig(t, 31, ph)) * burn; poly(c, [(-196, -14), (-196 - L_, 2), (-196, 16)], (1.0, 0.55, 0.15), 0.9); poly(c, [(-196, -7), (-196 - L_ * 0.55, 2), (-196, 10)], (1.0, 0.95, 0.70)); glow(c, -214, 2, 80 * burn, (1, 0.6, 0.2), 0.6)
    poly(c, [(-172, -16), (-214, -108), (-160, -108), (-92, -22)], dk); poly(c, [(-60, 4), (-190, 58), (-128, 58), (66, 10)], dk)
    vband(c, [(218, 6), (130, -20), (60, -34), (-120, -30), (-200, -18), (-200, 20), (-60, 28), (110, 22)], lt_, dk, -34, 28); blob(c, [(128, -18), (92, -50), (40, -54), (8, -34), (66, -28)], (0.22, 0.42, 0.58)); scurve(c, [(108, -30), (84, -44), (44, -46)], 5, (0.75, 0.92, 1.0), 0.9)
    if gear: [line(c, [(X, 20), (X, 62)], 7, dk) or ell(c, X, 66, 13, 13, INK) for X in (-80, 96)]
    if not stealth: line(c, [(-70, 40), (30, 34)], 10, WHITE); poly(c, [(30, 28), (52, 34), (30, 40)], RED); star5(c, -112, -4, 13, WHITE)
    c.restore()
    if k: flag(c, k, x - 176 * s * face, y - 66 * s, 34 * s, t, 0) if not rot else None
def bomber(c, x, y, s, t, rot=0.0, col=(0.16, 0.18, 0.23), a=1.0):
    """flying wing seen from below, 700 wide"""
    c.save(); at(c, x, y, s, rot); poly(c, [(0, -120), (350, 90), (300, 120), (226, 72), (150, 122), (76, 74), (0, 124), (-76, 74), (-150, 122), (-226, 72), (-300, 120), (-350, 90)], col, a); poly(c, [(0, -120), (350, 90), (336, 98), (0, -98), (-336, 98), (-350, 90)], mix(col, WHITE, 0.22), a); blob(c, [(0, -98), (44, -30), (34, 60), (0, 84), (-34, 60), (-44, -30)], mix(col, WHITE, 0.09), a); [rr(c, sx * 70 - 16, -14, 32, 60, 10, mix(col, INK, 0.4), a) for sx in (-1, 1)]; poly(c, [(-22, -66), (22, -66), (14, -52), (-14, -52)], (0.30, 0.46, 0.60), a); c.restore()
def deckjet(c, x, y, s, col=(0.60, 0.65, 0.72)): c.save(); at(c, x, y, s); poly(c, [(-60, -14), (-74, -44), (-54, -44), (-34, -18)], mix(col, INK, 0.25)); blob(c, [(74, -6), (40, -18), (-40, -20), (-66, -12), (-60, 2), (40, 4)], col); blob(c, [(44, -16), (28, -30), (6, -30), (-4, -18)], (0.24, 0.42, 0.58)); [line(c, [(X, 2), (X, 12)], 4, INK) for X in (-30, 34)]; c.restore()
def carrier(c, x, y, s, t, k="US", face=1, tilt=0.0, wk=1.0, ph=0.0, launch=None, crew=0):
    """aircraft carrier, 1300 long; launch 0..1 sends a jet off the bow"""
    col = (0.46, 0.51, 0.58); dk = mix(col, INK, 0.36); lt_ = mix(col, WHITE, 0.30); c.save(); c.translate(x, y + 4 * s * wig(t, 1.2, ph)); c.scale(s * face, s); c.rotate(tilt)
    vband(c, [(-640, -128), (660, -128), (560, 40), (-600, 40)], mix(col, WHITE, 0.10), dk, -128, 40); vband(c, [(-676, -168), (716, -168), (640, -122), (-650, -122)], lt_, col, -168, -122); rect(c, -676, -172, 1392, 9, (0.22, 0.25, 0.30)); [rr(c, -560 + 150 * i, -110, 104, 52, 8, mix(dk, INK, 0.35)) for i in range(7)]; poly(c, [(-600, 18), (572, 18), (556, 48), (-592, 48)], (0.62, 0.16, 0.16)); [line(c, [(-620 + 110 * i, -170), (-570 + 110 * i, -170)], 7, WHITE, 0.8) for i in range(11)]
    vband(c, [(120, -170), (136, -300), (300, -300), (318, -170)], lt_, mix(col, INK, 0.05), -300, -170); vband(c, [(156, -300), (166, -356), (268, -356), (280, -300)], lt_, col, -356, -300); [rr(c, 172 + 18 * i, -342, 12, 18, 3, (0.12, 0.18, 0.28)) for i in range(5)]; line(c, [(220, -356), (224, -470)], 12, dk); line(c, [(180, -420), (266, -424)], 8, dk); c.save(); c.translate(222, -440); c.scale(math.cos(t * 2 + ph), 1); rr(c, -44, -14, 88, 24, 8, lt_); c.restore(); ell(c, 224, -476, 8, 8, (1, 0.25, 0.2), 0.5 + 0.5 * wig(t, 6)); txt(c, "78", 228, -238, 62, WHITE) if face > 0 else None
    [deckjet(c, X, -184, 0.86) for X in (-596, -474, -352, -230, -108, 392)]
    c.restore()
    if launch is not None: u = launch; jet(c, x + face * s * lerp(400, 1500, u ** 1.5), y - s * (208 + 420 * max(0, u - 0.25) ** 1.4), s * 0.52, t, face, -0.30 * min(1, u * 1.6))
    if k: flag(c, k, x + face * s * 60, y - s * 372, 130 * s, t, 1.0, ph); line(c, [(x + face * s * 128, y - s * 300), (x + face * s * 128, y - s * 420)], 6 * s, dk)
    if wk: wake(c, x - 640 * s, x + 600 * s, y + 42 * s, t, wk, s * 1.2)
def sub(c, x, y, s, t, face=1, col=(0.17, 0.22, 0.30), rim=(0.45, 0.70, 0.85), k=None, ph=0.0, rot=0.0, eye=False):
    """submarine, 860 long, centre"""
    dk = mix(col, INK, 0.35); c.save(); at(c, x, y + 5 * s * wig(t, 0.9, ph), s, 0); c.scale(face, 1); c.rotate(rot)
    vband(c, [(-90, -86), (-72, -196), (62, -200), (110, -84)], mix(col, WHITE, 0.14), col, -200, -84); line(c, [(-8, -198), (-8, -256)], 9, dk); line(c, [(24, -198), (24, -232)], 9, dk); poly(c, [(-40, -150), (-120, -130), (-116, -120), (40, -138)], dk)
    g = cairo.LinearGradient(0, -92, 0, 92); g.add_color_stop_rgb(0, *mix(col, WHITE, 0.26)); g.add_color_stop_rgb(0.4, *col); g.add_color_stop_rgb(1, *dk); spath(c, [(430, -4), (398, -62), (300, -88), (0, -92), (-260, -80), (-400, -20), (-424, 0), (-400, 20), (-260, 78), (0, 90), (300, 86), (398, 58)]); c.set_source(g); c.fill(); scurve(c, [(396, -56), (300, -82), (0, -86), (-250, -76)], 5, rim, 0.55); poly(c, [(-372, -20), (-440, -112), (-396, -112), (-320, -34)], dk); poly(c, [(-372, 20), (-440, 104), (-396, 104), (-320, 34)], dk)
    [ell(c, -100 + 74 * i, -66, 13, 5, dk) for i in range(6)]; a = t * 9; [ell(c, -444, 44 * math.cos(a + i * TAU / 3), 11, 30 * abs(math.sin(a + i * TAU / 3)) + 6, (0.72, 0.60, 0.30)) for i in range(3)]
    if eye: ell(c, 330, -16, 20, 20, (1, 0.95, 0.6)); glow(c, 330, -16, 130, (1, 0.95, 0.6), 0.6)
    c.restore()
    if k: flag(c, k, x + 26 * s * face, y - 136 * s, 60 * s, t, 0)
def missile(c, x, y, s, rot, t, col=(0.90, 0.92, 0.95), band=RED, L=300, burn=1.0, ph=0.0, trail=0):
    """points along +x before rotation; centre"""
    c.save(); at(c, x, y, s, rot)
    if trail: [ell(c, -L / 2 - 40 - 46 * i, 6 * wig(t, 7, i), 26 + 9 * i, 22 + 8 * i, WHITE, 0.5 * (1 - i / trail)) for i in range(trail)]
    if burn > 0: f = (130 + 46 * wig(t, 37, ph)) * burn; glow(c, -L / 2 - 30, 0, 150 * burn, (1, 0.6, 0.2), 0.7); poly(c, [(-L / 2, -22), (-L / 2 - f, 0), (-L / 2, 22)], (1.0, 0.52, 0.12)); poly(c, [(-L / 2, -12), (-L / 2 - f * 0.55, 0), (-L / 2, 12)], (1, 0.95, 0.70))
    dk = mix(col, INK, 0.30); [poly(c, [(-L / 2 + 6, f * 20), (-L / 2 - 18, f * 66), (-L / 2 + 34, f * 58), (-L / 2 + 74, f * 22)], dk if f > 0 else mix(col, INK, 0.12)) for f in (-1, 1)]
    vband(c, [(-L / 2, -26), (L / 2 - 60, -26), (L / 2 - 60, 26), (-L / 2, 26)], mix(col, WHITE, 0.3), dk, -26, 26); spath(c, [(L / 2 - 62, -26), (L / 2 - 20, -17), (L / 2 + 14, 0), (L / 2 - 20, 17), (L / 2 - 62, 26)]); c.set_source_rgb(*band); c.fill(); rect(c, L / 2 - 100, -26, 18, 52, band); rect(c, -L / 2 + 6, -26, 14, 52, dk); c.restore()
def launcher(c, x, y, s, t, k="US", face=1, up_=0.0, n=3, col=None, big_=False, fire_=0.0, roll=0.0):
    """missile truck; y = road; up_ 0..1 raises the tubes"""
    col = col or CAMO.get(k, GREY); dk = mix(col, INK, 0.30); lt_ = mix(col, WHITE, 0.20); c.save(); c.translate(x, y + 2 * wig(t, 21) * min(1, abs(roll))); c.scale(s * face, s); ell(c, 0, 6, 470, 22, INK, 0.25)
    rr(c, -400, -128, 780, 56, 12, dk); vband(c, [(196, -120), (206, -300), (330, -300), (392, -214), (396, -90), (196, -90)], lt_, col, -300, -90); poly(c, [(254, -280), (322, -280), (364, -216), (254, -216)], (0.36, 0.58, 0.70)); rr(c, 372, -150, 30, 26, 8, (1, 0.94, 0.66)); [ell(c, X, Y, 30, 18, mix(col, INK, 0.22), 0.6) for X, Y in ((226, -180), (300, -140), (-360, -100))]
    c.save(); c.translate(-392 if big_ else -330, -140); c.rotate(-1.18 * up_ if not big_ else -1.45 * up_); W1 = 520 if big_ else 470
    if big_: vband(c, [(0, -130), (W1, -130), (W1 + 56, -74), (W1, -18), (0, -18)], lt_, dk, -130, -18); [rect(c, 60 + 150 * i, -130, 20, 112, dk) for i in range(4)]; poly(c, [(W1, -130), (W1 + 56, -74), (W1, -18)], mix(col, INK, 0.12))
    else:
        for j in range(2):
            for i in range(1): vband(c, [(0, -72 - 62 * j), (W1, -72 - 62 * j), (W1, -14 - 62 * j), (0, -14 - 62 * j)], lt_, dk, -72 - 62 * j, -14 - 62 * j); [rect(c, 40 + 120 * q, -72 - 62 * j, 14, 58, dk) for q in range(4)]; ell(c, W1, -43 - 62 * j, 13, 27, (0.16, 0.16, 0.20)); ell(c, W1 + 3, -43 - 62 * j, 8, 18, RED)
        if fire_ > 0: glow(c, W1 + 50, -70, 240 * fire_, (1, 0.8, 0.4), 0.9)
    c.restore(); line(c, [(-60, -128), (-330 + math.cos(1.18 * up_) * 260, -150 - math.sin(1.18 * up_) * 250)], 16, (0.66, 0.68, 0.72)) if up_ > 0.05 else None
    for X in (-330, -206, -60, 250, 344 if big_ else 250): ell(c, X, -48, 52, 52, (0.13, 0.13, 0.16)); ell(c, X, -48, 26, 26, mix(col, WHITE, 0.10)); [line(c, [(X, -48), (X + 22 * math.cos(t * 5 * roll + i * TAU / 5), -48 + 22 * math.sin(t * 5 * roll + i * TAU / 5))], 5, dk) for i in range(5)]
    c.restore()
    if k in ("US", "CN", "RU", "TW", "KP", "KR", "GB", "FI"): flag(c, k, x + 230 * s * face, y - 186 * s + 40 * s, 56 * s, t, 0)
def tank(c, x, y, s, t, k="RU", face=1, roll=1.0, aim=0.0, fire_=0.0, col=None, snow_=False):
    col = col or CAMO.get(k, GREY); dk = mix(col, INK, 0.32); lt_ = mix(col, WHITE, 0.20); c.save(); c.translate(x, y + 2 * wig(t, 23) * min(1, abs(roll))); c.scale(s * face, s); ell(c, 0, 4, 340, 20, INK, 0.25)
    rr(c, -300, -104, 600, 100, 50, (0.16, 0.16, 0.18)); [ell(c, -240 + 80 * i, -52, 34, 34, mix(col, INK, 0.18)) or ell(c, -240 + 80 * i, -52, 13, 13, dk) for i in range(7)]; [line(c, [(X, -106), (X + 14, -106)], 9, (0.30, 0.30, 0.33)) for X in range(-270 + int(t * 90 * roll) % 36, 270, 36)]
    vband(c, [(-316, -100), (-300, -168), (230, -172), (322, -110), (310, -92), (-310, -92)], lt_, dk, -172, -92); vband(c, [(-150, -168), (-126, -262), (70, -270), (136, -214), (130, -168)], lt_, col, -270, -168); [ell(c, X, Y, 34, 18, mix(col, INK, 0.22), 0.6) for X, Y in ((-60, -216), (40, -190), (-200, -134), (160, -138))]
    c.save(); c.translate(116, -220); c.rotate(-aim); r_ = -26 * fire_; rr(c, r_, -13, 280, 26, 8, dk); rr(c, 250 + r_, -18, 46, 36, 8, dk)
    if fire_ > 0: glow(c, 330, 0, 190 * fire_, (1, 0.8, 0.4), 0.95); ell(c, 336, 0, 56 * fire_, 32 * fire_, (1, 0.95, 0.7))
    c.restore(); rr(c, -60, -292, 84, 28, 10, dk)
    if snow_: [ell(c, X, -270 + abs(X) * 0.03, 30, 11, WHITE) for X in (-100, -40, 30)]; [ell(c, X, -172, 40, 12, WHITE) for X in (-260, -200, 180)]
    c.restore(); flag(c, k, x - 30 * s * face, y - 218 * s, 64 * s, t, 0) if k else None
def quad(c, x, y, s, t, ph=0.0, ai=0.0, col=(0.24, 0.26, 0.32), look=0.0, bomb=False, a=1.0, tilt=0.0):
    """small drone from the side, 300 wide, centre"""
    c.save(); at(c, x + 5 * wig(t, 2.3, ph), y + 9 * wig(t, 3.1, ph), s, 0.05 * wig(t, 2.0, ph) + tilt)
    [line(c, [(0, -8), (sx * 128, -36)], 15, mix(col, INK, 0.1)) for sx in (-1, 1)]
    for sx in (-1, 1): rr(c, sx * 128 - 13, -62, 26, 40, 8, col); ell(c, sx * 128, -66, 92, 9 + 3 * wig(t, 60, sx), (0.80, 0.86, 0.94), 0.55); ell(c, sx * 128, -66, 92 * abs(wig(t, 47, sx)), 5, WHITE, 0.8); ell(c, sx * 128, -20, 7, 7, (0.2, 1, 0.4) if sx > 0 else (1, 0.2, 0.2), 0.5 + 0.5 * wig(t, 9, sx))
    rr(c, -62, -38, 124, 58, 24, col); rr(c, -54, -34, 108, 18, 9, mix(col, WHITE, 0.22)); ell(c, 0, 26, 30, 28, mix(col, INK, 0.3)); e_ = mix((0.45, 0.80, 0.95), (1.0, 0.20, 0.16), ai); glow(c, 9 * look, 28, 74, e_, 0.55); ell(c, 9 * look, 28, 17, 17, e_); ell(c, 9 * look - 5, 22, 5, 5, WHITE); [line(c, [(sx * 34, 18), (sx * 50, 58)], 7, mix(col, INK, 0.2)) for sx in (-1, 1)]
    if bomb: blob(c, [(-13, 58), (13, 58), (15, 88), (0, 108), (-15, 88)], (0.40, 0.44, 0.30))
    c.restore()
def satellite(c, x, y, s, t, rot=0.0, dead=0.0, k=None):
    c.save(); at(c, x, y, s, rot); [line(c, [(0, 0), (sx * 90, 0)], 12, (0.6, 0.62, 0.68)) for sx in (-1, 1)]
    for sx in (-1, 1):
        rr(c, sx * 210 - 124, -58, 248, 116, 8, mix((0.16, 0.34, 0.74), INK, 0.45 * dead)); [line(c, [(sx * 210 - 124 + 41 * i, -56), (sx * 210 - 124 + 41 * i, 56)], 4, (0.66, 0.80, 0.98), 0.7) for i in range(1, 6)]; line(c, [(sx * 210 - 122, 0), (sx * 210 + 122, 0)], 4, (0.66, 0.80, 0.98), 0.7)
    vband(c, [(-62, -78), (62, -78), (62, 78), (-62, 78)], mix((1.0, 0.86, 0.42), INK, 0.4 * dead), mix((0.80, 0.54, 0.16), INK, 0.5 * dead), -78, 78); [line(c, [(-60, -40 + 38 * i), (60, -46 + 38 * i)], 3, WHITE, 0.35) for i in range(4)]; c.save(); c.translate(0, 96); ell(c, 0, 16, 52, 24, (0.90, 0.92, 0.96)); ell(c, 0, 20, 40, 16, (0.62, 0.66, 0.74)); line(c, [(0, 18), (0, 52)], 6, (0.6, 0.62, 0.68)); c.restore(); ell(c, 0, -92, 10, 10, (1, 0.2, 0.2) if dead > 0.3 else (0.3, 1, 0.5), 0.5 + 0.5 * wig(t, 8)); c.restore()
def hyper(c, x, y, s, rot, t, hot=1.0):
    """hypersonic glider: a dart in its own fire"""
    c.save(); at(c, x, y, s, rot); [ell(c, -170 - 74 * i, 7 * wig(t, 19, i), 100 - 9 * i, 36 - 3.4 * i, mix((1.0, 0.85, 0.5), (1.0, 0.35, 0.10), i / 8), 0.5 * hot * (1 - i / 9)) for i in range(9)]; glow(c, 80, 0, 260, (1.0, 0.6, 0.25), 0.7 * hot); scurve(c, [(-60, -76), (110, -50), (212, 0), (110, 50), (-60, 76)], 20, (1.0, 0.86, 0.55), 0.8 * hot); poly(c, [(190, 0), (-150, -58), (-116, 0), (-150, 58)], (0.26, 0.28, 0.35)); poly(c, [(190, 0), (-150, -58), (-116, 0)], (0.44, 0.48, 0.57)); poly(c, [(190, 0), (120, -12), (120, 12)], (1.0, 0.72, 0.35)); c.restore()
def mushroom(c, x, y, s, u, t, warm=1.0, a=1.0):
    """far, stylised cloud; y = ground, u 0..1 growth; warm 1 glowing -> 0 grey"""
    if u <= 0: return
    h = 620 * s * ease(u); r = 250 * s * ease(u); hot = mix((0.40, 0.36, 0.38), (1.0, 0.55, 0.22), warm); hi = mix((0.62, 0.58, 0.60), (1.0, 0.86, 0.52), warm); lo = mix((0.24, 0.21, 0.24), (0.66, 0.22, 0.14), warm)
    glow(c, x, y - h, r * 3.2, (1.0, 0.62, 0.28), 0.60 * warm * a); w = 84 * s * (0.5 + 0.5 * u)
    vband(c, [(x - w * 1.7, y), (x - w * 0.72, y - h * 0.45), (x - w * 0.9, y - h * 0.92), (x + w * 0.9, y - h * 0.92), (x + w * 0.72, y - h * 0.45), (x + w * 1.7, y)], hot, lo, y - h, y); R = rnd(6)
    for k in range(11): v = (k / 11 + t * 0.10) % 1; ell(c, x + w * (0.8 - 0.3 * math.sin(math.pi * v)) * math.sin(k * 2.4), y - h * 0.92 * v, w * 0.62, w * 0.40, mix(lo, hot, R.random()), 0.7 * a)
    for k in range(15): q = k / 14; X = x + (q - 0.5) * r * 3.0; ell(c, X, y - 10 * s, r * R.uniform(0.20, 0.36), r * R.uniform(0.10, 0.20), mix(lo, (0.5, 0.45, 0.42), 0.35), 0.9 * a)
    for k in range(17): an = k * TAU / 17; ell(c, x + math.cos(an) * r * 0.86, y - h + math.sin(an) * r * 0.36, r * 0.42, r * 0.34, mix(lo, hot, 0.5 + 0.5 * -math.sin(an)), a)
    for k in range(13): an = math.pi + k * math.pi / 12; ell(c, x + math.cos(an) * r * 0.70, y - h - r * 0.10 + math.sin(an) * r * 0.52, r * (0.36 + 0.05 * wig(t, 1.5, k)), r * 0.34, mix(hot, hi, 0.25 + 0.6 * abs(math.sin(an)) * R.uniform(0.6, 1)), a)
    ell(c, x, y - h + r * 0.30, r * 0.94, r * 0.15, lo, 0.85 * a)
def bird(c, x, y, s, t, face=1, fly=1.0, cap=False, wing=None, look=0.0, blink=True, tp=False, col=WHITE):
    """a small round sea bird; fly 0 = standing"""
    f = wig(t, 9.0) if wing is None else wing; dk = mix(col, (0.35, 0.45, 0.60), 0.35); c.save(); at(c, x, y - 6 * wig(t, 9) * fly * s, s); c.scale(face, 1)
    if fly < 0.5: [line(c, [(X, 50), (X, 92), (X + 16, 94)], 6, (0.98, 0.62, 0.16)) for X in (-14, 14)]
    poly(c, [(-62, -6), (-126, -22), (-120, 14), (-58, 24)], dk)
    if fly > 0.05: blob(c, [(-34, -14), (-54, -60 - 74 * f), (-28, -118 * f - 10), (22, -58 * f), (30, -10)], dk)
    ell(c, 0, 4, 72, 52, col); ell(c, 8, 24, 52, 28, WHITE); ell(c, 58, -30, 42, 40, col); poly(c, [(94, -38), (136, -22), (94, -14)], (0.98, 0.62, 0.16)); poly(c, [(94, -24), (124, -20), (94, -14)], (0.86, 0.46, 0.10))
    b_ = 0.12 if blink and t % 2.9 < 0.12 else 1; ell(c, 70 + 3 * look, -38, 8, 9.5 * b_, INK); ell(c, 73 + 3 * look, -42, 3, 3 * b_, WHITE); ell(c, 56, -18, 9, 6, (1, 0.55, 0.55), 0.6)
    if fly > 0.05: blob(c, [(-24, -8), (-70, -40 - 88 * f), (-52, -138 * f - 8), (14, -70 * f), (34, 0)], col); scurve(c, [(-58, -36 - 84 * f), (-42, -112 * f - 6)], 5, dk)
    elif wing is None: blob(c, [(-52, -14), (-8, -30), (34, -4), (4, 26), (-46, 18)], dk)
    else: blob(c, [(10, 6), (30, -26), (66, -84), (84, -78), (62, -20), (34, 16)], dk)
    if cap: c.new_path(); c.arc(56, -55, 41, math.pi * 1.02, TAU * 0.99); c.close_path(); c.set_source_rgb(*CAP); c.fill(); rr(c, 14, -65, 86, 13, 6, CAP2); rr(c, 76, -66, 46, 11, 5, CAP2)
    if tp: rr(c, 118, -40, 46, 42, 8, WHITE); ell(c, 118, -19, 9, 21, (0.86, 0.88, 0.92)); ell(c, 118, -19, 4, 9, (0.62, 0.52, 0.42)); scurve(c, [(160, -2), (166, 40 + 8 * wig(t, 5)), (150, 80), (164, 122 + 8 * wig(t, 5, 1))], 26, WHITE)
    c.restore()
def building(q, x, y, w, h, col, seed, lit=0.5, win=(1.0, 0.84, 0.48)):
    """x = left, y = ground"""
    q.save(); q.translate(x, y - h); R = rnd(seed); g = cairo.LinearGradient(0, 0, w, 0); g.add_color_stop_rgb(0, *mix(col, WHITE, 0.12)); g.add_color_stop_rgb(1, *mix(col, INK, 0.25)); q.new_path(); q.rectangle(0, 0, w, h); q.set_source(g); q.fill(); rect(q, 0, 0, w, 12, mix(col, WHITE, 0.25)); n = max(2, int(w / 44)); m = int((h - 30) / 50); ww = (w - 24) / n
    if seed % 3 == 0: rect(q, w * 0.42, -44, 8, 44, mix(col, INK, 0.2)); ell(q, w * 0.42 + 4, -46, 6, 6, (1, 0.3, 0.25))
    for i in range(n):
        for j in range(m): on = R.random() < lit; rect(q, 16 + i * ww, 30 + j * 50, ww - 13, 29, win if on else mix(col, INK, 0.42), 0.95 if on else 0.8)
    q.restore()
def skyline(c, name, y, t, col=(0.22, 0.28, 0.44), lit=0.5, seed=1, h=(180, 520), a=1.0, x0=-1500, x1=1500, dx=0.0):
    def f(q):
        R = rnd(seed); x = x0
        while x < x1: w = R.uniform(90, 190); building(q, x, y + 20, w, R.uniform(*h), mix(col, WHITE, R.uniform(0, 0.12)), int(R.uniform(1, 999)), lit); x += w + R.uniform(-6, 26)
    tile(f"sky{name}", x0, y - h[1] - 80, x1 - x0, h[1] + 130, f)(c, a, dx)
def console(c, x, y, w, h, t, col=(0.26, 0.32, 0.40), seed=1, leds=1.0):
    vband(c, [(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 + 26, y), (x - w / 2 - 26, y)], mix(col, WHITE, 0.16), mix(col, INK, 0.25), y - h, y); R = rnd(seed)
    for i in range(int(w / 44)):
        for j in range(int(h / 52)): X, Y = x - w / 2 + 30 + 44 * i, y - h + 30 + 50 * j; q = R.random(); (ell(c, X, Y, 9, 9, [(1, 0.3, 0.25), (0.3, 0.95, 0.5), (1, 0.8, 0.25)][int(q * 30) % 3], (0.35 + 0.65 * (wig(t, 2 + q * 5, q * 9) > 0)) * leds) if q < 0.6 else rr(c, X - 14, Y - 8, 28, 16, 4, mix(col, INK, 0.45)))
def screen(c, x, y, w, h, col=(0.03, 0.12, 0.12), rim=(0.18, 0.21, 0.27), gl=(0.2, 0.9, 0.6), a=0.25): glow(c, x, y, max(w, h) * 0.75, gl, a); rr(c, x - w / 2 - 16, y - h / 2 - 16, w + 32, h + 32, 26, rim); rr(c, x - w / 2, y - h / 2, w, h, 14, col)
def radar(c, x, y, r, t, dots=(), col=(0.25, 1.0, 0.55), sp=1.6, a=1.0):
    ell(c, x, y, r * 1.08, r * 1.08, (0.16, 0.19, 0.24)); ell(c, x, y, r, r, (0.02, 0.13, 0.09)); [c.new_path() or c.arc(x, y, r * q, 0, TAU) or c.set_line_width(3) or c.set_source_rgba(*col, 0.40) or c.stroke() for q in (0.33, 0.66, 0.985)]; line(c, [(x - r, y), (x + r, y)], 2, col, 0.35); line(c, [(x, y - r), (x, y + r)], 2, col, 0.35); an = t * sp
    c.save(); c.new_path(); c.arc(x, y, r, 0, TAU); c.clip()
    for k in range(16): q = an - k * 0.055; poly(c, [(x, y), (x + r * 1.02 * math.cos(q), y + r * 1.02 * math.sin(q)), (x + r * 1.02 * math.cos(q - 0.06), y + r * 1.02 * math.sin(q - 0.06))], col, 0.34 * (1 - k / 16))
    line(c, [(x, y), (x + r * math.cos(an), y + r * math.sin(an))], 5, col, 0.9)
    for (px, py, s_) in dots: b_ = 0.55 + 0.45 * wig(t, 6); glow(c, x + px * r, y + py * r, r * 0.13 * s_, (1, 0.35, 0.25), 0.9 * b_); ell(c, x + px * r, y + py * r, r * 0.032 * s_, r * 0.032 * s_, (1, 0.55, 0.40))
    c.restore()
def stripes(c, x, y, w, h, off=0.0, col=(1.0, 0.78, 0.12)):
    c.save(); c.new_path(); c.rectangle(x, y, w, h); c.clip(); rect(c, x, y, w, h, (0.10, 0.10, 0.12)); n = int(w / h) + 3; [poly(c, [(x + (2 * i - 2 + off % 2) * h, y + h), (x + (2 * i - 1 + off % 2) * h, y), (x + (2 * i + off % 2) * h, y), (x + (2 * i - 1 + off % 2) * h, y + h)], col) for i in range(n)]; c.restore()
def button(c, x, y, s, press=0.0, lit=0.0, label=None):
    rr(c, x - 130 * s, y - 40 * s, 260 * s, 120 * s, 24 * s, (0.20, 0.22, 0.28)); stripes(c, x - 118 * s, y - 32 * s, 236 * s, 20 * s); ell(c, x, y + 18 * s, 92 * s, 36 * s, (0.12, 0.13, 0.17)); d = 26 * s * (1 - 0.72 * press); rr(c, x - 74 * s, y + 10 * s - d, 148 * s, d + 14 * s, 10 * s, (0.60, 0.08, 0.08)); ell(c, x, y + 20 * s, 74 * s, 25 * s, (0.60, 0.08, 0.08)); glow(c, x, y - d, 190 * s, (1, 0.2, 0.1), 0.6 * lit); ell(c, x, y + 10 * s - d, 74 * s, 26 * s, mix((0.90, 0.16, 0.14), (1, 0.5, 0.4), lit)); ell(c, x - 18 * s, y + 3 * s - d, 30 * s, 8 * s, WHITE, 0.45)
def bighand(c, x, y, s, press=0.0, col=SKIN, sleeve=(0.24, 0.32, 0.44)):
    """a hand from the right with one finger pointing down at x, y"""
    skd = mix(col, (0.80, 0.46, 0.34), 0.35); c.save(); at(c, x, y, s); line(c, [(150, -210), (560, -330)], 150, sleeve); line(c, [(150, -210), (190, -222)], 156, mix(sleeve, WHITE, 0.3), cap=cairo.LINE_CAP_BUTT); ell(c, 90, -186, 92, 76, col); line(c, [(26, -170), (4, -112), (0, -30)], 50, col); ell(c, 0, -22, 17, 19, mix(col, WHITE, 0.45)); [line(c, [(66 + 38 * i, -160 + 8 * i), (58 + 38 * i, -104 + 10 * i), (84 + 36 * i, -92 + 8 * i)], 42, skd if i % 2 else mix(col, skd, 0.4)) for i in range(3)]; line(c, [(60, -230), (-20, -218), (-52, -178)], 42, col); c.restore()
def qmark(c, x, y, s, t, ph=0.0, col=GOLD, a=1.0): c.save(); at(c, x, y + 8 * wig(t, 3, ph), s, 0.12 * wig(t, 2.2, ph)); txt(c, "?", 0, 0, 120, col, stroke=16, a=a); c.restore()
def roll_(c, x, y, s, rot=0.0): c.save(); at(c, x, y, s, rot); rr(c, -44, -52, 88, 104, 14, WHITE); rect(c, 18, -52, 26, 104, (0.86, 0.89, 0.94), 0.8); ell(c, 0, -52, 44, 17, (0.97, 0.98, 1.0)); ell(c, 0, -52, 17, 7, (0.72, 0.62, 0.50)); [line(c, [(-40, Y), (40, Y)], 2, (0.76, 0.80, 0.88), 0.8) for Y in (-16, 18)]; c.restore()
