"""World War 3 film engine. One scene code, two shapes: FMT=V (1080x1920 reel) or FMT=W (1920x1080 YouTube).
Every scene draws on a STAGE: origin = the middle of the free picture area; x -520..520, y -460..460 is always visible in both shapes."""
import sys, os, math, json, random, subprocess, re, cairo, numpy as np
sys.path.insert(0, "/home/claude/kb/ww3"); sys.path.insert(0, "/home/claude/sf"); sys.path.insert(0, "/home/claude/kb/kola")
_a = sys.argv; sys.argv = ["x"]; from flat import *; import flat as _F
exec(compile(open("/home/claude/kb/kola/guy.py").read(), "guy.py", "exec"))
_h = open("/home/claude/kb/kola/head.py").read(); exec(compile(_h[_h.index("def tw(t"):], "head.py", "exec")); sys.argv = _a
def SS(c, s): s = max(abs(s), 1e-3); c.scale(s, s)
B = "/home/claude/kb/ww3/"; FPS = 30; FMT = os.environ.get("FMT", "V"); V = FMT == "V"; FW, FH = (1080, 1920) if V else (1920, 1080)
OX, OY, SC = (540, 1010, 1.0) if V else (960, 492, 0.90)
X0, X1, Y0, Y1 = -OX / SC, (FW - OX) / SC, -OY / SC, (FH - OY) / SC          # what the camera sees at zoom 1
P = lambda v, w: v if V else w
TL = json.load(open(B + "timeline.json")); LN = TL["lines"]; TOTAL = TL["total"]; CARDS = TL["cards"]
nw = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def T0(i): return LN[i]["t0"]
def T1(i): return LN[i]["t1"]
def W_(i, w, n=1):
    """time of the n-th word starting with w in line i"""
    k = 0
    for x, t in LN[i]["words"]:
        if nw(x).startswith(nw(w)): k += 1
        if k == n and nw(x).startswith(nw(w)): return t
    raise KeyError((i, w, n, LN[i]["text"]))
def up(t, a, d=0.3): return clamp((t - a) / d)                                # 0..1 ramp from a
def pop(t, a, d=0.32): return back(clamp((t - a) / d)) if t > a else 0.0       # springy 0..1
def eup(t, a, d=0.5): return eio(clamp((t - a) / d))
def bump(t, a, d=0.4): u = (t - a) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.0
def wig(t, f, p=0.0): return math.sin(t * f + p)
def rnd(seed): return random.Random(seed)
# ------------------------------------------------------------------ camera
def cam(c, x=0.0, y=0.0, z=1.0, rot=0.0, shake=0.0, t=0.0):
    """look at stage point x, y with zoom z"""
    c.identity_matrix(); sx = shake * (wig(t, 61) + 0.6 * wig(t, 97, 1)) * 0.6; sy = shake * (wig(t, 73, 2) + 0.6 * wig(t, 113)) * 0.6
    c.translate(OX, OY); c.scale(SC * z, SC * z); c.rotate(rot); c.translate(-x + sx, -y + sy)
BIG = 2600
def bg(c, stops, y0=None, y1=None):
    """vertical gradient over everything the camera can see; stops = colours top to bottom"""
    y0 = Y0 if y0 is None else y0; y1 = Y1 if y1 is None else y1; g = cairo.LinearGradient(0, y0, 0, y1); n = len(stops) - 1
    for k, s in enumerate(stops): g.add_color_stop_rgb(k / n, *s)
    c.new_path(); c.rectangle(-BIG, -BIG, 2 * BIG, 2 * BIG); c.set_source(g); c.fill()
def shade(c, col, a): c.new_path(); c.rectangle(-BIG, -BIG, 2 * BIG, 2 * BIG); c.set_source_rgba(*col, a); c.fill()
def vig(c, a=0.45):
    """darker corners, in screen space"""
    c.save(); c.identity_matrix(); g = cairo.RadialGradient(FW / 2, FH / 2, min(FW, FH) * 0.42, FW / 2, FH / 2, max(FW, FH) * 0.68); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0.02, a); c.set_source(g); c.paint(); c.restore()
_L2 = {}
def tile(name, x, y, w, h, fn, ss=1.0):
    """static art drawn once in stage coordinates (box x, y, w, h) -> call the result with (c, alpha)"""
    k = (name, w, h, ss)
    if k not in _L2:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * ss), int(h * ss)); q = cairo.Context(s); q.scale(ss, ss); q.translate(-x, -y); fn(q); s.flush(); _L2[k] = s
    s = _L2[k]
    def put(c, a=1.0, dx=0.0, dy=0.0):
        c.save(); c.translate(x + dx, y + dy); c.scale(1 / ss, 1 / ss); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR)
        c.paint_with_alpha(a) if a < 1 else c.paint(); c.restore()
    return put
