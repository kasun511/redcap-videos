import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/gold/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())

ACCENT = (1.0, 0.76, 0.24)           # gold — the metal the reel is about
CHIP = (0.62, 0.18, 0.16)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 1.6

# --- scene art. THUMBNAIL-STANDARD: the subject sits ABOVE the title block
#     (y 812-1274), so the circle and the bar are centred near y 620, not 1000.
goldbg(c, t, 0.0, lamp=1.25)
bench(c, t, 1430, 0.0)
sigil(c, 540, 620, 470, t, 1.0, glowk=0.95)
ingot(c, 540, 620, 1.05, t, goldk=1.0, lift=30)
sparks(c, 540, 610, t, n=14, r=260, seed=3, a=0.65)

# lead bars waiting in the corners -- the before, against the after
ingot(c, 140, 1395, 0.62, t, goldk=0.0)
ingot(c, 950, 1440, 0.58, t, goldk=0.0)

# --- pattern + depth
pattern_hex(c, (1.0, 0.78, 0.38), 0.075, 74)
pattern_vignette(c, 0.48)

# --- the hook
cover_badge(c, (0.10, 0.07, 0.04), (0.90, 0.22, 0.20))
cover_hook(c, "WE CAN TURN LEAD INTO GOLD", "NOBODY IS RICH",
           "A QUADRILLION DOLLARS AN OUNCE",
           ACCENT, CHIP, plate=(0.09, 0.06, 0.04))

guy(c, 180, 1890, 0.66, t, face=1, armF=1.2, armB=-0.2, mood="happy")

surf.write_to_png("/mnt/user-data/outputs/RedCapExplains_Lead_Into_Gold_cover.png")
print("cover ok")
