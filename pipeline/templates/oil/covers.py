"""Three covers for the oil and gas reel, each with a different hook. usage: covers.py [A B C]"""
import sys; WANT = sys.argv[1:] or ["A", "B", "C"]; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/oil/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb"); exec(open("/home/claude/kb/coverkit.py").read())
from PIL import Image
t = 1.0; YEL = (1.0, 0.82, 0.14)


def rays(c, x, y, col, a, n=20, w=0.075, r=2300, ph=0.0): [poly(c, [(x, y), (x + math.cos(an - w) * r, y + math.sin(an - w) * r), (x + math.cos(an + w) * r, y + math.sin(an + w) * r)], col, a) for an in (ph + k * TAU / n for k in range(n))]


def plate(c, y0, y1, col, edge, tilt=-0.022, a=0.93):
    c.save(); c.translate(540, (y0 + y1) / 2); c.rotate(tilt); c.translate(-540, -(y0 + y1) / 2); rr(c, 14, y0 + 14, 1052, y1 - y0, 30, (0, 0, 0), 0.35); rr(c, 14, y0, 1052, y1 - y0, 30, col, a); rect(c, 34, y0, 1012, 13, edge); rect(c, 34, y1 - 13, 1012, 13, edge); c.restore()


def fitw(c, s, size, maxw):
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    while c.set_font_size(size) or c.text_extents(s).x_advance > maxw: size -= 2
    return size


def kick(c, s, y, col, size=50, maxw=880):
    size = fitw(c, s, size, maxw); c.set_font_size(size); w = c.text_extents(s).x_advance + 84; shadow_rr(c, 540 - w / 2, y - 48, w, 96, 34, col); txt(c, s, 540, y + 1, size, WHITE)


def bigarrow(c, pts, w=26, col=WHITE):
    (x0, y0), (x1, y1) = pts[-2], pts[-1]; an = math.atan2(y1 - y0, x1 - x0); hl = w * 3.1; tip = (x1 + math.cos(an) * hl * 0.75, y1 + math.sin(an) * hl * 0.75); hd = [tip, (x1 - math.cos(an - 0.95) * hl, y1 - math.sin(an - 0.95) * hl), (x1 - math.cos(an + 0.95) * hl, y1 - math.sin(an + 0.95) * hl)]
    scurve(c, pts, w + 20, INK); poly(c, hd, INK); line(c, hd + [hd[0]], 22, INK); scurve(c, pts, w, col); poly(c, hd, col)


def ghost(c, kind, x, y, s, rot=0.0):
    """One of the dead, on its way up."""
    for sx in (-1, 1): blob(c, [(x + sx * 58 * s, y - 6 * s), (x + sx * 112 * s, y - 58 * s), (x + sx * 150 * s, y - 40 * s), (x + sx * 138 * s, y - 8 * s), (x + sx * 118 * s, y + 6 * s), (x + sx * 92 * s, y + 24 * s)], WHITE, 0.92)
    c.push_group(); plank(c, kind, x, y, s, t, mood=1, rot=rot); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(1, 1, 1, 0.24); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint_with_alpha(0.97)
    hy = y - (150 if kind == 1 else 104 if kind == 2 else 96) * s; c.save(); c.translate(x, hy); c.scale(1, 0.34); c.new_path(); c.arc(0, 0, 46 * s, 0, TAU); c.restore(); c.set_line_width(15 * s); c.set_source_rgb(1.0, 0.86, 0.26); c.stroke()


def deadpile(c, y0, y1, seed=3, topw=None, smin=0.62, smax=1.25):
    """Rows of dead plankton, back to front."""
    R = random.Random(seed); y = y0
    while y < y1:
        f = (y - y0) / (y1 - y0); s = lerp(smin, smax, f); hw = 640 if topw is None else min(640, topw + (y - y0) * 1.25); n = max(2, int(2 * hw / (112 * s)))
        for k in range(n + 1): plank(c, R.randrange(5), 540 - hw + 2 * hw * k / n + R.uniform(-22, 22), y + R.uniform(-20, 20), s * R.uniform(0.86, 1.12), 0.0, dead=1.0, rot=R.uniform(-0.8, 0.8))
        y += 84 * s