def at(c, x, y, s=1.0, rot=0.0, sy=None): s = s if abs(s) > 1e-4 else 1e-4; c.translate(x, y); c.rotate(rot); c.scale(s, s if sy is None else sy)
def clipr(c, x, y, w, h, r=0):
    c.new_path()
    if r: c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
    else: c.rectangle(x, y, w, h)
    c.clip()
def stars(c, t, n=150, a=1.0, seed=5, y1=600):
    def f(q):
        R = rnd(seed)
        for k in range(n * 3): r = R.uniform(0.8, 2.6); ell(q, R.uniform(-1300, 1300), R.uniform(-1150, y1), r, r, WHITE, R.uniform(0.25, 0.95))
    tile(f"stars{seed}{n}{y1}", -1300, -1150, 2600, 1150 + y1, f)(c, a); R = rnd(seed + 1)
    for k in range(18): x, y = R.uniform(-1050, 1050), R.uniform(-950, y1); r = 2.2 + 2.6 * abs(wig(t, R.uniform(1, 3), k)); ell(c, x, y, r, r, (0.85, 0.93, 1.0), 0.9 * a)
def space(c, t, dx=0.0):
    def f(q):
        g = cairo.LinearGradient(-1000, -1000, 1000, 1000); g.add_color_stop_rgb(0, 0.045, 0.045, 0.135); g.add_color_stop_rgb(0.5, 0.060, 0.070, 0.200); g.add_color_stop_rgb(1, 0.025, 0.045, 0.120); q.set_source(g); q.paint(); R = rnd(9)
        for k in range(24): glow(q, R.uniform(-1300, 1300), R.uniform(-1100, 1100), R.uniform(260, 600), [(0.40, 0.18, 0.60), (0.12, 0.34, 0.72), (0.62, 0.24, 0.40)][k % 3], R.uniform(0.08, 0.20))
        for k in range(520): r = R.uniform(0.8, 2.4); ell(q, R.uniform(-1400, 1400), R.uniform(-1200, 1200), r, r, WHITE, R.uniform(0.25, 0.9))
    tile("space", -1400, -1200, 2800, 2400, f)(c, 1.0, dx * 0.3); R = rnd(4)
    for k in range(34): x = (R.uniform(-1300, 1300) + dx + 1300) % 2600 - 1300; r = R.uniform(1.8, 4.4); ell(c, x, R.uniform(-1050, 1050), r, r, mix(WHITE, (0.7, 0.85, 1), R.random()), 0.4 + 0.5 * abs(wig(t, R.uniform(1, 3), k)))
def sea(c, y, t, cols=((0.10, 0.30, 0.46), (0.03, 0.12, 0.24)), n=7, amp=9, sp=40, crest=(0.55, 0.80, 0.92), a=0.35, seed=1):
    """rolling water from y down to the bottom"""
    g = cairo.LinearGradient(0, y, 0, y + 900); g.add_color_stop_rgb(0, *cols[0]); g.add_color_stop_rgb(1, *cols[1]); pts = [(x, y + amp * math.sin(x * 0.012 + t * 1.6) + amp * 0.5 * math.sin(x * 0.031 - t * 2.1)) for x in range(-1500, 1501, 40)]
    c.new_path(); c.move_to(-1500, BIG); [c.line_to(*p) for p in pts]; c.line_to(1500, BIG); c.close_path(); c.set_source(g); c.fill(); R = rnd(seed)
    for k in range(n * 9):
        d = R.random(); yy = y + 26 + 640 * d ** 1.4; L_ = 30 + 120 * d + 30 * R.random(); x = (R.uniform(-1500, 1500) + t * sp * (0.4 + d) * (1 if k % 2 else -0.6) + 1500) % 3000 - 1500
        scurve(c, [(x - L_, yy), (x - L_ * 0.4, yy - 5 - 5 * d), (x + L_ * 0.3, yy - 2), (x + L_, yy + 3)], 3 + 4 * d, crest, a * (0.35 + 0.65 * abs(wig(t, 1.3, k))))
def cloud(c, x, y, s, col=WHITE, a=0.9, seed=1):
    R = rnd(seed); n = 6 + seed % 3
    for k in range(n): u = k / (n - 1); r = (46 + 44 * math.sin(math.pi * u) + R.uniform(-8, 8)) * s; ell(c, x + (u - 0.5) * 330 * s, y - r * 0.42, r, r * 0.86, col, a)
    rr(c, x - 200 * s, y - 34 * s, 400 * s, 62 * s, 31 * s, col, a)
