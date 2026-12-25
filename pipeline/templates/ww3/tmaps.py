import sys, maps; globals().update({k: v for k, v in vars(maps).items() if not k.startswith("__")})
import time
S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1500); c = cairo.Context(S); c.set_source_rgb(0.1, 0.1, 0.14); c.paint()
ks = "US CN RU TW JP KR KP PH GB CA DE FR PL EE LV LT RO FI SE NO DK IS TR IN BR ZA NG KW QA CH AU NZ VU SB UA PK IL GR HR CY AT EU NATO ID AR EG CO IT BG HU NL".split()
for i, k in enumerate(ks): flag(c, k, 90 + (i % 13) * 145, 60 + (i // 13) * 100, 130, 0.3, 1)
t0 = time.time(); earth(c, 330, 760, 270, 125, 28, 1.0, {n: BLUE_ for n in ["Japan", "South Korea", "Philippines", "Taiwan"]} | {"China": RED_, "Russia": RED_, "North Korea": RED_}); print("earth", time.time() - t0)
garc(c, 330, 760, 270, 125, 28, (100, 38), (150, 10), 0.8); earth(c, 950, 760, 270, 20, 45, 1.0, {n: BLUE_ for n in NATO}, night=1, lights=1); earth(c, 1570, 760, 270, 60, 20, 3.0, {n: GREEN_ for n in NEUTRAL}, soot=0.6)
for k, (nm, lo, la, R, res) in enumerate((("asia", 126, 27, 2600, "50m"), ("east", 25, 55, 2700, "50m"), ("gulf", 53, 26.4, 7600, "10m"), ("taiwan", 120.6, 24.2, 13000, "10m"))):
    t0 = time.time(); r = Region(nm, lo, la, R, res); c.save(); c.translate(240 + 480 * k, 1270); c.scale(0.19, 0.19); c.rectangle(-1200, -1150, 2400, 2300); c.clip(); r.base(c); r.fill(c, "x", ["Taiwan", "Japan", "Poland", "Qatar", "Kuwait"], BLUE_); r.fill(c, "y", ["China", "Russia", "Iran"], RED_, 0.8); c.restore(); print(nm, round(time.time() - t0, 2))
S.write_to_png("st/maps.png")
