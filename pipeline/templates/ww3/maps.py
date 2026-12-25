"""Globe, regional war maps and flags."""
import eng; globals().update({k: v for k, v in vars(eng).items() if not k.startswith("__")})
import geo
G = geo.data(); BLUE_ = (0.20, 0.48, 0.92); RED_ = (0.88, 0.25, 0.23); GREEN_ = (0.22, 0.68, 0.42); LAND = (0.62, 0.66, 0.50); LANDW = (0.90, 0.88, 0.78)
R110 = [(n, [r for r in R if len(r) > 3]) for n, _, R in G["110m"]]; BY110 = dict(R110)
NATO = ["United States of America", "Canada", "United Kingdom", "Iceland", "Norway", "Sweden", "Finland", "Denmark", "Estonia", "Latvia", "Lithuania", "Poland", "Germany", "Netherlands", "Belgium", "Luxembourg", "France", "Spain", "Portugal", "Italy", "Slovenia", "Croatia", "Hungary", "Slovakia", "Czechia", "Romania", "Bulgaria", "Greece", "Turkey", "Albania", "Montenegro", "Macedonia"]
AFRICA = ["Algeria", "Angola", "Benin", "Botswana", "Burkina Faso", "Burundi", "Cameroon", "Central African Rep.", "Chad", "Congo", "Côte d'Ivoire", "Dem. Rep. Congo", "Djibouti", "Egypt", "Eq. Guinea", "Eritrea", "Ethiopia", "Gabon", "Gambia", "Ghana", "Guinea", "Guinea-Bissau", "Kenya", "Lesotho", "Liberia", "Libya", "Madagascar", "Malawi", "Mali", "Mauritania", "Morocco", "Mozambique", "Namibia", "Niger", "Nigeria", "Rwanda", "S. Sudan", "Senegal", "Sierra Leone", "Somalia", "Somaliland", "South Africa", "Sudan", "Tanzania", "Togo", "Tunisia", "Uganda", "W. Sahara", "Zambia", "Zimbabwe", "eSwatini"]
SAMERICA = ["Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador", "Guyana", "Paraguay", "Peru", "Suriname", "Uruguay", "Venezuela"]
NEUTRAL = AFRICA + SAMERICA + ["India", "Indonesia", "Mexico", "Bangladesh", "Pakistan", "Vietnam", "Malaysia", "Sri Lanka", "Nepal", "Cambodia", "Laos", "Thailand", "Myanmar", "Guatemala", "Honduras", "Nicaragua", "Costa Rica", "Panama", "Mongolia", "Kazakhstan"]
CITY = [(-74, 40.7), (-118, 34), (-87.6, 41.9), (-95.4, 29.8), (-79.4, 43.7), (-99.1, 19.4), (-77, 38.9), (-122.4, 37.8), (-80.2, 25.8), (-46.6, -23.5), (-43.2, -22.9), (-58.4, -34.6), (-74.1, 4.7), (-77, -12), (-0.1, 51.5), (2.35, 48.9), (13.4, 52.5), (-3.7, 40.4), (12.5, 41.9), (37.6, 55.8), (30.3, 59.9), (21, 52.2), (30.5, 50.5), (28.98, 41), (18.1, 59.3), (24.9, 60.2), (31.2, 30), (3.4, 6.5), (36.8, -1.3), (28, -26.2), (15.3, -4.3), (46.7, 24.7), (51.4, 35.7), (44.4, 33.3), (55.3, 25.2), (67, 24.9), (72.9, 19.1), (77.2, 28.6), (88.4, 22.6), (77.6, 13), (90.4, 23.8), (100.5, 13.8), (106.8, -6.2), (103.8, 1.35), (121, 14.6), (106.7, 10.8), (114.2, 22.3), (121.5, 31.2), (116.4, 39.9), (104, 30.6), (121.5, 25), (127, 37.6), (139.7, 35.7), (135.5, 34.7), (141.3, 43.1), (151.2, -33.9), (145, -37.8), (174.8, -36.8), (82.9, 55), (131.9, 43.1), (60.6, 56.8), (-21.9, 64.1), (9.2, 45.5), (4.9, 52.4), (16.4, 48.2), (-6.3, 53.3), (-9.1, 38.7), (23.7, 38), (69.2, 41.3), (39.8, 21.4), (32.9, 39.9)]
def g3(lon, lat, lon0, lat0):
    lo = math.radians(lon - lon0); la = math.radians(lat); l0 = math.radians(lat0); return math.cos(la) * math.sin(lo), -(math.cos(l0) * math.sin(la) - math.sin(l0) * math.cos(la) * math.cos(lo)), math.sin(l0) * math.sin(la) + math.cos(l0) * math.cos(la) * math.cos(lo)
