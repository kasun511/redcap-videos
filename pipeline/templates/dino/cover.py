import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/dino/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())
ACCENT = (1.0, 0.80, 0.22); CHIP = (0.82, 0.16, 0.14); t = 1.0
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
sky3(c, (0.13, 0.20, 0.52), (0.80, 0.36, 0.46), (1.0, 0.66, 0.28), 1500); glow(c, 760, 1180, 900, (1.0, 0.78, 0.36), 0.75)
for k in range(5): cloudp(c, 40 + k * 260, 380 + 120 * (k % 3), 1.0, (1.0, 0.74, 0.66), 0.42, k + 3)
# the rock, sailing past behind the badge
asteroid(c, 930, 470, 88, t, 1.0, an=0.42, spin=0.6)
# a city with something far too large in it
for k, (x, w_, h_, col, _) in enumerate(TW): blit(c, layer(f"tw{k}", w_, h_, lambda qq, w_=w_, h_=h_, col=col, k=k: tower(qq, w_, h_, col, 60 + k)), x + (-40 if k < 3 else 60), 1760 - h_)
rect(c, 0, 1690, W, 300, (0.24, 0.25, 0.32)); rect(c, 0, 1690, W, 16, (0.55, 0.55, 0.62)); [rect(c, 20 + k * 230, 1806, 130, 16, (0.95, 0.90, 0.70), 0.9) for k in range(5)]
# the animal that took your place, wearing your cap: head ABOVE the title block (y 812-1274)
sp = [(-420, 2050), (-120, 1650), (60, 1290), (190, 1010), (300, 800)]; rad = [520, 420, 330, 262, 214]
body(c, sp, rad, REX, REXB, REXP, 13, 3)
c.save(); c.translate(372, 700); c.rotate(-0.10); rexhead(c, 2.42, t, REX, REXB, 0.62, (0.28, 0.02)); c.restore()
c.save(); c.translate(412, 456); c.rotate(-0.20); redhat(c, 0, 0, 2.05); c.restore()
pattern_vignette(c, 0.34); cover_badge(c, (0.07, 0.07, 0.14), (0.92, 0.24, 0.20), y=214)
cover_hook(c, "THE ASTEROID MISSED", "YOU'RE GONE", "WHAT IF DINOSAURS LIVED?", ACCENT, CHIP, plate=(0.06, 0.05, 0.12))
guy(c, 800, 1868, 1.02, t, face=1, armF=2.35, armB=2.15, walk=0.9, phase=0.7, mood="scared")
surf.write_to_png("/mnt/user-data/outputs/RedCapExplains_What_If_The_Asteroid_Missed_cover.png")
print("cover ok")
