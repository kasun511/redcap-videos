import props; globals().update({k: v for k, v in vars(props).items() if not k.startswith("__")})
S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2000, 1700); c = cairo.Context(S); c.set_source_rgb(0.42, 0.56, 0.70); c.paint(); t = 1.3
warship(c, 300, 230, 0.6, t, "US", 1, "62"); warship(c, 860, 230, 0.6, t, "CN", -1, "173"); warship(c, 1420, 230, 0.6, t, "CN", 1, "2901", coast=True); jet(c, 1820, 80, 0.7, t, 1, -0.1); jet(c, 1820, 190, 0.7, t, -1, 0, stealth=True)
carrier(c, 440, 560, 0.6, t, "US", launch=0.5); sub(c, 1240, 470, 0.6, t, k="RU"); bomber(c, 1740, 420, 0.6, t)
launcher(c, 300, 860, 0.62, t, "US", up_=0.6); launcher(c, 860, 860, 0.62, t, "CN", up_=0.0, big_=True); tank(c, 1360, 860, 0.62, t, "RU"); tank(c, 1780, 860, 0.62, t, "PL", -1, fire_=0.8)
quad(c, 160, 1000, 0.8, t); quad(c, 460, 1000, 0.8, t, ai=1, bomb=True); satellite(c, 860, 1010, 0.6, t); hyper(c, 1360, 1000, 0.7, 0, t); missile(c, 1760, 1000, 0.8, -0.3, t, trail=5)
mushroom(c, 260, 1660, 0.75, 1, t, 1); mushroom(c, 700, 1660, 0.6, 0.8, t, 0.1); radar(c, 1060, 1360, 150, t, [(0.4, -0.3, 1)]); button(c, 1060, 1610, 0.9, 0.0, 0.5); bighand(c, 1060, 1590, 0.6)
bird(c, 1420, 1240, 0.9, 0.2); bird(c, 1700, 1240, 0.9, 0.2, fly=0, cap=True, tp=True); bird(c, 1880, 1240, 0.7, 0.2, fly=0, wing=1); console(c, 1560, 1640, 400, 200, t); screen(c, 1560, 1380, 300, 150); qmark(c, 1880, 1450, 1, t); roll_(c, 1880, 1600, 0.8)
S.write_to_png("st/props.png")
