# world.py : materials, the garage, the street outside
from g3 import *
import g3, random
import texs
BG = (.33, .24, .24)   # softer ink for the background
def setup(w=1080, h=1920, ss=2, sm=2048):
    g3.init(w, h, ss, sm); t = texs.all_tex(); X = {k: tex(k, v) for k, v in t.items()}; W1 = (1, 1, 1)
    # background (thin brown ink)
    mat("b_wall", W1, tex=X["wall"], tscale=.16, line=1, lcol=BG, shade=.95); mat("b_mint", W1, tex=X["mint"], tscale=.22, line=1, lcol=BG); mat("b_wood", W1, tex=X["wood"], tscale=.30, line=1, lcol=BG); mat("b_floor", W1, tex=X["floor"], tscale=.13, line=1, lcol=BG, wob=.0)
    mat("b_brick", W1, tex=X["brick"], tscale=.25, line=1, lcol=BG); mat("b_beam", (.78, .60, .46), tex=X["wood"], tscale=.5, line=1, lcol=BG); mat("b_grass", W1, tex=X["grass"], tscale=.20, line=1, lcol=(.22, .36, .18)); mat("b_road", W1, tex=X["road"], tscale=.15, line=1, lcol=BG); mat("b_path", (.98, .95, .92), tex=X["floor"], tscale=.2, line=1, lcol=BG)
    for n, c in dict(b_red=(.80, .25, .21), b_dark=(.26, .25, .30), b_grey=(.60, .62, .66), b_white=(.95, .94, .90), b_blue=(.28, .48, .72), b_yel=(.95, .75, .28), b_green=(.36, .62, .40), b_org=(.93, .52, .22), b_tyre=(.22, .21, .25), b_teal=(.25, .58, .58), b_pink=(.90, .55, .52), b_brown=(.50, .33, .24), b_cream=(.96, .88, .72)).items(): mat(n, c, line=1, lcol=BG, spec=.0, rim=0)
    mat("rooft", (1.0, .50, .40), tex=X["wood"], tscale=.22, line=1, lcol=BG); mat("b_steel", (.72, .74, .78), kind=1, gloss=.5, line=1, lcol=BG); mat("b_glass", (.72, .90, .98), kind=2, line=1, lcol=BG); mat("b_lamp", (1.0, .95, .72), kind=2, line=1, lcol=BG)
    mat("leaf", (.36, .62, .28), line=1, lcol=(.18, .32, .16)); mat("leaf2", (.47, .72, .34), line=1, lcol=(.18, .32, .16)); mat("bark", (.52, .36, .26), line=1, lcol=BG); mat("cloud", (1, 1, 1), kind=2, line=0, rim=.0); mat("line_w", (.95, .93, .86), line=0, cast=0)
    # engine
    mat("steel", (.76, .79, .84), kind=1, tex=X["metal"], tscale=.6, spec=.965, gloss=.72); mat("alu", (.88, .89, .92), kind=1, tex=X["metal"], tscale=.7, spec=.95, gloss=.5); mat("iron", (.44, .47, .55), kind=1, tex=X["cast"], tscale=.8, spec=.96, gloss=.45, wob=.06); mat("cast", (.70, .72, .77), tex=X["cast"], tscale=.6, spec=.965, wob=.05); mat("dark", (.24, .24, .30), spec=.93); mat("cut", (.96, .43, .20), tex=X["metal"], tscale=.7); mat("cutin", (.30, .24, .28), line=2)
    mat("gold", (.96, .74, .28), kind=1, spec=.95, gloss=.55); mat("copper", (.86, .50, .32), kind=1, spec=.95, gloss=.5); mat("blue", (.22, .50, .84), spec=.94, rim=.3); mat("red", (.88, .22, .18), spec=.95, rim=.2); mat("rust", (.66, .40, .32), tex=X["cast"], tscale=.7, wob=.08); mat("white", (.96, .95, .93), spec=.95); mat("yellow", (.98, .78, .20), spec=.95); mat("green", (.32, .66, .42), spec=.95); mat("teal", (.16, .62, .64), spec=.95, rim=.3); mat("orange", (.96, .52, .16), spec=.95); mat("rubber", (.20, .19, .24), spec=.90)
    mat("wood", W1, tex=X["bench"], tscale=.42, wob=.05); mat("woodd", (.80, .72, .66), tex=X["wood"], tscale=.6, wob=.05); mat("enamel", (.30, .52, .78), spec=.93, rim=.4); mat("enamelw", (.97, .95, .90), spec=.94); mat("water", (.30, .68, .95), kind=2, rim=.35, lcol=(.08, .25, .50)); mat("oil", (.98, .70, .12), kind=2, rim=.45, lcol=(.45, .24, .04)); mat("petrol", (.95, .78, .30), kind=2, rim=.4, lcol=(.45, .28, .05))
    # effects
    mat("fire", W1, kind=3, line=2, lcol=(.36, .08, .06), cast=0, recv=0); mat("smoke", (.52, .50, .54), line=2, lcol=(.22, .20, .24), cast=0, recv=0, shade=1.05); mat("smokew", (.93, .93, .95), line=2, lcol=(.45, .45, .52), cast=0, recv=0, shade=1.1); mat("spark", (1, .92, .45), kind=2, line=1, lcol=(.85, .38, .08), cast=0); mat("arrowb", (.25, .62, .98), kind=2, line=2, rim=.2, lcol=(.05, .16, .36), cast=0); mat("arrowr", (.98, .42, .25), kind=2, line=2, rim=.2, lcol=(.36, .08, .05), cast=0); mat("arrowy", (1.0, .82, .18), kind=2, line=2, rim=.2, lcol=(.36, .20, .02), cast=0); mat("arrowg", (.62, .60, .64), kind=2, line=2, rim=.2, lcol=(.2, .18, .2), cast=0); mat("glass", (.80, .93, 1.0), kind=2, line=1, alpha=.22, cast=0); mat("glow", (1, .86, .45), kind=2, alpha=.35, line=0, cast=0); mat("beam", (1, .97, .82), kind=2, alpha=.10, line=0, cast=0)
    # red cap
    mat("skin", (.98, .80, .66), spec=0, shade=1.22); mat("cap", (.89, .15, .15), spec=.975, rim=.2, shade=1.1); mat("cap2", (.70, .10, .12), spec=.95); mat("suit", (.22, .52, .74), shade=1.08); mat("suit2", (.15, .38, .58)); mat("pants", (.31, .32, .40), shade=1.08); mat("glove", (.93, .70, .34), shade=1.05); mat("strap", (.22, .20, .24)); mat("lens", (.62, .86, .95), kind=1, spec=.93, gloss=.35); mat("boot", (.36, .25, .22), spec=.93); mat("scarf", (.90, .20, .18)); mat("hair", (.40, .27, .22), shade=1.05); mat("eye", (.09, .07, .10), kind=0, line=0, spec=.90); mat("mouth", (.46, .11, .13), kind=2, line=1); mat("tongue", (.93, .45, .45), kind=2, line=0); mat("cheek", (1.0, .60, .54), kind=0, line=0, cast=0, alpha=1); mat("soot", (.30, .29, .33), line=0, cast=0); mat("sweat", (.60, .86, 1.0), kind=2, line=1, lcol=(.1, .3, .5)); mat("tooth", (1, .99, .95), kind=2, line=1); mat("badge", (.98, .82, .25), spec=.9)
    # car
    mat("car", (.12, .66, .66), spec=.955, rim=.35); mat("car2", (.96, .93, .84), spec=.95); mat("chrome", (.90, .92, .96), kind=1, spec=.95, gloss=.85); mat("tyre", (.17, .165, .20), spec=.9); mat("carin", (.42, .28, .22)); mat("lampy", (1, .96, .75), kind=2, line=2); mat("lampr", (.95, .20, .15), kind=2, line=2); mat("cglass", (.70, .90, 1.0), kind=2, alpha=.30, line=1, cast=0); mat("plate", (.98, .97, .92), line=1); mat("goat", (.95, .93, .88)); mat("goat2", (.55, .45, .40))
    upload_mats()
