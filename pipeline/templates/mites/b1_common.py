S0 = {n: s for n, s in SC}
def L(name, i, w, n=1, d=0.0): return WORD(i, w, n, d) - S0[name]                    # a word's time, measured inside its scene
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


def cam(c, x, y, zoom, rot=0.0):
    c.translate(W / 2, H / 2); c.rotate(rot); SS(c, zoom); c.translate(-x, -y)


def keys(lt, ks):
    """Camera path: [(time, x, y, zoom, rot)...], eased between keys."""
    if lt <= ks[0][0]: return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if lt <= b[0]: u = eio((lt - a[0]) / (b[0] - a[0])); return tuple(lerp(p, q, u) for p, q in zip(a[1:], b[1:]))
    return ks[-1][1:]


def shake(t, k): return (math.sin(t * 61) * 9 * k + math.sin(t * 37) * 5 * k, math.cos(t * 53) * 9 * k)


def prop(c, name, w, h, fn, x, y, s=1.0, a=1.0, ss=1.0):
    """Blit a cached prop with its foot (bottom centre) at x, y."""
    c.save(); c.translate(x, y); SS(c, s); blit(c, layer(name, w, h, fn, ss), -w / 2, -h, a); c.restore()


def P_fern(c, x, y, s, seed=1, col=FERN, a=1.0): prop(c, f"fern{seed}{col}", 560, 330, lambda q: fern(q, 280, 322, 1.25, col, seed), x, y, s, a, 1.7)
def P_cycad(c, x, y, s, seed=1, col=(0.26, 0.50, 0.28), a=1.0): prop(c, f"cyc{seed}{col}", 640, 640, lambda q: cycad(q, 320, 630, 1.0, col, seed, 0.25 * (-1) ** seed), x, y, s, a)
def P_con(c, x, y, s, seed=1, col=(0.18, 0.38, 0.30), snow=0.0, a=1.0): prop(c, f"con{seed}{col}{snow}", 380, 640, lambda q: conifer(q, 190, 636, 1.0, col, snow, seed), x, y, s, a)
def P_tree(c, x, y, s, seed=1, col=(0.30, 0.56, 0.30), a=1.0): prop(c, f"bl{seed}{col}", 560, 640, lambda q: broadleaf(q, 280, 636, 1.0, col, seed), x, y, s, a)


def fore(c, t, col, dx=0.0, n=7, s=1.5, y=H + 70, a=1.0, seed=1):
    """Two rows of foreground leaves in SCREEN space, so the bottom of a tall frame is never bare."""
    if a <= 0: return
    for row, (cc, sc, yy) in enumerate(((mix(col, WHITE, 0.10), 0.86, -120), (mix(col, INK, 0.28), 1.12, 0))):
        for k in range(n):
            x = (k * (W + 420) / n + 90 * row + dx * (0.7 + 0.5 * row)) % (W + 420) - 210; c.save(); c.translate(x, y + yy + (1 - back(a)) * 420); c.rotate(0.035 * math.sin(t * 1.5 + k * 1.3 + row)); P_fern(c, 0, 0, s * sc, 1 + (k + seed) % 3, cc); c.restore()


def cretsky(c, t, top=(0.10, 0.46, 0.80), mid=(0.46, 0.80, 0.92), bot=(1.0, 0.92, 0.66)):
    sky3(c, top, mid, bot, 1500); glow(c, 800, 560, 560, (1.0, 0.92, 0.62), 0.75); ell(c, 800, 560, 92, 92, (1.0, 0.96, 0.80), 0.95)
    for k in range(4): cloudp(c, (k * 420 + t * (9 + 3 * k)) % 1700 - 300, 470 + 130 * (k % 3), 0.8 + 0.25 * (k % 2), WHITE, 0.62, k + 2)


def oneface(c, ang, x, y, s, a=1.0): pass


def dgrad(c, y0, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgb(p, *k) for p, k in stops]; c.set_source(g)


def beams(c, t, n=6, a=0.10, col=(1.0, 1.0, 0.82), y1=1900, spread=190, x0=60, sway=26):
    for k in range(n): x = x0 + k * spread + sway * math.sin(t * 0.5 + k * 1.3); poly(c, [(x, -60), (x + 90, -60), (x - 60 + 40 * math.sin(k), y1), (x - 300 + 40 * math.sin(k), y1)], col, a * (0.7 + 0.3 * math.sin(t * 0.9 + k * 2)))


def yard(c, t, warm=0.0):
    """Petrol station: sky, sun, canopy, far town."""
    sky3(c, mix((0.05, 0.44, 0.72), (0.34, 0.22, 0.52), warm), mix((0.42, 0.80, 0.86), (0.96, 0.52, 0.42), warm), mix((1.0, 0.88, 0.60), (1.0, 0.78, 0.44), warm), 1500); glow(c, 860, 800, 620, (1.0, 0.92, 0.62), 0.62)
    for k in range(4): cloudp(c, (k * 430 + t * 14) % 1700 - 300, 420 + 120 * (k % 3), 0.95, WHITE, 0.66, k + 1)


