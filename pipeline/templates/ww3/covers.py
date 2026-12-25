"""covers.py : FMT=V (1080x1920 reel cover) or FMT=W (1920x1080 YouTube thumbnail, saved at 1280x720). Three hooks."""
import film, sys; from eng import *; from props import *; from maps import *; from people import *; import ch1, ch5, ch6
globals().update({k: v for k, v in vars(ch6).items() if not k.startswith("__")}); globals().update({k: getattr(ch5, k) for k in ("digi",)})
def rays(c, x, y, a, b, n=18, rot=0.0, al=1.0): c.new_path(); c.rectangle(0, 0, FW, FH); c.set_source_rgb(*a); c.fill(); [poly(c, [(x, y), (x + 3000 * math.cos(rot + TAU * i / n), y + 3000 * math.sin(rot + TAU * i / n)), (x + 3000 * math.cos(rot + TAU * (i + 0.5) / n), y + 3000 * math.sin(rot + TAU * (i + 0.5) / n))], b, al) for i in range(n)]
def fitsz(c, s, w, size): k = tw_(c, s, size); return size * min(1, w / k)
def T(c, s, x, y, size, col=WHITE, st=0.20, a="c", w=None, rot=0.0):
    size = fitsz(c, s, w, size) if w else size; ww = tw_(c, s, size); X = x if a == "c" else x + ww / 2; c.save(); at(c, X, y, 1, rot); txt(c, s, 0, size * 0.05, size, (0, 0, 0), stroke=size * st * 1.25, a=0.35); txt(c, s, 0, 0, size, col, stroke=size * st); c.restore(); return size
def plateT(c, s, x, y, size, bg_=RED, col=WHITE, w=None, rot=-0.035, a="c"):
    size = fitsz(c, s, w, size) if w else size; ww = tw_(c, s, size) + size * 0.55; X = x if a == "c" else x + ww / 2; c.save(); at(c, X, y, 1, rot); rr(c, -ww / 2 + 10, -size * 0.66 + 14, ww, size * 1.32, size * 0.16, INK, 0.45); rr(c, -ww / 2 - 9, -size * 0.66 - 9, ww + 18, size * 1.32 + 18, size * 0.20, WHITE); rr(c, -ww / 2, -size * 0.66, ww, size * 1.32, size * 0.16, bg_); txt(c, s, 0, 0, size, col); c.restore()
def whatif(c): tag(c, *P((540, 302), (196, 92)), "WHAT IF?", 1.0, (0.07, 0.08, 0.13), GOLD, P(62, 60), WHITE)
def reticle(c, x, y, r, col=(1.0, 0.16, 0.12), w=16):
    glow(c, x, y, r * 1.6, col, 0.30); [arc_(c, x, y, r, a0 + 0.16, a0 + 1.41, w, col) for a0 in (0, TAU / 4, TAU / 2, 3 * TAU / 4)]; [line(c, [(x + math.cos(a) * r * 0.80, y + math.sin(a) * r * 0.80), (x + math.cos(a) * r * 1.26, y + math.sin(a) * r * 1.26)], w, col) for a in (0, TAU / 4, TAU / 2, 3 * TAU / 4)]