def gxy(lon, lat, x, y, r, lon0, lat0): a, b, z = g3(lon, lat, lon0, lat0); return x + a * r, y + b * r, z
def earth(c, x, y, r, lon0, lat0, t=0.0, cols=None, land=LAND, sea=((0.18, 0.50, 0.80), (0.05, 0.19, 0.42)), night=0.0, halo=(0.40, 0.75, 1.0), clouds=1.0, border=0.35, ice=0.0, lights=0.0, dark=0.72, soot=0.0):
    """orthographic Earth; cols = {country: (r, g, b)}; soot 0..1 covers the sky with smoke, starting in the north"""
    glow(c, x, y, r * 1.22, halo, 0.42); g = cairo.RadialGradient(x - r * 0.35, y - r * 0.4, r * 0.1, x, y, r * 1.05); S0, S1 = mix(sea[0], (0.78, 0.86, 0.92), ice * 0.75), mix(sea[1], (0.42, 0.52, 0.64), ice * 0.6)
    g.add_color_stop_rgb(0, *mix(S0, WHITE, 0.12)); g.add_color_stop_rgb(0.6, *S0); g.add_color_stop_rgb(1, *S1); c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source(g); c.fill(); c.save(); c.new_path(); c.arc(x, y, r, 0, TAU); c.clip()
    for n, rs in R110:
        col = (cols or {}).get(n); k = col or (land if n not in ("Antarctica", "Greenland") else (0.86, 0.90, 0.92)); k = mix(k, (0.92, 0.95, 0.98), ice * (0.8 if not col else 0.35))
        for q in rs:
            if ringpath(c, q, x, y, r, lon0, lat0): c.set_source_rgb(*k); c.fill_preserve(); c.set_source_rgba(*mix(k, WHITE, 0.45), border); c.set_line_width(max(1.0, r * 0.0035)); c.stroke()
    if clouds > 0:
        R = rnd(3)
        for k in range(14):
            lo = (R.uniform(0, 360) + t * 2.4) % 360; la = R.uniform(-60, 64); L_ = R.uniform(16, 40); wd = r * R.uniform(0.020, 0.046)
            for q_ in range(3):
                f = 1 - 0.27 * q_; q = np.array([(lo + 3 * q_ + L_ * f * (j / 7 - 0.5), la + 0.9 * math.sin(j * 0.45 + k) + 1.4 * q_) for j in range(8)]); px, py, z = _proj(q[:, 0], q[:, 1], lon0, lat0)
                if (z > 0.08).all(): scurve(c, [(x + px[j] * r, y + py[j] * r) for j in range(8)], wd * (1 + 0.25 * q_), WHITE, 0.15 * clouds)
    if soot > 0:
        R = rnd(8)
        for k in range(64):
            la0 = R.uniform(25, 62); st = R.uniform(0, 0.45); u = clamp((soot - st) / 0.5)
            if u <= 0: continue
            lo = R.uniform(0, 360) + t * R.uniform(5, 9); la = la0 - (la0 + 48) * R.random() * u ** 1.3; a_, b_, z = g3(lo, la, lon0, lat0)
            if z > 0.02: q = r * R.uniform(0.14, 0.26) * (0.4 + 0.6 * u); c.save(); at(c, x + a_ * r, y + b_ * r, 1, math.atan2(b_, a_)); c.scale(max(0.25, z), 1); glow(c, 0, 0, q * 1.5, (0.10, 0.09, 0.11), 0.80 * min(1, u * 1.6)); c.restore()
        c.set_source_rgba(0.10, 0.09, 0.11, 0.62 * clamp(soot * 1.3 - 0.45)); c.paint()
    if night > 0: c.set_source_rgba(0.01, 0.02, 0.09, 0.66 * night); c.paint()
    if lights > 0:
        for k, (lo, la) in enumerate(CITY):
            X, Y, z = gxy(lo, la, x, y, r, lon0, lat0)
            if z > 0.05: glow(c, X, Y, r * 0.034, (1.0, 0.82, 0.42), 0.9 * lights * min(1, z * 3)); ell(c, X, Y, r * 0.0075, r * 0.0075, (1, 0.95, 0.75), lights)
    sh = cairo.RadialGradient(x - r * 0.42, y - r * 0.46, r * 0.5, x - r * 0.1, y - r * 0.1, r * 1.32); sh.add_color_stop_rgba(0, 0, 0, 0.05, 0); sh.add_color_stop_rgba(1, 0, 0.01, 0.07, dark); c.set_source(sh); c.paint(); c.restore()
