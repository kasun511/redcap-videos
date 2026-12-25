

# ================================================================== 11  NOT FOREVER
def neon(c, s, x, y, size, col, on=1.0, anchor="c"):
    c.save(); c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); e = c.text_extents(s); x0 = x - e.width / 2 - e.x_bearing if anchor == "c" else x
    for w_, a in ((34, 0.14), (20, 0.26), (11, 1.0)): c.new_path(); c.move_to(x0, y); c.text_path(s); c.set_line_width(w_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*(mix((0.24, 0.20, 0.30), col, on)), a * (on if a < 1 else 1)); c.stroke()
    c.new_path(); c.move_to(x0, y); c.text_path(s); c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.92 * on); c.stroke(); c.restore()


def velvet(c, t, hue=0):
    g = cairo.RadialGradient(540, 1050, 60, 540, 1050, 1250); g.add_color_stop_rgb(0, 0.46, 0.18, 0.52); g.add_color_stop_rgb(1, 0.10, 0.04, 0.18); c.set_source(g); c.rectangle(-900, -900, 3000, 3900); c.fill()
    for k in range(9): x = -40 + 145 * k; scurve(c, [(x, -60), (x + 26 * math.sin(k), 500), (x - 18, 1100), (x + 14, 1700)], 40, (0.62, 0.30, 0.68) if k % 2 else (0.12, 0.05, 0.20), 0.22)


def bigring(c, x, y, s, t, mood="happy", look=(0, 0), a=0.0, **kw):
    """A ring standing up, with the stone on top."""
    c.save(); c.translate(x, y); SS(c, s); c.new_path(); c.arc(0, 0, 150, 0, TAU); c.set_line_width(44); c.set_source_rgb(0.74, 0.48, 0.10); c.stroke(); c.new_path(); c.arc(0, 0, 150, 0, TAU); c.set_line_width(33); c.set_source_rgb(*GOLD); c.stroke(); c.new_path(); c.arc(0, 0, 156, math.pi * 1.05, math.pi * 1.40); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.8); c.stroke()
    [line(c, [(sd * 34, -148), (sd * 84, -236)], 20, (0.86, 0.60, 0.16)) for sd in (-1, 1)]; c.restore(); gem(c, x, y - 262 * s, 0.98 * s, t, kind="cut", mood=mood, look=look, **kw)


def s_forever(c, t, lt, d):
    NT = L("forever", 11, "not", 1, 1.0) - 0.04; br = lt > NT; v = max(0, lt - NT); c.save(); sx, sy = shake(t, 0.9 * (1 - clamp(v / 0.35)) if br else 0); cam(c, 540 + sx, 975 + sy, lerp(1.0, 1.07, eio(lt / d))); velvet(c, t); poly(c, [(420, 780), (660, 780), (960, 1700), (120, 1700)], (1.0, 0.92, 0.80), 0.10)
    rr(c, 90, 430, 900, 300, 40, (0.09, 0.05, 0.13)); c.new_path(); rr(c, 104, 444, 872, 272, 32, (0.14, 0.08, 0.20)); [line(c, [(x, 440), (x, -80)], 7, (0.42, 0.40, 0.50)) for x in (240, 840)]; fl = 1.0 if not br else (0.25 + 0.75 * (math.sin(t * 47) > 0.2)) * (0.6 if v > 0.5 else 1)
    PK = (1.0, 0.34, 0.62); neon(c, "FOR", 330, 632, 170, PK, fl if br else 1.0); sw = 0 if not br else (0.62 * (1 - math.exp(-v * 5) * math.cos(v * 13))); c.save(); c.translate(492, 520); c.rotate(sw); neon(c, "EVER", 0, 112, 170, PK, 1.0 if not br else 0.35 * fl, "l"); c.restore()
    if br and v < 1.2: sparks(c, 500, 560, t, 16, 130, 3, 1 - v / 1.2)
    rr(c, 210, 1520, 660, 190, 40, (0.40, 0.08, 0.20)); rr(c, 222, 1512, 636, 150, 40, (0.66, 0.16, 0.32)); rr(c, 440, 1496, 200, 40, 18, (0.30, 0.05, 0.14)); bigring(c, 540, 1360, 1.24, t, mood="smug" if not br else "shock", look=(0, -0.8) if br else (0.2, 0)); [sparkle(c, 540 + 240 * math.cos(q * 2.1), 1040 + 170 * math.sin(q * 1.7), 58 * abs(math.sin(t * 3 + q)) * (0.4 if br else 1)) for q in range(5)]; c.restore()


