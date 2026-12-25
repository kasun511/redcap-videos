"""Two covers for the deepest-hole reel, each with a different hook. usage: covers.py [A B]"""
import sys; WANT = sys.argv[1:] or ["A", "B"]; sys.argv = ["x", "none"]; REEL = "kola"
exec(open("/home/claude/kb/kola/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb"); exec(open("/home/claude/kb/coverkit.py").read()); exec(open("/home/claude/kb/coverlib.py").read())
t = 1.0; YEL = (1.0, 0.84, 0.20)


def aurora2(c, t, y=420, a=1.0):
    """the same lights, in columns that meet exactly, so no hairlines show"""
    for b, (col, yy, amp, h) in enumerate((((0.20, 0.95, 0.62), y, 90, 420), ((0.25, 0.75, 0.95), y - 150, 70, 360), ((0.72, 0.35, 0.95), y - 260, 60, 300))):
        for i in range(0, 1080, 4):
            f = i * 0.006 + b * 2; top = yy + math.sin(f + t * 0.5) * amp + math.sin(f * 2.7 - t * 0.7) * amp * 0.4; q = 0.40 + 0.35 * math.sin(f * 3.1 + t * 1.3 + b); g = cairo.LinearGradient(0, top - h, 0, top)
            g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(0.72, *col, 0.34 * q * a); g.add_color_stop_rgba(1, *mix(col, WHITE, 0.3), 0); c.new_path(); c.rectangle(i, int(top - h), 4, int(h)); c.set_source(g); c.fill()


def cover_a(c):
    """THE DEEPEST HOLE FITS UNDER A PLATE. The plate is the lid; the hole never ends."""
    DK = (0.04, 0.07, 0.15); arctic(c, 2.4); vgrad(c, 0, H, (0.05, 0.10, 0.36), (0.10, 0.46, 0.62)); aurora2(c, 2.4, 520, 1.6); aurora2(c, 5.1, 470, 1.3); GR = 706; HW = 384; glow(c, 540, 500, 470, (0.60, 1.0, 0.86), 0.55)
    blit(c, layer("cvg", 1500, 2600, lambda q: (q.set_operator(cairo.OPERATOR_SOURCE), rect(q, 0, 0, 1500, 2600, (0, 0, 0), 0.0), q.set_operator(cairo.OPERATOR_OVER), hills(q, GR - 40, (0.24, 0.40, 0.60), 5, 60, -100, 1600, 1200, 110), strata(q, 1500, GR + 16, 2600, 3, None, 190), spath(q, [(-60, GR + 6), (300, GR - 10), (700, GR + 4), (1100, GR - 8), (1560, GR + 6), (1560, GR + 84), (1100, GR + 62), (700, GR + 86), (300, GR + 60), (-60, GR + 84)]), q.set_source_rgb(0.95, 0.98, 1.0), q.fill())), -210, 0)
    deepwall(c, 540, HW, GR, 2300, 2, 0.0); g = cairo.RadialGradient(540, 2010, 30, 540, 1960, 660); g.add_color_stop_rgba(0, 1.0, 0.46, 0.10, 0.95); g.add_color_stop_rgba(0.45, 0.78, 0.18, 0.06, 0.55); g.add_color_stop_rgba(1, 0.4, 0.06, 0.04, 0.0); c.save(); c.rectangle(540 - HW / 2 + 8, 1262, HW - 16, 700); c.clip(); c.set_source(g); c.paint(); c.restore()
    ell(c, 540, GR + 4, HW / 2 + 12, 48, (0.30, 0.22, 0.20)); ell(c, 540, GR + 4, HW / 2, 42, (0.06, 0.05, 0.09)); poly(c, [(540 - HW / 2, GR + 4), (540 + HW / 2, GR + 4), (540 + HW / 2, GR + 170), (540 - HW / 2, GR + 170)], (0.06, 0.05, 0.09))
    [line(c, [(540 + sd * 192, y), (540 + sd * 192, y + 22)], 8, YEL) for sd in (-1, 1) for y in range(560, 690, 38)]
    guy(c, 212, GR + 14, 0.89, 1.0, mood="happy", armF=1.62, elbF=0.10, armB=0.75, elbB=0.9, lean=0.05); dish(c, 540, 500, 192, 1.0, 1.0); fork(c, 822, 510, 1.22, -0.02); knife(c, 936, 510, 1.22, 0.05)
    # and it keeps going
    [line(c, [(540 + sd * (HW / 2 + 40), y), (540 + sd * (HW / 2 + 40 + (54 if k % 5 == 0 else 28)), y)], 7 if k % 5 == 0 else 5, WHITE, 0.75) for sd in (-1, 1) for k, y in enumerate(range(1310, 1930, 44))]; tricone(c, 540, 1650, 0.92, 1.0, 0.0); c.save(); c.translate(540, 1650 - 118); gface(c, 1.0, "worry", (0, 0.9), 0.2, y=0, gap=36, r=22, cheeks=False); c.restore()
    plate(c, 826, 1262, DK, YEL); txt(c, "THE DEEPEST HOLE", 540, 916, fitw(c, "THE DEEPEST HOLE", 122, 930), WHITE, stroke=14); txt(c, "FITS UNDER A PLATE", 540, 1046, fitw(c, "FITS UNDER A PLATE", 170, 960), YEL, stroke=19); kick(c, "IT GOES DOWN 12 KM", 1182, (0.86, 0.16, 0.14), 58); cover_badge(c, DK, YEL, y=196)


def cover_b(c):
    """SCREAMS FROM THE DEEPEST HOLE? One frightened listener on top, a lot of company below."""
    OR = (1.0, 0.62, 0.16); DK = (0.10, 0.03, 0.08); g = cairo.LinearGradient(0, 0, 0, H); [g.add_color_stop_rgb(p, *k) for p, k in ((0, (0.16, 0.06, 0.26)), (0.42, (0.46, 0.12, 0.26)), (0.62, (0.30, 0.06, 0.10)), (1, (0.12, 0.02, 0.05)))]; c.set_source(g); c.paint(); rays(c, 540, 560, (1.0, 0.70, 0.50), 0.13, 18, 0.085)
    c.save(); c.rectangle(0, 0, W, 1000); c.clip(); gs = 2.0; gx, gy = 540, 1352; [(c.new_path(), c.arc(540, 590, r, a0, a0 + 0.9), c.set_line_width(20), c.set_line_cap(cairo.LINE_CAP_ROUND), c.set_source_rgba(1.0, 0.86, 0.60, al), c.stroke()) for r, al in ((330, 0.95), (400, 0.65), (470, 0.35)) for a0 in (-0.45, math.pi - 0.45)]; guy(c, gx, gy, gs, 1.0, mood="scared", armF=1.95, elbF=1.25, armB=-1.95, elbB=-1.25); headset(c, gx, gy, gs); c.restore()
    deepwall(c, 540, 860, 1200, 2300, 4, 0.0); glow(c, 540, 1900, 760, (1.0, 0.36, 0.06), 0.85); line(c, [(540, 1240), (540, 1340)], 12, (0.10, 0.10, 0.14)); rr(c, 508, 1262, 64, 128, 20, (0.34, 0.36, 0.44)); ell(c, 540, 1420, 60, 68, (0.66, 0.70, 0.79)); [line(c, [(540 + 20 * k, 1368), (540 + 20 * k, 1474)], 5, (0.34, 0.36, 0.44)) for k in (-2, -1, 0, 1, 2)]
    [flame_(c, 130 + 137 * k, 1960, 2.5 + 0.5 * (k % 2), 1.0, k * 1.7) for k in range(7)]
    for x, y, s, ph in ((262, 1560, 1.42, 0.0), (826, 1530, 1.36, 1.6), (540, 1720, 1.62, 3.1)): ghosty(c, x, y, s, 1.0, 1.0, ph)
    [flame_(c, 60 + 160 * k, 2000, (1.7 + 0.4 * (k % 2)) * (0.62 if k == 3 else 1.0), 1.3, k * 2.1) for k in range(7)]
    plate(c, 826, 1262, DK, OR); txt(c, "SCREAMS FROM", 540, 916, fitw(c, "SCREAMS FROM", 134, 900), WHITE, stroke=15); txt(c, "THE DEEPEST HOLE?", 540, 1048, fitw(c, "THE DEEPEST HOLE?", 170, 960), OR, stroke=19); kick(c, "12 KM UNDER RUSSIA", 1182, (0.84, 0.13, 0.12), 58); cover_badge(c, DK, OR, y=196)



from PIL import Image, ImageDraw, ImageFont
for n in WANT:
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf); globals()["cover_" + n.lower()](c); surf.write_to_png(f"/tmp/cover_{REEL}_{n}.png")
ims = [Image.open(f"/tmp/cover_{REEL}_{n}.png").convert("RGB") for n in WANT]
FT = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 60); sh = Image.new("RGB", (680 * len(ims) + 40, 1300), (22, 22, 26)); d_ = ImageDraw.Draw(sh)
for k, im in enumerate(ims): sh.paste(im.resize((640, 1138), Image.LANCZOS), (40 + 680 * k, 126)); d_.text((40 + 680 * k + 320, 62), WANT[k], font=FT, fill=(255, 255, 255), anchor="mm")
sh.save(f"/tmp/covers_{REEL}.jpg", quality=93); print("ok", WANT)