def garc(c, x, y, r, lon0, lat0, A, Bq, u, col=(1.0, 0.72, 0.30), h=0.32, w=5, head=True, tail=1.0, a=1.0):
    """missile track between two places, height h (globe radii), drawn up to u"""
    if u <= 0: return None
    def v(lo, la): lo, la = math.radians(lo), math.radians(la); return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
    p, q = v(*A), v(*Bq); om = math.acos(clamp(float(p @ q), -1, 1)); n = 30; pts = []
    for k in range(n + 1):
        s = k / n
        if s > u or s < u - tail: continue
        w_ = (math.sin((1 - s) * om) * p + math.sin(s * om) * q) / math.sin(om); lo, la = math.degrees(math.atan2(w_[1], w_[0])), math.degrees(math.asin(clamp(w_[2], -1, 1))); X, Y, z = g3(lo, la, lon0, lat0); f = 1 + h * math.sin(math.pi * s); pts.append((x + X * r * f, y + Y * r * f, z > 0 or math.hypot(X, Y) * f > 1, s))
    for k in range(len(pts) - 1):
        if pts[k][2] and pts[k + 1][2]: f = clamp((pts[k][3] - (u - tail)) / max(tail, 0.01)); line(c, [pts[k][:2], pts[k + 1][:2]], w * 2.6, col, 0.16 * a * (0.3 + 0.7 * f)); line(c, [pts[k][:2], pts[k + 1][:2]], w, col, a * (0.25 + 0.75 * f))
    if head and pts and pts[-1][2] and u < 1: glow(c, pts[-1][0], pts[-1][1], w * 6, (1, 0.92, 0.70), 0.9 * a); ell(c, pts[-1][0], pts[-1][1], w * 1.1, w * 1.1, WHITE, a)
    return pts[-1] if pts else None
def ghit(c, lon, lat, x, y, r, lon0, lat0, u, s=1.0, col=(1.0, 0.50, 0.14)):
    """a flash on the globe that leaves an ember"""
    if u <= 0: return
    X, Y, z = gxy(lon, lat, x, y, r, lon0, lat0)
    if z > 0.02: f = 1 - clamp(u); q = r * 0.085 * s; glow(c, X, Y, q * (1.2 + 2.0 * f), col, 0.40 + 0.6 * f); ell(c, X, Y, q * (0.16 + 0.60 * f), q * (0.16 + 0.60 * f), mix(col, (1, 0.97, 0.85), 0.3 + 0.7 * f), 0.95)
def pin(c, x, y, s, col, k=1.0, t=0.0):
    if k <= 0.01: return
    c.save(); at(c, x, y, s * k); ell(c, 0, 4, 26, 9, INK, 0.3); blob(c, [(0, 0), (-44, -70), (-50, -112), (0, -160), (50, -112), (44, -70)], col); ell(c, 0, -108, 22, 22, WHITE); c.restore()
