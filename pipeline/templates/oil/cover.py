import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/oil/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())
ACCENT = (1.0, 0.78, 0.16); CHIP = (0.84, 0.18, 0.14); t = 1.0
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
# petrol-station teal, sunburst out of the nozzle, benzene rings in the pattern
vgrad(c, 0, H, (0.04, 0.34, 0.42), (0.03, 0.16, 0.26)); CX, CY = 470, 560
for k in range(22): an = k * TAU / 22; poly(c, [(CX, CY), (CX + math.cos(an - 0.07) * 2000, CY + math.sin(an - 0.07) * 2000), (CX + math.cos(an + 0.07) * 2000, CY + math.sin(an + 0.07) * 2000)], (0.20, 0.66, 0.70), 0.26)
pattern_hex(c, (0.80, 1.0, 1.0), 0.13, 92, 4); glow(c, CX, CY, 620, (1.0, 0.80, 0.30), 0.85)
# what everyone thinks comes out of the pump
sp = [(800, 588), (700, 596), (610, 610), (520, 590), (450, 530)]; rad = [46, 58, 92, 118, 128]
c.save(); body(c, sp, rad, REX, REXB, REXP, 9, 3); c.restore()
c.save(); c.translate(494, 522); c.scale(-1, 1); c.rotate(-0.06); rexhead(c, 1.86, t, REX, REXB, 0.66, (0.30, 0.10)); c.restore()
nozzle(c, 792, 588, 1.12, rot=0.0)
R = random.Random(6); [(lambda x, y, s_: (blob(c, [(x, y - 26 * s_), (x + 17 * s_, y + 4 * s_), (x, y + 22 * s_), (x - 17 * s_, y + 4 * s_)], PETROL), ell(c, x - 5 * s_, y + 2 * s_, 4 * s_, 7 * s_, (1.0, 0.95, 0.70))))(x, y, s_) for x, y, s_ in ((742, 700, 1.5), (664, 742, 1.2), (590, 764, 1.7), (806, 756, 1.1), (700, 468, 1.1), (836, 470, 0.9))]
# what really does
glow(c, 296, 1590, 420, (0.60, 1.0, 0.50), 0.45); plank(c, 4, 296, 1590, 3.2, t, face=True); shades(c, 296, 1594, 3.2)
for kd, x, y, s_ in ((1, 520, 1376, 0.86), (0, 92, 1356, 0.80), (2, 494, 1780, 0.92), (3, 150, 1836, 0.86)): plank(c, kd, x, y, s_, t, ph=x, mood=1)
rect(c, 0, 1880, W, 60, (0.02, 0.10, 0.17)); pattern_vignette(c, 0.30); cover_badge(c, (0.05, 0.10, 0.16), (0.94, 0.64, 0.10), y=214)
cover_hook(c, "YOUR CAR NEVER RAN ON", "DINOSAURS", "SO WHAT ARE YOU BURNING?", ACCENT, CHIP, plate=(0.03, 0.08, 0.13))
guy(c, 800, 1884, 1.16, t, face=-1, armF=2.45, elbF=0.2, armB=-2.3, lean=-0.06, phase=0.7, mood="scared")
OUT_ = "/mnt/user-data/outputs/RedCapExplains_Where_Oil_And_Gas_Come_From_cover.png"; surf.write_to_png(OUT_)
from PIL import Image
im = Image.open(OUT_).convert("RGB"); im.save(OUT_); w_ = Image.new("RGB", (540 + 320, 960), (20, 20, 20)); w_.paste(im.resize((540, 960)), (0, 0)); w_.paste(im.resize((300, 533)), (550, 0)); w_.save("/tmp/cov.jpg", quality=90); print("cover ok")
