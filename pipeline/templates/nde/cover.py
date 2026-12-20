import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/nde/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())

ACCENT = (0.40, 0.88, 0.90)          # clinical teal
CHIP = (0.58, 0.16, 0.20)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 1.6

# THUMBNAIL-STANDARD: the subject sits ABOVE the title block (y 812-1274).
ndebg(c, t, 0.0, lamp=1.3)
floor(c, t, 1430, 0.0)
wallshelf(c, 540, 600, 2.05, t, 1.0, reveal=1.0)      # the card, face up, readable
bed(c, 470, 1420, 1.08, t)
monitor(c, 930, 1330, 0.84, t, alive=0.0, label="NO OUTPUT")

pattern_grid(c, (0.45, 0.90, 0.92), 0.070, 96)
pattern_vignette(c, 0.48)

cover_badge(c, (0.04, 0.09, 0.12), (0.90, 0.22, 0.20))
cover_hook(c, "THEY TESTED THE AFTERLIFE", "NOBODY SAW IT",
           "2,060 CARDIAC ARRESTS",
           ACCENT, CHIP, plate=(0.03, 0.08, 0.11))

guy(c, 180, 1890, 0.66, t, face=1, armF=1.2, armB=-0.2, mood="worried")

surf.write_to_png("/mnt/user-data/outputs/RedCapExplains_They_Tested_The_Afterlife_cover.png")
print("cover ok")
