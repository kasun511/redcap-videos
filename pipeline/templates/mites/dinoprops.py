# ================================================================== A WORLD WHERE THE ROCK MISSED
# Everything is drawn from smooth curves. Facing is +x; origin = the ground under the hips.
_LAY = {}


def layer(name, w, h, fn, ss=1.0):
    """Draw once, reuse every frame. Static scenery (forests, city, starfields) is far too
       heavy to re-draw 30 times a second."""
    key = (name, w, h, ss)
    if key not in _LAY:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * ss), int(h * ss)); q = cairo.Context(s)
        q.scale(ss, ss); fn(q); s.flush(); _LAY[key] = s
    return _LAY[key], ss


def blit(c, lay, x, y, a=1.0):
    s, ss = lay
    c.save(); c.translate(x, y); c.scale(1 / ss, 1 / ss); c.set_source_surface(s, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BILINEAR)
    c.paint_with_alpha(a) if a < 1 else c.paint(); c.restore()


def spath(c, pts, closed=True):
    """Catmull-Rom through the points, as a path."""
    n = len(pts); c.new_path(); c.move_to(*pts[0])
    g = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                   p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if closed: c.close_path()


def blob(c, pts, col, a=1.0): spath(c, pts); c.set_source_rgba(*col, a); c.fill()


def scurve(c, pts, w, col, a=1.0):
    spath(c, pts, False); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col, a); c.stroke()


def tube(sp, rad):
    """Outline of a tapering tube along a spine: the way every neck, tail and body is built."""
    L, R = [], []; n = len(sp)
    for i, (x, y) in enumerate(sp):
        x0, y0 = sp[max(0, i - 1)]; x1, y1 = sp[min(n - 1, i + 1)]
        dx, dy = x1 - x0, y1 - y0; m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        L.append((x + nx * rad[i], y + ny * rad[i])); R.append((x - nx * rad[i], y - ny * rad[i]))
    return L + R[::-1]


def body(c, sp, rad, col, belly, pat=None, patn=0, seed=1, top=0.16, dark=0.30, a=1.0):
    """Shaded animal body: base colour, light back, pale belly, soft under-shadow, markings.
       tube() puts the belly side (+y) first, so the shading follows the animal's own curve."""
    out = tube(sp, rad); n = len(sp)
    spath(c, out); c.save(); c.clip_preserve(); c.set_source_rgba(*col, a); c.fill()
    # pale belly: the lower ~45% of the tube
    low = [(x, y + r * 0.22) for (x, y), r in zip(sp, rad)]
    spath(c, out[:n] + low[::-1]); c.set_source_rgba(*belly, 0.75 * a); c.fill()
    # shadow right under the animal
    lo2 = [(x, y + r * 0.66) for (x, y), r in zip(sp, rad)]
    spath(c, out[:n] + lo2[::-1]); c.set_source_rgba(*mix(col, INK, 0.45), dark * a); c.fill()
    # lit back
    hi = [(x, y - r * 0.60) for (x, y), r in zip(sp, rad)]
    spath(c, hi + out[n:]); c.set_source_rgba(1, 1, 0.92, top * a); c.fill()
    if pat:
        R = random.Random(seed)
        for k in range(patn):                              # tapering bars off the spine
            f = 0.10 + 0.84 * (k + 0.5) / patn; q = f * (n - 1); i = min(n - 2, int(q)); u = q - i
            x = lerp(sp[i][0], sp[i + 1][0], u); y = lerp(sp[i][1], sp[i + 1][1], u); r = lerp(rad[i], rad[i + 1], u)
            dx, dy = sp[i + 1][0] - sp[i][0], sp[i + 1][1] - sp[i][1]; m = math.hypot(dx, dy) or 1
            tx, ty = dx / m, dy / m; nx, ny = ty, -tx           # towards the back
            w = r * R.uniform(0.13, 0.24) + 3; dep = R.uniform(0.15, 0.55)
            poly(c, [(x + nx * r * 1.15 - tx * w, y + ny * r * 1.15 - ty * w), (x + nx * r * 1.15 + tx * w, y + ny * r * 1.15 + ty * w),
                     (x - nx * r * (dep - 0.5) + tx * w * 0.2, y - ny * r * (dep - 0.5) + ty * w * 0.2)], pat, 0.62 * a)
    c.restore()


def fuzz(c, sp, rad, col, t, n=60, L=30, w=7, seed=4, a=1.0, back=True, lo=0.0, hi=1.0):
    """Feathers: short tapering strokes lying along the back, moving a little in the wind."""
    R = random.Random(seed); m_ = len(sp)
    for k in range(n):
        f = lo + (hi - lo) * (k + R.random() * 0.8) / n; q = f * (m_ - 1); i = min(m_ - 2, int(q)); u = q - i
        x = lerp(sp[i][0], sp[i + 1][0], u); y = lerp(sp[i][1], sp[i + 1][1], u); r = lerp(rad[i], rad[i + 1], u)
        dx, dy = sp[i + 1][0] - sp[i][0], sp[i + 1][1] - sp[i][1]; m = math.hypot(dx, dy) or 1
        tx, ty = dx / m, dy / m; nx, ny = ty, -tx
        s = R.uniform(0.70, 1.0) if back else R.uniform(-0.8, 1.0)
        bx, by = x + nx * r * s, y + ny * r * s; ln = L * R.uniform(0.7, 1.3)
        an = math.atan2(-ty * 0.86 + ny * 0.42, -tx * 0.86 + nx * 0.42) + 0.10 * math.sin(t * 2.6 + k * 0.7)
        ex, ey = bx + math.cos(an) * ln, by + math.sin(an) * ln
        poly(c, [(bx + math.cos(an + 1.57) * w, by + math.sin(an + 1.57) * w), (ex, ey), (bx - math.cos(an + 1.57) * w, by - math.sin(an + 1.57) * w)],
             mix(col, WHITE if R.random() > 0.5 else INK, R.uniform(0, 0.16)), a)


def taper(c, x0, y0, x1, y1, w0, w1, col, a=1.0):
    """One bone of a limb, wide end first, rounded at both ends."""
    an = math.atan2(y1 - y0, x1 - x0); s, k = math.sin(an), math.cos(an)
    c.new_path(); c.arc(x0, y0, w0, an + math.pi / 2, an - math.pi / 2 + TAU)
    c.line_to(x1 + s * w1, y1 - k * w1); c.arc(x1, y1, w1, an - math.pi / 2, an + math.pi / 2); c.close_path()
    c.set_source_rgba(*col, a); c.fill()


def eye(c, x, y, r, iris, t, look=(0.2, 0.0), lid=0.0, ph=0.0, slit=False):
    bl = 1.0 if (t + ph) % 3.7 < 0.13 else lid
    ell(c, x, y, r * 1.16, r * 1.16, INK, 0.55); ell(c, x, y, r, r, iris)
    if slit: ell(c, x + look[0] * r, y + look[1] * r, r * 0.24, r * 0.72, INK)
    else: ell(c, x + look[0] * r, y + look[1] * r, r * 0.56, r * 0.56, INK)
    ell(c, x + look[0] * r + r * 0.24, y - r * 0.30, r * 0.22, r * 0.22, WHITE, 0.95)
    return bl


def lidcover(c, x, y, r, col, k):
    """Upper eyelid sliding down: 0 open, 1 shut."""
    if k <= 0.02: return
    c.save(); c.new_path(); c.arc(x, y, r * 1.2, 0, TAU); c.clip()
    rect(c, x - r * 1.4, y - r * 1.4, r * 2.8, r * 2.6 * k, col); c.restore()


# ------------------------------------------------------------------ SAUROPOD (Alamosaurus)
SAUR = (0.47, 0.56, 0.47); SAURB = (0.83, 0.82, 0.68); SAURP = (0.24, 0.34, 0.33)


