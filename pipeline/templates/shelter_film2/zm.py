# zm: 61.4 to 70.85. cold beans, a can opener that fails, scissors, a plaster, two can openers
from props import *
A, B = 61.40, 70.85; EXP = .55
def build(f0, f1):
    begin(f0, f1); desk(); dark(.05); lamp(2.1, DY, Z_CEIL - .05, 16); area((1.9, 6.9, -1.5), (3.4, 7.4, -2.5), 15); area((2.6, 8.6, -1.9), (3.3, 7.4, -2.4), 5, (.7, .82, 1.)); br = paint("brown", (.28, .09, .03), .5, 0, .12); x = XW - .42; Q = [(-.10, 0), (0, 0), (.10, 0), (-.05, 1), (.05, 1), (0, 2)]
    for i, (dy, z) in enumerate(Q): o = tin(x, DY + .16 + dy, ZT + z * .115, br); fall(o, 62.15 + i * .16, .5, 0, .006)
    # the opener on the wall: the can hangs crooked, slips and falls
    w = add(lambda b: [box(b, -.02, 0, -.03, .03, -.05, .05), box(b, -.10, -.02, -.008, .008, -.008, .012), cyl(b, (-.10, 0, -.004), (-.10, 0, .02), .016, 24), cyl(b, (-.085, .024, -.012), (-.085, .024, .014), .012, 20)], "wop", M.steel, .003, (WX, DY - .19, ZT + .30)); cr = add(lambda b: [box(b, -.006, .006, 0, .09, -.006, .006), cyl(b, (-.03, .085, 0), (.006, .085, 0), .011, 16)], "wcr", M.red, .003, (-.115, 0, .02), w)
    for f in frames(f0 / FPS, f1 / FPS): t = f / FPS; u = max(0, min(t, 65.7) - 64.5); key(cr, f, rot=(3.4 * u + (0 if t < 65.7 else .5 * math.sin((t - 65.7) * 14) * math.exp(-(t - 65.7) * 4)), 0, 0))
    c = tin(WX - .100, DY - .205, ZT + .185, br); base = Vector(c.location); T0 = 65.72; gd = ZT + .042; tf = math.sqrt(2 * (base.z - gd) / 9.8)
    key(c, F0[0], hide=True); key(c, int(63.95 * FPS), hide=False)
    for ch in c.children: key(ch, F0[0], hide=True); key(ch, int(63.95 * FPS), hide=False)
    for f in frames(63.95, f1 / FPS):
        t = f / FPS; v = ease((t - 63.95) / .40); p = base + Vector((-.55, 0, -.05)) * (1 - v); a = math.radians(13) * ease((t - 64.6) / 1.0) + .03 * math.sin(t * 24) * (64.6 < t < T0)
        if t > T0: u = t - T0; p = base + Vector((-.12 * min(u, tf) - .05 * ease((u - tf) / .5), -.10 * ease((u - tf) / .8), -4.9 * min(u, tf) ** 2)); a = math.radians(13) + (math.pi / 2 - math.radians(13)) * ease(u / tf); 
        key(c, f, loc=p, rot=(a, 0, 0 if t < T0 + tf else -1.2 * ease((t - T0 - tf) / .8)))
    e, H = scissors(); e.location = (x - .10, DY - .13, ZT + .165); e["dest"] = list(e.location)
    for f in frames(65.9, f1 / FPS):
        t = f / FPS; v = eo((t - 66.15) / .45); d = Vector(e["dest"]); dn = ease((t - 67.35) / .25); p = d + Vector((-.3, -.2, .6)) * (1 - v); key(e, f, loc=p.lerp(Vector((x - .13, DY - .02, ZT + .012)), dn), rot=(math.radians(200) * 1 + math.radians(0), math.radians(86) * dn, .15)); op = .30 * (.5 + .5 * math.cos((t - 66.60) * 14)) if 66.6 < t < 67.35 else .30 * (1 - ease((t - 67.35) / .2)) if t >= 66.6 else .30; [key(o, f, rot=(op * s, 0, 0)) for o, s in zip(H, (-1, 1))]
    for o in [q for k in H for q in [k] + list(k.children)]: key(o, F0[0], hide=True); key(o, int(66.1 * FPS), hide=False)
    pk = paint("skinp", (.66, .40, .25), .6, 0, .05); pl = add(lambda b: [box(b, -.013, .013, -.045, .045, 0, .004), box(b, -.0135, .0135, -.014, .014, .003, .006)], "plaster", pk, .002, (x - .16, DY - .24, ZT + .002)); pl.rotation_euler = (0, 0, .5); add(lambda b: [cyl(b, (.007 * i, .008 * j, .005), (.007 * i, .008 * j, .0066), .0011, 8) for i in (-1, 0, 1) for j in (-1, 0, 1)], "hol", plain("hol", (.3, .16, .1), .8), 0, par=pl); fall(pl, 67.95, .45, 3., .0)
    bx = add(lambda b: box(b, -.05, .05, -.09, .09, 0, .12), "aidb", M.white, .010, (XW - .17, DY - .53, ZT)); add(lambda b: [box(b, -.0515, -.049, -.014, .014, .025, .095), box(b, -.0516, -.049, -.035, .035, .046, .074)], "acr", paint("gcross", (.02, .30, .07), .5, 0, .1), .001, par=bx); put(bx, 67.75, (0, 0, .5), .4)
    for i, (dy, t) in enumerate(((.045, 69.05), (-.045, 69.35))): o = opener(); o.scale = (1.35,) * 3; o.location = (x - .20, DY + .02 + dy * 1.5, ZT + .006); o["dest"] = list(o.location); fall(o, t, .55, 0, .012)
    cuts([(61.4, [(61.4, (2.25, 7.92, -2.12), (3.2, 7.52, -2.36), 28), (63.7, (2.35, 7.72, -2.16), (3.2, 7.50, -2.36), 29)]), (63.9, [(63.9, (2.62, 7.02, -2.12), (3.55, 7.20, -2.29), 26), (65.7, (2.72, 7.02, -2.16), (3.55, 7.19, -2.31), 27), (66.2, (2.55, 7.05, -2.13), (3.40, 7.22, -2.42), 26), (68.4, (2.42, 7.05, -2.10), (3.25, 7.24, -2.44), 26), (69.1, (2.22, 7.27, -2.10), (3.15, 7.40, -2.40), 25), (70.85, (2.32, 7.29, -2.14), (3.15, 7.41, -2.40), 26)])], f0, f1); linear()
PTS = dict(a=(XW - .62, DY + .02, ZT + .27))
