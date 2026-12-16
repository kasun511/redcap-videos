import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/batt/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())

ACCENT = (1.0, 0.62, 0.20)           # hot amber — the heat in the reel
CHIP = (0.62, 0.18, 0.16)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 1.6

# --- scene art: the swollen phone, lit from the bulge, with the cell showing
labbg(c, t, heat=0.30)
rect(c, -400, 1560, W + 800, 900, (0.14, 0.15, 0.20), 1)
line(c, [(-400, 1560), (W + 800, 1560)], 6, (0.30, 0.20, 0.18), 1)
glow(c, 560, 1010, 520, (1.0, 0.52, 0.18), 0.30)
phone(c, 560, 1040, 1.62, t, swell=0.92, pct=0.22, lit=0.95)
sparks(c, 560, 700, t, n=10, r=150, seed=3, a=0.55)

# --- pattern + depth
pattern_grid(c, (1.0, 0.70, 0.35), 0.075, 92)
pattern_vignette(c, 0.46)

# --- the hook
cover_badge(c, (0.10, 0.08, 0.07), (0.90, 0.22, 0.20))
cover_hook(c, "YOUR BATTERY IS", "EATING ITSELF", "THE BULGE IS THE WARNING.",
           ACCENT, CHIP, plate=(0.09, 0.06, 0.05))

guy(c, 180, 1890, 0.66, t, face=1, armF=1.2, armB=-0.2, mood="worried")

surf.write_to_png("/mnt/user-data/outputs/RedCapExplains_Phone_Battery_cover.png")
print("cover ok")