def sauropod(c, x, y, s, t, face=1, walk=0.0, neck=0.0, col=SAUR, belly=SAURB, pat=SAURP, chew=0.0, ph=0.0, a=1.0, seed=1):
    """neck 0 = level and reaching forward, 1 = held high. Titanosaurs carried a very long neck."""
    if a <= 0: return
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.scale(s * face, s)
    g = t * 2.1 + ph; bob = math.sin(g * 2) * 6 * walk
    c.translate(0, bob)
    dk = mix(col, INK, 0.34)
    def leg(px, py, phase, cc, front):
        sw = math.sin(g + phase) * walk; lift = max(0, math.cos(g + phase)) * walk
        kx, ky = px + sw * 52 + (12 if front else -8), py + 170 - lift * 18
        fx_, fy_ = px + sw * 96, -4 - lift * 34 - bob
        taper(c, px, py, kx, ky, 74, 50, cc); taper(c, kx, ky, fx_, fy_ - 30, 50, 44, cc)
        rr(c, fx_ - 52, fy_ - 42, 104, 46, 18, cc)
        for q in range(3): ell(c, fx_ + 14 + q * 16, fy_ - 6, 9, 10, mix(cc, WHITE, 0.45))
    leg(-215, -330, 0.6, dk, False); leg(205, -330, 3.7, dk, True)
    # spine, tail tip to skull
    sp, rad = [], []
    for i in range(7):
        u = i / 6.0
        sp.append((lerp(-1080, -300, u), lerp(-250, -452, u ** 0.8) + math.sin(t * 1.2 + ph + (1 - u) * 3) * 46 * (1 - u) ** 1.2))
        rad.append(lerp(5, 92, u ** 1.5))
    sp += [(-190, -474), (-60, -482), (70, -478), (185, -470)]; rad += [128, 150, 150, 124]
    L = 118.0; an = lerp(-0.42, -0.80, neck); px, py = 262, -494
    for i in range(8):
        sp.append((px, py)); rad.append([92, 72, 60, 52, 46, 42, 39, 37][i])
        aa = an - (0.10 + 0.115 * neck) * math.sin(i * 0.52) + 0.035 * math.sin(t * 1.0 + ph + i * 0.5) + (0.16 * i / 7 if neck < 0.5 else 0.06 * i / 7)
        px += math.cos(aa) * L; py += math.sin(aa) * L
    body(c, sp, rad, col, belly, pat, 26, seed)
    # head
    hx, hy = sp[-1]; dx, dy = hx - sp[-2][0], hy - sp[-2][1]
    c.save(); c.translate(hx, hy); c.rotate(math.atan2(dy, dx) * 0.35 + 0.30 + 0.05 * math.sin(t * 0.9 + ph))
    j = chew * (0.5 + 0.5 * math.sin(t * 6)) * 14
    blob(c, [(-30, 12), (20, 26 + j), (84, 34 + j), (116, 24 + j), (70, 10), (0, 0)], mix(col, INK, 0.12))
    blob(c, [(-44, -30), (-12, -58), (34, -56), (72, -34), (122, -22), (134, 2), (112, 20), (50, 22), (-10, 26), (-44, 14)], mix(col, WHITE, 0.07))
    scurve(c, [(128, 8), (84, 15), (40, 13)], 5, mix(col, INK, 0.5), 0.8)
    ell(c, 104, -16, 6, 5, mix(col, INK, 0.6)); bl = eye(c, 26, -26, 13, (0.95, 0.75, 0.25), t, (0.15, 0.05), ph=ph)
    lidcover(c, 26, -26, 13, mix(col, INK, 0.1), bl if bl > 0.5 else 0.18)
    c.restore()
    leg(-275, -330, 3.7, mix(col, INK, 0.08), False); leg(140, -330, 0.6, mix(col, INK, 0.08), True)
    c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


# ------------------------------------------------------------------ TYRANNOSAUR
REX = (0.55, 0.38, 0.27); REXB = (0.90, 0.78, 0.58); REXP = (0.27, 0.16, 0.13)


def rexhead(c, s, t, col, belly, jaw=0.0, look=(0.25, 0.05), feather=None, ph=0.0, lid=0.18):
    """Skull with its hinge at the origin, facing +x. Deep, boxy, brow over a forward-facing eye."""
    c.save(); SS(c, s); dk = mix(col, INK, 0.30)
    c.save(); c.translate(6, 34); c.rotate(jaw * 0.52)                      # lower jaw
    blob(c, [(-26, -16), (60, -4), (150, -6), (212, -14), (222, 8), (196, 34), (110, 48), (20, 44), (-28, 22)], mix(col, belly, 0.45))
    if jaw > 0.08:
        blob(c, [(24, -6), (90, 0), (176, -6), (196, -16), (150, 12), (60, 16)], (0.62, 0.20, 0.22))
        for k in range(8): tx = 62 + k * 19; poly(c, [(tx - 7, -2), (tx + 1, -25 + abs(k - 4) * 2), (tx + 8, -2)], (0.97, 0.94, 0.84))
    c.restore()
    blob(c, [(-66, -34), (-40, -92), (22, -116), (72, -98), (132, -78), (204, -62), (238, -28), (234, 6), (206, 20), (120, 22), (44, 34), (-10, 52), (-56, 40)], col)
    blob(c, [(-10, 46), (50, 28), (120, 16), (208, 14), (230, 0), (232, -14), (170, -4), (80, 2), (10, 16)], mix(col, belly, 0.55), 0.8)
    for k in range(9): tx = 66 + k * 18; poly(c, [(tx - 7, 18), (tx + 2, 42 - abs(k - 4) * 2.4 + (0 if jaw > 0.08 else -8)), (tx + 9, 17)], (0.97, 0.94, 0.84))
    scurve(c, [(-14, 40), (40, 28), (120, 20), (210, 16)], 6, mix(col, INK, 0.55), 0.7)
    blob(c, [(-34, -90), (18, -120), (78, -102), (64, -84), (10, -88)], mix(col, INK, 0.28))              # brow
    ell(c, 204, -40, 11, 8, mix(col, INK, 0.62)); ell(c, 106, -46, 26, 15, dk, 0.35)
    if feather:
        R = random.Random(5)
        for k in range(26):
            u = k / 25; bx, by = lerp(-66, 40, u), lerp(-30, -116, min(1, u * 1.5)); an = math.pi + 0.9 - u * 1.0 + 0.08 * math.sin(t * 2.4 + k)
            ln = R.uniform(26, 50); poly(c, [(bx + 6, by + 6), (bx + math.cos(an) * ln, by - abs(math.sin(an)) * ln * 0.8), (bx - 6, by - 6)], mix(feather, INK if k % 3 else WHITE, 0.12))
    bl = eye(c, 38, -66, 19, (0.98, 0.72, 0.18), t, look, ph=ph, slit=True); lidcover(c, 38, -66, 19, mix(col, INK, 0.28), bl if bl > 0.5 else lid)
    c.restore()


def tyranno(c, x, y, s, t, face=1, walk=0.0, jaw=0.0, col=REX, belly=REXB, pat=REXP, feather=None, tilt=0.0, ph=0.0, a=1.0, head=0.0, look=(0.25, 0.05), sit=0.0):
    if a <= 0: return
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.scale(s * face, s)
    g = t * 3.0 + ph; bob = -abs(math.sin(g)) * 12 * walk + sit * 190
    c.translate(0, bob)
    HX, HY = -20, -430
    def leg(phase, cc, dx):
        sw = math.sin(g + phase) * walk + (0.42 if phase else -0.34) * (1 - min(1, walk * 2)); lift = max(0, math.cos(g + phase)) * walk
        kx, ky = HX + dx + 92 + sw * 60, HY + 168 - lift * 30
        ax_, ay_ = HX + dx - 6 + sw * 128, -118 - lift * 58 - bob * (1 - sit)
        fx_, fy_ = HX + dx + 62 + sw * 150, -8 - lift * 44 - bob * (1 - sit)
        if sit > 0.5: kx, ky, ax_, ay_, fx_, fy_ = HX + dx + 150, -214, HX + dx + 6, -196, HX + dx + 120, -196
        taper(c, HX + dx, HY + 20, kx, ky, 98, 50, cc); taper(c, kx, ky, ax_, ay_, 46, 25, cc); taper(c, ax_, ay_, fx_, fy_ - 12, 25, 21, cc)
        for k in range(3): taper(c, fx_, fy_ - 12, fx_ + 54 - k * 26, fy_ + 2 - (1 if k else 0), 18, 10, cc); ell(c, fx_ + 64 - k * 26, fy_ + 2, 11, 6, (0.16, 0.13, 0.12))
    leg(math.pi, mix(col, INK, 0.34), 44)
    sp, rad = [], []
    for i in range(7):
        u = i / 6.0; sp.append((lerp(-900, -190, u), lerp(-500, -446, u) + math.sin(t * 1.7 + ph + (1 - u) * 2.6) * 40 * (1 - u) ** 1.2)); rad.append(lerp(6, 96, u ** 1.25))
    c_ = tilt * 60
    sp += [(-60, -446), (70, -456 - c_ * .3), (186, -486 - c_ * .7), (268, -546 - c_), (322, -606 - c_ * 1.2)]; rad += [138, 136, 116, 86, 72]
    if feather: fuzz(c, sp, rad, feather, t, 120, 44, 9, 4, lo=0.02, hi=0.98)
    body(c, sp, rad, col, belly, pat, 22, 3)
    if feather: fuzz(c, sp, rad, mix(feather, WHITE, 0.12), t, 90, 34, 8, 9, lo=0.05, hi=0.97)
    # two-fingered arms
    ax0, ay0 = 196, -410 - c_ * .6
    sx, sy = ax0 + 34, ay0 + 56 + 5 * math.sin(t * 3 + ph); taper(c, ax0, ay0, sx, sy, 24, 14, mix(col, INK, 0.14)); taper(c, sx, sy, sx + 40, sy + 18, 13, 9, mix(col, INK, 0.14))
    for k in (0, 1): taper(c, sx + 40, sy + 18, sx + 60, sy + 24 + k * 14, 7, 3, (0.18, 0.15, 0.13))
    c.save(); c.translate(346, -640 - c_ * 1.3); c.rotate(-0.04 + head); rexhead(c, 1.0, t, col, belly, jaw, look, feather, ph); c.restore()
    leg(0, mix(col, INK, 0.08), 0)
    c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


# ------------------------------------------------------------------ TRICERATOPS
TRI = (0.42, 0.50, 0.56); TRIB = (0.80, 0.80, 0.72); FRILL = (0.83, 0.42, 0.30)


