# engine.py : every part of the engine. crank axis = X, cylinder = +Y, crank centre at the origin
from g3 import *
import random
RC, RL, RB, ROOF = .5, 1.55, .5, 2.52          # crank radius, rod, bore, roof height
CR = .38                                       # piston pin to crown
def pin_y(th): return RC * math.cos(th) + math.sqrt(RL * RL - (RC * math.sin(th)) ** 2)
def crown(th): return pin_y(th) + CR
ORDER = {0: 0.0, 2: math.pi, 3: 2 * math.pi, 1: 3 * math.pi}   # firing 1-3-4-2 : angle at which each cylinder fires
XS4 = [-1.95, -.65, .65, 1.95]; THROW = [0, math.pi, math.pi, 0]
FIRE_AT = [0.0, 3 * math.pi, math.pi, 2 * math.pi]          # crank angle (0..4pi) of the bang in cylinder 0..3
def fluid(x0, x1, y0, y1, z, d): return box(x1 - x0, y1 - y0, d).t((x0 + x1) / 2, (y0 + y1) / 2, z - d / 2)
def egg(r, lift, n=40):  # cam lobe, nose at +y
    p = []; rn = .10; c = r + lift - rn; b = math.acos((r - rn) / c)
    for q in np.linspace(b, TAU - b, n): p.append((r * math.sin(q), r * math.cos(q)))
    for q in np.linspace(-b, b, 14): p.append((rn * math.sin(q), c + rn * math.cos(q)))
    return p
def lobe_lift(a, w=1.05, lift=.24):  # a = angle from the nose, smooth bump
    a = (a + math.pi) % TAU - math.pi; return lift * (math.cos(a / w * math.pi / 2) ** 2 if abs(a) < w else 0.0)