class Region:
    """a flat war map: orthographic cut-out drawn once as a thick board piece"""
    def __init__(s, name, lon0, lat0, R, res="50m", land=LANDW, sea=((0.22, 0.56, 0.78), (0.10, 0.34, 0.58)), hw=1300, hh=1250, ss=1.0, ox=0, oy=0, edge=(0.62, 0.54, 0.40), bcol=(0.62, 0.56, 0.44)):
        s.n, s.lon0, s.lat0, s.R, s.land, s.sea, s.hw, s.hh, s.ss, s.ox, s.oy, s.edge, s.bcol = name, lon0, lat0, R, land, sea, hw, hh, ss, ox, oy, edge, bcol; s.rings = {}
        for n, _, rs in G[res]:
            for q in rs:
                if len(q) < 4: continue
                X, Y, z = _proj(q[:, 0], q[:, 1], lon0, lat0)
                if z.min() < 0.05: q = q[z > 0.05]; X, Y, z = _proj(q[:, 0], q[:, 1], lon0, lat0) if len(q) > 3 else (np.zeros(1) + 9, np.zeros(1), 0)
                X = X * R + ox; Y = Y * R + oy
                if X.max() < -hw or X.min() > hw or Y.max() < -hh or Y.min() > hh or (X.max() - X.min() < 5 and Y.max() - Y.min() < 5): continue
                if len(X) > 60:                                            # drop points closer than 1.4 px
                    keep = [0]
                    for k in range(1, len(X)):
                        if abs(X[k] - X[keep[-1]]) + abs(Y[k] - Y[keep[-1]]) > 1.6: keep.append(k)
                    X, Y = X[keep], Y[keep]
                s.rings.setdefault(n, []).append((X, Y))
    def p(s, lon, lat): a, b, _ = g3(lon, lat, s.lon0, s.lat0); return a * s.R + s.ox, b * s.R + s.oy
    def path(s, q, r, dy=0):
        X, Y = r; q.new_path(); q.move_to(X[0], Y[0] + dy); [q.line_to(X[k], Y[k] + dy) for k in range(1, len(X))]; q.close_path()
    def base(s, c, a=1.0):
        def f(q):
            g = cairo.RadialGradient(0, 0, 100, 0, 0, 1500); g.add_color_stop_rgb(0, *s.sea[0]); g.add_color_stop_rgb(1, *s.sea[1]); q.set_source(g); q.paint(); R = rnd(5)
            for k in range(120): x, y = R.uniform(-s.hw, s.hw), R.uniform(-s.hh, s.hh); scurve(q, [(x - 26, y), (x - 10, y - 6), (x + 8, y + 2), (x + 26, y - 4)], 3, WHITE, 0.13)
            for w, al in ((46, 0.10), (26, 0.14)):
                for rs in s.rings.values():
                    for r in rs: s.path(q, r); q.set_line_width(w); q.set_line_join(cairo.LINE_JOIN_ROUND); q.set_source_rgba(1, 1, 1, al); q.stroke()
            for dy in range(16, 0, -2):
                for rs in s.rings.values():
                    for r in rs: s.path(q, r, dy); q.set_source_rgb(*mix(s.edge, INK, 0.012 * dy)); q.fill()
            for rs in s.rings.values():
                for r in rs: s.path(q, r); q.set_source_rgb(*s.land); q.fill_preserve(); q.set_line_width(3); q.set_source_rgba(*s.bcol, 0.9); q.stroke()
        tile("reg" + s.n, -s.hw, -s.hh, 2 * s.hw, 2 * s.hh, f, s.ss)(c, a)
    def fill(s, c, key, names, col, a=1.0):
        if a <= 0: return
        def f(q):
            for n in names:
                for r in s.rings.get(n, []): s.path(q, r); q.set_source_rgb(*col); q.fill_preserve(); q.set_line_width(4); q.set_source_rgba(*mix(col, WHITE, 0.5), 1); q.stroke()
        tile("reg" + s.n + key, -s.hw, -s.hh, 2 * s.hw, 2 * s.hh, f, s.ss)(c, a)
# ------------------------------------------------------------------ flags, 300 x 200 box
def star5(q, x, y, r, col, rot=0.0): poly(q, [(x + (r if k % 2 == 0 else r * 0.40) * math.sin(rot + k * math.pi / 5), y - (r if k % 2 == 0 else r * 0.40) * math.cos(rot + k * math.pi / 5)) for k in range(10)], col)
def _hs(q, cs, ws=None):
    ws = ws or [1] * len(cs); y = 0
    for col, w in zip(cs, ws): h = 200 * w / sum(ws); rect(q, 0, y, 300, h + 1, col); y += h
def _vs(q, cs, ws=None):
    ws = ws or [1] * len(cs); x = 0
    for col, w in zip(cs, ws): h = 300 * w / sum(ws); rect(q, x, 0, h + 1, 200, col); x += h