def tricera(c, x, y, s, t, face=1, walk=0.0, col=TRI, belly=TRIB, ph=0.0, a=1.0, graze=0.0, pat=0, frill=None):
    if a <= 0: return
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.scale(s * face, s); g = t * 2.6 + ph; bob = math.sin(g * 2) * 5 * walk; c.translate(0, bob)
    def leg(px, phase, cc):
        sw = math.sin(g + phase) * walk; lift = max(0, math.cos(g + phase)) * walk
        kx, ky = px + sw * 34 + 6, -118 - lift * 14; fx_, fy_ = px + sw * 62, -6 - lift * 26 - bob
        taper(c, px, -230, kx, ky, 64, 40, cc); taper(c, kx, ky, fx_, fy_ - 24, 38, 34, cc); rr(c, fx_ - 40, fy_ - 32, 82, 36, 14, cc)
        for q in range(3): ell(c, fx_ + 6 + q * 14, fy_ - 4, 8, 8, mix(cc, WHITE, 0.4))
    leg(-190, 0.5, mix(col, INK, 0.34)); leg(150, 3.6, mix(col, INK, 0.34))
    sp = [(-520, -180 + 12 * math.sin(t * 1.6 + ph)), (-420, -226), (-300, -270), (-170, -306), (-20, -318), (130, -304), (236, -286)]; rad = [8, 40, 82, 124, 138, 122, 92]
    body(c, sp, rad, col, belly, mix(col, INK, 0.5) if pat == 0 else pat, 14, 6)
    leg(-245, 3.6, mix(col, INK, 0.08)); leg(98, 0.5, mix(col, INK, 0.08))
    c.save(); c.translate(262, -312); c.rotate(0.10 + 0.30 * graze + 0.03 * math.sin(t * 1.3 + ph))
    blob(c, [(10, 78), (-86, 40), (-150, -60), (-140, -168), (-66, -228), (26, -206), (70, -120), (64, 0)], mix(col, INK, 0.18))   # frill
    blob(c, [(8, 52), (-64, 24), (-112, -62), (-104, -146), (-50, -190), (18, -172), (50, -104), (46, -8)], frill or FRILL)
    for k in range(9): an = math.pi * (0.62 + k * 0.115); ell(c, -36 + math.cos(an) * 122, -78 + math.sin(an) * 146, 17, 17, mix(TRIB, WHITE, 0.2))
    for ox, oy, L_ in ((36, -98, 1.0), (70, -84, 0.92)):                       # brow horns
        blob(c, [(ox - 26, oy + 12), (ox + 40 * L_, oy - 62 * L_), (ox + 150 * L_, oy - 128 * L_), (ox + 66 * L_, oy - 40 * L_), (ox + 26, oy + 18)], (0.96, 0.92, 0.80))
    blob(c, [(-20, -86), (40, -108), (104, -70), (176, -30), (214, 26), (190, 74), (150, 62), (80, 66), (6, 58), (-30, 0)], col)
    blob(c, [(166, -22), (214, 24), (194, 84), (168, 62), (152, 20)], mix(TRIB, INK, 0.12))                            # beak
    blob(c, [(128, -52), (150, -112), (176, -30)], (0.96, 0.92, 0.80))                                              # nose horn
    scurve(c, [(174, 52), (110, 44), (56, 30)], 6, mix(col, INK, 0.5), 0.7)
    bl = eye(c, 58, -44, 14, (0.90, 0.70, 0.25), t, (0.2, 0.1), ph=ph); lidcover(c, 58, -44, 14, mix(col, INK, 0.12), bl if bl > 0.5 else 0.2)
    c.restore(); c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


# ------------------------------------------------------------------ SMALL FEATHERED THEROPOD (a troodontid)
def raptor(c, x, y, s, t, face=1, walk=0.0, col=(0.30, 0.42, 0.52), belly=(0.90, 0.82, 0.66), crest=(0.90, 0.45, 0.20), ph=0.0, cap=0.0, a=1.0, look=(0.25, 0.0), bow=0.0, jaw=0.0):
    """Big eye, long legs, feathered arms. cap = the red cap, 0..1."""
    if a <= 0: return
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.scale(s * face, s); g = t * 7.0 + ph; bob = -abs(math.sin(g)) * 10 * walk; c.translate(0, bob)
    HX, HY = 0, -262
    def leg(phase, cc, dx):
        sw = math.sin(g + phase) * walk + (0.55 if phase else -0.40) * (1 - min(1, walk * 2)); lift = max(0, math.cos(g + phase)) * walk
        kx, ky = HX + dx + 46 + sw * 40, HY + 92 - lift * 22; ax_, ay_ = HX + dx - 26 + sw * 84, -86 - lift * 46 - bob; fx_, fy_ = HX + dx + 18 + sw * 104, -6 - lift * 34 - bob
        taper(c, HX + dx, HY + 8, kx, ky, 50, 24, cc); taper(c, kx, ky, ax_, ay_, 20, 10, (0.72, 0.56, 0.30)); taper(c, ax_, ay_, fx_, fy_ - 6, 10, 8, (0.72, 0.56, 0.30))
        for k in range(3): taper(c, fx_, fy_ - 5, fx_ + 36 - k * 18, fy_ + 2, 7, 4, (0.62, 0.46, 0.24))
    leg(math.pi, mix(col, INK, 0.35), 22)
    for k in range(9):                                                      # tail fan
        an = math.pi + 0.10 + (k - 4) * 0.085 + 0.04 * math.sin(t * 2 + k); taper(c, -330, -330, -330 + math.cos(an) * 190, -330 + math.sin(an) * 190, 9, 17, mix(crest if k % 2 else col, INK, 0.12))
    b_ = bow * 90
    sp = [(-430, -336 + 10 * math.sin(t * 2.2 + ph)), (-300, -326), (-180, -306), (-70, -290), (30, -290 + b_ * .2), (104, -330 + b_ * .6), (150, -392 + b_), (184, -444 + b_ * 1.2)]
    rad = [10, 20, 34, 66, 70, 54, 38, 34]
    fuzz(c, sp, rad, col, t, 80, 30, 7, 3); body(c, sp, rad, col, belly, mix(col, INK, 0.5), 15, 5); fuzz(c, sp, rad, mix(col, WHITE, 0.12), t, 60, 24, 6, 8)
    for k in range(7):                                                      # wing feathers
        an = 2.10 - k * 0.10 + 0.05 * math.sin(t * 3 + k); taper(c, 96, -286 + b_ * .5, 96 + math.cos(an) * 128, -286 + b_ * .5 + math.sin(an) * 128, 10, 14, mix(crest if k % 2 else col, INK, 0.10))
    taper(c, 92, -304 + b_ * .5, 146, -248 + b_ * .5, 24, 13, mix(col, INK, 0.12))
    leg(0, mix(col, INK, 0.06), 0)
    c.save(); c.translate(196, -470 + b_ * 1.3); c.rotate(0.35 * bow + 0.04 * math.sin(t * 2.6 + ph))
    if jaw > 0.05: c.save(); c.rotate(jaw * 0.4); blob(c, [(0, 14), (90, 18), (124, 14), (90, 30), (10, 32)], mix(belly, INK, 0.12)); c.restore()
    blob(c, [(-52, 14), (-50, -38), (-8, -66), (44, -54), (96, -20), (134, 0), (130, 16), (70, 22), (6, 34), (-40, 40)], col)
    blob(c, [(0, 28), (60, 16), (128, 12), (132, 4), (80, 2), (20, 8)], belly, 0.9)
    if cap < 0.5:
        for k in range(8): an = -2.5 + k * 0.10 + 0.05 * math.sin(t * 3 + k); taper(c, -34 + k * 7, -44 - k * 2, -34 + k * 7 + math.cos(an) * 62, -44 - k * 2 + math.sin(an) * 62, 6, 9, mix(crest, INK, 0.1 * (k % 2)))
    ell(c, 116, -4, 5, 4, INK, 0.7); bl = eye(c, 26, -20, 21, (1.0, 0.80, 0.22), t, look, ph=ph); lidcover(c, 26, -20, 21, mix(col, INK, 0.15), bl if bl > 0.5 else 0.06)
    if cap > 0: redhat(c, 2, -46, 0.86, a=1.0, drop=(1 - clamp(cap)) * 160)
    c.restore(); c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


def redhat(c, x, y, s, a=1.0, rot=0.0, drop=0.0):
    """The channel's cap on its own: same shape and colours as the one on Red Cap's head."""
    c.save(); c.translate(x, y - drop); c.rotate(rot); SS(c, s)
    c.new_path(); c.arc(0, 0, 74, math.pi, TAU); c.close_path(); c.set_source_rgba(*CAP, a); c.fill()
    c.new_path(); c.arc(0, 0, 74, math.pi * 1.06, math.pi * 1.42); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 0.55, 0.5, 0.45 * a); c.stroke()
    rr(c, -76, -14, 152, 22, 11, CAP2, a); rr(c, 40, -16, 74, 18, 9, CAP2, a); ell(c, 0, -74, 9, 7, CAP2, a); c.restore()


# ------------------------------------------------------------------ MAMMAL (one rig from shrew to wolf)
FUR = (0.50, 0.36, 0.26)


