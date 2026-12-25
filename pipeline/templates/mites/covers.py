"""Two covers for the face-mite reel, each with a different hook. usage: covers.py [A B]"""
import sys; WANT = sys.argv[1:] or ["A", "B"]; sys.argv = ["x", "none"]; REEL = "mites"
exec(open("/home/claude/kb/mites/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb"); exec(open("/home/claude/kb/coverkit.py").read()); exec(open("/home/claude/kb/coverlib.py").read())
t = 1.0; YEL = (1.0, 0.82, 0.14)


def cover_a(c):
    """THEY LIVE ON YOUR FACE. He is cross-eyed, looking at the animal standing on his own nose."""
    g = cairo.RadialGradient(540, 560, 60, 540, 560, 1300); g.add_color_stop_rgb(0, 0.60, 0.95, 0.92); g.add_color_stop_rgb(1, 0.02, 0.34, 0.46); c.set_source(g); c.paint(); rays(c, 540, 560, WHITE, 0.16, 18, 0.085)
    bigface(c, 540, 616, 1.20, t, cross=1.0, look=(0, -0.25), mouth="wavy", brow=1.0, browin=-0.8, pup=0.72, blink=False)
    for x, y, s, r, m, ph in ((112, 640, 0.66, -0.55, "grin", 1.0), (974, 640, 0.66, 0.55, "happy", 2.1), (300, 392, 0.40, -0.30, "grin", 3.0), (792, 392, 0.40, 0.32, "grin", 4.0)): mite(c, x, y, s, t, rot=r, wave=1.0, mood=m, ph=ph, bend=0.5)
    ell(c, 540, 812, 150, 20, (0.4, 0.1, 0.1), 0.25); mite(c, 540, 566, 1.02, t, wave=1.0, mood="grin", bend=0.25, ph=0.35)
    for x, y, s, r, ph in ((150, 1560, 0.80, 0.5, 0.2), (420, 1640, 0.74, -0.2, 1.4), (690, 1600, 0.78, 0.25, 2.6), (940, 1560, 0.80, -0.45, 3.7)): mite(c, x, y, s, t, rot=r, wave=1.0, mood="grin", ph=ph, bend=0.5)
    plate(c, 826, 1262, (0.05, 0.10, 0.14), YEL); txt(c, "THEY LIVE ON", 540, 924, fitw(c, "THEY LIVE ON", 140, 900), WHITE, stroke=16); txt(c, "YOUR FACE", 540, 1054, fitw(c, "YOUR FACE", 176, 960), YEL, stroke=20); kick(c, "YOU CAN'T WASH THEM OFF", 1182, (0.86, 0.14, 0.12), 56); cover_badge(c, (0.05, 0.10, 0.14), YEL, y=196)


def cover_b(c):
    """THEY MATE ON YOUR FACE, WHILE YOU SLEEP. Dinner for two on the end of a sleeping man's nose."""
    PK = (1.0, 0.46, 0.66); vgrad(c, 0, H, (0.20, 0.16, 0.46), (0.08, 0.05, 0.22)); rr(c, -200, 40, 1480, 2200, 260, (0.66, 0.70, 0.94)); bigface(c, 540, 500, 1.40, t, cap=False, lid=1.0, mouth="sleep", coat=False, blink=False)
    blob(c, [(-200, 1330), (120, 1270), (540, 1310), (960, 1270), (1280, 1330), (1300, 2300), (-220, 2300)], (0.86, 0.36, 0.34)); blob(c, [(-200, 1330), (120, 1270), (540, 1310), (960, 1270), (1280, 1330), (1280, 1440), (960, 1384), (540, 1420), (120, 1384), (-200, 1440)], (0.98, 0.94, 0.88)); [poly(c, [(x, y), (x + 70, y + 70), (x, y + 140), (x - 70, y + 70)], (0.94, 0.52, 0.42), 0.8) for y in (1500, 1670, 1840) for x in range(-100, 1300, 220)]
    c.save(); nightfx(c, 1.0, (0.50, 0.48, 0.88)); c.restore(); glow(c, 540, 620, 560, (1.0, 0.62, 0.36), 0.62); glow(c, 540, 610, 260, (1.0, 0.86, 0.52), 0.62)
    bow = lambda q: (blob(q, [(0, -150), (-62, -196), (-66, -124)], (0.98, 0.36, 0.56)), blob(q, [(0, -150), (62, -196), (66, -124)], (0.98, 0.36, 0.56)), ell(q, 0, -154, 17, 17, (0.86, 0.22, 0.44))) and None
    mite(c, 338, 640, 0.80, t, rot=0.16, stiff=1, mood="love", hold=lambda q, hx, hy: rose(q, hx, hy, 1.35, 0.25)); mite(c, 742, 640, 0.80, t, rot=-0.16, stiff=1, mood="love", ph=1.2, col=(0.98, 0.86, 0.92), hat=bow)
    TY = 722; rect(c, 529, TY, 22, 120, (0.46, 0.26, 0.20)); poly(c, [(430, TY), (650, TY), (632, TY + 66), (586, TY + 42), (540, TY + 70), (494, TY + 42), (448, TY + 66)], (0.90, 0.24, 0.32)); ell(c, 540, TY, 110, 28, (0.98, 0.98, 1.0)); rect(c, 530, TY - 82, 20, 78, (1.0, 0.95, 0.84)); blob(c, [(540, TY - 146), (557, TY - 106), (540, TY - 84), (523, TY - 106)], (1.0, 0.78, 0.26)); [ell(c, 540 + sd * 62, TY - 2, 23, 8, (0.80, 0.84, 0.94)) for sd in (-1, 1)]
    for x, y, r, ro in ((546, 436, 56, 0.0), (440, 372, 28, -0.3), (650, 376, 32, 0.3), (546, 318, 22, 0.1)): heart(c, x, y, r, rot=ro)
    plate(c, 826, 1262, (0.10, 0.05, 0.20), PK); txt(c, "THEY MATE ON", 540, 924, fitw(c, "THEY MATE ON", 140, 900), WHITE, stroke=16); txt(c, "YOUR FACE", 540, 1054, fitw(c, "YOUR FACE", 176, 960), PK, stroke=20); kick(c, "WHILE YOU SLEEP", 1182, (0.42, 0.28, 0.86), 58); cover_badge(c, (0.10, 0.05, 0.20), PK, y=196)


from PIL import Image, ImageDraw, ImageFont
for n in WANT:
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf); globals()["cover_" + n.lower()](c); surf.write_to_png(f"/tmp/cover_{REEL}_{n}.png")
ims = [Image.open(f"/tmp/cover_{REEL}_{n}.png").convert("RGB") for n in WANT]
FT = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 60); sh = Image.new("RGB", (680 * len(ims) + 40, 1300), (22, 22, 26)); d_ = ImageDraw.Draw(sh)
for k, im in enumerate(ims): sh.paste(im.resize((640, 1138), Image.LANCZOS), (40 + 680 * k, 126)); d_.text((40 + 680 * k + 320, 62), WANT[k], font=FT, fill=(255, 255, 255), anchor="mm")
sh.save(f"/tmp/covers_{REEL}.jpg", quality=93); print("ok", WANT)