def s_slowly(c, t, lt, d):
    EV, TU, LE = L("slowly", 11, "every", 1, 2.3), L("slowly", 11, "turning", 1, 3.4), L("slowly", 11, "lead", 1, 4.6); u = lt / d; c.save(); x_, y_, z_, r_ = keys(lt, [(0, 540, 1010, 1.0, 0.0), (EV, 540, 1000, 1.05, 0.0), (LE, 540, 980, 1.16, 0.0), (d, 540, 980, 1.18, 0.0)]); cam(c, x_, y_, z_, r_)
    # the window: seasons race by while almost nothing happens to the stone
    rect(c, -300, -300, 1700, 2000, (0.93, 0.84, 0.70)); [rect(c, x, -300, 60, 2000, (0.89, 0.78, 0.62)) for x in range(-280, 1400, 130)]; se = (lt * 1.15) % 4; k0, f = int(se), se - int(se); SK = [(0.56, 0.84, 0.98), (0.22, 0.60, 0.94), (0.96, 0.74, 0.46), (0.72, 0.78, 0.88)]; GN = [(0.52, 0.80, 0.38), (0.26, 0.62, 0.28), (0.90, 0.52, 0.18), (0.95, 0.97, 1.0)]; mm = eio((f - 0.7) / 0.3); sk, gn = mix(SK[k0], SK[(k0 + 1) % 4], mm), mix(GN[k0], GN[(k0 + 1) % 4], mm)
    rr(c, 150, 400, 780, 660, 20, (0.58, 0.36, 0.22)); c.save(); c.rectangle(180, 430, 720, 600); c.clip(); rect(c, 180, 430, 720, 600, sk); ell(c, 760 - 60 * f, 530 + 20 * f, 50, 50, (1.0, 0.95, 0.70)); blob(c, [(100, 960), (360, 880), (640, 930), (1000, 860), (1000, 1100), (100, 1100)], mix(gn, WHITE, 0.10)); rect(c, 330, 760, 34, 230, (0.42, 0.28, 0.20)); [ell(c, 346 + a_, 730 + b_, r, r * 0.92, gn if (k0 != 3 or mm > 0.5) else mix(gn, (0.6, 0.7, 0.8), 0.2)) for a_, b_, r in ((-76, 10, 78), (0, -58, 92), (82, 4, 80), (4, 40, 70))]; R = random.Random(2); [ell(c, 180 + (R.uniform(0, 720) + 60 * math.sin(t + k)) % 720, 430 + (R.uniform(0, 600) + t * (150 if k0 == 3 else 110)) % 600, 7, 7, WHITE if k0 == 3 else GN[2], 0.9) for k in range(26) if k0 in (2, 3)]; c.restore(); [rect(c, 531, 430, 18, 600, (0.58, 0.36, 0.22)), rect(c, 180, 720, 720, 18, (0.58, 0.36, 0.22)), rr(c, 110, 1040, 860, 44, 12, (0.68, 0.44, 0.27))]
    q_ = 1500; rect(c, -300, q_, 1700, 900, (0.52, 0.31, 0.19)); rect(c, -300, q_, 1700, 24, (0.72, 0.47, 0.29)); [line(c, [(-300, y), (1400, y + 12)], 4, (0.42, 0.24, 0.14), 0.6) for y in (1590, 1680, 1790)]; ell(c, 540, q_ + 60, 330, 44, (0, 0, 0), 0.20); g_ = 0.62 * eio((lt - TU + 0.05) / (LE - TU + 0.25)); md = "happy" if lt < TU else "shock" if lt < LE + 0.1 else "sad"
    lk = (0, 0) if lt < TU else (0, 0.9); S_ = 2.55; X, Y = 540, q_ + 52 - 150 * S_; gem(c, X, Y, S_, t, kind="cut", mood=md, look=lk, ph=0.6)
    if g_ > 0: c.save(); yl = Y + 158 * S_ - 270 * S_ * g_; c.new_path(); c.move_to(X - 600, yl); [c.line_to(X - 600 + 60 * k, yl + (14 if k % 2 else -12)) for k in range(21)]; c.line_to(X + 600, 2200); c.line_to(X - 600, 2200); c.close_path(); c.clip(); gem(c, X, Y, S_, t, kind="cut", mood=md, look=lk, ph=0.6, grey=1.0, shine=0.35); c.restore(); R = random.Random(5); [c.save() or c.translate(X + R.uniform(-150, 150), Y + 60 + (R.uniform(0, 340) + t * 160) % 340) or c.rotate(t * 2 + k) or poly(c, [(-14, 0), (0, -9), (15, 0), (0, 9)], (0.30, 0.31, 0.37), 0.9) or c.restore() for k in range(12)]; blob(c, [(X - 150, q_ + 66), (X - 60, q_ + 40), (X + 30, q_ + 34), (X + 150, q_ + 66), (X, q_ + 78)], (0.26, 0.27, 0.33), clamp(g_ * 2))
    snail(c, 60 + 72 * lt, q_ + 150, 1.35, t); c.restore()