def mammal(c, x, y, s, t, face=1, walk=0.0, big=0.0, col=FUR, ph=0.0, scared=0.0, a=1.0, mask=0.0):
    """big 0 = rat-shaped (long snout, thin tail), 1 = stocky, longer in the leg."""
    if a <= 0: return
    if a < 1: c.push_group()
    c.save(); c.translate(x + math.sin(t * 46) * 2.2 * scared, y); c.scale(s * face, s); g = t * lerp(13, 6.5, big) + ph; LH = lerp(34, 92, big)
    bob = -abs(math.sin(g)) * 6 * walk; c.translate(0, bob); by = -LH - 58; dk = mix(col, INK, 0.32)
    def leg(px, phase, cc):
        sw = math.sin(g + phase) * walk; lift = max(0, math.cos(g + phase)) * walk; w = lerp(15, 24, big)
        kx, ky = px + sw * 16 + 5, -LH * 0.52 - lift * 8; fx_, fy_ = px + sw * 34, -6 - lift * 14 - bob
        taper(c, px, by + 34, kx, ky, w * 1.35, w * 0.8, cc); taper(c, kx, ky, fx_, fy_, w * 0.8, w * 0.6, cc); ell(c, fx_ + 9, fy_, w * 0.95, w * 0.5, mix(cc, INK, 0.2))
    leg(-92, 0.4, dk); leg(78, 3.5, dk)
    tl = [(-128 - 40 * k, by + 8 - 10 * k + math.sin(t * 3 + ph - k * 0.8) * (6 + 5 * k)) for k in range(5)]
    for k in range(4): line(c, [tl[k], tl[k + 1]], lerp(lerp(15, 5, k / 3), lerp(34, 20, k / 3), big), mix(col, INK, 0.16))
    sp = [(-150, by + 14), (-96, by - 4), (-20, by - 14), (56, by - 4), (112, by - 6), (150, by - 20)]; rad = [28, 62, 74, 64, 52, 44]
    fuzz(c, sp, rad, col, t, 70, 20, 6, 2); body(c, sp, rad, col, mix(col, (1, 0.93, 0.80), 0.55), mix(col, INK, 0.45), 9, 4, top=0.12)
    leg(-118, 3.5, mix(col, INK, 0.06)); leg(52, 0.4, mix(col, INK, 0.06))
    c.save(); c.translate(172, by - 34); c.rotate(-0.12 * scared + 0.04 * math.sin(t * 2.4 + ph)); sn = lerp(1.16, 0.96, big)
    ell(c, -30, -46, 22, 25, dk); ell(c, -14, -50, 23, 27, mix(col, WHITE, 0.10)); ell(c, -13, -47, 12, 16, (0.88, 0.60, 0.55))
    blob(c, [(-56, 10), (-46, -42), (0, -58), (44, -36), (84 * sn, -4), (100 * sn, 14), (84 * sn, 30), (30, 40), (-26, 44)], col)
    blob(c, [(-6, 42), (40, 34), (90 * sn, 26), (98 * sn, 14), (60, 10), (14, 18)], mix(col, (1, 0.95, 0.84), 0.62), 0.9)
    if mask > 0: blob(c, [(-34, -36), (6, -40), (48, -20), (78, 0), (40, 8), (0, -4), (-30, -8)], mix(col, INK, 0.62), 0.75 * mask)
    ell(c, 100 * sn, 12, 11, 9, (0.18, 0.12, 0.12)); er = 11 + 5 * scared; bl = eye(c, 22, -14, er, (0.24, 0.14, 0.10), t, (0.25, 0.0 - 0.3 * scared), ph=ph)
    if scared > 0: ell(c, 22 + er * 0.35, -14 - er * 0.35, er * 0.32, er * 0.32, WHITE)
    lidcover(c, 22, -14, er, mix(col, INK, 0.1), bl if bl > 0.5 else 0)
    for k in (-1, 0, 1): scurve(c, [(76 * sn, 18 + k * 5), (54 * sn, 24 + k * 12), (34, 26 + k * 18)], 2.4, WHITE, 0.45)
    scurve(c, [(92 * sn, 24), (74 * sn, 31), (54, 30)], 3.5, INK, 0.55); c.restore(); c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


# ------------------------------------------------------------------ APE, seated-front to standing
def ape(c, x, y, s, t, a=1.0, ph=0.0):
    if a <= 0: return
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); SS(c, s); col = (0.30, 0.20, 0.17); sk = (0.72, 0.52, 0.42); br = math.sin(t * 2.2 + ph) * 3
    for sx in (-1, 1): taper(c, sx * 34, -150, sx * 54, -22, 44, 30, mix(col, INK, 0.15)); rr(c, sx * 54 - 36, -26, 76, 28, 13, sk)
    for sx in (-1, 1):
        hx_ = sx * (128 + 5 * math.sin(t * 2 + ph)); taper(c, sx * 70, -288 + br, sx * 118, -170, 40, 28, mix(col, INK, 0.08)); taper(c, sx * 118, -170, hx_, -56, 27, 21, col); ell(c, hx_, -46, 24, 26, sk)
    blob(c, [(-92, -270 + br), (-60, -326 + br), (0, -338 + br), (60, -326 + br), (92, -270 + br), (88, -160), (50, -108), (0, -100), (-50, -108), (-88, -160)], col)
    blob(c, [(-50, -250 + br), (0, -276 + br), (50, -250 + br), (52, -170), (0, -134), (-52, -170)], mix(col, sk, 0.55))
    c.save(); c.translate(0, -386 + br)
    for sx in (-1, 1): ell(c, sx * 78, 0, 22, 25, sk)
    ell(c, 0, -8, 76, 78, col); blob(c, [(-52, -18), (-30, -44), (0, -30), (30, -44), (52, -18), (44, 30), (0, 58), (-44, 30)], sk)
    ell(c, 0, 30, 42, 30, mix(sk, WHITE, 0.16)); ell(c, -8, 14, 4, 5, INK, 0.7); ell(c, 8, 14, 4, 5, INK, 0.7); scurve(c, [(-20, 38), (0, 44), (20, 38)], 4.5, INK, 0.7)
    bl = (t + ph) % 3.4 < 0.12
    for sx in (-22, 22): ell(c, sx, -10, 9, 2 if bl else 11, INK); (None if bl else ell(c, sx + 3, -14, 3, 3, WHITE))
    c.restore(); c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


# ------------------------------------------------------------------ THE DINOSAUR PERSON (our own design: crested, striped, three-fingered)
def dinoperson(c, x, y, s, t, wave=0.0, shrug=0.0, cap=0.0, talk=0.0, a=1.0):
    if a <= 0: return
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); SS(c, s); col = (0.24, 0.52, 0.50); bel = (0.93, 0.86, 0.64); st = (0.10, 0.28, 0.32); cr = (0.95, 0.50, 0.20); br = math.sin(t * 2.0) * 4
    tl = [(20, -260), (110, -190), (190, -120), (270, -70 + 12 * math.sin(t * 2)), (340, -78 + 18 * math.sin(t * 2 - 0.6))]
    body(c, tl[::-1], [6, 16, 28, 42, 54], mix(col, INK, 0.16), mix(bel, INK, 0.1), st, 7, 2)
    for sx in (-1, 1):
        taper(c, sx * 44, -300, sx * 66, -160, 50, 34, col); taper(c, sx * 66, -160, sx * 58, -34, 32, 22, mix(col, INK, 0.06))
        for k in range(3): taper(c, sx * 58, -26, sx * 58 + (k - 1) * 34 + sx * 8, -6, 18, 11, mix(col, INK, 0.12)); ell(c, sx * 58 + (k - 1) * 38 + sx * 8, -3, 10, 7, INK, 0.75)
    def arm(sx, up):
        shx, shy = sx * 82, -520 + br; ex, ey = shx + sx * lerp(44, 92, up), shy + lerp(118, 30, up); hx_, hy_ = ex + sx * lerp(4, 30, up) + (14 * math.sin(t * 9) * wave if sx > 0 else 0), ey + lerp(112, -118, up)
        taper(c, shx, shy, ex, ey, 30, 22, col); taper(c, ex, ey, hx_, hy_, 21, 15, mix(col, INK, 0.05)); ell(c, hx_, hy_, 21, 21, mix(col, INK, 0.05))
        for k in range(3): an = (math.pi / 2 if up < 0.5 else -math.pi / 2) + (k - 1) * 0.42; taper(c, hx_, hy_, hx_ + math.cos(an) * 44, hy_ + math.sin(an) * 44, 10, 6, mix(col, INK, 0.12))
    arm(-1, shrug * 0.6); blob(c, [(-92, -520 + br), (-52, -566 + br), (0, -574 + br), (52, -566 + br), (92, -520 + br), (78, -400), (64, -300), (0, -252), (-64, -300), (-78, -400)], col)
    blob(c, [(-48, -530 + br), (0, -548 + br), (48, -530 + br), (46, -400), (36, -300), (0, -276), (-36, -300), (-46, -400)], bel)
    for k in range(5): scurve(c, [(-42 + k, -490 + k * 44 + br * .6), (0, -480 + k * 44 + br * .6), (42 - k, -490 + k * 44 + br * .6)], 4, mix(bel, INK, 0.3), 0.55)
    for k in range(4):
        for sx in (-1, 1): poly(c, [(sx * 88, -500 + k * 52), (sx * 84, -480 + k * 52), (sx * 56, -486 + k * 52)], st, 0.7)
    arm(1, wave); taper(c, 0, -560 + br, 0, -624 + br, 40, 38, col)
    c.save(); c.translate(0, -700 + br); c.rotate(0.05 * math.sin(t * 1.5) + 0.10 * shrug)
    if cap < 0.5:
        for k in range(9): an = -math.pi / 2 + (k - 4) * 0.17; taper(c, (k - 4) * 10, -78, math.cos(an) * 74 + (k - 4) * 12, -78 + math.sin(an) * (92 + 14 * math.sin(t * 3 + k)), 9, 12, mix(cr, INK if k % 2 else WHITE, 0.10))
    blob(c, [(-100, -30), (-74, -92), (0, -112), (74, -92), (100, -30), (78, 34), (46, 78), (0, 92), (-46, 78), (-78, 34)], col)
    blob(c, [(-50, 30), (0, 14), (50, 30), (42, 70), (0, 84), (-42, 70)], mix(bel, col, 0.2))
    for sx in (-1, 1): poly(c, [(sx * 98, -46), (sx * 100, -20), (sx * 66, -44)], st, 0.7); ell(c, sx * 12, 34, 4.5, 6, INK, 0.75)
    for sx in (-1, 1):
        bl = eye(c, sx * 46, -14, 30, (1.0, 0.78, 0.22), t, (0.10 * math.sin(t * 0.8), 0.04), slit=True); lidcover(c, sx * 46, -14, 30, mix(col, INK, 0.12), bl if bl > 0.5 else 0.10)
    m = 5 + 12 * talk * abs(math.sin(t * 9)); ell(c, 0, 62, 25, m, (0.38, 0.12, 0.14))
    if cap > 0: redhat(c, 0, -52, 1.36, drop=(1 - clamp(cap)) * 240)
    c.restore(); c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)