R_ = random.Random(4)
def tyre(r=1.0, w=.55, hub="b_steel", ty="b_tyre"):
    t = lathe([(r * .56, -w / 2), (r * .86, -w / 2), (r * .97, -w * .36), (r, -w * .18), (r, w * .18), (r * .97, w * .36), (r * .86, w / 2), (r * .56, w / 2)], 40, loop=True).mt(ty); h = lathe([(0, -w * .30), (r * .5, -w * .32), (r * .57, -w * .42), (r * .57, w * .42), (r * .5, w * .32), (r * .2, w * .22), (r * .16, w * .36), (0, w * .38)], 32).mt(hub); return t + h
class Garage:
    """x -9..9, z -6.5 (back wall) .. 7 (open door), floor 0"""
    def __init__(s, hole=False):
        A = s.A = []; a = lambda g, M=None, fl=0: A.append((up(g), np.eye(4) if M is None else M, fl)); s.X, s.Zb, s.Zf, s.Hh = 9.0, -6.5, 7.0, 8.6; X, Zb, Zf, Hh = s.X, s.Zb, s.Zf, s.Hh
        a(box(2 * X, .3, Zf - Zb).mt("b_floor").t(0, -.15, (Zf + Zb) / 2)); 
        # back wall: planks below, plaster above, rail between
        a(box(2 * X, 3.0, .2).mt("b_mint").t(0, 1.5, Zb - .1), fl=1); a(box(2 * X, Hh - 3.0, .2).mt("b_wall").t(0, 3 + (Hh - 3) / 2, Zb - .12), fl=1); a(box(2 * X, .22, .16, .04, 1).mt("b_beam").t(0, 3.05, Zb + .05)); a(box(2 * X, .4, .12).mt("b_beam").t(0, .2, Zb + .05))
        # side walls (left has a big window)
        L = Zf - Zb; zc = (Zf + Zb) / 2
        for sx in (-1, 1):
            a(box(.2, 3.0, L).mt("b_mint").t(sx * (X + .1), 1.5, zc), fl=1); a(box(.16, .22, L, .04, 1).mt("b_beam").t(sx * (X - .05), 3.05, zc))
            wz0, wz1, wy0, wy1 = -4.2, .6, 3.9, 7.2
            a((box(.2, Hh - 3, wz0 - Zb).t(sx * (X + .12), 3 + (Hh - 3) / 2, (wz0 + Zb) / 2) + box(.2, Hh - 3, Zf - wz1).t(sx * (X + .12), 3 + (Hh - 3) / 2, (Zf + wz1) / 2) + box(.2, wy0 - 3, wz1 - wz0).t(sx * (X + .12), (3 + wy0) / 2, (wz0 + wz1) / 2) + box(.2, Hh - wy1, wz1 - wz0).t(sx * (X + .12), (Hh + wy1) / 2, (wz0 + wz1) / 2)).mt("b_wall"), fl=1)
            f = None
            for z in (wz0, (wz0 + wz1) / 2, wz1): f = box(.24, wy1 - wy0 + .2, .16).t(sx * X, (wy0 + wy1) / 2, z) + (f if f else 0)
            for y in (wy0, (wy0 + wy1) / 2, wy1): f = f + box(.24, .16, wz1 - wz0 + .2).t(sx * X, y, (wz0 + wz1) / 2)
            a(f.mt("b_white"), fl=1); a(box(.5, .12, wz1 - wz0 + .5).mt("b_beam").t(sx * (X - .15), wy0 - .1, (wz0 + wz1) / 2), fl=1)
        # roof boards and beams
        s.roof = up(box(2 * X + .6, .2, L + .4).mt("b_wood").t(0, Hh + .1, zc)); s.roofh = None
        for z in (-4.6, -1.4, 1.8, 5.0): a(box(2 * X, .42, .34, .03, 1).mt("b_beam").t(0, Hh - .5, z), fl=1); a((box(.24, 2.0, .24).rz(.78).t(-X + .75, Hh - 1.35, z) + box(.24, 2.0, .24).rz(-.78).t(X - .75, Hh - 1.35, z)).mt("b_beam"), fl=1)
        # hanging lamp
        for x in (-3.6, 4.6): a(cyl(.03, 1.6, n=6).mt("b_dark").t(x, 6.5, -2.6), fl=1); a(lathe([(.12, .5), (.2, .42), (.75, 0), (.70, 0), (.16, .36), (.10, .44)], 28, loop=True).mt("b_red").t(x, 6.1, -2.6), fl=1); a(ball(.2, 14, 9).mt("b_lamp").t(x, 6.12, -2.6), fl=1)
        # work bench along the back wall
        bz = Zb + 1.0; a(box(7.6, .22, 1.8, .04, 1).mt("b_wood").t(-3.4, 2.35, bz)); 
        for x in (-7.0, -3.4, .2): a(box(.3, 2.3, .3).mt("b_beam").t(x, 1.15, bz + .6)); a(box(.3, 2.3, .3).mt("b_beam").t(x, 1.15, bz - .6))
        a(box(7.2, .14, 1.5).mt("b_beam").t(-3.4, .7, bz)); 
        for i, (x, c, w, h) in enumerate([(-6.4, "b_org", .9, .7), (-5.2, "b_blue", 1.0, .9), (-2.4, "b_green", 1.1, .6), (-1.0, "b_red", .8, .9)]): a(box(w, h, .9, .05, 1).mt(c).t(x, .78 + h / 2, bz + .1))
        # vice, cans, box on the bench
        a((box(.5, .3, .5, .04, 1).t(0, .15, 0) + box(.7, .34, .24, .04, 1).t(0, .45, .15) + box(.7, .34, .2, .04, 1).t(0, .45, .5) + cyl(.06, .9, n=10).rx(math.pi / 2).t(0, .45, 0)).mt("b_blue").t(-1.2, 2.46, bz + .3))
        for x, c, r, h in [(-6.7, "b_yel", .28, .7), (-6.0, "b_red", .24, .5), (-5.5, "b_green", .26, .62), (-3.2, "b_white", .22, .5)]: a(cyl(r, h, .04, 22).mt(c).t(x, 2.46, bz) + torus(r, .03, 22, 6).mt("b_steel").t(x, 2.46 + h, bz) + cyl(r * .9, .03, n=20).mt("b_steel").t(x, 2.46 + h, bz))
        a(box(1.2, .55, .7, .05, 1).mt("b_red").t(-4.3, 2.74, bz) + box(.6, .08, .1, .02, 1).mt("b_dark").t(-4.3, 3.12, bz))
        # peg board with tools
        px, py, pz = -3.6, 5.0, Zb + .1; a(box(5.4, 2.7, .1, .02, 1).mt("b_cream").t(px, py, pz)); a((box(5.7, .16, .16).t(px, py + 1.4, pz) + box(5.7, .16, .16).t(px, py - 1.4, pz) + box(.17, 2.9, .18).t(px - 2.75, py, pz) + box(.17, 2.9, .18).t(px + 2.75, py, pz)).mt("b_beam"))
        def tool(g, x, y, r=0): a(g.rz(r).t(px + x, py + y, pz + .13))
        ham = box(.12, 1.3, .1, .03, 1).mt("b_wood") + box(.62, .24, .2, .04, 1).mt("b_steel").t(0, .7, 0); tool(ham, -2.2, 0, .05)
        wr = lambda k: (box(.13 * k, 1.1 * k, .08, .02, 1) + extrude([(.2 * math.cos(q), .2 * math.sin(q)) for q in np.linspace(2.2, 7.2, 14)] + [(.02, .02)], .1).sc(k * 1.1).t(0, .62 * k, 0) + torus(.14 * k, .055 * k, 16, 6).rx(math.pi / 2).t(0, -.62 * k, 0)).mt("b_steel")
        for i, k in enumerate((1.05, .9, .75, .6)): tool(wr(k), -1.55 + i * .5, .15, 0)
        saw = extrude([(-.75, -.2), (.75, -.05), (.75, .2), (-.75, .28)], .05).mt("b_steel") + (box(.5, .55, .12, .06, 1)).mt("b_org").t(-.95, .05, 0); tool(saw, 1.55, .65)
        for i, c in enumerate(("b_red", "b_yel", "b_blue", "b_green")): tool(cyl(.09, .42, .02, 10).mt(c) + cyl(.03, .6, n=8).mt("b_steel").t(0, -.6, 0), .6 + i * .42, -.55)
        # shelf on the right with paint, tyres below, tool chest
        for y in (4.3, 6.0): a(box(5.2, .16, 1.1, .02, 1).mt("b_wood").t(5.6, y, Zb + .6)); a((box(.12, .5, .8).t(3.6, y - .3, Zb + .45) + box(.12, .5, .8).t(7.6, y - .3, Zb + .45)).mt("b_dark"))
        for x, y, c, r, h in [(3.5, 4.38, "b_blue", .34, .8), (4.3, 4.38, "b_red", .30, .6), (5.0, 4.38, "b_yel", .34, .75), (7.3, 4.38, "b_white", .32, .8), (4.0, 6.08, "b_green", .32, .7), (7.6, 6.08, "b_org", .3, .75)]: a(cyl(r, h, .04, 22).mt(c).t(x, y, Zb + .6) + torus(r, .035, 22, 6).mt("b_steel").t(x, y + h, Zb + .6))
        a((box(1.2, .8, .7, .05, 1).mt("b_brown") + torus(.2, .05, 18, 6).rx(math.pi / 2).mt("b_cream").t(-.28, 0, .36) + cyl(.16, .05, n=16).rx(math.pi / 2).mt("b_dark").t(-.28, 0, .34) + box(.36, .3, .05).mt("b_cream").t(.3, .1, .36)).t(6.2, 4.8, Zb + .6)); a(box(1.3, 1.0, .8, .03, 1).mt("b_cream").t(5.5, 6.58, Zb + .6) + box(.3, 1.02, .82).mt("b_org").t(5.5, 6.58, Zb + .6))
        for i in range(3): a(tyre(1.0, .52), T(7.2, .28 + i * .54, Zb + 1.4) @ RY(i * 1.3))
        a(tyre(1.0, .52), T(5.5, .98, Zb + .62) @ RX(math.pi / 2 - .22))
        c = box(2.2, 2.5, 1.4, .06, 1).mt("b_red").t(0, 1.55, 0)
        for i, h in enumerate((.42, .42, .55, .7)): y = .55 + sum((.42, .42, .55, .7)[::-1][:i]) * 1.06; hh = (.42, .42, .55, .7)[::-1][i]; c = c + box(1.95, hh, .1, .02, 1).mt("b_pink" if False else "b_red").t(0, y + hh / 2, .72) + box(1.2, .07, .1, .02, 1).mt("b_steel").t(0, y + hh * .7, .80)
        for x in (-.8, .8):
            for z in (-.5, .5): c = c + cyl(.16, .14, n=12).rz(math.pi / 2).mt("b_dark").t(x, .16, z)
        a(c, T(2.4, 0, Zb + 1.1)); a(cyl(.9, .04, n=36).mt("b_white").rx(math.pi / 2).t(1.7, 6.2, Zb) + torus(.92, .07, 36, 8).rx(math.pi / 2).mt("b_dark").t(1.7, 6.2, Zb + .04)); s.clock = (1.7, 6.2, Zb + .09); s.hm = up(box(.07, .62, .04).t(0, .26, 0).mt("b_dark")); s.hh = up(box(.09, .42, .04).t(0, .17, 0).mt("b_red"))
        # plants and a broom by the side walls, barrel and jerrycans left
        bar = lathe([(0, 0), (.62, 0), (.66, .06), (.66, .7), (.70, .74), (.66, .78), (.66, 1.4), (.70, 1.44), (.66, 1.48), (.66, 2.0), (.62, 2.06), (.58, 2.02), (0, 2.02)], 36).mt("b_blue"); a(bar.t(-7.9, 0, -2.6)); a(bar.mt("b_org").t(7.9, 0, -2.2)); a(bar.mt("b_teal").t(8.0, 0, .2))
        for x, z, r in [(-7.9, -.9, .5), (-8.0, 2.4, .2)]: a((box(.9, 1.2, .45, .08, 1).t(0, .6, 0) + box(.5, .08, .12, .02, 1).t(0, 1.36, 0) + box(.08, .2, .12).t(-.2, 1.28, 0) + box(.08, .2, .12).t(.2, 1.28, 0)).mt("b_red" if r > .3 else "b_green").ry(r).t(x, 0, z))
        a(cyl(.05, 4.2, n=8).mt("b_wood").rz(.12).t(-8.3, 0, 1.2) + box(.9, .5, .2, .04, 1).mt("b_yel").t(-8.3, .25, 1.2))
        # outside: path, lawn, hedge, trees, road
        O = s.O = []; o = lambda g, M=None, fl=1: O.append((up(g), np.eye(4) if M is None else M, fl)); o(box(240, .1, 240).mt("b_grass").t(0, -.42, 0)); o(box(8.5, .12, 16).mt("b_path").t(0, -.34, 15)); o(box(240, .12, 7).mt("b_road").t(0, -.32, 27)); 
        for x in range(-60, 61, 6): o(box(2.4, .1, .22).mt("line_w").t(x, -.29, 27))
        s.tree = []
        for k in range(3):
            q = random.Random(k); g = sweep([(0, -.4, 0), (.05, 1.4, 0), (-.05, 3, 0)], [.42, .30, .26], 10).mt("bark"); L = None
            for i in range(9): an = i * 2.4; rr = 0 if i == 0 else 1.0; L = ico(2).sc(q.uniform(1.0, 1.5) * (1.35 if i == 0 else .95)).t(rr * math.cos(an) * 1.1, 4.2 + q.uniform(-.7, 1.2), rr * math.sin(an) * 1.1).mt("leaf" if i % 2 else "leaf2") + (L if L else 0)
            s.tree.append(up(g + L))
        q = random.Random(9)
        for i in range(26):
            an = i / 26 * TAU; d = q.uniform(20, 32); x, z = d * math.cos(an), d * math.sin(an)
            if abs(x) < 7 and z > 0: continue
            if abs(z - 27) < 5: z += 9
            O.append((s.tree[i % 3], T(x, 0, z) @ RY(i) @ S(q.uniform(.9, 1.5)), 1))
        for i in range(-6, 7):
            if abs(i) > 1: o(box(3.6, 1.7, 1.4, .5, 3).mt("leaf2" if i % 2 else "leaf").t(i * 3.8, .5, 21))
        s.cl = []; q = random.Random(2)
        g = None
        for i in range(7): g = ico(2).sc(q.uniform(1.6, 3.2)).t((i - 3) * 2.2, q.uniform(-.4, 1.2), 0).mt("cloud") + (g if g else 0)
        s.cloud = up(g.sc(1, .62, .6))
        # house over the road
        o((box(9, 5.5, 6).mt("b_brick").t(0, 2.4, 0) + hull([(-5.2, 5.1, -3.6), (5.2, 5.1, -3.6), (-5.2, 5.1, 3.6), (5.2, 5.1, 3.6), (-4.6, 8.4, 0), (4.6, 8.4, 0)]).mt("b_dark") + box(1.5, 3.0, .2).mt("b_teal").t(0, 1.2, -3.05) + box(1.6, 1.5, .2).mt("b_glass").t(-2.8, 2.8, -3.05) + box(1.6, 1.5, .2).mt("b_glass").t(2.8, 2.8, -3.05)).t(9, 0, 37))
    def draw(s, S_, t=0.0, roof=True, outside=True, inside=True):
        if inside:
            for m, M, f in s.A: S_.add(m, M, flags=f)
            if roof: S_.add(s.roof, flags=1)
            x, y, z = s.clock; S_.add(s.hm, T(x, y, z) @ RZ(-t * .6)); S_.add(s.hh, T(x, y, z + .02) @ RZ(-2.1 - t * .05))
        if outside:
            for m, M, f in s.O: S_.add(m, M, flags=f)
            for i in range(9): an = i * .7 + .3; S_.add(s.cloud, T(95 * math.cos(an) + t * .5, 30 + 9 * math.sin(i * 2.1), 95 * math.sin(an)) @ RY(-an + math.pi / 2) @ g3.S(1.5 + .5 * math.sin(i)), flags=1)
