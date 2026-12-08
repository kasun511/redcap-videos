import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/cable/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())

ACCENT = (0.32, 0.88, 1.0)          # deep-sea cyan
CHIP = (0.06, 0.40, 0.62)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 2.2

# --- scene art: the ocean column, the cable on the floor, the cross-section as hero
seawater(c, 300, 1500, t, 1.0, dark=0.12)
# ship removed from the cover: it collided with the badge pill
# the cable falling from the ship into the deep, so the upper half is not empty
line(c, [(848, 250), (892, 430), (930, 700), (880, 1010), (820, 1340), (760, 1560)], 13, (0.42, 0.47, 0.56), 0.75)
line(c, [(848, 250), (892, 430), (930, 700), (880, 1010), (820, 1340), (760, 1560)], 7, (0.12, 0.13, 0.17), 1.0)
for _k, _f in enumerate([0.18, 0.44, 0.70]):
    _y = 292 + (1560 - 292) * _f
    glow(c, 905 - 150 * _f, _y, 44, ACCENT, 0.5)
fishy(c, 300, 600, 1.25, t, 0.75, face=1)
fishy(c, 190, 820, 0.78, t, 0.55, face=1, col=(0.5, 0.48, 0.64))
seabed(c, 1500, t)
cablerun(c, 1572, t, 1.0, 30, 1.0, sag=30)
siltdrift(c, t, 1440, 1900, 1.0, 30, 5)
cablexs(c, 788, 1616, 0.82, t, 1.0, labels=0.0)

# --- pattern + depth
pattern_strands(c, ACCENT, 0.09)
pattern_vignette(c, 0.5)

# --- the hook
cover_badge(c, (0.04, 0.09, 0.15), ACCENT)
cover_hook(c, "99% OF THE INTERNET", "IS IN THE MUD", "NOT IN THE CLOUD.",
           ACCENT, CHIP, plate=(0.03, 0.06, 0.11))

guy(c, 180, 1900, 0.66, t, face=1, armF=1.3, armB=-0.2, mood="happy")

surf.write_to_png("/mnt/user-data/outputs/RedCapExplains_Undersea_Cables_cover.png")
print("cover ok")