# ------------------------------------------------------------------ BIRDS
def crow(c, x, y, s, t, face=1, stick=0.0, peck=0.0, tilt=0.0, ph=0.0, grub=0.0, a=1.0):
    """The clever dinosaur: black with a blue sheen, a tool in its beak."""
    c.save(); c.translate(x, y); c.scale(s * face, s); blk = (0.09, 0.10, 0.15); sh = (0.22, 0.30, 0.52); lg = (0.20, 0.19, 0.22)
    for dx in (-14, 30): taper(c, dx, -96, dx + 10, -10, 13, 8, lg); [taper(c, dx + 10, -8, dx + 10 + k, 0, 7, 4, lg) for k in (34, 14, -22)]
    c.save(); c.translate(6, -150); c.rotate(0.30 * peck)
    for k in range(5): an = math.pi - 0.36 + k * 0.10; taper(c, -90, 26, -90 + math.cos(an) * 190, 26 + math.sin(an) * 190, 16, 13, mix(blk, sh, 0.10 * k))
    sp = [(-150, 40), (-90, 14), (-10, -12), (70, -40), (122, -84)]; rad = [18, 62, 86, 72, 50]
    body(c, sp, rad, blk, mix(blk, sh, 0.35), None, top=0.20, dark=0.4)
    blob(c, [(30, -58), (-40, -44), (-130, 8), (-206, 62), (-120, 50), (-30, 40), (40, 8)], mix(blk, sh, 0.28))
    for k in range(5): scurve(c, [(-10 - k * 22, -20 + k * 10), (-70 - k * 22, 10 + k * 11), (-130 - k * 14, 40 + k * 5)], 4, mix(sh, WHITE, 0.25), 0.55)
    c.save(); c.translate(140, -112); c.rotate(-0.30 * peck + tilt + 0.05 * math.sin(t * 2.2 + ph))
    blob(c, [(54, -12), (110, -8), (168, 10), (110, 18), (54, 26)], (0.15, 0.15, 0.19)); line(c, [(60, 8), (160, 10)], 3, INK, 0.8)
    ell(c, 0, 0, 66, 60, blk); ell(c, -8, -18, 44, 30, sh, 0.35); eye(c, 24, -8, 15, (0.62, 0.42, 0.22), t, (0.25, 0), ph=ph)
    if stick > 0:
        line(c, [(92, 6), (92 + 210 * stick, 58 * stick + 6)], 10, (0.62, 0.44, 0.26)); line(c, [(92, 4), (92 + 210 * stick, 58 * stick + 3)], 3, (0.85, 0.66, 0.42))
        if grub > 0:
            gx, gy = 92 + 210, 64; [ell(c, gx + 10 + 15 * k, gy + 12 * math.sin(t * 7 + k) * 0.6 + 6 * k, 15, 13, mix((0.98, 0.90, 0.70), INK, 0.05 * (k % 2)), grub) for k in range(4)]
    c.restore(); c.restore(); c.restore()


def chicken(c, x, y, s, t, face=1, walk=0.0, ph=0.0, stare=0.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s * face, s); g = t * 8 + ph; wh = (0.98, 0.96, 0.92); hb = math.sin(g) * 12 * walk; yl = (0.96, 0.66, 0.18)
    for k, dx in enumerate((-10, 34)):
        sw = math.sin(g + k * math.pi) * walk * 34; taper(c, dx, -100, dx + sw * 0.5, -54, 13, 8, yl); taper(c, dx + sw * 0.5, -54, dx + sw, -8 - max(0, math.cos(g + k * math.pi)) * 14 * walk, 8, 6, yl)
        for q in (30, 10, -20): taper(c, dx + sw, -7 - max(0, math.cos(g + k * math.pi)) * 14 * walk, dx + sw + q, -max(0, math.cos(g + k * math.pi)) * 14 * walk, 6, 4, yl)
    for k in range(6): an = math.pi + 0.55 + k * 0.17; taper(c, -92, -196, -92 + math.cos(an) * 118, -196 + math.sin(an) * 118, 22, 20, mix(wh, INK, 0.05 + 0.03 * (k % 2)))
    sp = [(-120, -196), (-70, -168), (0, -156), (70, -186), (100, -250), (112 + hb, -308)]; rad = [34, 74, 88, 72, 48, 38]
    body(c, sp, rad, wh, (0.88, 0.85, 0.80), None, top=0.0, dark=0.12)
    blob(c, [(34, -196), (-30, -206), (-104, -178), (-128, -140), (-60, -122), (10, -130)], mix(wh, INK, 0.09)); [scurve(c, [(-20 - 26 * k, -160 + 4 * k), (-52 - 22 * k, -140 + 2 * k)], 5, mix(wh, INK, 0.22), 0.8) for k in range(3)]
    c.save(); c.translate(120 + hb, -330); c.rotate(0.03 * math.sin(t * 3))
    for k, (bx, by, br_) in enumerate(((-26, -44, 17), (-2, -56, 21), (24, -48, 17))): ell(c, bx, by, br_, br_ * 1.15, (0.88, 0.16, 0.16))
    ell(c, 0, 0, 47, 48, wh); poly(c, [(38, -10), (92, 6), (38, 20)], yl); line(c, [(42, 6), (84, 6)], 3, INK, 0.5); ell(c, 34, 36, 13, 21, (0.86, 0.15, 0.16))
    ell(c, 14, -8, 14, 14, (1, 0.72, 0.25)); ell(c, 14 + 3 * (1 - stare), -8, 8, 1.5 if (t + ph) % 3.1 < 0.1 else 9, INK); ell(c, 18, -12, 3, 3, WHITE)
    if stare > 0: line(c, [(-4, -26), (30, -20 + 2)], 6 * stare, mix(wh, INK, 0.55))
    c.restore(); c.restore()


def flyer(c, x, y, s, t, kind=0, col=INK, ph=0.0, a=1.0, face=1):
    """Small birds in flight, eight different builds, for the flock."""
    k = kind % 8; c.save(); c.translate(x, y); c.scale(s * face, s); f = math.sin(t * [9, 5, 13, 4, 7, 11, 3.2, 6][k] + ph)
    span = [1.0, 1.5, 0.75, 1.9, 1.1, 0.8, 2.1, 1.25][k]; L = [1.0, 1.2, 0.8, 1.1, 1.5, 0.9, 1.3, 1.0][k]
    c2 = mix(col, WHITE, 0.30)
    blob(c, [(-64 * L, -4), (-100 * L, 10), (-60 * L, 14), (0, 22), (46 * L, 12), (62 * L, -4), (40 * L, -20), (-10, -18)], col, a)
    neck = [0, 0, 0, 0, 46, 0, 0, 60][k]; hx = 58 * L + neck
    if neck: line(c, [(44 * L, -6), (hx, -16)], 15, col, a)
    ell(c, hx, -12, 19, 18, col, a); bl_ = [22, 26, 42, 30, 44, 18, 34, 60][k]; poly(c, [(hx + 12, -20), (hx + 12 + bl_, -8), (hx + 12, -2)], (0.98, 0.68, 0.22), a); ell(c, hx + 5, -16, 3.6, 3.6, WHITE, a)
    for q, cc in ((0, mix(col, INK, 0.25)), (1, c2)):                     # wings: broad at the shoulder, fingered at the tip
        up = f * 84 * span; o = q * 9
        blob(c, [(30 + o, -9), (14 + o, -9 - up * 0.52), (-14 * span + o, -10 - up * 1.12), (-46 * span + o, -8 - up * 1.52), (-40 * span + o, -6 - up * 1.16), (-34 * span + o, -4 - up * 0.70), (-34 + o, 2)], cc, a)
        for j in range(3): e0 = (-(16 + 13 * j) * span + o, -9 - up * (1.00 - 0.16 * j)); taper(c, *e0, e0[0] - (30 - 4 * j) * span, e0[1] - up * 0.22 + 7, 7 * span, 2.5, mix(cc, INK, 0.08), a)
    c.restore()


# ================================================================== SCENERY
sys.path.insert(0, "/home/claude/kb")
import numpy as np
from coast import COASTS as _CO
_RINGS = [np.array(r, dtype=float) for r in _CO]
MOSS = (0.24, 0.42, 0.26); MOSS2 = (0.13, 0.27, 0.22); FERN = (0.36, 0.60, 0.28); HAZE = (0.70, 0.84, 0.80)


def hills(c, y, col, seed=1, amp=90, x0=-400, x1=W + 400, base=H + 400, step=150):
    R = random.Random(seed); pts = [(x0 - 200, base)]; x = x0 - 200
    while x <= x1 + 200: pts.append((x, y + R.uniform(-amp, amp))); x += step
    c.new_path(); c.move_to(*pts[0]); c.line_to(*pts[1])
    for i in range(1, len(pts) - 1):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]; mx = (ax + bx) / 2; c.curve_to(mx, ay, mx, by, bx, by)
    c.line_to(x1 + 200, base); c.close_path(); c.set_source_rgb(*col); c.fill()


