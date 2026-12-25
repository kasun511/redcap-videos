def rays(c, x, y, col, a, n=20, w=0.075, r=2300, ph=0.0): [poly(c, [(x, y), (x + math.cos(an - w) * r, y + math.sin(an - w) * r), (x + math.cos(an + w) * r, y + math.sin(an + w) * r)], col, a) for an in (ph + k * TAU / n for k in range(n))]


def plate(c, y0, y1, col, edge, tilt=-0.022, a=0.93):
    c.save(); c.translate(540, (y0 + y1) / 2); c.rotate(tilt); c.translate(-540, -(y0 + y1) / 2); rr(c, 14, y0 + 14, 1052, y1 - y0, 30, (0, 0, 0), 0.35); rr(c, 14, y0, 1052, y1 - y0, 30, col, a); rect(c, 34, y0, 1012, 13, edge); rect(c, 34, y1 - 13, 1012, 13, edge); c.restore()


def fitw(c, s, size, maxw):
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    while c.set_font_size(size) or c.text_extents(s).x_advance > maxw: size -= 2
    return size


def kick(c, s, y, col, size=50, maxw=880):
    size = fitw(c, s, size, maxw); c.set_font_size(size); w = c.text_extents(s).x_advance + 84; shadow_rr(c, 540 - w / 2, y - 48, w, 96, 34, col); txt(c, s, 540, y + 1, size, WHITE)


def bigarrow(c, pts, w=26, col=WHITE):
    (x0, y0), (x1, y1) = pts[-2], pts[-1]; an = math.atan2(y1 - y0, x1 - x0); hl = w * 3.1; tip = (x1 + math.cos(an) * hl * 0.75, y1 + math.sin(an) * hl * 0.75); hd = [tip, (x1 - math.cos(an - 0.95) * hl, y1 - math.sin(an - 0.95) * hl), (x1 - math.cos(an + 0.95) * hl, y1 - math.sin(an + 0.95) * hl)]
    scurve(c, pts, w + 20, INK); poly(c, hd, INK); line(c, hd + [hd[0]], 22, INK); scurve(c, pts, w, col); poly(c, hd, col)


def grade(c, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgba(p, *col, a) for p, col, a in stops]; c.new_path(); c.rectangle(0, y0, W, y1 - y0); c.set_source(g); c.fill()