def grade(c, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgba(p, *col, a) for p, col, a in stops]; c.new_path(); c.rectangle(0, y0, W, y1 - y0); c.set_source(g); c.fill()


def cover_a(c):
    """23 TONNES DIED FOR THIS. The bottle as a holy relic, on the heap that paid for it."""
    vgrad(c, 0, H, (0.66, 0.07, 0.10), (0.20, 0.01, 0.06)); rays(c, 540, 560, (1.0, 0.62, 0.20), 0.24, 18, 0.085, ph=0.09); glow(c, 540, 560, 640, (1.0, 0.72, 0.24), 0.95)
    poly(c, [(300, 860), (430, 760), (650, 760), (790, 860), (1100, 1100), (1100, 1930), (-20, 1930), (-20, 1100)], (0.20, 0.22, 0.14)); deadpile(c, 790, 1330, 5, 150, 0.60, 0.92)
    glow(c, 540, 560, 330, (1.0, 0.90, 0.50), 0.8); bottle(c, 540, 790, 1.62, t, 1.0, shine=1.0)
    for kd, x, y, s_, r_ in ((4, 184, 452, 1.20, -0.16), (2, 896, 436, 1.08, 0.15), (1, 226, 664, 0.86, 0.10), (0, 872, 640, 0.84, -0.08)): ghost(c, kd, x, y, s_, r_)
    deadpile(c, 1290, 1560, 9, None, 1.0, 1.2); guy(c, 540, 2130, 1.62, t, face=1, armF=1.80, elbF=1.42, armB=-1.80, elbB=-1.42, mood="scared", scarf=True); deadpile(c, 1700, 2010, 12, None, 1.35, 1.7)
    grade(c, ((0, (0.10, 0, 0.02), 0.0), (1, (0.10, 0, 0.02), 0.45)), 1500, H)
    plate(c, 826, 1262, (0.05, 0.02, 0.03), YEL); txt(c, "23 TONNES", 520, 936, 164, YEL, stroke=18); txt(c, "DIED FOR THIS", 520, 1060, 112, WHITE, stroke=14); kick(c, "YOU BURN IT IN 10 MINUTES", 1182, (0.86, 0.14, 0.12), 54)
    bigarrow(c, [(966, 1040), (1026, 980), (1030, 868), (960, 790), (830, 762), (728, 740)], 24); cover_badge(c, (0.06, 0.03, 0.05), YEL, y=196)


def slime(c, x, y, s, col=(0.36, 0.80, 0.34)):
    """The thing in your tank, squeezed out of the nozzle and not happy about it. Neck to the right."""
    c.save(); c.translate(x, y); c.scale(s, s); dk = mix(col, INK, 0.34)
    B = [(330, -34), (236, -52), (170, -150), (60, -226), (-90, -232), (-216, -150), (-262, -10), (-226, 130), (-120, 214), (30, 222), (150, 150), (232, 48), (330, 34)]
    blob(c, [(px * 1.045 - 4, py * 1.05 + 10) for px, py in B], dk); blob(c, B, col); blob(c, [(-200, -120), (-100, -206), (40, -206), (120, -150), (10, -168), (-110, -140), (-190, -40)], mix(col, WHITE, 0.45), 0.75)
    for k, (px, py, r) in enumerate(((-196, 40, 30), (-150, 128, 36), (-40, 178, 34), (76, 160, 30), (150, 86, 24), (96, -130, 26), (180, -40, 20), (240, 0, 16))): ell(c, px, py, r, r * 0.86, mix(col, INK, 0.16)); ell(c, px - r * 0.2, py - r * 0.2, r * 0.6, r * 0.5, mix(col, WHITE, 0.22))
    for sx, r in ((-112, 78), (48, 88)): ell(c, sx, -40, r + 9, r + 9, dk); ell(c, sx, -40, r, r, WHITE); ell(c, sx - 8, -22, r * 0.46, r * 0.50, INK); ell(c, sx - 18, -44, r * 0.17, r * 0.17, WHITE); c.save(); c.new_path(); c.arc(sx, -40, r + 2, 0, TAU); c.clip(); rect(c, sx - 110, -140, 220, 42, mix(col, INK, 0.12)); c.restore()
    line(c, [(-196, -150), (-60, -108)], 22, dk); line(c, [(136, -152), (0, -112)], 22, dk)
    blob(c, [(-120, 96), (-60, 74), (0, 88), (44, 78), (60, 104), (22, 150), (-50, 160), (-106, 138)], (0.36, 0.07, 0.10)); blob(c, [(-76, 136), (-30, 120), (24, 132), (0, 150), (-50, 156)], (0.94, 0.42, 0.42)); [ell(c, bx, 72, 20, 12, (1.0, 0.55, 0.52), 0.8) for bx in (-196, 140)]
    c.restore()