def fern(c, x, y, s, col, seed=1, spread=1.0):
    R = random.Random(seed)
    for k in range(8):
        a0 = -math.pi / 2 + (k - 3.5) * 0.30 * spread + R.uniform(-0.08, 0.08); L = R.uniform(150, 230) * s; px, py, an = x, y, a0; pts = []
        for i in range(10):
            pts.append((px, py)); an += (a0 + math.pi / 2) * 0.11 + (0.05 if a0 > -math.pi / 2 else -0.05); px += math.cos(an) * L / 9; py += math.sin(an) * L / 9
        cc = mix(col, WHITE if k % 2 else INK, 0.10); line(c, pts, 5 * s, mix(cc, INK, 0.18))
        for i in range(1, 10):
            (ax, ay), (bx, by) = pts[i - 1], pts[i]; d = math.atan2(by - ay, bx - ax); lf = (46 - i * 3.6) * s
            for sd in (-1, 1):
                q = d + sd * 1.05; poly(c, [(bx - math.cos(d) * 6 * s, by - math.sin(d) * 6 * s), (bx + math.cos(q) * lf, by + math.sin(q) * lf), (bx + math.cos(d) * 10 * s, by + math.sin(d) * 10 * s)], cc)


def conifer(c, x, y, s, col, snow=0.0, seed=1):
    R = random.Random(seed); rect(c, x - 13 * s, y - 60 * s, 26 * s, 62 * s, mix(col, (0.25, 0.16, 0.12), 0.7))
    for k in range(6):
        w = (170 - k * 25) * s * R.uniform(0.92, 1.08); yy = y - (50 + k * 78) * s
        pts = [(x - w, yy), (x - w * 0.45, yy - 14 * s), (x, yy + 12 * s), (x + w * 0.45, yy - 14 * s), (x + w, yy), (x + w * 0.30, yy - 88 * s), (x, yy - 128 * s), (x - w * 0.30, yy - 88 * s)]
        poly(c, pts, mix(col, INK, 0.16 - 0.03 * k))
        if snow: poly(c, [(x - w * 0.92, yy - 6 * s), (x - w * 0.30, yy - 88 * s), (x, yy - 128 * s), (x + w * 0.16, yy - 104 * s), (x - w * 0.12, yy - 62 * s), (x - w * 0.34, yy - 30 * s)], (0.80, 0.90, 1.0), 0.75 * snow)


def cycad(c, x, y, s, col, seed=1, lean=0.0):
    """Trunk with a crown of arching leaves: the tree people expect beside a dinosaur."""
    R = random.Random(seed); tx, ty = x + lean * 160 * s, y - 330 * s
    taper(c, x, y, (x + tx) / 2 - 10 * s, (y + ty) / 2, 30 * s, 23 * s, (0.36, 0.26, 0.19)); taper(c, (x + tx) / 2 - 10 * s, (y + ty) / 2, tx, ty, 23 * s, 18 * s, (0.40, 0.29, 0.21))
    for k in range(7): u = k / 7; line(c, [(lerp(x, tx, u) - 22 * s, lerp(y, ty, u) - 8 * s), (lerp(x, tx, u) + 20 * s, lerp(y, ty, u) - 2 * s)], 4 * s, (0.26, 0.18, 0.13), 0.7)
    for k in range(12):
        a0 = -math.pi / 2 + (k - 5.5) * 0.36 + R.uniform(-0.05, 0.05); px, py, an = tx, ty, a0; L = R.uniform(210, 270) * s; pts = [(px, py)]
        for i in range(8): an += (0.17 if math.cos(a0) > 0 else -0.17); px += math.cos(an) * L / 8; py += math.sin(an) * L / 8; pts.append((px, py))
        cc = mix(col, WHITE if k % 2 else INK, 0.10); wd = [8, 20, 25, 25, 22, 17, 11, 6, 2]
        blob(c, tube(pts, [w_ * s for w_ in wd]), cc); line(c, pts, 3 * s, mix(cc, INK, 0.3), 0.6)


def broadleaf(c, x, y, s, col, seed=1):
    R = random.Random(seed); taper(c, x, y, x + 6 * s, y - 300 * s, 30 * s, 20 * s, (0.34, 0.24, 0.18))
    for k in range(9): an = R.uniform(0, TAU); d = R.uniform(20, 120) * s; r = R.uniform(80, 125) * s; ell(c, x + math.cos(an) * d, y - 380 * s + math.sin(an) * d * 0.8, r, r * 0.88, mix(col, INK if k < 4 else WHITE, 0.14 if k < 4 else 0.07))


def cloudp(c, x, y, s, col=WHITE, a=0.9, seed=1):
    R = random.Random(seed)
    for k in range(7): ell(c, x + (k - 3) * 60 * s, y - R.uniform(0, 36) * s, R.uniform(56, 86) * s, R.uniform(36, 58) * s, col, a)
    rr(c, x - 230 * s, y - 4 * s, 460 * s, 52 * s, 26 * s, col, a)


def asteroid(c, x, y, r, t, heat=1.0, an=2.3, spin=0.0, a=1.0):
    """an = the direction it is travelling, so the fire streams out behind it."""
    if heat > 0.02:
        bx, by = -math.cos(an), -math.sin(an); nx, ny = -by, bx
        glow(c, x, y, r * 2.6, (1.0, 0.45, 0.12), 0.55 * heat * a)
        for k, (w_, L, col) in enumerate(((1.16, 4.6, (0.86, 0.20, 0.08)), (0.92, 3.7, (1.0, 0.46, 0.10)), (0.62, 2.7, (1.0, 0.78, 0.28)), (0.34, 1.8, (1.0, 0.96, 0.78)))):
            f = 1 + 0.07 * math.sin(t * 17 + k * 1.7); wb = 0.10 * math.sin(t * 9 + k)
            pts = [(x + nx * r * w_ - bx * r * 0.35, y + ny * r * w_ - by * r * 0.35), (x + nx * r * w_ * 0.86 + bx * r * L * 0.35, y + ny * r * w_ * 0.86 + by * r * L * 0.35),
                   (x + nx * r * (0.34 * w_ + wb) + bx * r * L * 0.74 * f, y + ny * r * (0.34 * w_ + wb) + by * r * L * 0.74 * f), (x + nx * r * wb + bx * r * L * f, y + ny * r * wb + by * r * L * f),
                   (x - nx * r * (0.34 * w_ - wb) + bx * r * L * 0.72 * f, y - ny * r * (0.34 * w_ - wb) + by * r * L * 0.72 * f), (x - nx * r * w_ * 0.86 + bx * r * L * 0.35, y - ny * r * w_ * 0.86 + by * r * L * 0.35),
                   (x - nx * r * w_ - bx * r * 0.35, y - ny * r * w_ - by * r * 0.35), (x - bx * r * 1.06, y - by * r * 1.06)]
            blob(c, pts, col, (0.55, 0.72, 0.85, 0.9)[k] * heat * a)
    R = random.Random(12); n = 15; c.save(); c.translate(x, y); c.rotate(spin); base = (0.33, 0.28, 0.27)
    out = [(math.cos(k * TAU / n) * r * R.uniform(0.86, 1.06), math.sin(k * TAU / n) * r * R.uniform(0.86, 1.06)) for k in range(n)]
    poly(c, out, base, a); c.save(); c.new_path(); c.move_to(*out[0]); [c.line_to(*p) for p in out[1:]]; c.close_path(); c.clip()
    c.rotate(-spin); lx, ly = math.cos(an), math.sin(an)
    lg = cairo.LinearGradient(-lx * r, -ly * r, lx * r, ly * r); lg.add_color_stop_rgba(0, *mix(base, INK, 0.62), a); lg.add_color_stop_rgba(0.45, *mix(base, INK, 0.18), a); lg.add_color_stop_rgba(1, *mix(mix(base, WHITE, 0.28), (1.0, 0.52, 0.20), 0.55 * heat), a); c.set_source(lg); c.paint(); c.rotate(spin)
    for k in range(11):
        q = R.uniform(0, TAU); d = R.uniform(0.05, 0.78) * r; cr = r * R.uniform(0.08, 0.22); cx_, cy_ = math.cos(q) * d, math.sin(q) * d
        ell(c, cx_, cy_, cr, cr * 0.82, mix(base, INK, 0.52), 0.85 * a); ell(c, cx_ + cr * 0.16, cy_ + cr * 0.18, cr * 0.74, cr * 0.58, mix(base, WHITE, 0.10), 0.8 * a)
    c.restore(); c.restore()
    if heat > 0.02:                                                                     # the glowing leading edge
        c.new_path(); c.arc(x, y, r * 1.0, an - 1.05, an + 1.05); c.set_line_width(r * 0.13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 0.82, 0.42, 0.8 * heat * a); c.stroke()
        Q = random.Random(int(t * 20))
        for k in range(12):
            q = an + math.pi + Q.uniform(-0.5, 0.5); d = r * Q.uniform(1.2, 4.2); ell(c, x + math.cos(q) * d, y + math.sin(q) * d, Q.uniform(3, 9), Q.uniform(3, 9), (1, 0.80, 0.35), a * heat * Q.uniform(0.4, 0.9))


# ------------------------------------------------------------------ A REAL GLOBE
def _proj(lon, lat, lon0, lat0):
    lo = np.radians(lon - lon0); la = np.radians(lat); l0 = math.radians(lat0)
    x = np.cos(la) * np.sin(lo); y = math.cos(l0) * np.sin(la) - math.sin(l0) * np.cos(la) * np.cos(lo); z = math.sin(l0) * np.sin(la) + math.cos(l0) * np.cos(la) * np.cos(lo)
    m = np.hypot(x, y); m[m == 0] = 1; hid = z < 0
    x = np.where(hid, x / m, x); y = np.where(hid, y / m, y); return x, -y, z


