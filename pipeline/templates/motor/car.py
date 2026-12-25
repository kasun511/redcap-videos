# car.py : an open car with the engine in full view. +X is forward, wheels on y = 0
from kit import *
class Car:
    def __init__(s):
        U = up; r = (box(8.0, .24, .20, .03, 1).t(-.1, .98, .66) + box(8.0, .24, .20, .03, 1).t(-.1, .98, -.66)).mt("dark")
        for x in (-3.6, -.4, 3.3): r = r + box(.22, .18, 1.4).t(x, .96, 0).mt("dark")
        r = r + (cyl(.09, 3.0, .01, 12).rx(math.pi / 2).t(3.05, .82, -1.5) + cyl(.11, 3.2, .01, 12).rx(math.pi / 2).t(-2.5, 1.12, -1.6)).mt("steel"); s.frame = U(r)
        P = []
        for x, y0, y1, z0, z1 in [(.0, .92, 2.10, .72, .66), (-.35, .80, 2.34, .92, .80), (-1.2, .74, 2.30, 1.05, .98), (-2.6, .80, 2.34, 1.02, .92), (-3.5, 1.0, 2.05, .84, .66), (-3.95, 1.35, 1.75, .56, .46)]: P += [(x, y0, a * z0 * .8) for a in (-1, 1)] + [(x, y0 + .16, a * z0) for a in (-1, 1)] + [(x, y1 - .14, a * z1 * 1.02) for a in (-1, 1)] + [(x, y1, a * z1 * .86) for a in (-1, 1)]
        b = hull(P).mt("car"); s.body = U(b, 24); s.pit = U(hull([(1.0 * math.cos(q) * .98 - 1.35, y, .78 * math.sin(q)) for q in np.linspace(0, TAU, 26, endpoint=False) for y in (2.30, 2.365)]).mt("carin") , 40); s.rim = U(G((torus(.98, .07, 44, 9).sc(1, 1, .80).t(-1.35, 2.37, 0)).v, torus(.98, .07, 44, 9).f).mt("car2"), 50)
        s.stripe = U(box(3.6, .16, .04, .01, 1).t(-1.75, 1.62, 1.04).mt("car2") if False else box(2.2, .15, .05, .01, 1).t(-1.75, 1.55, 1.045).mt("car2")); s.seat = U(box(.42, 1.15, 1.35, .18, 3).rz(.16).t(-2.32, 2.55, 0).mt("carin"), 40)
        fr = sweep(round_path([(0, 0, -.74), (0, .82, -.66), (0, .82, .66), (0, 0, .74)], .18, 6), .04, 8).mt("chrome"); s.ws = U(fr, 50); s.wg = U(box(.02, .78, 1.36).t(0, .40, 0).mt("cglass")); s.wheel = U(torus(.36, .045, 30, 8).mt("dark") + (box(.68, .05, .08) + box(.08, .05, .68)).mt("chrome") + cyl(.10, .08, .02, 16).mt("chrome") + cyl(.04, 1.0, n=8).t(0, -1.0, 0).mt("chrome"), 40)
        g = box(.46, 1.95, 1.66, .16, 3).mt("car") + box(.10, 1.5, 1.24, .03, 1).t(.21, -.05, 0).mt("dark")
        for z in np.linspace(-.52, .52, 9): g = g + box(.06, 1.48, .055, .01, 1).t(.27, -.05, z).mt("chrome")
        g = g + sweep([(.25, .72, -.64), (.25, .72, .64), (.25, -.82, .64), (.25, -.82, -.64)], .05, 8, closed=True).mt("chrome") + cyl(.13, .16, .03, 16).t(0, .98, 0).mt("chrome") + ball(.09, 12, 8).t(0, 1.18, 0).mt("red"); s.grille = U(g, 40)
        l = lathe([(0, -.32), (.16, -.28), (.30, -.10), (.34, .08), (.34, .14), (.28, .14), (0, .10)], 30).mt("chrome") + lathe([(0, .16), (.18, .15), (.28, .12), (.28, .10), (0, .08)], 30).mt("lampy"); s.lamp = U(l.rz(-math.pi / 2), 40); s.stalk = U((box(.10, .10, 2.5, .02, 1)).mt("chrome")); s.wf = U(tyre(.84, .50, "chrome", "tyre")); s.wr = U(tyre(1.18, .78, "chrome", "tyre")); s.cap = U(cyl(.20, .06, .02, 20).mt("red"))
        s.rw = U(box(.3, .3, .3, .05, 1).mt("yellow").t(.3, .4, 0)); pi = None
        s.tail = U((cyl(.12, .06, .02, 16).rz(math.pi / 2)).mt("lampr")); s.plate = U(box(.05, .34, .9, .02, 1).mt("plate"))
        # road world
        q = random.Random(8); s.fence = U((box(5.9, .12, .08).t(0, .75, 0) + box(5.9, .12, .08).t(0, .35, 0) + sum([box(.28, 1.1, .08).t(-2.7 + i * .6, .55, .05) for i in range(10)], 0)).mt("b_white")); s.post = U(cyl(.09, 6.2, n=10).mt("b_dark") + sweep([(0, 6.1, 0), (0, 6.6, .3), (0, 6.7, 1.4)], .07, 8).mt("b_dark") + box(.34, .16, .8, .05, 1).t(0, 6.66, 1.5).mt("b_dark"))
        def house(c, rf): return (box(6.5, 4.6, 5).mt(c).t(0, 2.3, 0) + hull([(x * 3.8, 4.5, z * 3.1) for x in (-1, 1) for z in (-1, 1)] + [(-3.2, 7.2, 0), (3.2, 7.2, 0)]).mt(rf) + box(1.2, 2.4, .2).mt("b_beam").t(.2, 1.2, 2.55) + sum([box(1.3, 1.3, .2).mt("b_glass").t(x, 2.6, 2.55) + box(1.6, .14, .3).mt("b_white").t(x, 1.86, 2.6) for x in (-2, 2.2)], 0) + box(.9, 1.8, .9).mt("b_brick").t(-1.8, 6.6, -.4))
        s.houses = [U(house("b_cream", "b_red")), U(house("b_blue", "b_brown")), U(house("b_brick", "b_dark")), U(house("b_pink", "b_teal"))]; s.sign = U(cyl(.05, 2.4, n=8).mt("b_steel") + cyl(.55, .06, n=28).rx(math.pi / 2).t(0, 2.6, .05).mt("b_red") + cyl(.42, .07, n=28).rx(math.pi / 2).t(0, 2.6, .055).mt("b_white"))
        s.path = U(box(400, .10, 2.6).mt("b_path")); s.road = U(box(400, .1, 9).mt("b_road")); s.grass = U(box(400, .1, 200).mt("b_grass")); s.dash = U(box(2.6, .05, .24).mt("line_w")); s.edge = U(box(400, .05, .16).mt("line_w"))
    def world(s, S, x, t=0.0, near=True):
        """the street, x = distance driven"""
        S.add(s.grass, T(-(x % 20), -.12, 0), flags=1); S.add(s.road, T(-(x % 13.65), -.05, 0), flags=1); S.add(s.path, T(-(x % 10), -.045, -6.1), flags=1); S.add(s.path, T(-(x % 10), -.045, 6.1), flags=1)
        for i in range(-6, 9): S.add(s.dash, T(i * 6 - (x % 6), .0, 0), flags=1)
        for z in (-4.2, 4.2): S.add(s.edge, T(0, .0, z), flags=1)
        for i in range(-5, 6): xx = i * 13 - (x % 52) + 26; k = (i + int(x // 52) * 4) % 4; S.add(s.houses[(i % 4)], T(i * 13 - (x % 52), -.1, -15.5), flags=1)
        for i in range(-9, 10): S.add(s.fence, T(i * 6.2 - (x % 6.2), -.1, -8.6), flags=1)
        for i in range(-5, 6): xx = i * 9.5 - (x % 28.5); S.add(Wd.G.tree[i % 3], T(xx + 4, 0, -10.4) @ RY(i) @ g3S(.8), flags=1)
        for i in range(-3, 4): S.add(s.post, T(i * 17 - (x % 17) + 3, 0, -5.4), flags=0)
        for i in range(-2, 3): S.add(s.sign, T(i * 31 - (x % 31) + 9, 0, -5.6), flags=0)
        if near:
            for i in range(-5, 6): S.add(Wd.G.tree[i % 3], T(i * 14 - (x % 42), 0, 15) @ RY(i * 2) @ g3S(1.1), flags=1)
        for i in range(9): an = i * .7 + .3; S.add(Wd.G.cloud, T(95 * math.cos(an) - x * .04, 27 + 9 * math.sin(i * 2.1), 95 * math.sin(an)) @ RY(-an + math.pi / 2) @ g3S(1.5 + .5 * math.sin(i)), flags=1)
    def draw(s, S, M, t, roll=0.0, th=0.0, covers=0.0, mood="joy", hands=True, fire=True, bob=1.0, look=(0, 0), driver=True, engine=True, kw=None, steer=0.0, arms=None, mouth=0.0, wheels=None):
        """roll = wheel angle"""
        b = .035 * bob * math.sin(t * 17) + .02 * bob * math.sin(t * 29 + 1); B = M @ T(0, b, 0) @ RZ(.008 * bob * math.sin(t * 13)); A = S.add
        for x, r, wd, mm in [(3.05, .84, 1.42, s.wf), (-2.5, 1.18, 1.50, s.wr)]:
            for z in (-1, 1): W_ = M @ T(x, r, z * wd) @ RY((0 if z > 0 else math.pi) - (steer if x > 0 else 0)) @ RX(math.pi / 2) @ RY(roll * z * (.84 / r)); A(mm, W_); A(s.cap, W_ @ T(0, (.22 if x > 0 else .33), 0))
        A(s.frame, B); A(s.body, B); A(s.pit, B); A(s.rim, B); A(s.stripe, B); A(s.stripe, B @ g3S(1, 1, -1)); A(s.seat, B); W2 = B @ T(-.30, 2.30, 0) @ RZ(.22); A(s.ws, W2); A(s.wg, W2, flags=3); st = B @ T(-.86, 2.62, 0) @ RZ(-1.05 + math.pi) @ RX(math.pi) @ RY(steer * 3); A(s.wheel, B @ T(-.86, 2.66, 0) @ RZ(1.0) @ RY(steer * 3 + .05 * math.sin(t * 9))); A(s.grille, B @ T(3.62, 1.80, 0)); A(s.stalk, B @ T(3.45, 1.55, 0))
        for z in (-1, 1): A(s.lamp, B @ T(3.62, 1.86, z * 1.18)); A(s.tail, B @ T(-3.75, 1.5, z * .52))
        Me = B @ T(1.72, 1.66, 0) @ g3S(.50)
        if engine: eng4(S, th, Me, covers=covers, fire=fire, t=t, rad=0, chain=True, oil=.7, water=.0 if covers else 1.0, **(kw or {}))
        if driver:
            D = B @ T(-1.62, 1.02, 0) @ RY(math.pi / 2) @ g3S(.92); h = arms or [(.30, 1.98, .82), (-.30, 1.98, .82)]
            Wd.R.draw(S, M=D, crouch=.35, hands=h, feet=[(.25, .3, 1.0), (-.25, .3, 1.0)], look=look, mood=mood, t=t, mouth=mouth, lean=-.05 + .03 * math.sin(t * 11), tilt=.05 * math.sin(t * 7))
        return B, Me