def cover_b(c):
    """YOUR CAR RUNS ON THIS. The picture finishes the sentence."""
    vgrad(c, 0, H, (1.0, 0.80, 0.14), (0.98, 0.54, 0.08)); rays(c, 420, 560, WHITE, 0.26, 20, 0.08, ph=0.05); c.save(); c.new_path(); [(c.arc(60 * i + (30 if j % 2 else 0), 60 * j, 11, 0, TAU), c.close_path()) for i in range(19) for j in range(33)]; c.set_source_rgba(0.80, 0.36, 0.0, 0.20); c.fill(); c.restore()
    glow(c, 400, 560, 460, WHITE, 0.75); slime(c, 410, 556, 1.10); nozzle(c, 748, 556, 1.16)
    for kd, x, y, s_, r_ in ((2, 118, 330, 0.62, 0.2), (3, 868, 352, 0.62, -0.25), (0, 760, 742, 0.62, 0.1)): plank(c, kd, x, y, s_, t, mood=0, rot=r_)
    car(c, 560, 1846, 1.42, t, tank=0.0, driver=False, col=(0.16, 0.52, 0.78)); tx, ty, tw, th = 560 - 334 * 1.42, 1846 - 196 * 1.42, 170 * 1.42, 118 * 1.42; c.save(); rr(c, tx + 8, ty + 8, tw - 16, th - 16, 30, (0.96, 0.64, 0.10)); c.new_path(); c.rectangle(tx + 10, ty + 10, tw - 20, th - 20); c.clip(); [plank(c, [4, 0, 2, 4, 0, 2, 4, 0][k], tx + 40 + (k % 4) * 56, ty + 46 + (k // 4) * 74, 0.48, t, mood=0, ph=k, rot=0.3 * math.sin(k * 2)) for k in range(8)]; c.restore()
    guy(c, 858, 1886, 1.24, t, face=-1, armF=2.35, elbF=0.25, armB=-2.2, mood="scared")
    plate(c, 826, 1262, (0.06, 0.05, 0.08), (0.90, 0.16, 0.12)); txt(c, "YOUR CAR", 550, 910, 118, WHITE, stroke=14); txt(c, "RUNS ON THIS", 560, 1048, fitw(c, "RUNS ON THIS", 142, 880), YEL, stroke=18); kick(c, "AND IT IS NOT DINOSAURS", 1182, (0.88, 0.14, 0.12), 54)
    bigarrow(c, [(82, 1034), (40, 966), (34, 872), (92, 794), (168, 750)], 24); cover_badge(c, (0.06, 0.05, 0.08), (0.88, 0.14, 0.12), y=196)


def cover_c(c):
    """The police line-up. The dinosaur is innocent, so who is in the tank?"""
    vgrad(c, 0, H, (0.72, 0.80, 0.86), (0.42, 0.50, 0.60)); [rect(c, 0, 300 + k * 86, W, 5 if k % 2 else 11, (0.30, 0.36, 0.46), 0.55) for k in range(20)]; glow(c, 520, 520, 720, WHITE, 0.85)
    c.save(); c.translate(6, 14); body(c, [(1010, 900), (900, 760), (800, 640), (690, 560), (610, 520)], [210, 196, 172, 150, 132], (0.20, 0.24, 0.32), (0.20, 0.24, 0.32), a=0.25); c.restore()
    body(c, [(1040, 960), (930, 800), (820, 670), (700, 580), (610, 520)], [230, 214, 186, 158, 136], REX, REXB, REXP, 9, 3); c.save(); c.translate(600, 520); c.scale(-1, 1); c.rotate(-0.02); rexhead(c, 2.0, t, REX, REXB, 0.30, (-0.45, 0.05), lid=0.0); c.restore()
    c.save(); c.translate(318, 700); c.rotate(-0.05); rr(c, -262, -84, 524, 172, 16, (0, 0, 0), 0.28); rr(c, -270, -92, 524, 172, 16, (0.10, 0.11, 0.14)); rr(c, -256, -78, 496, 144, 10, (0.97, 0.96, 0.92)); txt(c, "NOT ME", -8, -4, 116, (0.10, 0.11, 0.14)); c.restore()
    for ax, ay, bx, by in ((760, 800, 598, 700), (716, 846, 556, 772)): line(c, [(ax, ay), ((ax + bx) / 2 + 20, (ay + by) / 2 + 34), (bx, by)], 40, mix(REX, INK, 0.12)); [line(c, [(bx + 6, by - 10 + j * 14), (bx - 26, by - 6 + j * 14)], 13, INK) for j in range(2)]
    [blob(c, [(x, y - 34), (x + 19, y + 7), (x, y + 27), (x - 19, y + 7)], (0.36, 0.74, 1.0)) for x, y in ((930, 400), (984, 486))]
    rect(c, 0, 1700, W, 300, (0.24, 0.29, 0.38)); poly(c, [(150, 1262), (430, 1262), (640, 1800), (-40, 1800)], (1.0, 0.96, 0.70), 0.55); ell(c, 300, 1800, 330, 62, (1.0, 0.94, 0.62), 0.75)
    plank(c, 4, 300, 1620, 2.35, t, face=False); [(ell(c, 300 + sx * 58, 1604, 42, 46, WHITE), ell(c, 300 + sx * 58 + 22, 1610, 18, 22, INK)) for sx in (-1, 1)]; line(c, [(262, 1700), (290, 1688), (318, 1702), (346, 1690)], 11, INK); [blob(c, [(x, y - 30), (x + 17, y + 6), (x, y + 24), (x - 17, y + 6)], (0.52, 0.82, 1.0)) for x, y in ((150, 1520), (452, 1500), (476, 1600))]
    lens(c, 452, 1560, 122, t, lambda q: (rect(q, 300, 1400, 320, 320, (0.42, 0.80, 0.48)), ell(q, 440, 1566, 92, 98, WHITE), ell(q, 480, 1574, 42, 50, INK), ell(q, 466, 1552, 13, 13, WHITE), rect(q, 300, 1420, 320, 62, (0.30, 0.64, 0.38))), handle=-0.21); guy(c, 812, 1886, 1.22, t, face=-1, armF=1.55, armB=-0.5, mood="worried")
    plate(c, 826, 1262, (0.07, 0.08, 0.12), YEL); txt(c, "DINOSAURS", 540, 932, 156, YEL, stroke=18); txt(c, "ARE IN PETROL?", 540, 1058, 118, WHITE, stroke=15); kick(c, "SO WHO IS IN YOUR TANK?", 1182, (0.86, 0.14, 0.12), 54); cover_badge(c, (0.07, 0.08, 0.12), YEL, y=196)


for n in WANT:
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf); globals()["cover_" + n.lower()](c); surf.write_to_png(f"/tmp/cover_{n}.png")
ims = [Image.open(f"/tmp/cover_{n}.png").convert("RGB") for n in WANT]
from PIL import ImageDraw, ImageFont
FT = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 60); sh = Image.new("RGB", (680 * len(ims) + 40, 1300), (22, 22, 26)); d_ = ImageDraw.Draw(sh)
for k, im in enumerate(ims): sh.paste(im.resize((640, 1138), Image.LANCZOS), (40 + 680 * k, 126)); d_.text((40 + 680 * k + 320, 62), WANT[k], font=FT, fill=(255, 255, 255), anchor="mm")
sh.save("/tmp/covers.jpg", quality=93); sm = Image.new("RGB", (300 * len(ims), 533)); [sm.paste(im.resize((300, 533), Image.LANCZOS), (300 * k, 0)) for k, im in enumerate(ims)]; sm.save("/tmp/covers_small.jpg", quality=90); print("ok", WANT)
