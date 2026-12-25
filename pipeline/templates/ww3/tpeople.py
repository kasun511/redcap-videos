import people; globals().update({k: v for k, v in vars(people).items() if not k.startswith("__")})
S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2000, 1560); c = cairo.Context(S); c.set_source_rgb(0.30, 0.42, 0.56); c.paint()
ms = ["calm", "angry", "shout", "worried", "smug", "tired", "shock"]
for i, k in enumerate(LEAD): x = 130 + (i % 9) * 218; y = 330 + (i // 9) * 350; flag(c, k, x, y - 150, 200, 0, 1) if k not in ("X", "PJ", "AF", "OF", "Y") else None; leader(c, k, x, y, 0.52, 0.5 + i, ms[i % 7], look=((-1) ** i * 0.6, 0)); txt(c, k, x - 80, y + 12, 26, WHITE)
leader(c, "CN", 260, 1160, 0.75, 1.3, "angry", arm=(1.5, 0.05), look=(1, 0)); leader(c, "GB", 860, 1160, 0.75, 1.3, "shout", arm=(1.5, 0.05), look=(1, 0), face=-1); leader(c, "RU", 1330, 1160, 0.75, 1.3, "angry", arm=(0.5, -1.2), arm2=(0.5, -1.2)); leader(c, "AF", 1750, 1160, 0.75, 1.3, "smug", arm=(0.3, -1.8), arm2=(0.3, -1.8))
for i, k in enumerate(["US", "CN", "RU", "TW", "GB", "FI", "KP", "UA"]): soldier(c, k, 120 + 150 * i, 1540, 0.62, 0.4 + i, gun=-0.4 if i % 2 else None, armF=0.9, elbF=0.8)
grandma(c, 1340, 1540, 0.62, 0.5); brother(c, 1480, 1540, 0.62, 0.5); kid(c, 1600, 1540, 0.62, 0.5); red(c, 1720, 1540, 0.62, 0.5); cat(c, 1840, 1540, 0.7, 0.5)
S.write_to_png("st/people.png")