def smoke(c, x, y, s, t, col=(0.20, 0.19, 0.22), n=16, h=520, w=150, seed=1, a=0.85, wind=0.0):
    """a climbing column"""
    R = rnd(seed)
    for k in range(n): u = (R.random() + t * R.uniform(0.10, 0.18)) % 1; r = (30 + 90 * u) * s * R.uniform(0.7, 1.2); ell(c, x + (R.uniform(-1, 1) * w * u + wind * u * u) * s + 12 * wig(t, 1.4, k), y - h * u * s, r, r * 0.88, mix(col, WHITE, 0.10 * R.random()), a * min(1, 4 * (1 - u)) * min(1, 6 * u))
def fire(c, x, y, s, t, n=5, seed=1):
    glow(c, x, y - 40 * s, 230 * s, (1.0, 0.50, 0.12), 0.55); R = rnd(seed)
    for k in range(n): flame_(c, x + (k - (n - 1) / 2) * 46 * s + R.uniform(-8, 8) * s, y, s * R.uniform(0.7, 1.25), t, k * 1.7)
def boom(c, x, y, r, u, seed=1, col=((1.0, 0.95, 0.72), (1.0, 0.62, 0.16), (0.84, 0.26, 0.10))):
    """a cartoon burst, u 0..1"""
    if not 0 < u < 1: return
    R = rnd(seed); g_ = ease(min(1, u * 1.7)); f = 1 - clamp((u - 0.45) / 0.55); glow(c, x, y, r * 2.3 * g_, col[1], 0.75 * f)
    for k in range(13): an = k * TAU / 13 + R.uniform(-0.2, 0.2); q = r * g_ * R.uniform(0.45, 0.95); s = r * R.uniform(0.28, 0.46) * (1 - 0.35 * u); ell(c, x + math.cos(an) * q, y + math.sin(an) * q, s, s, mix(col[2], (0.22, 0.18, 0.20), clamp(u * 1.6 - 0.4)), 0.95 * f)
    ell(c, x, y, r * 0.86 * g_, r * 0.82 * g_, col[1], f); ell(c, x, y, r * 0.55 * g_, r * 0.52 * g_, col[0], f)
    for k in range(14): an = R.uniform(0, TAU); q0 = r * (0.8 + 1.2 * u) * R.uniform(0.7, 1.2); line(c, [(x + math.cos(an) * q0, y + math.sin(an) * q0), (x + math.cos(an) * (q0 + 34), y + math.sin(an) * (q0 + 34))], 7, col[0], 0.9 * f)
def rain(c, t, n=80, a=0.35, sl=0.22, col=(0.75, 0.86, 1.0)):
    R = rnd(3)
    for k in range(n): v = R.uniform(900, 1500); y = (R.uniform(0, 2100) + t * v) % 2100 - 1050; x = (R.uniform(0, 2500) - t * v * sl) % 2500 - 1250; line(c, [(x, y), (x - 46 * sl, y + 46)], 3, col, a)
def snow(c, t, n=110, a=0.9, col=WHITE, vk=1.0, seed=2, ash=0.0):
    R = rnd(seed)
    for k in range(n): v = R.uniform(70, 210) * vk; x = (R.uniform(0, 2500) - t * v * 0.45 + 26 * wig(t, 1.4, k)) % 2500 - 1250; y = (R.uniform(0, 2100) + t * v) % 2100 - 1050; r = R.uniform(2.5, 8); ell(c, x, y, r, r * (1 - 0.5 * ash), mix(col, INK, ash * 0.4 * R.random()), a * R.uniform(0.45, 1))
# ------------------------------------------------------------------ text on the picture
def tw_(c, s, size): c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); return c.text_extents(s).x_advance
def tag(c, x, y, s, k=1.0, bg_=(0.07, 0.08, 0.13), col=WHITE, size=34, rim=None, stem=0):
    """a label that belongs to a thing"""
    if k <= 0.01: return
    w = tw_(c, s, size) + size * 1.1; c.save(); at(c, x, y, k)
    if stem: line(c, [(0, 0), (0, stem)], 5, rim or bg_); ell(c, 0, stem, 9, 9, rim or bg_)
    if rim: rr(c, -w / 2 - 5, -size * 0.80 - 5, w + 10, size * 1.6 + 10, size * 0.55, rim)
    rr(c, -w / 2, -size * 0.80, w, size * 1.6, size * 0.45, bg_); txt(c, s, 0, 0, size, col); c.restore()