def _patch(lon, lat, rho, seed):
    """A ragged spherical cap. Radius wobbles about rho so its AREA stays that of the cap."""
    R = random.Random(seed); n = 26; wob = [1 + 0.17 * math.sin(k * 3 * TAU / n + seed) + 0.09 * math.sin(k * 7 * TAU / n + seed * 2) for k in range(n)]
    q = math.sqrt(n / sum(w_ * w_ for w_ in wob)); out = []; la0, lo0 = math.radians(lat), math.radians(lon)
    for k in range(n):
        d = math.radians(rho * wob[k] * q); b = k * TAU / n; la = math.asin(math.sin(la0) * math.cos(d) + math.cos(la0) * math.sin(d) * math.cos(b))
        lo = lo0 + math.atan2(math.sin(b) * math.sin(d) * math.cos(la0), math.cos(d) - math.sin(la0) * math.sin(la)); out.append((math.degrees(lo), math.degrees(la)))
    return np.array(out)


# Twelve caps of 12 degrees = 12 x (1 - cos 12) / 2 = 13.1% of the sphere. The area is the
# claim being made ("thirteen percent of the planet"), so it is enforced here, not eyeballed.
# Positions: big oil and gas provinces, as an illustration of "hydrocarbon-rich" ground.
OILSPOTS = [(-91, 21), (-108, 50), (-66, 6), (-40, -19), (5, 3), (18, 29), (49, 27), (72, 62), (2, 58), (-151, 70), (112, 1), (118, -20)]
assert abs(len(OILSPOTS) * (1 - math.cos(math.radians(12))) / 2 - 0.13) < 0.004
_PATCH = [_patch(lo, la, 12, 3 + k) for k, (lo, la) in enumerate(OILSPOTS)]


def ringpath(c, ring, x, y, r, lon0, lat0):
    """Orthographic polygon, cut at the limb. Where a coastline goes behind the globe it is
       closed along the SHORTER way round the limb; simply clamping hidden points to the edge
       wraps the whole disc and floods the Pacific with land."""
    px, py, z = _proj(ring[:, 0], ring[:, 1], lon0, lat0); vis = z > 0; n = len(px)
    if not vis.any(): return False
    if vis.all():
        c.new_path(); c.move_to(x + px[0] * r, y + py[0] * r)
        for k in range(1, n): c.line_to(x + px[k] * r, y + py[k] * r)
        c.close_path(); return True
    st = next(k for k in range(n) if vis[k] and not vis[k - 1]); out = []; leave = None
    def edge(i, j): f = z[i] / (z[i] - z[j]) if z[i] != z[j] else 0.5; ex, ey = px[i] + (px[j] - px[i]) * f, py[i] + (py[j] - py[i]) * f; m = math.hypot(ex, ey) or 1; return ex / m, ey / m
    def arc(p, q):
        a0, a1 = math.atan2(p[1], p[0]), math.atan2(q[1], q[0]); d = (a1 - a0 + math.pi) % TAU - math.pi; m = max(1, int(abs(d) / 0.12)); return [(math.cos(a0 + d * j / m), math.sin(a0 + d * j / m)) for j in range(1, m + 1)]
    first = None
    for q in range(n):
        k = (st + q) % n; prev = (k - 1) % n
        if vis[k] and not vis[prev]:
            e = edge(k, prev); first = first or e
            if leave: out += arc(leave, e)
            out.append(e)
        if vis[k]: out.append((px[k], py[k]))
        elif vis[prev]: leave = edge(prev, k); out.append(leave)
    if leave and first: out += arc(leave, first)
    c.new_path(); c.move_to(x + out[0][0] * r, y + out[0][1] * r); [c.line_to(x + u * r, y + v * r) for u, v in out[1:]]; c.close_path(); return True


def globe(c, x, y, r, t, lon0, lat0, spots=None, a=1.0, land=(0.42, 0.62, 0.34), sea=((0.16, 0.50, 0.80), (0.05, 0.20, 0.44))):
    glow(c, x, y, r * 1.24, (0.40, 0.75, 1.0), 0.50 * a); ell(c, x, y, r * 1.025, r * 1.025, (0.62, 0.86, 1.0), 0.5 * a)
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.4, r * 0.1, x, y, r * 1.05); g.add_color_stop_rgba(0, *mix(sea[0], WHITE, 0.12), a); g.add_color_stop_rgba(0.6, *sea[0], a); g.add_color_stop_rgba(1, *sea[1], a)
    c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source(g); c.fill(); c.save(); c.new_path(); c.arc(x, y, r, 0, TAU); c.clip()
    for ring in _RINGS:
        if ringpath(c, ring, x, y, r, lon0, lat0): c.set_source_rgba(*(land if ring[:, 1].mean() > -62 else (0.80, 0.84, 0.80)), a); c.fill_preserve(); c.set_source_rgba(*mix(land, WHITE, 0.35), 0.55 * a); c.set_line_width(r * 0.006); c.stroke()
    if spots:
        for k, ring in enumerate(_PATCH):
            u = clamp(spots * (len(_PATCH) + 3) - k) if isinstance(spots, float) else 1
            if u > 0.02 and ringpath(c, ring, x, y, r, lon0, lat0):
                p = 0.80 + 0.12 * math.sin(t * 4 + k); c.set_source_rgba(1.0, 0.45, 0.08, p * u * a); c.fill_preserve(); c.set_source_rgba(1, 0.80, 0.38, u * a); c.set_line_width(r * 0.011); c.stroke()
    R = random.Random(3)
    for k in range(15):                                                                 # drifting cloud streaks
        lo = (R.uniform(0, 360) + t * 3.0) % 360; la = R.uniform(-60, 64); L_ = R.uniform(16, 40); wd = r * R.uniform(0.022, 0.050)
        for q_ in range(3):
            f = 1 - 0.27 * q_; q = np.array([(lo + 3 * q_ + L_ * f * (j / 7 - 0.5), la + 0.9 * math.sin(j * 0.45 + k) + 1.4 * q_) for j in range(8)]); px, py, z = _proj(q[:, 0], q[:, 1], lon0, lat0)
            if (z > 0.08).all(): scurve(c, [(x + px[j] * r, y + py[j] * r) for j in range(8)], wd * (1 + 0.25 * q_), WHITE, 0.17 * a)
    sh = cairo.RadialGradient(x - r * 0.42, y - r * 0.46, r * 0.5, x - r * 0.1, y - r * 0.1, r * 1.32); sh.add_color_stop_rgba(0, 0, 0, 0.05, 0); sh.add_color_stop_rgba(1, 0, 0.01, 0.07, 0.72 * a); c.set_source(sh); c.paint(); c.restore()


def cosmos(c, t, dx=0.0, warm=0.0):
    """Deep space with real depth: gas, dust lanes and three layers of stars."""
    def far(q):
        g = cairo.LinearGradient(0, 0, 500, H); g.add_color_stop_rgb(0, 0.055, 0.045, 0.150); g.add_color_stop_rgb(0.5, 0.075, 0.070, 0.220); g.add_color_stop_rgb(1, 0.030, 0.060, 0.150); q.set_source(g); q.paint(); R = random.Random(9)
        for k in range(26):
            cx_, cy_ = R.uniform(-100, W + 500), R.uniform(-100, H + 100); glow(q, cx_, cy_, R.uniform(260, 560), [(0.44, 0.18, 0.62), (0.14, 0.34, 0.72), (0.70, 0.26, 0.42)][k % 3], R.uniform(0.10, 0.24))
        for k in range(330): ell(q, R.uniform(0, W + 400), R.uniform(0, H), R.uniform(0.8, 2.3), R.uniform(0.8, 2.3), WHITE, R.uniform(0.3, 0.9))
    blit(c, layer("cosmos", W + 400, H, far), -200 + dx * 0.3, 0); R = random.Random(4)
    for k in range(46): sx = (R.uniform(0, W + 300) + dx) % (W + 300) - 150; sy = R.uniform(0, H); r = R.uniform(1.8, 4.6); ell(c, sx, sy, r, r, mix(WHITE, (0.7, 0.85, 1.0), R.random()), 0.45 + 0.5 * abs(math.sin(t * R.uniform(1, 3) + k)))


def crosshair(c, x, y, r, t, col=RED, a=1.0):
    for q in (1.0, 0.56): c.new_path(); c.arc(x, y, r * q, 0, TAU); c.set_line_width(r * 0.10); c.set_source_rgba(*col, a); c.stroke()
    for k in range(4): an = k * TAU / 4 + t * 0.6; line(c, [(x + math.cos(an) * r * 0.72, y + math.sin(an) * r * 0.72), (x + math.cos(an) * r * 1.36, y + math.sin(an) * r * 1.36)], r * 0.12, col, a)
    ell(c, x, y, r * 0.12, r * 0.12, col, a)


def dust(c, x, y, r, u, col=(0.72, 0.64, 0.52), n=12, seed=1, a=1.0):
    """A puff that opens and thins. u 0..1"""
    if not 0 < u < 1: return
    R = random.Random(seed)
    for k in range(n): an = math.pi + R.uniform(0.05, 0.95) * math.pi; d = r * ease(u) * R.uniform(0.4, 1.2); q = r * R.uniform(0.18, 0.34) * (0.5 + u); ell(c, x + math.cos(an) * d, y + math.sin(an) * d * 0.55, q, q * 0.85, mix(col, WHITE, R.uniform(0, 0.25)), a * (1 - u) * 0.8)


def motes(c, t, n, col, seed=1, vy=-14, vx=8, r=(2, 6), a=0.6, y0=0, y1=H):
    R = random.Random(seed)
    for k in range(n): px = (R.uniform(0, W + 200) + t * vx * R.uniform(0.6, 1.6) + 20 * math.sin(t + k)) % (W + 200) - 100; py = y0 + (R.uniform(0, y1 - y0) + t * vy * R.uniform(0.6, 1.6)) % (y1 - y0); q = R.uniform(*r); ell(c, px, py, q, q, col, a * R.uniform(0.4, 1))