def _cross(q, bgc, cc, inner=None): rect(q, 0, 0, 300, 200, bgc); rect(q, 82, 0, 44, 200, cc); rect(q, 0, 78, 300, 44, cc); inner and (rect(q, 93, 0, 22, 200, inner), rect(q, 0, 89, 300, 22, inner))
def _jack(q, w=300, h=200):
    q.save(); clipr(q, 0, 0, w, h); rect(q, 0, 0, w, h, (0.02, 0.13, 0.42)); u = w / 300
    for wd, col in ((40, WHITE), (14, (0.80, 0.07, 0.18))): line(q, [(0, 0), (w, h)], wd * u, col); line(q, [(w, 0), (0, h)], wd * u, col)
    for wd, col in ((66, WHITE), (38, (0.80, 0.07, 0.18))): rect(q, w / 2 - wd * u / 2, 0, wd * u, h, col); rect(q, 0, h / 2 - wd * u / 2, w, wd * u, col)
    q.restore()
def _flag(q, k):
    Rr, Bl, Gn, Ye, Bk = (0.82, 0.10, 0.16), (0.06, 0.20, 0.52), (0.04, 0.48, 0.28), (0.99, 0.82, 0.10), (0.08, 0.08, 0.10)
    if k == "US": _hs(q, [Rr if i % 2 == 0 else WHITE for i in range(13)]); rect(q, 0, 0, 126, 108, (0.12, 0.18, 0.42)); [star5(q, 14 + 20 * i + (10 if j % 2 else 0), 13 + 20 * j, 7, WHITE) for j in range(5) for i in range(6 - j % 2)]
    elif k == "CN": rect(q, 0, 0, 300, 200, (0.87, 0.14, 0.10)); star5(q, 56, 56, 34, Ye); [star5(q, x, y, 12, Ye, 0.5) for x, y in ((108, 22), (130, 46), (130, 78), (108, 100))]
    elif k == "RU": _hs(q, [WHITE, (0.0, 0.22, 0.65), (0.84, 0.17, 0.12)])
    elif k == "TW": rect(q, 0, 0, 300, 200, (0.90, 0.10, 0.14)); rect(q, 0, 0, 150, 100, (0.02, 0.12, 0.55)); [poly(q, [(75 + 42 * math.cos(a), 50 + 42 * math.sin(a)), (75 + 24 * math.cos(a + 0.26), 50 + 24 * math.sin(a + 0.26)), (75 + 24 * math.cos(a - 0.26), 50 + 24 * math.sin(a - 0.26))], WHITE) for a in [i * TAU / 12 for i in range(12)]]; ell(q, 75, 50, 24, 24, (0.02, 0.12, 0.55)); ell(q, 75, 50, 21, 21, WHITE)
    elif k == "JP": rect(q, 0, 0, 300, 200, WHITE); ell(q, 150, 100, 60, 60, (0.74, 0.0, 0.18))
    elif k == "KR":
        rect(q, 0, 0, 300, 200, WHITE); q.save(); q.translate(150, 100); q.rotate(0.55); ell(q, 0, 0, 50, 50, (0.0, 0.28, 0.63)); q.new_path(); q.arc(0, 0, 50, math.pi, TAU); q.close_path(); q.set_source_rgb(0.80, 0.18, 0.23); q.fill(); ell(q, -25, 0, 25, 25, (0.80, 0.18, 0.23)); ell(q, 25, 0, 25, 25, (0.0, 0.28, 0.63)); q.restore()
        for x, y, r in ((56, 46, -0.98), (244, 154, -0.98), (244, 46, 0.98), (56, 154, 0.98)): q.save(); q.translate(x, y); q.rotate(r); [rect(q, -22, -15 + 12 * i, 44, 8, Bk) for i in range(3)]; q.restore()
    elif k == "KP": _hs(q, [(0.01, 0.31, 0.64), WHITE, (0.93, 0.11, 0.15), WHITE, (0.01, 0.31, 0.64)], [6, 2, 20, 2, 6]); ell(q, 104, 100, 44, 44, WHITE); star5(q, 104, 102, 42, (0.93, 0.11, 0.15))
    elif k == "PH": _hs(q, [(0.0, 0.22, 0.66), (0.81, 0.07, 0.15)]); poly(q, [(0, 0), (172, 100), (0, 200)], WHITE); ell(q, 56, 100, 20, 20, Ye); [line(q, [(56 + 24 * math.cos(a), 100 + 24 * math.sin(a)), (56 + 36 * math.cos(a), 100 + 36 * math.sin(a))], 7, Ye) for a in [i * TAU / 8 for i in range(8)]]
    elif k == "GB": _jack(q)
    elif k == "CA": _vs(q, [Rr, WHITE, Rr], [1, 2, 1]); poly(q, [(150, 40), (160, 62), (176, 54), (170, 84), (188, 70), (194, 82), (212, 80), (202, 104), (210, 110), (176, 136), (180, 146), (153, 142), (154, 166), (146, 166), (147, 142), (120, 146), (124, 136), (90, 110), (98, 104), (88, 80), (106, 82), (112, 70), (130, 84), (124, 54), (140, 62)], Rr)
    elif k in ("AU", "NZ"): rect(q, 0, 0, 300, 200, (0.0, 0.13, 0.41)); _jack(q, 150, 100); [star5(q, x, y, r, WHITE if k == "AU" else Rr) for x, y, r in ((225, 34, 13), (225, 166, 14), (190, 88, 13), (260, 74, 13)) + (((75, 150, 22),) if k == "AU" else ())]
    elif k == "FI": _cross(q, WHITE, (0.0, 0.21, 0.50))
    elif k == "SE": _cross(q, (0.0, 0.42, 0.65), (0.99, 0.80, 0.0))
    elif k == "DK": _cross(q, (0.78, 0.06, 0.18), WHITE)
    elif k == "NO": _cross(q, (0.73, 0.05, 0.18), WHITE, (0.0, 0.13, 0.36))
    elif k == "IS": _cross(q, (0.01, 0.32, 0.61), WHITE, (0.86, 0.12, 0.21))
    elif k == "CH": rect(q, 0, 0, 300, 200, (0.86, 0.10, 0.14)); rect(q, 130, 40, 40, 120, WHITE); rect(q, 90, 80, 120, 40, WHITE)
    elif k == "TR": rect(q, 0, 0, 300, 200, (0.89, 0.04, 0.09)); ell(q, 108, 100, 50, 50, WHITE); ell(q, 122, 100, 40, 40, (0.89, 0.04, 0.09)); star5(q, 172, 100, 24, WHITE, -0.32)
    elif k == "PK": rect(q, 0, 0, 300, 200, (0.0, 0.25, 0.10)); rect(q, 0, 0, 75, 200, WHITE); ell(q, 186, 100, 50, 50, WHITE); ell(q, 200, 90, 45, 45, (0.0, 0.25, 0.10)); star5(q, 214, 72, 18, WHITE, 0.6)
    elif k == "IN": _hs(q, [(1.0, 0.60, 0.20), WHITE, (0.07, 0.53, 0.03)]); [q.new_path() or q.arc(150, 100, 27, 0, TAU) or q.set_line_width(4) or q.set_source_rgb(0, 0, 0.50) or q.stroke()]; [line(q, [(150, 100), (150 + 26 * math.cos(a), 100 + 26 * math.sin(a))], 1.6, (0, 0, 0.5)) for a in [i * TAU / 24 for i in range(24)]]
    elif k == "BR": rect(q, 0, 0, 300, 200, (0.0, 0.61, 0.23)); poly(q, [(24, 100), (150, 20), (276, 100), (150, 180)], (1.0, 0.87, 0.0)); ell(q, 150, 100, 44, 44, (0.0, 0.15, 0.46)); scurve(q, [(107, 92), (150, 92), (193, 114)], 9, WHITE)
    elif k == "ZA": _hs(q, [(0.88, 0.23, 0.16), (0.0, 0.14, 0.58)]); line(q, [(0, 0), (112, 100), (300, 100)], 66, WHITE, cap=cairo.LINE_CAP_BUTT); line(q, [(0, 200), (112, 100)], 66, WHITE); poly(q, [(0, 26), (92, 100), (0, 174)], (1.0, 0.72, 0.11)); line(q, [(0, 0), (112, 100), (300, 100)], 40, (0.0, 0.47, 0.29), cap=cairo.LINE_CAP_BUTT); line(q, [(0, 200), (112, 100)], 40, (0.0, 0.47, 0.29)); poly(q, [(0, 42), (72, 100), (0, 158)], Bk)
    elif k == "KW": _hs(q, [(0.0, 0.48, 0.24), WHITE, (0.81, 0.07, 0.15)]); poly(q, [(0, 0), (75, 66), (75, 134), (0, 200)], Bk)
    elif k == "QA": rect(q, 0, 0, 300, 200, (0.54, 0.08, 0.22)); poly(q, [(0, 0), (92, 0)] + [(120 if i % 2 else 92, 200 * i / 18) for i in range(1, 18)] + [(92, 200), (0, 200)], WHITE)
    elif k == "IL": rect(q, 0, 0, 300, 200, WHITE); rect(q, 0, 20, 300, 30, (0.0, 0.22, 0.72)); rect(q, 0, 150, 300, 30, (0.0, 0.22, 0.72)); [q.new_path() or q.move_to(150, 100 - 36 * f) or q.line_to(181, 100 + 18 * f) or q.line_to(119, 100 + 18 * f) or q.close_path() or q.set_line_width(6) or q.set_source_rgb(0, 0.22, 0.72) or q.stroke() for f in (1, -1)]
    elif k == "GR": _hs(q, [(0.05, 0.37, 0.69) if i % 2 == 0 else WHITE for i in range(9)]); rect(q, 0, 0, 111, 111, (0.05, 0.37, 0.69)); rect(q, 44, 0, 22, 111, WHITE); rect(q, 0, 44, 111, 22, WHITE)
    elif k == "HR": _hs(q, [(0.90, 0.10, 0.12), WHITE, (0.09, 0.09, 0.59)]); [rect(q, 120 + 12 * i, 60 + 14 * j, 12, 14, (0.90, 0.10, 0.12) if (i + j) % 2 == 0 else WHITE) for i in range(5) for j in range(5)]
    elif k == "CY": rect(q, 0, 0, 300, 200, WHITE); blob(q, [(92, 88), (140, 74), (214, 44), (196, 80), (160, 108), (112, 112)], (0.90, 0.58, 0.10)); scurve(q, [(110, 140), (150, 158), (190, 140)], 8, (0.32, 0.46, 0.22))
    elif k == "VU": _hs(q, [(0.82, 0.06, 0.20), (0.0, 0.58, 0.26)]); line(q, [(0, 0), (120, 100), (300, 100)], 46, Bk); line(q, [(0, 200), (120, 100)], 46, Bk); line(q, [(0, 8), (112, 100), (300, 100)], 14, Ye); line(q, [(0, 192), (112, 100)], 14, Ye); poly(q, [(0, 26), (88, 100), (0, 174)], Bk); scurve(q, [(22, 84), (46, 80), (52, 104), (32, 116), (20, 104)], 8, Ye)
    elif k == "SB": rect(q, 0, 0, 300, 200, (0.13, 0.35, 0.22)); poly(q, [(0, 0), (300, 0), (0, 200)], (0.0, 0.31, 0.73)); line(q, [(-10, 206), (310, -6)], 12, Ye); [star5(q, x, y, 12, WHITE) for x, y in ((28, 28), (92, 28), (60, 54), (28, 80), (92, 80))]
    elif k == "UA": _hs(q, [(0.0, 0.34, 0.72), (1.0, 0.84, 0.0)])
    elif k == "EU": rect(q, 0, 0, 300, 200, (0.0, 0.20, 0.60)); [star5(q, 150 + 66 * math.sin(a), 100 - 66 * math.cos(a), 11, Ye) for a in [i * TAU / 12 for i in range(12)]]
    elif k == "NATO": rect(q, 0, 0, 300, 200, (0.0, 0.15, 0.45)); q.new_path(); q.arc(150, 100, 52, 0, TAU); q.set_line_width(6); q.set_source_rgb(1, 1, 1); q.stroke(); [line(q, [(150 + 40 * dx, 100 + 40 * dy), (150 + 72 * dx, 100 + 72 * dy)], 5, WHITE) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]; [poly(q, [(150, 100 - 46 * f), (150 + 11, 100 - 11 * f), (150, 100)], WHITE) or poly(q, [(150, 100 - 46 * f), (150 - 11, 100 - 11 * f), (150, 100)], (0.72, 0.82, 0.95)) or poly(q, [(150 + 46 * f, 100), (150 + 11 * f, 111), (150, 100)], WHITE) or poly(q, [(150 + 46 * f, 100), (150 + 11 * f, 89), (150, 100)], (0.72, 0.82, 0.95)) for f in (1, -1)]
    else:
        H3 = {"DE": [Bk, (0.87, 0, 0), (1.0, 0.81, 0.0)], "PL": [WHITE, (0.86, 0.08, 0.24)], "EE": [(0.0, 0.45, 0.81), Bk, WHITE], "LT": [(0.99, 0.73, 0.07), (0.0, 0.42, 0.27), (0.76, 0.15, 0.18)], "AT": [(0.93, 0.16, 0.22), WHITE, (0.93, 0.16, 0.22)], "ID": [(0.90, 0.0, 0.10), WHITE], "BG": [WHITE, (0.0, 0.59, 0.43), (0.84, 0.15, 0.07)], "HU": [(0.81, 0.16, 0.22), WHITE, (0.26, 0.44, 0.31)], "AR": [(0.46, 0.67, 0.86), WHITE, (0.46, 0.67, 0.86)], "NL": [(0.68, 0.11, 0.16), WHITE, (0.13, 0.27, 0.55)], "EG": [(0.81, 0.07, 0.15), WHITE, Bk]}
        V3 = {"FR": [(0.0, 0.14, 0.58), WHITE, (0.93, 0.16, 0.22)], "IT": [(0.0, 0.57, 0.27), WHITE, (0.81, 0.17, 0.22)], "RO": [(0.0, 0.17, 0.50), (0.99, 0.82, 0.09), (0.81, 0.07, 0.15)], "NG": [(0.0, 0.53, 0.32), WHITE, (0.0, 0.53, 0.32)]}
        if k in H3: _hs(q, H3[k])
        elif k in V3: _vs(q, V3[k])
        elif k == "LV": _hs(q, [(0.62, 0.19, 0.22), WHITE, (0.62, 0.19, 0.22)], [2, 1, 2])
        elif k == "CO": _hs(q, [Ye, (0.0, 0.22, 0.58), Rr], [2, 1, 1])
        else: raise KeyError(k)