def big(c, s, x, y, size, col=WHITE, k=1.0, rot=0.0, stroke=None):
    if k <= 0.01: return
    c.save(); at(c, x, y, k, rot); txt(c, s, 0, 0, size, col, stroke=stroke if stroke is not None else size * 0.16); c.restore()
def stamp(c, s, x, y, size, col, k, rot=-0.16):
    """rubber stamp slamming down, k 0..1"""
    if k <= 0.01: return
    z = lerp(2.4, 1.0, ease(k)); w = tw_(c, s, size) + size * 0.9; c.save(); at(c, x, y, z, rot); a = min(1, k * 2.5); c.new_path(); c.rectangle(-w / 2, -size * 0.78, w, size * 1.56); c.set_line_width(size * 0.12); c.set_source_rgba(*col, a); c.stroke(); rect(c, -w / 2, -size * 0.78, w, size * 1.56, col, 0.14 * a); txt(c, s, 0, 0, size, col, a=a); c.restore()
# ------------------------------------------------------------------ captions, time pill, watermark (screen space)
GOLD_ = (1.0, 0.80, 0.20); CAPG = []
for e_ in LN:
    ws = e_["words"]; gs = []; cur = []; mw, mc = P((3, 15), (6, 32))
    for w, t in ws:
        if cur and (len(cur) == mw or re.search(r"[.?!:]$", cur[-1][0]) or (cur[-1][0].endswith(",") and len(cur) >= P(1, 3)) or sum(len(x) for x, _ in cur) + len(cur) + len(w) > mc): gs.append(cur); cur = []
        cur.append((w, t))
    if cur: gs.append(cur)
    for k, g in enumerate(gs): CAPG.append((g[0][1] - 0.04, (gs[k + 1][0][1] - 0.04) if k + 1 < len(gs) else e_["t1"] + 0.18, g))
def caption(c, t):
    for a, b, g in CAPG:
        if a <= t < b:
            sz = P(88, 58); y = P(288, 966); u = [w.upper() for w, _ in g]; c.identity_matrix(); sp = sz * 0.30; wd = [tw_(c, w, sz) for w in u]; tot = sum(wd) + sp * (len(u) - 1); k = min(1.0, P(1000, 1760) / tot); z = k * (0.86 + 0.14 * ease((t - a) / 0.09))
            j = max([i for i, (_, tt) in enumerate(g) if tt - 0.03 <= t] or [0]); c.save(); c.translate(FW / 2, y); c.scale(z, z); x = -tot / 2
            if not V: rr(c, -tot / 2 - 34, -sz * 0.82, tot + 68, sz * 1.64, 22, (0.02, 0.03, 0.06), 0.55)
            for i, w in enumerate(u): txt(c, w, x + wd[i] / 2, 0, sz, GOLD_ if i == j else WHITE, stroke=sz * 0.20); x += wd[i] + sp
            c.restore(); return
def pill(c, t, clock):
    """the film clock: clock = [(time, text)]; big when it changes, then docked at the top"""
    cur = None
    for a, s in clock:
        if t >= a: cur = (a, s)
    if not cur or not cur[1]: return
    a, s = cur; sz = P(56, 40); w = tw_(c, s, sz) + sz * 1.5
    def one(x, y, z, al):
        if al <= 0.01: return
        c.identity_matrix(); c.push_group(); c.translate(x, y); c.scale(z, z); rr(c, -w / 2 - 5, -sz * 0.86 - 5, w + 10, sz * 1.72 + 10, sz * 0.86, WHITE, 0.95); rr(c, -w / 2, -sz * 0.86, w, sz * 1.72, sz * 0.80, (0.80, 0.13, 0.13)); ell(c, -w / 2 + sz * 0.62, 0, sz * 0.17, sz * 0.17, WHITE, 0.55 + 0.45 * wig(t, 5)); txt(c, s, sz * 0.26, 0, sz, WHITE); c.pop_group_to_source(); c.identity_matrix(); c.paint_with_alpha(al)
    u = t - a; z0 = min(P(2.0, 2.1), P(980, 1500) / w)
    if u < 1.25: one(FW / 2, P(700, 176), z0 * (0.7 + 0.3 * back(clamp(u / 0.28))) * (1 - 0.25 * clamp((u - 0.95) / 0.3)), 1 - clamp((u - 0.95) / 0.3))
    if u > 1.0: one(P(FW / 2, 60 + w / 2), P(150, 74), 1.0, clamp((u - 1.0) / 0.25))
def mark(c): c.identity_matrix(); txt(c, "@redcapsurvive", *P((540, 1762), (1870, 1046)), P(34, 26), WHITE, P("c", "r"), stroke=4, a=0.62)