def arc_(c, x, y, r, a0, a1, w, col): c.new_path(); c.arc(x, y, r, a0, a1); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.stroke()
def scope(c, x, y, r):
    glow(c, x, y, r * 1.5, (0.2, 1.0, 0.5), 0.35); ell(c, x + 8, y + 16, r + 26, r + 26, INK, 0.45); ell(c, x, y, r + 24, r + 24, (0.09, 0.11, 0.14)); ell(c, x, y, r + 8, r + 8, (0.30, 0.36, 0.42)); ell(c, x, y, r, r, (0.02, 0.15, 0.11)); glow(c, x, y, r, (0.10, 0.75, 0.42), 0.55); c.save(); c.new_path(); c.arc(x, y, r, 0, TAU); c.clip(); [arc_(c, x, y, r * q, 0, TAU, 4, (0.12, 0.50, 0.32)) for q in (0.33, 0.66, 0.985)]; [line(c, [(x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], 4, (0.12, 0.50, 0.32)) for a in (0, TAU / 8, TAU / 4, 3 * TAU / 8)]; [poly(c, [(x, y), (x + r * 1.1 * math.cos(-0.5 - 0.05 * k), y + r * 1.1 * math.sin(-0.5 - 0.05 * k)), (x + r * 1.1 * math.cos(-0.5 - 0.05 * (k + 1.2)), y + r * 1.1 * math.sin(-0.5 - 0.05 * (k + 1.2)))], (0.35, 1.0, 0.60), 0.42 * (1 - k / 18)) for k in range(18)]; c.restore()
def A(c):
    """a white bird on a missile, seen on the radar screen"""
    bx, by = P((540, 935), (1380, 470)); R_ = P(418, 392); rays(c, bx, by, (0.60, 0.07, 0.09), (0.93, 0.30, 0.12), 20, 0.1); glow(c, bx, by, P(1000, 1000), (1.0, 0.80, 0.30), 0.60); scope(c, bx, by, R_); s = P(1.50, 1.24); yn = by + 216 * s + P(196, 166); launch_nose(c, bx + P(0, 0), yn, s, 0.0); k = P(2.85, 2.62); bird(c, bx - 18 * k, by + P(56, 50), k, 0.3, 1, fly=0, cap=True, blink=False, tp=False, look=0.0); r = R_ * 0.90; [(line(c, [(bx + math.cos(a) * r * 0.97, by + math.sin(a) * r * 0.97), (bx + math.cos(a) * r * 1.22, by + math.sin(a) * r * 1.22)], P(30, 28), INK), line(c, [(bx + math.cos(a) * r * 0.97, by + math.sin(a) * r * 0.97), (bx + math.cos(a) * r * 1.22, by + math.sin(a) * r * 1.22)], P(18, 17), (1.0, 0.20, 0.16))) for a in P((0, TAU / 2), (0, TAU / 2, 3 * TAU / 4))]
    if V: T(c, "THIS BIRD", 540, 440, 186, WHITE, w=900); plateT(c, "STARTS WW3", 540, 1546, 168, RED, WHITE, w=880)
    else: T(c, "THIS", 90, 300, 300, WHITE, a="l"); T(c, "BIRD", 90, 560, 300, GOLD, a="l"); plateT(c, "STARTS WW3", 78, 850, 176, RED, WHITE, a="l", w=850)
def B_(c):
    """the Earth is the last meal"""
    x, y = P((540, 1150), (1330, 690)); rays(c, x, y - 80, (0.05, 0.10, 0.22), (0.09, 0.19, 0.36), 18, 0.05); glow(c, x, y - 100, 900, (0.45, 0.70, 1.0), 0.35); s = P(1.0, 0.98); c.save(); at(c, x, y, s); red(c, 0, P(330, 330), P(2.05, 1.95), 0.4, mood="scared", armF=0.95, elbF=0.75, armB=-0.95, elbB=-0.75, cold=0.55); vband(c, [(-2400, 170), (2400, 170), (2400, 1400), (-2400, 1400)], (0.36, 0.22, 0.17), (0.12, 0.07, 0.07), 170, 900); rect(c, -2400, 166, 4800, 12, (0.55, 0.36, 0.26)); plate(c, 0, 215, 500); ell(c, 0, 205, 230, 36, INK, 0.35); earth(c, 0, -20, 292, 30, 28, 0.0, land=(0.60, 0.66, 0.44), night=0.10, lights=0.0); [glow(c, a, b, 120, (1, 0.5, 0.15), 0.75) or fire(c, a, b + 20, 0.62, 0.3 + i, 4, i) for i, (a, b) in enumerate(((-120, -120), (70, -60), (-30, 70), (150, 90)))]; [(ell(c, sx * 440, 120, 58, 52, (0.25, 0.25, 0.3)), (ch1.fork_ if sx < 0 else ch1.knife_)(c, sx * 440, 40, 1.65, sx * 0.10)) for sx in (-1, 1)]; c.restore(); snow(c, 0.7, 90, 0.8)
    if V: T(c, "5 BILLION DIE", 540, 438, 172, WHITE, w=940); plateT(c, "NOT FROM BOMBS", 540, 1560, 150, GOLD, INK, w=880)
    else: T(c, "5 BILLION", 80, 300, 214, WHITE, a="l", w=960); T(c, "DIE", 80, 540, 250, (1.0, 0.30, 0.24), a="l"); plateT(c, "NOT FROM BOMBS", 66, 890, 146, GOLD, INK, a="l", w=960)
def C_(c):
    """the president in pyjamas"""
    x, y, s = P((420, 1600, 1.80), (1330, 1110, 1.70)); rays(c, x, y - 520 * s, (0.08, 0.09, 0.24), (0.14, 0.15, 0.36), 18, 0.12); wx, wy, ww, wh = P((700, 520, 300, 380), (1570, 40, 310, 380)); rr(c, wx - 18, wy - 18, ww + 36, wh + 36, 12, (0.30, 0.27, 0.42)); c.save(); clipr(c, wx, wy, ww, wh, 6); rect(c, wx, wy, ww, wh, (0.70, 0.26, 0.10)); glow(c, wx + ww / 2, wy + wh * 0.6, 360, (1, 0.8, 0.35), 0.9); mushroom(c, wx + ww / 2, wy + wh + 10, 0.44, 1, 0.4, 1.0); c.restore(); rect(c, wx + ww / 2 - 7, wy, 14, wh, (0.30, 0.27, 0.42))
    glow(c, x, y - 420 * s, 760, (1.0, 0.45, 0.30), 0.40); rr(c, x - 300 * s, y - 420 * s, 600 * s, 420 * s, 110 * s, (0.90, 0.92, 1.0)); leader(c, "PJ", x, y, s, 0.4, "shock", (0.0, 0.1), arm=(2.2, 0.7), hold=lambda q: (rr(q, -10, -70, 40, 140, 16, (0.90, 0.10, 0.10)), rr(q, -30, -78, 60, 40, 14, (0.90, 0.10, 0.10)), rr(q, -30, 38, 60, 40, 14, (0.90, 0.10, 0.10))))
    if V: T(c, "10 MINUTES", 540, 438, 182, GOLD, w=900); plateT(c, "TO END THE WORLD", 540, 1580, 130, RED, WHITE, w=890)
    else: T(c, "10", 80, 310, 320, GOLD, a="l"); T(c, "MINUTES", 80, 570, 216, WHITE, a="l", w=800); plateT(c, "TO END THE WORLD", 66, 860, 130, RED, WHITE, a="l", w=960)
def part(c, n):
    """WHAT IF? and PART n OF 2, side by side at the top of the grid crop"""
    a, b = "WHAT IF?", f"PART {n} OF 2"; z = 60; wa, wb = tw_(c, a, z) + z * 1.1, tw_(c, b, z) + z * 1.1; x0 = 540 - (wa + wb + 36) / 2; tag(c, x0 + wa / 2, 302, a, 1.0, (0.07, 0.08, 0.13), GOLD, z, WHITE); tag(c, x0 + wa + 36 + wb / 2, 302, b, 1.0, RED, WHITE, z, WHITE)
def make(fn, name, n=0):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, FW, FH); c = cairo.Context(s); fn(c); c.identity_matrix(); part(c, n) if n else whatif(c); s.write_to_png(f"/home/claude/kb/ww3/cov/{name}_{FMT}.png")
if __name__ == "__main__" and "parts" in sys.argv: make(A, "part1", 1); make(B_, "part2", 2); sys.exit()
if __name__ == "__main__":
    for f, n in ((A, "bird"), (B_, "plate"), (C_, "phone")):
        if len(sys.argv) < 2 or n in sys.argv[1:]: make(f, n)
