import sys; sys.argv = ["x", "none"]
exec(open("/home/claude/kb/atoms/scenes.py").read().split('if __name__ == "__main__":')[0])
sys.path.insert(0, "/home/claude/kb")
exec(open("/home/claude/kb/coverkit.py").read())

ACCENT = (0.45, 0.88, 1.00)          # hydrogen cyan
CHIP = (0.74, 0.22, 0.16)            # supernova red

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
t = 1.6

# --- scene art: the body of atoms, a dying star behind it, iron crossing the dark
c.save(); c.identity_matrix(); vgrad(c, 0, H, (0.045, 0.055, 0.115), (0.008, 0.012, 0.030)); c.restore()
R = random.Random(4)
for k in range(150):
    x = R.uniform(0, W); y = R.uniform(0, H); r = R.uniform(1.5, 4.0)
    ell(c, x, y, r, r, WHITE, R.uniform(0.35, 0.95))

glow(c, 206, 404, 400, (1.0, 0.62, 0.26), 0.32)          # the star that made you, dying
starcut(c, 206, 404, 158, t, 1.0, heat=1.0, shells=1.0)
for k in range(16):                                       # its iron, thrown outward
    an = R.uniform(0, TAU); d = R.uniform(215, 540)
    ell(c, 206 + math.cos(an) * d, 404 + math.sin(an) * d,
        R.uniform(6, 13), R.uniform(6, 13), mix(IRON, WHITE, R.random() * 0.45), 0.92)

remnant(c, 880, 352, 26, t, 0.95)
remnant(c, 962, 598, 18, t, 0.80)

atomfig(c, 556, 1178, 1560, t, 1.0, hyd=0.62, dotr=1.5, glowk=1.0, ghost=0.24)

# --- pattern + depth
pattern_grid(c, (0.55, 0.85, 1.0), 0.055, 112, 2)
pattern_vignette(c, 0.50)

# --- the hook
cover_badge(c, (0.05, 0.06, 0.12), (0.90, 0.22, 0.20))
cover_hook(c, "NOT ONE ATOM IN YOU", "STARTED HERE", "YOU ARE SECOND-HAND STARS",
           ACCENT, CHIP, plate=(0.04, 0.05, 0.10))

surf.write_to_png("/home/claude/kb/atoms/RedCapExplains_Not_One_Atom_cover.png")
print("cover ok")