class Engine:
    def __init__(s):
        U = lambda g, c=32: up(g, c); s.U = U
        # ---- kitchen pot and lid (stage one)
        potp = [(0, 0), (.52, 0), (.57, .05), (.57, 1.50), (.60, 1.55), (.50, 1.55), (.50, .07), (0, .07)]
        s.pot = U(lathe(potp, 56, loop=False).mt("enamel")); 
        s.potU = U(cut(lathe([(r_, ROOF - y_) for r_, y_ in potp], 56, math.radians(98), math.radians(312), loop=True), 'enamel', 'cut')); s.potcut = None
        h = lambda sx: sweep(round_path([(sx * .55, 1.28, -.17), (sx * .80, 1.28, -.17), (sx * .80, 1.28, .17), (sx * .55, 1.28, .17)], .12), .05, 10); s.potrim = U(torus(.585, .03, 56, 8).mt("white").t(0, 1.55, 0)); s.poth = U((h(1) + h(-1)).mt("enamelw"))
        s.lid = U(lathe([(0, .0), (.56, .0), (.60, .03), (.57, .07), (.36, .14), (0, .17)], 48).mt("enamel") + lathe([(0, .15), (.07, .16), (.06, .24), (.13, .27), (.14, .33), (.08, .38), (0, .39)], 22).mt("enamelw"), 28)
        # ---- piston with three rings, rod
        g = [(0, -.30), (.42, -.30), (.42, -.33), (.485, -.33), (.485, .10)]
        for y in (.10, .19, .28): g += [(.455, y), (.455, y + .045), (.485, y + .045)] if y < .27 else [(.455, y), (.455, y + .03), (.485, y + .03)]
        g += [(.485, CR - .02), (.465, CR), (0, CR)]; s.piston = U(lathe(g, 56).mt("alu")); rn = None
        for y in (.10, .19, .28): rn = tube(.45, .497, .036, 48).mt("dark").t(0, y + .003, 0) + rn
        s.rings = U(rn); s.wrist = U(cyl(.11, .5, .01, 20).rz(math.pi / 2).t(.25, 0, 0).mt("steel"))
        ro = None; a = lambda R, x0, x1: [(R * math.cos(q), R * math.sin(q)) for q in np.linspace(x0, x1, 18)]
        prof = [(x, y) for x, y in a(.25, math.pi * .68, math.pi * 2.32)] + [(.095, .32), (.075, RL - .24)] + [(x, y + RL) for x, y in a(.165, -math.pi * .30, math.pi * 1.30)] + [(-.075, RL - .24), (-.095, .32)]
        s.rod = U((extrude(prof, .20, .02).mt("steel") + extrude([(-.045, .36), (.045, .36), (.036, RL - .26), (-.036, RL - .26)], .21).mt("dark") + (box(.12, .10, .24, .02, 1).t(-.20, -.08, 0) + box(.12, .10, .24, .02, 1).t(.20, -.08, 0)).mt("dark")).ry(math.pi / 2))
        # ---- bent bar (one throw) and the long one with four
        R = .125; one = [(-1.45, 0, 0), (-.36, 0, 0), (-.36, RC, 0), (.36, RC, 0), (.36, 0, 0), (1.55, 0, 0)]; s.crank1 = U(sweep(round_path(one, .15, 7), R, 18).mt("iron"), 40)
        p = [(-3.55, 0, 0)]
        for x, th in zip(XS4, THROW): k = RC * (1 if th == 0 else -1); p += [(x - .31, 0, 0), (x - .31, k, 0), (x + .31, k, 0), (x + .31, 0, 0)]
        s.crank4 = U(sweep(round_path(p + [(3.35, 0, 0)], .15, 6), R, 18).mt("iron"), 40)
        # ---- heavy wheel
        rim = lathe([(.80, -.19), (1.08, -.19), (1.12, -.15), (1.12, .15), (1.08, .19), (.80, .19), (.77, .14), (.77, -.14)], 64, loop=True).mt("iron"); hub = cyl(.24, .44, .03, 28).t(0, -.22, 0).mt("iron"); sp = None
        for i in range(5): sp = box(.58, .16, .17, .03, 1).t(.50, 0, 0).ry(i * TAU / 5).mt("iron") + sp
        s.fly = U((rim + hub + sp).rz(math.pi / 2)); s.flymark = U((box(.30, .395, .20, .02, 1).t(.95, 0, 0).mt("yellow")).rz(math.pi / 2)); ge = None
        for i in range(48): ge = box(.09, .16, .07).t(1.14, 0, 0).ry(i * TAU / 48).mt("steel") + ge
        s.ringgear = U(ge.rz(math.pi / 2).t(.08, 0, 0)); s.nut = U(cyl(.17, .12, .02, 6).rz(math.pi / 2).mt("gold"))
        # ---- stand: wooden goat table and iron frame
        T_ = box(3.0, .24, 2.1, .03, 1).mt("wood"); s.ttop = U(T_.t(0, -.12, 0)); s.tleg = U(box(.26, 2.0, .26, .03, 1).t(0, -1.0, 0).mt("woodd")); s.tbar = U(box(2.3, .18, .14, .02, 1).mt("woodd")); s.hoof = U(box(.34, .22, .34, .05, 1).t(0, .08, 0).mt("rubber"))
        def post(x): return (extrude([(-.42, -1.22), (.42, -1.22), (.42, -1.10), (.20, -.10), (.20, .06)] + [(.21 * math.cos(q), .21 * math.sin(q)) for q in np.linspace(.3, math.pi - .3, 9)] + [(-.20, .06), (-.20, -.10), (-.42, -1.10)], .20, .02).ry(math.pi / 2).mt("teal") + tube(.13, .19, .26, 24).rz(math.pi / 2).t(.13, 0, 0).mt("gold")).t(x, 0, 0)
        s.posts = U(post(-.80) + post(.80)); s.col = U((box(1.9, .12, 1.5, .03, 1).t(0, -1.19, -.10) + box(.44, 3.5, .26, .04, 1).t(0, .56, -.90) + box(.9, .16, .40, .03, 1).t(0, 1.12, -.72) + box(.9, .16, .40, .03, 1).t(0, 2.22, -.72)).mt("teal"))
        s.clamp = U((tube(.60, .70, .16, 48, math.radians(100), math.radians(310)).t(0, 1.04, 0) + tube(.60, .70, .16, 48, math.radians(100), math.radians(310)).t(0, 2.14, 0)).mt("teal"))
        # ---- steel cylinder with a window, head with two doors
        cy = [(.50, .95), (.76, .95), (.76, 1.06), (.64, 1.08), (.64, 2.40), (.76, 2.42), (.76, 2.52), (.50, 2.52)]; s.sleeve = U(cut(lathe(cy, 60, math.radians(78), math.radians(300), loop=True), "steel", "cut"))
        s.head = U(s.headg(.88)); s.headc = U(s.headg(.65)); s.headback = None
        v = lathe([(0, 0), (.185, 0), (.19, .035), (.12, .075), (.055, .16), (.038, .26), (.038, 1.14), (.055, 1.15), (.055, 1.20), (0, 1.20)], 28); s.valI = U(v.mt("blue")); s.valE = U(v.mt("red")); s.ret = U(lathe([(0, 0), (.13, 0), (.16, .04), (.16, .08), (0, .08)], 24).mt("gold"))
        s.spr = Dyn(50); s.plug = U(cyl(.055, .12, n=14).t(0, -.05, 0).mt("steel") + cyl(.09, .26, .01, 6).t(0, .07, 0).mt("steel") + lathe([(0, .33), (.065, .33), (.06, .42), (.07, .46), (.055, .50), (.065, .54), (.05, .70), (0, .72)], 18).mt("white") + cyl(.035, .10, .01, 10).t(0, .70, 0).mt("gold") + sweep([(.05, -.05, 0), (.05, -.11, 0), (.0, -.11, 0)], .014, 6).mt("steel"))
        s.lobeI = U(extrude(egg(.14, .24), .20, .015).ry(math.pi / 2).mt("gold")); s.shaft1 = U(cyl(.085, 2.35, .01, 22).rz(math.pi / 2).t(1.28, 0, 0).mt("gold")); s.shaft4 = U(cyl(.085, 6.2, .01, 22).rz(math.pi / 2).t(3.35, 0, 0).mt("gold")); s.cambr = U(box(.14, .92, .30, .02, 1).t(0, -.36, -.12).mt("teal") + tube(.09, .16, .16, 20).rz(math.pi / 2).t(.08, 0, 0).mt("teal"))
        s.spk1 = U((extrude(gearpoly(14, .235, .05), .10).ry(math.pi / 2)).mt("steel") + cyl(.10, .16, .01, 16).rz(math.pi / 2).t(.08, 0, 0).mt("dark")); s.spk2 = U((extrude(gearpoly(28, .435, .05), .10).ry(math.pi / 2)).mt("steel") + cyl(.12, .16, .01, 16).rz(math.pi / 2).t(.08, 0, 0).mt("dark"))
        s.link = U((extrude([(.045 * math.cos(q) , (.075 if math.sin(q) > 0 else -.075) + .045 * math.sin(q)) for q in np.linspace(0, TAU, 14, endpoint=False)], .16, .01).ry(math.pi / 2)).mt("dark")); s.link2 = U((extrude([(.04 * math.cos(q) , (.075 if math.sin(q) > 0 else -.075) + .04 * math.sin(q)) for q in np.linspace(0, TAU, 14, endpoint=False)], .10, .01).ry(math.pi / 2)).mt("steel")); s.spkmark = U(box(.03, .16, .07).t(.055, .26, 0).mt("yellow"))
        # ports: pipes
        s.pipeI = U(sweep(round_path([(-.84, 3.02, 0), (-1.25, 3.02, 0), (-1.45, 3.35, -.1), (-1.45, 3.75, -.1)], .25, 8), .15, 18, capr=False).mt("blue") + lathe([(0, 0), (.42, 0), (.46, .05), (.46, .30), (.42, .35), (0, .35)], 32).t(-1.45, 3.74, -.1).mt("white") + torus(.46, .03, 32, 6).t(-1.45, 3.92, -.1).mt("blue"))
        s.pipeE = U(sweep(round_path([(.84, 3.02, 0), (1.22, 3.02, 0), (1.42, 2.6, -.3), (1.42, 1.6, -.9), (1.6, 1.5, -1.6)], .3, 8), .15, 18, capr=False).mt("rust"))
        s.fourth()
    def headg(s, w):  # cut in half at z=0: left piece, middle, right, with the two channels between them
        y0, y1, zb = ROOF, 3.34, -.86; vx = .235; r = .165
        def arc(cx, cy, R, a, b, n=9): return [(cx + R * math.cos(q), cy + R * math.sin(q)) for q in np.linspace(a, b, n)]
        L = [(-w, y0), (-vx - r - .04, y0), (-vx - r + .02, y0 + .10)] + arc(-vx - r - .10, y0 + .15, .13, 0, math.pi / 2, 6) + [(-w, y0 + .30)]
        up_ = [(-w, y0 + .62)] + arc(-vx - .13, y0 + .30, .32, math.pi / 2, .06, 9)
        M_ = up_ + [(-vx + r - .02, y0 + .10), (-vx + r + .04, y0)]; M_ = M_ + [(-x, y) for x, y in M_[::-1]] + [(w, y1), (-w, y1)]
        mk = lambda p: extrude(p, -zb).t(0, 0, zb / 2); g = mk(L) + mk([(-x, y) for x, y in L[::-1]]) + mk(M_); n = np.cross(g.v[g.f[:, 1]] - g.v[g.f[:, 0]], g.v[g.f[:, 2]] - g.v[g.f[:, 0]]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12; zc = g.v[g.f].mean(1)[:, 2]
        g = G(g.v, g.f, np.where((n[:, 2] > .9) & (zc > -.01), MI["cut"], MI["cast"])); bk = box(2 * w - .02, y1 - y0 - .06, .30).t(0, (y0 + y1) / 2, -.60).mt("cutin"); return g + bk
    def fourth(s):
        U = s.U; W4 = 2.75; zb = -.95; g = None; y0, y1 = .95, ROOF; ro, gap = .57, .08
        for x in XS4: g = cut(lathe([(.50, y0), (ro, y0), (ro, y1), (.50, y1)], 48, math.radians(90), math.radians(270), loop=True), "steel", "cut").t(x, 0, 0) + g
        s.sleeve4 = U(g); f = box(5.5, .14, -zb).mt("cast").t(0, y0 + .02, zb / 2); 
        def plate(x0, x1, ya, yb): b = box(x1 - x0, yb - ya, -zb - .005).t((x0 + x1) / 2, (ya + yb) / 2, zb / 2 - .002); n = np.cross(b.v[b.f[:, 1]] - b.v[b.f[:, 0]], b.v[b.f[:, 2]] - b.v[b.f[:, 0]]); return G(b.v, b.f, np.where(n[:, 2] > 1e-6, MI["cut"], MI["cast"]))
        b = plate(-W4, -W4 + .13, y0, y1) + plate(W4 - .13, W4, y0, y1) + box(5.5, y1 - y0, .10).t(0, (y0 + y1) / 2, zb + .05).mt("cast")
        for i in range(5): xa = -W4 + .13 if i == 0 else XS4[i - 1] + ro; xb = W4 - .13 if i == 4 else XS4[i] - ro; b = b + plate(xa, xb, y0, y0 + .15) + plate(xa, xb, y1 - .12, y1)
        s.block4 = U(b); s.jackx = [(-W4 + .13 if i == 0 else XS4[i - 1] + ro, W4 - .13 if i == 4 else XS4[i] - ro) for i in range(5)]
        s.jback = U(box(5.2, y1 - y0 - .2, .05).t(0, (y0 + y1) / 2, zb + .12).mt("cutin"))
        # lower case (back half) with bearing walls, oil pan
        c = plate(-W4, -W4 + .13, -.98, y0) + plate(W4 - .13, W4, -.98, y0) + box(5.5, 1.95, .10).t(0, -.02, zb + .05).mt("cast")
        for x in (-1.30, 0, 1.30): c = c + box(.12, .95, .72, .02, 1).mt("cast").t(x, .52, -.56) + box(.20, .34, .30, .03, 1).mt("teal").t(x, .02, -.24)
        s.case4 = U(c); p = plate(-W4, -W4 + .10, -1.62, -.98) + plate(W4 - .10, W4, -1.62, -.98) + plate(-W4 + .1, W4 - .1, -1.62, -1.52) + box(5.5, .64, .08).t(0, -1.30, zb + .04).mt("dark"); s.pan4 = U(p); s.oilp = U(box(5.28, .40, .84).t(0, -1.32, -.48).mt("oil"))
        # closing halves and the finished clothes
        def shell(w, h, d, b): return box(w, h, d, b, 3)
        cb = box(5.5, 3.50, .22, .05, 1).t(0, .77, .84).mt("cast")
        for x in XS4: cb = cb + cyl(.30, .10, .02, 26).rx(math.pi / 2).t(x, 1.78, .93).mt("gold")
        for x in np.linspace(-2.6, 2.6, 7): cb = cb + box(.10, 2.3, .12, .03, 1).t(x, 1.2, .97).mt("cast")
        cb = cb + box(5.5, .14, .34, .03, 1).t(0, .0, .90).mt("cast") + (box(.12, 3.50, .94).t(-2.69, .77, .42) + box(.12, 3.50, .94).t(2.69, .77, .42)).mt("cast"); s.front4 = U(cb)
        s.headf = U((box(5.6, .82, .90, .05, 2).t(0, 2.93, .46)).mt("alu") + (box(5.6, .06, 1.9, .01, 1).t(0, 2.52, 0)).mt("dark")); s.panf = U(hull([(x * 2.75, -.98, z) for x in (-1, 1) for z in (-.95, .95)] + [(x * 2.55, -1.66, z) for x in (-1, 1) for z in (-.7, .7)] + [(x * 2.75, -1.12, z) for x in (-1, 1) for z in (-.95, .95)]).mt("dark"))
        vc = box(5.5, .92, 1.45, .28, 4).t(0, 3.86, -.05).mt("red")
        for z in (-.36, -.12, .12, .36): vc = vc + box(4.4, .07, .10, .03, 1).t(-.2, 4.34, z - .05).mt("white")
        vc = vc + cyl(.22, .22, .03, 24).t(2.25, 4.28, -.05).mt("yellow") + box(5.6, .10, 1.55, .02, 1).t(0, 3.42, -.05).mt("dark"); s.vcover = U(vc)
        ex = None
        for x in XS4: ex = sweep(round_path([(x, 2.98, .80), (x, 2.98, 1.18), (x * .55, 2.35, 1.42), (x * .18 + .1, 1.60, 1.40)], .35, 8), .17, 16).mt("rust") + box(.52, .46, .10, .04, 1).t(x, 2.98, .93).mt("rust") + ex
        s.exman = U(ex + sweep(round_path([(.1, 1.75, 1.40), (.1, .9, 1.40), (-.6, .2, 1.45), (-1.7, .1, 1.45)], .4, 8), .24, 18).mt("rust"))
        inn = None
        for x in XS4: inn = sweep(round_path([(x, 3.0, -.85), (x, 3.1, -1.5), (x * .8, 4.1, -1.7), (x * .6, 4.6, -1.2)], .4, 8), .17, 14).mt("alu") + inn
        s.inman = U(inn + sweep([(-1.5, 4.7, -1.2), (1.5, 4.7, -1.2)], .27, 18).mt("alu")); s.filter = U(lathe([(0, 0), (.80, 0), (.86, .06), (.86, .34), (.80, .42), (.2, .46), (0, .46)], 44).mt("yellow") + tube(.845, .885, .22, 44).t(0, .10, 0).mt("white") + cyl(.10, .14, .02, 6).t(0, .44, 0).mt("dark"))
        # radiator and fan, hoses, starter, key, spark leads, pulleys
        r = box(.34, 2.7, 2.3, .03, 1).mt("dark")
        for y in np.linspace(-1.15, 1.15, 13): r = r + box(.38, .05, 2.15).t(0, y, 0).mt("steel")
        r = r + box(.48, .36, 2.5, .10, 2).t(0, 1.45, 0).mt("dark") + box(.48, .36, 2.5, .10, 2).t(0, -1.45, 0).mt("dark") + cyl(.20, .16, .03, 20).t(0, 1.62, .7).mt("gold"); s.rad = U(r)
        fb = cyl(.22, .26, .04, 22).rz(math.pi / 2).t(.13, 0, 0).mt("yellow")
        for i in range(6): fb = fb + (box(.05, .92, .42, .015, 1).x(RY(.45)).t(0, .60, 0)).x(RX(i * TAU / 6)).mt("yellow")
        s.fan = U(fb); s.hoseT = U(sweep(round_path([(2.60, 3.05, -.2), (3.3, 3.15, -.2), (3.9, 2.75, .2), (4.55, 2.65, .2)], .4, 9), .17, 16).mt("rubber") + (torus(.18, .035, 20, 6).rz(math.pi / 2).t(2.85, 3.08, -.2) + torus(.18, .035, 20, 6).rz(math.pi / 2).t(4.4, 2.66, .2)).mt("gold")); s.hoseB = U(sweep(round_path([(2.60, 1.15, -.4), (3.4, 1.0, -.5), (3.9, .1, -.5), (4.55, .0, -.5)], .4, 9), .17, 16).mt("rubber"))
        st = cyl(.36, 1.05, .05, 30).rz(math.pi / 2).mt("yellow") + cyl(.37, .10, .01, 30).rz(math.pi / 2).t(-.1, 0, 0).mt("dark") + cyl(.37, .10, .01, 30).rz(math.pi / 2).t(-.85, 0, 0).mt("dark") + cyl(.17, .62, .04, 20).rz(math.pi / 2).t(-.18, .46, 0).mt("copper") + cyl(.10, .28, .01, 14).rz(math.pi / 2).t(-1.0, 0, 0).mt("steel"); s.starter = U(st); s.pinion = U(extrude(gearpoly(10, .235, .07), .22, .01).ry(math.pi / 2).mt("gold"))
        ky = extrude([(.32 * math.cos(q), .32 * math.sin(q) * .86) for q in np.linspace(.35, TAU - .35, 26)] + [(.42, -.09), (1.28, -.09), (1.34, 0), (1.28, .09), (1.12, .09), (1.08, .02), (1.0, .02), (.96, .09), (.86, .09), (.82, .02), (.74, .02), (.70, .09), (.42, .09)], .07, .012); s.key = U(ky.mt("steel") + extrude([(.40 * math.cos(q) - .03, .40 * math.sin(q) * .9) for q in np.linspace(0, TAU, 28, endpoint=False)], .15, .03).mt("rubber") + tube(.0001, .08, .17, 16).rx(math.pi / 2).t(-.27, 0, .085).mt("steel")); s.lock = U(lathe([(0, 0), (.40, 0), (.44, .04), (.44, .10), (.30, .14), (0, .14)], 36).rx(math.pi / 2).mt("chrome") + box(.05, .34, .03).t(0, 0, .14).mt("dark"))
        le = None
        for i, x in enumerate(XS4): le = sweep(round_path([(x, 3.35, .62), (x, 3.75, .95), (x * .7 - .3, 4.25, 1.0), (-2.2 + i * .12, 4.5, .62 - i * .1), (-2.95, 4.05, .35 - i * .18)], .3, 6), .05, 8).mt("rubber") + cyl(.10, .30, .02, 12).rx(.5).t(x, 3.28, .56).mt("rubber") + le
        s.leads = U(le + box(.36, .66, .9, .05, 1).t(-3.02, 3.8, .1).mt("dark")); s.pul = U(lathe([(0, -.08), (.34, -.08), (.27, 0), (.34, .08), (.14, .12), (0, .12)], 30).rz(math.pi / 2).mt("steel")); s.dip = U(sweep(round_path([(-2.1, .6, 1.1), (-2.1, 3.0, 1.25), (-2.1, 3.3, 1.4)], .2, 5), .035, 7).mt("steel") + torus(.12, .035, 18, 6).rx(math.pi / 2).t(-2.1, 3.45, 1.42).mt("yellow"))
        s.handle = U(sweep(round_path([(0, 0, 0), (.55, 0, 0), (.55, .85, 0), (1.25, .85, 0)], .10, 5), .07, 12).mt("steel") + cyl(.12, .52, .04, 16).rz(-math.pi / 2).t(.75, .85, 0).mt("red"))
        s.drop = U(lathe([(.0, -.10), (.06, -.085), (.095, -.03), (.09, .03), (.05, .10), (.0, .20)], 16)); s.ball = [U(ico(2)), U(ico(3))]; s.bubble = s.ball[0]
        ah = lambda: None; s.starm = U(extrude([((.5 if i % 2 == 0 else .2) * math.cos(i * math.pi / 5), (.5 if i % 2 == 0 else .2) * math.sin(i * math.pi / 5)) for i in range(10)], .14, .03).mt("spark"))
    # ------------------------------------------------------------ drawing
    def chain(s, S, M, x, y2, th, r1=.20, r2=.40, k=1.0, n=66):
        """chain around the small wheel at 0 and the big one at y2, moves with the crank"""
        d = y2; b = math.asin((r2 - r1) / d); L1 = math.sqrt(d * d - (r2 - r1) ** 2); a1 = math.pi - 2 * b; a2 = math.pi + 2 * b; tot = 2 * L1 + r1 * a1 + r2 * a2; off = th * r1
        for i in range(n):
            q = ((i / n) * tot * 1.0 + off) % tot
            if q < L1: f = q / L1; y0, z0 = r1 * math.sin(-b), r1 * math.cos(b); y1, z1 = d + r2 * math.sin(-b), r2 * math.cos(b); y, z, a = y0 + (y1 - y0) * f, z0 + (z1 - z0) * f, math.atan2(z1 - z0, y1 - y0)
            elif q < L1 + r2 * a2: p = -b + (q - L1) / r2; y, z, a = d + r2 * math.sin(p), r2 * math.cos(p), -p
            elif q < 2 * L1 + r2 * a2: f = (q - L1 - r2 * a2) / L1; y1, z1 = r1 * math.sin(-b), -r1 * math.cos(b); y0, z0 = d + r2 * math.sin(-b), -r2 * math.cos(b); y, z, a = y0 + (y1 - y0) * f, z0 + (z1 - z0) * f, math.atan2(z1 - z0, y1 - y0)
            else: p = math.pi + b + (q - 2 * L1 - r2 * a2) / r1; y, z, a = r1 * math.sin(p), r1 * math.cos(p), -p
            S.add(s.link if i % 2 else s.link2, M @ T(x, y, z) @ RX(a), obj=900 + i % 2)
    def valve(s, S, M, x, lift, kind, z=0.0, sprk=True, dy=0.0):
        S.add(s.valI if kind == "I" else s.valE, M @ T(x, ROOF - .01 - lift + dy, z), obj=700 + (kind == "I")); yt = ROOF + 1.10 - lift + dy
        if sprk: S.add(s.ret, M @ T(x, yt, z), obj=702); h = max(.12, yt - 3.34); S.add(s.sprm(h), M @ T(x, 3.34, z) @ g3S(1, h, 1), obj=703)
    def sprm(s, h):
        if not hasattr(s, "_sp"): s._sp = up(spring(.115, .022, 4.2, 1.0, 7, 12).mt("steel"), 60)
        return s._sp
    def ventil(s, th4, fire=0.0):
        """lifts (intake, exhaust) for a cylinder; th4 = crank angle since its bang, 0..4pi"""
        a = (th4 % (4 * math.pi)) / 2; return lobe_lift(a - 1.25 * math.pi, 0.92), lobe_lift(a - .75 * math.pi, .92)   # exhaust open around 270 deg of crank, intake around 450 deg
    def lobes(s, S, M, x, camy, a0):
        """a0 = cam angle since the bang; nose points down when a0 hits the opening angle"""
        S.add(s.lobeI, M @ T(x - .235, camy, 0) @ RX(a0 - 1.25 * math.pi + math.pi), obj=710); S.add(s.lobeI, M @ T(x + .235, camy, 0) @ RX(a0 - .75 * math.pi + math.pi), obj=711)
def g3S(*a): return np.diag([*(a if len(a) == 3 else (a[0],) * 3), 1.0])
