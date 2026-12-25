"""Two covers for the diamond reel, each with a different hook. usage: covers.py [A B]"""
import sys; WANT = sys.argv[1:] or ["A", "B"]; sys.argv = ["x", "none"]; REEL = "diamond"
exec(open("/home/claude/kb/diamond/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb"); exec(open("/home/claude/kb/coverkit.py").read()); exec(open("/home/claude/kb/coverlib.py").read())
t = 1.0; YEL = (1.0, 0.82, 0.14)


def halfgem(c, x, y, s, k, mood, look):
    gem(c, x, y, s, t, kind="cut", mood=mood, look=look, ph=0.6); c.save(); yl = y + 158 * s - 270 * s * k; c.new_path(); c.move_to(x - 900, yl); [c.line_to(x - 900 + 60 * j, yl + (16 if j % 2 else -14)) for j in range(31)]; c.line_to(x + 900, 2400); c.line_to(x - 900, 2400); c.close_path(); c.clip(); gem(c, x, y, s, t, kind="cut", mood=mood, look=look, ph=0.6, grey=1.0, shine=0.35); c.restore()


def cover_a(c):
    """DIAMONDS TURN INTO PENCIL LEAD. One stone, already half way there."""
    PK = (0.46, 0.90, 1.0); g = cairo.RadialGradient(540, 520, 60, 540, 520, 1300); g.add_color_stop_rgb(0, 0.66, 0.26, 0.78); g.add_color_stop_rgb(1, 0.10, 0.03, 0.24); c.set_source(g); c.paint(); rays(c, 540, 560, (1.0, 0.72, 1.0), 0.13, 18, 0.085)
    halfgem(c, 540, 588, 2.36, 0.52, "shock", (0, 0.9)); [sparkle(c, x, y, r) for x, y, r in ((214, 360, 62), (862, 330, 78), (930, 520, 44), (150, 560, 40))]; R = random.Random(4); [poly(c, [(x - 16, y), (x, y - 11), (x + 18, y), (x, y + 10)], (0.34, 0.35, 0.42)) for x, y in ((R.uniform(300, 780), R.uniform(700, 820)) for _ in range(16))]
    for x, r_, s_, mo in ((250, -0.10, 1.30, "grin"), (540, 0.0, 1.46, "grin"), (830, 0.10, 1.30, "grin")): pencilman(c, x, 1960, s_, t, rot=r_, mood=mo, look=(0, -0.8), arms=(-2.3, -2.8, 2.3, 2.8), L_=330)
    plate(c, 826, 1262, (0.07, 0.04, 0.15), PK); txt(c, "DIAMONDS TURN INTO", 540, 916, fitw(c, "DIAMONDS TURN INTO", 120, 930), WHITE, stroke=14); txt(c, "PENCIL LEAD", 540, 1050, fitw(c, "PENCIL LEAD", 176, 930), PK, stroke=20); kick(c, "THEY ARE NOT FOREVER", 1182, (0.86, 0.14, 0.40), 56); cover_badge(c, (0.07, 0.04, 0.15), PK, y=196)


def cover_b(c):
    """DIAMONDS COME FROM COAL? The machine says so. The coal does not."""
    vgrad(c, 0, H, (0.12, 0.42, 0.48), (0.05, 0.14, 0.20)); rays(c, 540, 600, (1.0, 0.96, 0.70), 0.15, 18, 0.085); coalman(c, 236, 560, 1.36, t, mood="scream", look=(0.8, 0)); gem(c, 846, 566, 1.42, t, kind="cut", mood="angry", look=(-0.9, 0)); [sparkle(c, x, y, r) for x, y, r in ((1000, 380, 60), (700, 372, 36), (1010, 700, 36))]
    arrow(c, 440, 566, 648, 566, WHITE, 40); cross(c, 536, 566, 106, RED, 44); coalman(c, 540, 1610, 2.2, t, mood="shock", look=(0, -0.9), arms=(-2.2, -2.7, 2.2, 2.7)); hazard(c, 0, 1290, W, 46, 0); guy(c, 900, 1960, 1.5, t, face=-1, mood="worried", armF=1.7, elbF=0.9, armB=-0.6)
    plate(c, 826, 1262, (0.05, 0.08, 0.11), YEL); txt(c, "DIAMONDS COME", 540, 916, fitw(c, "DIAMONDS COME", 130, 900), WHITE, stroke=15); txt(c, "FROM COAL?", 540, 1050, fitw(c, "FROM COAL?", 176, 930), YEL, stroke=20); kick(c, "MOST ARE OLDER THAN PLANTS", 1182, (0.86, 0.14, 0.12), 54); cover_badge(c, (0.05, 0.08, 0.11), YEL, y=196)


from PIL import Image, ImageDraw, ImageFont
for n in WANT:
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf); globals()["cover_" + n.lower()](c); surf.write_to_png(f"/tmp/cover_{REEL}_{n}.png")
ims = [Image.open(f"/tmp/cover_{REEL}_{n}.png").convert("RGB") for n in WANT]
FT = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 60); sh = Image.new("RGB", (680 * len(ims) + 40, 1300), (22, 22, 26)); d_ = ImageDraw.Draw(sh)
for k, im in enumerate(ims): sh.paste(im.resize((640, 1138), Image.LANCZOS), (40 + 680 * k, 126)); d_.text((40 + 680 * k + 320, 62), WANT[k], font=FT, fill=(255, 255, 255), anchor="mm")
sh.save(f"/tmp/covers_{REEL}.jpg", quality=93); print("ok", WANT)
