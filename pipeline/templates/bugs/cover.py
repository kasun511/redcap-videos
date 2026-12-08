import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/bugs/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())

ACCENT = (1.0, 0.80, 0.16)           # honey gold
CHIP = (0.20, 0.52, 0.24)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 1.6

# --- scene art: a meadow in full summer, one big bee as the hero
meadowsky(c, 0.0, t, 920, 520)
meadow(c, 1300, t, 0.0, blades=90)
for (fx, dy, fs, ci) in FLOWERS:
    flowerhead(c, fx, 1300 + dy, fs * 1.15, t, PETAL[ci], 1.0)
butterflybug(c, 210, 620, 1.15, t, 1.0, PETAL[1], 0.4)
beetlebug(c, 905, 700, 0.95, t, 1.0, 2.1)
beebug(c, 800, 1480, 2.35, t, 1.0, 0.0)        # the hero bee, big, lower right
pollenpuff(c, 800, 1520, t, 0.85, 120, 16, 5)

# --- pattern + depth
pattern_hex(c, (1.0, 0.92, 0.55), 0.085, 82)
pattern_vignette(c, 0.42)

# --- the hook
cover_badge(c, (0.09, 0.11, 0.07), (0.90, 0.22, 0.20))
cover_hook(c, "75% OF YOUR FOOD", "NEEDS A BUG", "NO BUGS. NO HARVEST.",
           ACCENT, CHIP, plate=(0.06, 0.09, 0.05))

guy(c, 190, 1890, 0.66, t, face=1, armF=1.3, armB=-0.2, mood="happy")

surf.write_to_png("/mnt/user-data/outputs/RedCapExplains_If_All_Insects_Vanished_cover.png")
print("cover ok")
