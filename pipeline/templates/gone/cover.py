import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/gone/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())

ACCENT = (0.46, 0.92, 0.50)          # ivy green taking the city back
CHIP = (0.62, 0.16, 0.14)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 2.0

# --- scene art: the skyline half-reclaimed, a collapsed street in front
deadsky(c, 0.78, t, stars=False)
cityage(c, 1420, t, age=0.62, lit=0.0)
rect(c, -40, 1452, W + 80, 600, (0.24, 0.38, 0.22))
R = random.Random(21)
for _k in range(30):
    gx = R.uniform(-20, W + 20)
    line(c, [(gx, 1480), (gx + R.uniform(-14, 14), 1480 - R.uniform(20, 70))], 6,
         mix(IVY, IVY_L, R.random()), 0.95)
for _k in range(9):
    ell(c, R.uniform(-20, W + 20), 1540 + R.uniform(0, 300), R.uniform(44, 96), R.uniform(26, 52),
        mix(IVY, IVY_L, R.random()))
# a lone lit window, the last one
rect(c, 742, 1012, 18, 30, (1.0, 0.84, 0.42))
glow(c, 751, 1027, 110, (1, 0.84, 0.42), 0.35)

# --- pattern + depth
pattern_grid(c, (0.80, 0.92, 0.80), 0.055)
pattern_vignette(c, 0.52)

# --- the hook
cover_badge(c, (0.07, 0.09, 0.08), (0.90, 0.22, 0.20))
cover_hook(c, "THE LIGHTS LAST", "TWO DAYS", "MANHATTAN LASTS 500 YEARS.",
           ACCENT, CHIP, plate=(0.05, 0.07, 0.05))

guy(c, 170, 1900, 0.64, t, face=1, armF=1.2, armB=-0.2, mood="calm")

surf.write_to_png("/mnt/user-data/outputs/RedCapExplains_If_Humans_Vanished_cover.png")
print("cover ok")