def s_bones(c, t, lt, d):
    SW = L("bones", 11, "not", 3, 1.4) - 0.06; dead = lt > SW; im = clamp((lt - SW) / 0.35); c.save(); u = eio(lt / d); cam(c, 540, lerp(1050, 1010, u), lerp(1.06, 1.16, u)); A_, B_ = ((0.98, 0.80, 0.54), (0.90, 0.56, 0.40)) if not dead else ((0.30, 0.30, 0.50), (0.10, 0.10, 0.24)); g = cairo.RadialGradient(540, 960, 60, 540, 960, 1200); g.add_color_stop_rgb(0, *A_); g.add_color_stop_rgb(1, *B_); c.set_source(g); c.rectangle(-300, -300, 1800, 2700); c.fill(); [rect(c, x, -300, 6, 1900, mix(B_, WHITE, 0.10), 0.7) for x in range(-280, 1400, 120)]; rect(c, -300, 1600, 1800, 800, mix(B_, INK, 0.45))
    F1, F2 = ((0.24, 0.56, 0.50), (0.32, 0.68, 0.60)) if not dead else ((0.20, 0.28, 0.34), (0.27, 0.36, 0.42)); rr(c, 180, 720, 720, 860, 130, F1); rr(c, 204, 744, 672, 800, 116, F2); rr(c, 100, 1130, 210, 520, 90, F1); rr(c, 770, 1130, 210, 520, 90, F1); rr(c, 112, 1142, 186, 180, 84, F2); rr(c, 782, 1142, 186, 180, 84, F2); rr(c, 250, 1360, 580, 260, 60, mix(F2, WHITE, 0.12)); [rect(c, x, 1620, 60, 60, (0.40, 0.25, 0.16)) for x in (180, 840)]
    ring_ = lambda q, hx, hy: bigring(q, hx + 6, hy - 70, 0.56, t, mood="smug", look=(-0.6, 0)); ring_2 = lambda q, hx, hy: bigring(q, hx + 6, hy - 70, 0.56, t, mood="smug", look=(-0.6, 0)); PX, PY, PS = 470, 1660, 1.86
    if not dead: guy(c, PX, PY, PS, t, sit=1.0, mood="happy", armF=1.40, elbF=1.10, armB=-0.5, elbB=0.6, holdF=ring_)
    else: skelcap(c, PX, PY, PS, t, armF=1.40, elbF=1.10, armB=-0.5, elbB=0.6, hold=ring_2); cobweb(c, 196, 736, 1.6 * ease(im), 0.75); c.save(); c.translate(884, 736); c.scale(-1, 1); cobweb(c, 0, 0, 1.2 * ease(im), 0.7); c.restore(); spiderlet(c, 830, 900 + 20 * math.sin(t * 2), 0.8, t, thread=700); cloudpuff(c, 520, 1200, 420, (0.80, 0.80, 0.90), 0.75 * (1 - im), 22, 4, im)
    [sparkle(c, 716 + 130 * math.cos(q * 1.9 + 0.3), 850 + 120 * math.sin(q * 2.4), 54 * abs(math.sin(t * 3.4 + q))) for q in range(5)]; c.restore()


# ================================================================== 12  TELL THEM
def s_tell(c, t, lt, d):
    CO = L("tell", 12, "coal", 1, 2.7) - 0.30; IN = L("tell", 12, "diamond", 1, 1.4); c.save(); u = eio(lt / d); cam(c, 540, lerp(1020, 1000, u), lerp(1.12, 1.0, u)); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.12, 0.10, 0.30); g.add_color_stop_rgb(1, 0.52, 0.26, 0.46); c.set_source(g); c.rectangle(-300, -300, 1800, 2700); c.fill()
    R = random.Random(3); [glow(c, R.uniform(0, 1080), R.uniform(80, 1100), R.uniform(30, 90), [(1.0, 0.80, 0.44), (0.98, 0.52, 0.66), (0.56, 0.72, 1.0)][k % 3], 0.34 + 0.14 * math.sin(t * 2 + k)) for k in range(26)]; rect(c, -300, 1560, 1800, 800, (0.20, 0.10, 0.22)); [folk(c, k, 60 + 190 * k, 1600, 1.15, t, mood="happy", armF=0.2, armB=-0.2, face=1 if k % 2 else -1) for k in (0, 3, 6, 7, 2, 1)]; rect(c, -300, -300, 1800, 2700, (0.16, 0.08, 0.24), 0.46)
    pt = 1.5 + 0.12 * math.sin(t * 9); folk(c, 9, 280, 1990, 2.05, t, face=1, mood="happy", armF=pt, elbF=0.7, armB=-0.4, holdF=lambda q, hx, hy: bigring(q, hx + 30, hy - 30, 0.32, t, mood="happy")); bb = back(clamp((lt - IN + 0.10) / 0.25))
    if bb > 0:
        c.save(); c.translate(430, 690); SS(c, 1.38 * bb); poly(c, [(-90, 120), (-10, 120), (-70, 196)], WHITE); shadow_rr(c, -270, -150, 560, 290, 80, WHITE); gem(c, -130, -4, 0.72, t, kind="cut", face=False); txt(c, "=", 14, -8, 130, INK); a_ = back(clamp((lt - CO) / 0.2)); coalman(c, 156, 0, 0.72 * max(0.001, a_), t, face=False); c.restore()
    nx = lerp(1500, 822, eio((lt - CO + 0.05) / 0.4)); guy(c, nx, 1996, 2.05, t, face=-1, walk=1.0 * (nx > 842), mood="happy", armF=2.5 + 0.10 * math.sin(t * 10), elbF=0.35, armB=-0.5, elbB=-0.4); c.restore()


def s_again(c, t, lt, d): s_press(c, t, lt, d, again=True)
