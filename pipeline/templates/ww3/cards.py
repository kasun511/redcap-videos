"""Chapter cards (Red Cap walks the time line) and the film clock."""
import props; globals().update({k: v for k, v in vars(props).items() if not k.startswith("__")})
SCN = []; LABS = ["START", "HOUR 1", "WHO", "WEAPONS", "HOME", "BOMB", "DAY 1", "WINTER", "LIFE", "1983"]
PAL = [((0.10, 0.14, 0.34), (0.98, 0.50, 0.24)), ((0.12, 0.08, 0.30), (0.60, 0.40, 1.0)), ((0.08, 0.16, 0.34), (0.36, 0.68, 1.0)), ((0.08, 0.09, 0.14), (1.0, 0.36, 0.28)), ((0.26, 0.15, 0.12), (1.0, 0.72, 0.34)), ((0.16, 0.03, 0.04), (1.0, 0.26, 0.16)), ((0.34, 0.18, 0.10), (1.0, 0.86, 0.56)), ((0.10, 0.12, 0.17), (0.66, 0.78, 0.92)), ((0.06, 0.18, 0.15), (0.42, 0.90, 0.58)), ((0.05, 0.12, 0.10), (0.36, 1.0, 0.60))]
def mk(i, C_):
    def f(c, t, lt, d):
        A, Bq = PAL[i]; bg(c, [mix(A, INK, 0.45), A, mix(A, INK, 0.30)]); cam(c, 0, 0, 1.0 + 0.04 * lt / d); srays(c, 0, 0, t, Bq, 18, 0.06); glow(c, 0, -80, 720, Bq, 0.22); k = pop(t, C_["t"] - 0.12, 0.34); s_ = C_["title"]; ws = s_.split(); L = [s_] if not V or len(s_) < 13 else ([" ".join(ws[:2]), " ".join(ws[2:])] if len(ws) > 2 else ws)
        sz = min(P(150, 170), *[P(980, 1700) / (tw_(c, q, 100) / 100) for q in L]); [big(c, q, 0, P(-160, -170) + (j - (len(L) - 1) / 2) * sz * 1.12, sz, WHITE, k) for j, q in enumerate(L)]; w = P(470, 860); y = P(330, 250); rr(c, -w * k, y - 7, 2 * w * k, 14, 7, WHITE, 0.30); n = len(PAL); x = lambda q: lerp(-w, w, q / (n - 1)); pos = lerp(max(0, i - 1), i, eio(clamp((lt - 0.35) / 1.0))) if i else lerp(-0.7, 0, eio(clamp((lt - 0.2) / 1.0))); rr(c, -w, y - 7, max(1, x(max(0, pos)) + w), 14, 7, Bq)
        [ell(c, x(q), y, 17 if q != i else 25, 17 if q != i else 25, Bq if q <= pos + 0.02 else (0.46, 0.48, 0.54)) or (ell(c, x(q), y, 10, 10, WHITE) if q == i else None) for q in range(n)]; red(c, x(pos), y - 26, P(0.52, 0.56), t, walk=1.0 if 0.35 < lt < 1.35 else 0.0, mood=["calm", "worried", "worried", "scared", "worried", "scared", "scared", "cold", "happy", "calm"][i], cold=1.0 if i == 7 else 0.0)
        if lt < 0.12: shade(c, WHITE, 0.55 * (1 - lt / 0.12))
    return f
for i, C_ in enumerate(CARDS): SCN.append((C_["t"] - 0.16, "card_" + C_["id"], mk(i, C_)))
def inside(t): return any(C_["t"] - 0.16 <= t < C_["t"] + C_["d"] + 0.0 for C_ in CARDS)
CLK = [(0.0, ""), (T0(6) + 0.05, "TOMORROW, 02:14"), (T0(8) - 0.05, "TOMORROW, 05:20"), (T0(11) - 0.10, "HOUR 1"), (T0(15) - 0.05, "DAY 1"), (T0(18) - 0.05, "DAY 2"), (T0(24) - 0.05, "WEEK 2"), (T0(28) - 0.05, "WEEK 3"), (T0(31) + 1.6, ""), (T0(44) - 0.05, "DAY 3"), (T0(45) - 0.05, "DAY 4"), (T0(46) - 0.05, "DAY 5"), (T0(49) - 0.05, "DAY 12"), (T0(50) - 0.05, "WEEK 3"), (T0(52) - 0.05, "2 MONTHS LATER"), (T0(53) - 0.1, ""), (T0(56) - 0.05, "HOUR 0"), (T0(58) - 0.05, ""), (T0(61) - 0.05, "+ 3 HOURS"), (T0(62) - 0.05, "+ 3 H 45 MIN"), (T0(63) - 0.05, "+ 4 H 30 MIN"), (T0(65) - 0.05, "THE FLASH"), (T0(67) - 0.05, "10 MINUTES LEFT"), (T0(68) - 0.05, "DAY 1"), (T0(69) + 1.6, "DAY 2"), (T0(70) - 0.05, ""), (T0(71) - 0.05, "WEEK 1 AFTER"), (T0(73) - 0.05, "WEEK 3 AFTER"), (T0(74) - 0.05, "FIRST SUMMER"), (T0(75) - 0.05, ""), (T0(78) - 0.05, "YEAR 3"), (T0(80) - 0.05, ""), (T0(86) - 0.05, "YEAR 1"), (T0(88) - 0.05, "YEAR 5"), (T0(89) - 0.05, "YEAR 8"), (T0(90) - 0.05, "YEAR 9"), (T0(91) - 0.05, "YEAR 10"), (T0(92) - 0.3, ""), (T0(94) - 0.05, "26 SEPT 1983"), (T0(98) - 0.05, "TOMORROW, 05:20"), (T1(101) + 0.9, "")]
_BD = cairo.ImageSurface.create_from_png("/home/claude/cruise/brand/badge_explains.png")
def badge(c, x, y, w, a=1.0): c.identity_matrix(); c.save(); c.translate(x, y); c.scale(w / 880, w / 880); c.set_source_surface(_BD, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint_with_alpha(a); c.restore()
def clock(c, t):
    if inside(t): return
    cur = [q for q in CLK if t >= q[0]][-1]
    if V: badge(c, 330, 60, 420, up(t, cur[0], 0.3) if t > 1 else 1.0) if not cur[1] else None
    else: badge(c, 1590, 34, 296, 0.96)
    pill(c, t, CLK)