def flag(c, k, x, y, w, t=0.0, wave=1.0, ph=0.0, a=1.0):
    """x, y = middle; w = width"""
    key = "flag" + k
    if key not in _L2: s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 300, 200); _flag(cairo.Context(s), k); s.flush(); _L2[key] = s
    s = _L2[key]; u = w / 300; c.save(); at(c, x - w / 2, y - w / 3, u); n = 14 if wave else 1; dw = 300 / n
    for i in range(n):
        o = 9 * wave * math.sin(t * 5 + ph - i * 0.55) * (i / n) ** 0.6 if wave else 0; c.save(); c.rectangle(i * dw - 0.4, o, dw + 0.8, 200); c.clip(); c.set_source_surface(s, 0, o); c.paint_with_alpha(a)
        if wave: k_ = math.cos(t * 5 + ph - i * 0.55); c.set_source_rgba(*(WHITE if k_ > 0 else INK), 0.15 * abs(k_) * a); c.paint()
        c.restore()
    if not wave: c.new_path(); c.rectangle(0, 0, 300, 200); c.set_line_width(5); c.set_source_rgba(1, 1, 1, 0.9 * a); c.stroke()
    c.restore()
def flagpole(c, k, x, y, s, t, h=300, w=190, ph=0.0): line(c, [(x, y), (x, y - h * s)], 9 * s, (0.70, 0.73, 0.78)); ell(c, x, y - h * s, 9 * s, 9 * s, GOLD); flag(c, k, x + (w / 2 + 4) * s, y - (h - w / 3 - 6) * s, w * s, t, 1.0, ph)
def roundflag(c, k, x, y, r, t=0.0, rim=WHITE): ell(c, x, y, r + r * 0.12, r + r * 0.12, rim); c.save(); c.new_path(); c.arc(x, y, r, 0, TAU); c.clip(); flag(c, k, x + (r * 0.3 if k in ("US", "CN", "TW", "AU", "NZ") else 0), y, r * 3.05, t, 0); c.restore()