def saurobones(c, x, y, s, t, a=1.0, neck=0.0, ph=0.0, buried=0.0):
    """The same pose as sauropod(), as a skeleton, so one can become the other."""
    if a <= 0: return
    c.save(); c.translate(x, y); SS(c, s); bn = (0.93, 0.88, 0.76); bd = (0.70, 0.60, 0.48)
    if a < 1: c.push_group()
    sp = [(lerp(-1080, -300, i / 6), lerp(-250, -452, (i / 6) ** 0.8)) for i in range(7)] + [(-190, -474), (-60, -482), (70, -478), (185, -470)]; L = 118.0; an = lerp(-0.42, -0.80, neck); px, py = 262, -494
    for i in range(8): sp.append((px, py)); aa = an - (0.10 + 0.115 * neck) * math.sin(i * 0.52) + (0.16 * i / 7 if neck < 0.5 else 0.06 * i / 7); px += math.cos(aa) * L; py += math.sin(aa) * L
    for ox, k in ((-215, 0), (205, 0), (-275, 1), (140, 1)):
        cc = mix(bd, bn, k); taper(c, ox, -380, ox + 8, -190, 25, 17, cc); taper(c, ox + 8, -180, ox + 2, -40, 19, 14, cc); ell(c, ox + 6, -186, 25, 20, cc); [taper(c, ox + 4, -34, ox - 30 + q * 24, -4, 9, 7, cc) for q in range(4)]
    for k in range(9):
        u = k / 8; rx = lerp(-150, 190, u); L_ = 250 * math.sin(math.pi * (0.22 + 0.62 * u)); scurve(c, [(rx, -474), (rx - 44, -474 + L_ * 0.45), (rx - 16, -474 + L_)], 15, mix(bn, bd, 0.25 + 0.3 * (k % 2)))
    taper(c, -290, -480, -180, -404, 46, 26, bn); taper(c, 236, -470, 150, -360, 34, 20, bn)
    for i in range(len(sp) - 1):                                                         # vertebrae
        (ax, ay), (bx, by) = sp[i], sp[i + 1]; d = math.hypot(bx - ax, by - ay); m = max(1, int(d / 42)); q = lerp(9, 27, clamp(i / 6)) if i < 8 else lerp(27, 17, clamp((i - 9) / 8))
        for j in range(m):
            u = (j + 0.5) / m; vx, vy = lerp(ax, bx, u), lerp(ay, by, u); an_ = math.atan2(by - ay, bx - ax); c.save(); c.translate(vx, vy); c.rotate(an_); poly(c, [(-7, -q * 0.7), (4, -q * 2.0), (14, -q * 0.7)], bd); rr(c, -17, -q * 0.78, 34, q * 1.56, q * 0.5, bn); c.restore()
    hx, hy = sp[-1]; dx, dy = hx - sp[-2][0], hy - sp[-2][1]; c.save(); c.translate(hx, hy); c.rotate(math.atan2(dy, dx) * 0.35 + 0.30)
    blob(c, [(-36, -26), (-6, -52), (34, -50), (76, -32), (122, -18), (128, 4), (60, 12), (-20, 18)], bn); ell(c, 24, -26, 14, 13, INK, 0.75); ell(c, 86, -14, 12, 8, INK, 0.6); blob(c, [(-20, 24), (40, 26), (116, 18), (108, 32), (30, 42)], bd); c.restore()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def chick(c, x, y, s, t, ph=0.0, face=1, a=1.0):
    """Tyrannosaur hatchling: downy, oversized eye, stubby snout, already has the brow."""
    c.save(); c.translate(x, y + 4 * math.sin(t * 5 + ph)); c.scale(s * face, s); col = (0.80, 0.83, 0.88); R = random.Random(int(ph * 10) + 1); op = max(0, math.sin(t * 5.2 + ph * 2)) ** 3
    for k in range(30): an = math.pi * (0.80 + 0.95 * k / 29); taper(c, -14 + math.cos(an) * 74, -40 + math.sin(an) * 66, -14 + math.cos(an) * (98 + 9 * R.random()), -40 + math.sin(an) * (90 + 9 * R.random()) + 2 * math.sin(t * 6 + k), 13, 4, mix(col, WHITE if k % 2 else (0.55, 0.60, 0.70), 0.30))
    ell(c, -12, -34, 86, 78, col); ell(c, 10, -10, 58, 50, (0.95, 0.95, 0.98))
    c.save(); c.translate(24, -112); c.rotate(-0.16 - 0.14 * op + 0.05 * math.sin(t * 2.2 + ph))
    if op > 0.03: c.save(); c.rotate(0.55 * op); blob(c, [(6, 22), (70, 24), (108, 18), (100, 40), (50, 48), (4, 44)], (0.90, 0.88, 0.90)); blob(c, [(14, 20), (68, 22), (98, 18), (62, 34)], (0.80, 0.34, 0.38)); c.restore()
    for k in range(9): an = math.pi * (0.95 + 0.62 * k / 8); taper(c, math.cos(an) * 56, math.sin(an) * 56, math.cos(an) * 84, math.sin(an) * 82 + 2 * math.sin(t * 5 + k), 11, 3, mix(col, WHITE if k % 2 else (0.55, 0.60, 0.70), 0.28))
    blob(c, [(-62, 4), (-46, -48), (4, -66), (52, -46), (100, -18), (118, 6), (104, 26), (46, 32), (-6, 44), (-50, 36)], col); blob(c, [(-6, 42), (50, 30), (106, 24), (116, 8), (64, 16), (10, 22)], (0.96, 0.96, 0.98), 0.9)
    scurve(c, [(108, 20), (62, 26), (16, 28)], 5, (0.36, 0.40, 0.50), 0.8); ell(c, 100, -8, 5, 4, (0.30, 0.33, 0.42)); bl = eye(c, 16, -10, 27, (0.98, 0.74, 0.22), t, (0.14, -0.06), ph=ph); lidcover(c, 16, -10, 27, mix(col, INK, 0.16), bl if bl > 0.5 else 0.0); c.restore(); c.restore()


def aurora(c, t, y=420, a=1.0):
    """northern lights in narrow columns that meet exactly, drawn small and scaled up, so no thin lines show"""
    sm = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 300); q_ = cairo.Context(sm)
    for b, (col, yy, amp, h) in enumerate((((0.20, 0.95, 0.62), y, 90, 420), ((0.25, 0.75, 0.95), y - 150, 70, 360), ((0.72, 0.35, 0.95), y - 260, 60, 300))):
        for i in range(0, 1080, 8):
            f = i * 0.006 + b * 2; top = yy + math.sin(f + t * 0.5) * amp + math.sin(f * 2.7 - t * 0.7) * amp * 0.4; q = 0.40 + 0.35 * math.sin(f * 3.1 + t * 1.3 + b); y0, y1 = int((top - h) / 4), int(top / 4) + 1; g = cairo.LinearGradient(0, (top - h) / 4, 0, top / 4)
            g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(0.72, *col, 0.34 * q * a); g.add_color_stop_rgba(1, *mix(col, WHITE, 0.3), 0); q_.rectangle(i // 4, y0, 2, y1 - y0); q_.set_source(g); q_.fill()
    c.save(); c.scale(4, 4); p = cairo.SurfacePattern(sm); p.set_filter(cairo.FILTER_BILINEAR); p.set_extend(cairo.EXTEND_PAD); c.set_source(p); c.rectangle(0, 0, 270, 300); c.fill(); c.restore()


def snowfall(c, t, n=90, a=0.9, seed=2):
    R = random.Random(seed)
    for k in range(n): v = R.uniform(90, 240); px = (R.uniform(0, W + 200) - t * v * 0.35 + 26 * math.sin(t * 1.4 + k)) % (W + 200) - 100; py = (R.uniform(0, H) + t * v) % (H + 40) - 20; q = R.uniform(2.5, 8); ell(c, px, py, q, q, WHITE, a * R.uniform(0.45, 1))


def tower(q, w, h, col, seed, lit=0.55):
    """One building, drawn at the origin with its foot at y = h."""
    R = random.Random(seed); g = cairo.LinearGradient(0, 0, w, 0); g.add_color_stop_rgb(0, *mix(col, WHITE, 0.10)); g.add_color_stop_rgb(1, *mix(col, INK, 0.25)); q.new_path(); q.rectangle(0, 0, w, h); q.set_source(g); q.fill()
    rect(q, 0, 0, w, 16, mix(col, WHITE, 0.25)); rect(q, w * 0.7, 0, w * 0.3, h, INK, 0.10); n = max(3, int(w / 46)); m = int((h - 40) / 56); ww = (w - 30) / n
    for i in range(n):
        for j in range(m): on = R.random() < lit; rect(q, 20 + i * ww, 38 + j * 56, ww - 16, 34, (1.0, 0.84, 0.48) if on else mix(col, INK, 0.42), 0.95 if on else 0.75)


def sky3(c, top, mid, bot, y1=H):
    """Three stops. A straight blend from blue to cream goes grey in the middle and reads as dead space."""
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(0.42, *mid); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()


def bigarm(c, x0, y0, x1, y1, w=1.0, col=(0.90, 0.92, 0.96)):
    """A straight, visible arm with a glove: the rig's own arms are too short to reach over a helmet."""
    taper(c, x0, y0, x1, y1, 24 * w, 19 * w, col); ell(c, x1, y1, 26 * w, 26 * w, (0.25, 0.27, 0.34)); line(c, [(lerp(x0, x1, 0.84), lerp(y0, y1, 0.84))] * 2, 50 * w, (0.86, 0.20, 0.20))
