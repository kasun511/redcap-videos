# sc1.py : from the hook to the heavy wheel
from car import *
PI = math.pi
def carinit(): Wd.C = Car()
B2 = (-1.95, 0, -1.05)                       # his place behind the table
def behind(S, t, **k): q = dict(pos=B2, yaw=.55, t=t, look=(.25, .05)); q.update(k); return Wd.R.draw(S, **q)
def garage(S, t, **k): Wd.G.draw(S, t=t, **k)
def handm(k, i=0): return Wd.R.hp[i]
# 0 ---------------------------------------------------------------- the hook: a car full of explosions
def s0(S, t, lt):
    x = 15 * lt; Wd.C.world(S, x, t); fast = sm(t, w(0, "hundred") - .1, w(0, "hundred") + .5); th = 11.5 * lt + 9 * max(0, lt - 2.6) ** 1.6 + .55
    B, Me = Wd.C.draw(S, np.eye(4), t, x / .84, th, mood="joy", kw=dict(heat=.0), look=(.12 * math.sin(t * 2), 0), arms=[(.30, 1.98, .82), (-.30, 1.98, .82)] if t > .9 or t < 0 else None)
    # flames jump out of the four pipes in turn
    for i in range(4):
        c = (th - FIRE_AT[i]) % (4 * PI)
        if c < PI * 1.3: p = pt(Me, (XS4[i] * 1.0, 4.55, -.15)); fireball(S, p, .66 + .10 * fast, .10 + c / (PI * 1.3) * .88, i + 11, n=9, up_=.9)
    puffs(S, (-4.4, .9, .5), (lt * 1.0) % .8 + .12, 6, .28, .9, .5, .9, "smokew", int(lt / .8), (-1, .15, 0)); e, a, f = cam(lt, [(0, (8.8, 5.0, 7.1), (.68, 2.66, 0), 39), (2.3, (8.1, 4.3, 7.1), (.78, 2.66, 0), 37.5), (4.4, (4.4, 3.7, 5.0), (1.45, 2.85, 0), 35)]); e, a = shake(e, a, t, 0, .02 + .03 * fast, 99)
    return dict(e=e, a=a, f=f, kw=dict(sh=8.0, sc=(0, 2, 0)))
# 1 ---------------------------------------------------------------- one pot
def s1(S, t, lt):
    garage(S, t); table(S); k = w(1, "engine") - t0(1); y = bounce((lt - k + .30) / .55) * 3.2 if lt > k - .30 else 9; E = Wd.E; sq = 1 - .14 * bump(lt, k - .02, .16); M = T(0, YT + y, 0) @ RZ(.14 * bump(lt, k + .05, .3)) @ g3S(K1 / math.sqrt(sq), K1 * sq, K1 / math.sqrt(sq))
    if y < 8: S.add(E.pot, M); S.add(E.potrim, M); S.add(E.poth, M)
    puffs(S, (0, YT + .1, .2), lt - k - .02, 9, .20, 1.0, .1, .6, "smokew", 3); one = pop(t, w(1, "just") - .12, .3); hd = [(.62 + .36 * one, 1.75 + 1.72 * one, .45), None] if one > 0 else [(.6, 2.1, .6), (-.6, 2.1, .6)]
    behind(S, t, hands=hd, mood="joy" if lt < k + .5 else "smug", look=(.38, .12 - .1 * one), lean=.05)
    if one > 0: h = Wd.R.hp[0]; S.add(up_box("fing", .075, .30, .075, "glove"), T(h[0], h[1] + .24 * one, h[2]) @ g3S(1, one, 1), obj=5010)
    e, a, f = cam(lt, [(0, (3.4, 5.0, 9.6), (-.3, 2.9, 0), 40), (2.6, (1.9, 4.3, 7.0), (-.45, 2.75, 0), 36)]); e, a = shake(e, a, lt, k, .07, .4); return dict(e=e, a=a, f=f)
def potstand(S, M=None): E = Wd.E; M = T(0, YT, 0) @ g3S(K1) if M is None else M; S.add(E.pot, M); S.add(E.potrim, M); S.add(E.poth, M); return M
# 2 ---------------------------------------------------------------- petrol, air, spark, bang
def s2a(S, t, lt):
    garage(S, t); table(S); potstand(S); E = Wd.E; a_ = w(2, "air") ; sp = w(2, "spark"); lid = w(2, "a", 2)
    pour = sm(t, t0("2a") + .0, w(2, "petrol") + .1) * (1 - sm(t, a_ - .15, a_ + .15)); Wd.R.draw(S, pos=(-1.75, 0, -.75), yaw=.75, t=t, look=(.12, .22), hands=[(.42, 3.10 + .1 * pour, 1.15), (.02, 2.62, 1.22)] if t < a_ + .1 else [(.55, 2.6, .75), (-.45, 2.3, .8)], mood="calm" if t < sp else "worried", lean=.10)
    if t < a_ + .18:
        up_ = 3.4 * sm(t, a_ - .1, a_ + .2); J_ = T(-.66, 3.40 + up_, .12) @ RY(-.12) @ RZ(-1.22 * pour - .10) @ T(.05, -.75, 0) @ g3S(.80); S.add(Wd.jerry, J_); tip = pt(J_, (.52, 1.29, 0))
        if pour > .7:
            q = np.linspace(0, 1, 14); P = np.c_[tip[0] + (.03 - tip[0]) * q ** .75, tip[1] + (YT + .75 - tip[1]) * (q * q * .8 + .2 * q), tip[2] * (1 - q)]; S.add(dyn("pour", sweep(P, .055 + .012 * np.sin(q * 16 - t * 30), 10).mt("petrol")), flags=1); drops(S, (.03, YT + 1.25, 0), t, 5, .3, -1.6, "petrol", .7, 4, .22, 6.0)
    ar = lin(t, a_ - .20, a_ + .22)
    if 0 < ar and t < sp: q = np.linspace(0, 1, 26); arrow(S, "air", np.c_[1.6 * (1 - q) ** 1.3 * np.cos(q * 5.2) + .02, YT + 2.35 - 1.55 * q, 1.2 * (1 - q) ** 1.3 * np.sin(q * 5.2) + .1], .065, "arrowb", ar, tail=lin(t, a_ + .12, a_ + .46))
    ly = 1 - sm(t, lid - .16, lid + .06)
    if t > lid - .16: S.add(E.lid, T(0, YT + 1.55 * K1 + 1.8 * ly + .0, 0) @ RX(.35 * ly) @ g3S(K1))
    if t > sp - .06: k = .16 + .06 * math.sin(t * 60); S.add(Wd.star, T(.47, YT + .55, .28) @ RY(.7) @ RZ(t * 9) @ g3S(k * pop(t, sp - .06, .2)), flags=1); sparks(S, (.47, YT + .55, .28), (t - sp) % .25 + .02, 9, 2.4, .28, int((t - sp) / .25), (.8, .3, .7))
    e, a, f = cam(lt, [(0, (2.3, 4.9, 6.9), (-.62, 2.95, 0), 38), (1.2, (1.9, 4.4, 6.2), (-.50, 2.80, 0), 37), (2.2, (1.4, 3.8, 5.0), (-.22, 2.60, 0), 35)]); e, a = shake(e, a, t, sp, .02, 9); return dict(e=e, a=a, f=f)
def s2b(S, t, lt):  # bang: the lid leaves
    b = w(2, "bang"); u = t - b; garage(S, t); J = T(0, -.10 * bump(t, b, .25), 0); table(S, J); potstand(S, T(0, YT - .1 * bump(t, b, .25), 0) @ g3S(K1 * (1 + .12 * bump(t, b, .2)), K1 * (1 - .15 * bump(t, b, .2)), K1 * (1 + .12 * bump(t, b, .2)))); E = Wd.E
    ly = YT + 1.55 * K1 + 26 * max(0, u); S.add(E.lid, T(.12 * u, ly, 0) @ RX(u * 3) @ RZ(u * 5) @ g3S(K1)); fireball(S, (0, YT + 1.75, 0), 1.55, u / .72 + .05, 4, n=14, sq=(.8, 1.25, .8), up_=.8); puffs(S, (0, YT + 1.9, 0), u - .22, 14, .62, 1.7, 1.2, 1.25, "smoke", 5); stars(S, (0, YT + 1.8, 0), u, 9, 2.6, .20, .6, 6); lt_ = max(0, 1 - u / .5)
    Wd.R.draw(S, pos=(-1.75 - .30 * outc(u * 3), 0, -.65), yaw=.75, t=t, look=(-.1, -.12), hands=[(.75, 3.25, .45), (-.75, 3.25, .45)], mood="scared", lean=-.28 * outc(u * 4), soot=1.0 if u > .28 else 0, capoff=T(-2.0 - .5 * u, 4.4 + 4.6 * u - 4.2 * u * u, -.7) @ RY(u * 5) @ RX(u * 6) if u > .05 else None, hair=u > .05)
    e, a, f = cam(lt, [(0, (2.0, 3.8, 6.6), (-.55, 2.85, 0), 38), (1.0, (2.5, 3.6, 8.2), (-.85, 3.35, 0), 40)]); e, a = shake(e, a, t, b, .24, .6); return dict(e=e, a=a, f=f, kw=dict(p1=((0, YT + 2.0, .3), (1.0 * lt_, .62 * lt_, .22 * lt_), 3.2)), fx=dict(flash=max(0, 1 - u / .10) * .85))
def roofhole(S, c=(0, 8.6, 0)):
    if not hasattr(Wd, "holes"):
        q = random.Random(3); g = None
        for i in range(13): a = i / 13 * TAU; r = q.uniform(.95, 1.3); g = box(.20, .07, q.uniform(.5, .95), .01, 1).mt("b_wood").x(T((r + .1) * math.sin(a), q.uniform(-.05, .35), (r + .1) * math.cos(a)) @ RY(a + q.uniform(-.3, .3)) @ RX(-q.uniform(.35, .9))) + g
        Wd.holes = up(g); X, Z0, Z1, H0 = 9.3, -6.7, 7.2, 8.7; h = 1.05; Wd.roofh = up((box(X - h, .2, Z1 - Z0).t(-(X + h) / 2, H0, (Z0 + Z1) / 2) + box(X - h, .2, Z1 - Z0).t((X + h) / 2, H0, (Z0 + Z1) / 2) + box(2 * h, .2, -h - Z0).t(0, H0, (Z0 - h) / 2) + box(2 * h, .2, Z1 - h).t(0, H0, (Z1 + h) / 2)).mt("b_wood"))
        sh = [(-9.6, 8.7), (9.6, 8.7), (9.6, 8.95), (-9.6, 8.95)]; Wd.top = up(box(X - h, .16, Z1 - Z0).t(-(X + h) / 2, 8.9, (Z0 + Z1) / 2).mt("rooft") + box(X - h, .16, Z1 - Z0).t((X + h) / 2, 8.9, (Z0 + Z1) / 2).mt("rooft") + box(2 * h, .16, -h - Z0).t(0, 8.9, (Z0 - h) / 2).mt("rooft") + box(2 * h, .16, Z1 - h).t(0, 8.9, (Z1 + h) / 2).mt("rooft"))
    S.add(Wd.roofh, flags=1); S.add(Wd.holes, T(c[0], c[1] + .1, c[2]), flags=1)
def s2c(S, t, lt):  # above the roof: the lid climbs into the sky
    Wd.G.draw(S, t=t, inside=False); roofhole(S); S.add(Wd.top, flags=1); L = 9.3
    for sx in (-1, 1): S.add(up_box("gw", .3, 8.8, 13.9, "b_brick"), T(sx * 9.2, 4.3, .25), flags=1)
    S.add(up_box("gb", 18.6, 8.8, .3, "b_brick"), T(0, 4.3, -6.7), flags=1); S.add(up_box("gf", 18.6, 1.6, .3, "b_brick"), T(0, 7.9, 7.1), flags=1)
    u = lt; y = 9.4 + 9.0 * outc(u / 1.5); puffs(S, (0, 9.0, 0), lt + .12, 12, .75, 1.8, 1.2, 1.5, "smokew", 8); lx = -2.1 * outc(u / 1.3); q = [(lx * k, 9.2 + (y - 9.6) * k, 0) for k in np.linspace(0, 1, 9)]
    for i, p in enumerate(q[:-1]): rr = .30 * (1 - lt * .30) * (.5 + .5 * math.sin(i * 2.1) ** 2); S.add(Wd.sph[1], T(p[0] + .15 * math.sin(i * 1.7), p[1], .15 * math.cos(i * 2.3)) @ g3S(max(rr, .02)), obj=3300, mat="smokew", flags=1)
    S.add(Wd.E.lid, T(lx, y, 0) @ RX(.5 + u * 5) @ RZ(u * 3) @ g3S(.95)); bx = 3.4 - 1.5 * lt; S.add(up(ball(.01), 60) if False else birdm(), T(bx, 14.8 + .1 * math.sin(t * 9), 1.4) @ RY(-1.9) @ g3S(1.25), flags=1)
    for sx in (-1, 1): S.add(wingm(), T(bx, 14.9 + .1 * math.sin(t * 9), 1.4) @ RY(-1.9) @ RZ(sx * (.25 + .65 * math.sin(t * 17))) @ g3S(sx * 1.25, 1.25, 1.25), flags=1)
    if lt > 1.12: S.add(Wd.star, T(lx, y, .4) @ RY(.45) @ RZ(lt * 6) @ g3S(.95 * bump(lt, 1.12, .34) + .01), flags=1)
    e, a, f = cam(lt, [(0, (5.8, 15.2, 11.6), (0, 11.0, 0), 46), (.9, (5.4, 16.8, 11.2), (0, 14.0, 0), 46), (1.6, (5.2, 17.2, 11.0), (0, 15.6, 0), 45)]); return dict(e=e, a=a, f=f, kw=dict(sh=13, sc=(0, 9, 0)))
def birdm():
    if not hasattr(Wd, "bird"): Wd.bird = up((ball(.26, 18, 11).sc(.8, .85, 1.5) + ball(.19, 16, 10).t(0, .18, .42)).mt("white") + lathe([(0, 0), (.06, 0), (0, .22)], 8).rx(PI / 2).t(0, .16, .58).mt("orange") + hull([(-.12, 0, -.3), (.12, 0, -.3), (-.17, .04, -.75), (.17, .04, -.75), (0, .08, -.4)]).mt("b_grey") + (ball(.035, 8, 5).t(.10, .24, .55) + ball(.035, 8, 5).t(-.10, .24, .55)).mt("eye"), 45); Wd.wing = up(hull([(0, 0, .25), (0, 0, -.25), (.85, .10, .05), (.80, .10, -.22), (.4, .10, .18), (.4, .03, -.25)]).mt("b_grey"), 40)
    return Wd.bird
def wingm(): birdm(); return Wd.wing
def s2d(S, t, lt):  # soot face looks up
    garage(S, t, roof=False); roofhole(S); table(S); potstand(S); puffs(S, (0, YT + 1.2, 0), (lt + .5) % 1.6, 7, .22, .4, 1.6, 1.5, "smoke", int((lt + .5) / 1.6)); no = w(2, "not") - t0("2d"); up_ = 1 - sm(lt, no - .2, no + .15); cp = lt - (w(2, "back") - t0("2d")) + .02
    if not hasattr(Wd, "ray"): Wd.ray = up(lathe([(1.0, 7.2), (1.5, 0), (0, 0)], 26).mt("beam"), 60, False)
    S.add(Wd.ray, T(-1.25, 0, .3), flags=3); c = None
    if cp < 0: c = T(-1.5, 4.32 + 5.2 * (1 - cl(1 + cp / .45)) ** 1 + .0, .35) @ RY(3 * cp) if cp > -.45 else False
    Wd.R.draw(S, pos=(-1.5, 0, .3), yaw=.30, t=t, look=(.10 + .15 * math.sin(lt * 3) * (1 - up_), -.55 * up_ + .05), mood="tired" if up_ < .5 else "wow", soot=1.0, capoff=c, hair=c is not None, hands=[(.55, 1.9, .45), (-.55, 1.9, .45)] if up_ > .3 else None, sq=1 - .07 * bump(lt, w(2, "back") - t0("2d"), .25), blink=(lt % .9) < .1)
    puffs(S, (-1.5, 4.5, .3), (lt + .3) % 1.3, 4, .12, .3, .9, 1.2, "smoke", int((lt + .3) / 1.3) + 40); e, a, f = cam(lt, [(0, (-.1, 1.5, 5.0), (-1.0, 4.2, .2), 47), (1.0, (.05, 2.4, 4.6), (-1.15, 3.6, .3), 40), (2.6, (-.15, 3.1, 4.0), (-1.25, 3.3, .3), 36)]); return dict(e=e, a=a, f=f)
# 3 ---------------------------------------------------------------- the lid goes inside
def s3a(S, t, lt):
    garage(S, t); table(S); E = Wd.E; A = S.add; M = M1; A(E.posts, M); A(E.col, M); A(E.clamp, M); f0 = w(3, "lid") - t0("3a"); fl = sm(lt, f0 - .35, f0 + .05); cutk = lt > f0 + .16
    if fl < 1 or not cutk: c = lerp(0, 1, fl); A(E.pot, T(0, lerp(YT + 1.45 * 1.0 + .9, wy(ROOF), c) + .5 * math.sin(PI * c), lerp(1.4, 0, c)) @ RX(PI * c) @ g3S(K1)) if fl < 1 else A(E.pot, T(0, wy(ROOF), 0) @ RX(PI) @ g3S(K1))
    else: A(E.potU, M)
    stars(S, (0, wy(1.9), .5), lt - f0 - .16, 8, 1.1, .16, .4, 3); ins = w(3, "inside") - t0("3a"); p0 = lt - ins + .1; sl = w(3, "slide") - t0("3a")
    if p0 > 0: y = lerp(-1.1, 1.35, sm(p0, 0, .36)) + .55 * math.sin((lt - ins - .30) * 7.2) * sm(lt, ins + .3, ins + .5); A(E.lid, M @ T(0, y + CR, 0) @ RX(PI) @ g3S(.83, 1, .83))
    else: y = -1.1
    hy = wy(y - .10); behind(S, t, pos=(-1.75, 0, .35), yaw=1.05, hands=[(.15, max(hy, 1.75), 1.55), (-.5, 2.1, .8)] if p0 > -.3 else [(.4, 3.2, 1.2), (-.4, 3.2, 1.2)], look=(.1, .15), mood="calm", lean=.12); e, a, f = cam(lt, [(0, (2.7, 4.5, 7.2), (-.62, 3.10, 0), 38), (2.6, (1.8, 3.6, 5.9), (-.50, 3.02, 0), 37)]); return dict(e=e, a=a, f=f)
def s3b(S, t, lt):  # pop: a real piston
    garage(S, t); table(S); k = w(3, "piston") - t0("3b"); p = lt > k - .05; sq = 1 + .22 * bump(lt, k - .05, .3); E = Wd.E; M = M1; y = 1.15 + .12 * math.sin(lt * 5); A = S.add; A(E.posts, M); A(E.col, M); A(E.clamp, M); A(E.potU, M)
    if not p: A(E.lid, M @ T(0, y + CR, 0) @ RX(PI) @ g3S(.83, 1, .83))
    else: Q = M @ T(0, y, .0) @ g3S(1, sq, 1); A(E.piston, Q, obj=50); A(E.rings, Q, obj=51)
    stars(S, (0, wy(1.3), .45), lt - k + .05, 11, 1.25, .17, .5, 13); e, a, f = cam(lt, [(0, (1.5, 3.9, 3.6), (0, wy(1.35), 0), 34), (1.1, (.9, 3.7, 3.3), (0, wy(1.35), 0), 32)]); return dict(e=e, a=a, f=f)
def s3c(S, t, lt):  # bang, down, and it stays
    b = t0("3c") + .28; b = w(3, "bang") + .10; u = t - b; garage(S, t); table(S); E = Wd.E; M = M1; A = S.add; dn = w(3, "down"); y = lerp(1.72, -.86, inc(lin(t, b + .02, b + .30))) + .10 * bump(t, b + .30, .16); A(E.posts, M); A(E.col, M); A(E.clamp, M); A(E.potU, M); Q = M @ T(0, y, 0) @ RZ(.05 * sm(t, b + .3, b + .4)); A(E.piston, Q, obj=50); A(E.rings, Q, obj=51)
    cylfire(S, M, max(y + CR, .75), u / .55, 21); fireball(S, (0, wy(.75), .1), .62, (u - .27) / .6, 9, n=9); puffs(S, (0, YT + .1, .1), u - .31, 11, .24, 1.3, .15, .8, "smokew", 9); po = sm(t, w(3, "and"), w(3, "stays")); tap = abs(math.sin((t - w(3, "stays")) * 9)) * .16 if t > w(3, "stays") else 0
    behind(S, t, pos=(-1.75, 0, .25), yaw=1.1, look=(.05, .30), hands=[(.05, 2.25 - .35 * po + tap, 1.15 + .15 * po), (-.55, 2.1, .7)], mood="scared" if 0 < u < .6 else ("calm" if u < 0 else "worried"), lean=.18 * po)
    if po > .3: h = Wd.R.hp[0]; A(Wd.wrench, frame_to((h[0], h[1] - .1, h[2]), (h[0] + .55, h[1] - .30 - tap * 1.0, h[2] - .25)) @ T(0, -.35, 0) @ g3S(.62))
    l = max(0, 1 - max(u, 0) / .4) if u > 0 else 0; e, a, f = cam(lt, [(0, (2.0, 3.6, 5.6), (-.32, 2.95, 0), 38), (2.6, (1.8, 3.3, 5.9), (-.55, 2.62, 0), 37)]); e, a = shake(e, a, t, b, .16, .5); return dict(e=e, a=a, f=f, kw=dict(p1=((0, wy(1.6), .5), (.9 * l, .5 * l, .15 * l), 2.2)), fx=dict(flash=.5 * max(0, 1 - u / .08) if u > 0 else 0))
# 4 ---------------------------------------------------------------- wheels go round, the bent bar
def s4a(S, t, lt):
    garage(S, t); g = w(4, "they") - t0("4a"); dn = w(4, "down") - t0("4a"); x = 1.3 * 0 - 0; k = lt - g; y = 1.0 + 2.6 * bounce((lt - .1) / .62) if lt < .75 else 1.0
    r = 0 if k < 0 else 3.6 * max(0, k) ** 1.6; X = -.2 + r; S.add(Wd.tyre, T(X, y * 1.05, .4) @ RZ(-r / 1.05) @ RX(PI / 2) @ g3S(1.05))
    if k > -.05: q = np.linspace(2.7, -1.0, 24); arrow(S, "rd", [(X + 1.62 * math.cos(z), 1.05 + 1.62 * math.sin(z), 1.0) for z in q], .10, "arrowy", lin(k, -.05, .35), 2.3)
    puffs(S, (-.2, .1, .5), lt - .42, 8, .25, 1.2, .1, .6, "smokew", 2); Wd.R.draw(S, pos=(-1.95, 0, -1.2), yaw=.5, t=t, look=(.1 + .9 * cl(k * 1.2), .15), mood="wow" if k < .1 else "joy", hands=[(.75, 2.3, .5), (-.75, 2.3, .5)] if k < 0 else [(.8, 3.4, .4), (-.7, 2.2, .5)])
    e, a, f = cam(lt, [(0, (.9, 2.7, 7.6), (-.55, 2.45, 0), 38), (1.2, (1.0, 2.7, 7.4), (-.5, 2.45, 0), 38), (2.4, (2.6, 2.9, 8.2), (1.45, 2.30, 0), 38)]); e, a = shake(e, a, lt, .42, .08, .4); return dict(e=e, a=a, f=f)
def s4b(S, t, lt):  # the bent bar flies in and takes the rod
    garage(S, t); table(S); k = w(4, "bent") - t0("4b"); u = sm(lt, k - .45, k + .02); d = 1 - u; th = .35 + 2.0 * max(0, lt - k - .15); E = Wd.E; M, py = eng(S, th, crank=False, rod=False, fly=False, head=False, camsh=False, pot=True, piston=None); S.add(E.crank1, M @ T(3.4 * d, .9 * math.sin(PI * u) + .5 * d, 1.4 * d) @ RZ(-.6 * d) @ RX(th + 5 * d)); rk = sm(lt, k - .02, k + .30); y0 = lerp(-.6 if rk < 1 else py, py, rk); S.add(E.piston, M @ T(0, lerp(1.2, py, rk), 0), obj=50); S.add(E.rings, M @ T(0, lerp(1.2, py, rk), 0), obj=51)
    q = V3(0, RC * math.cos(th), RC * math.sin(th)); o = V3(-2.6, 1.6, 1.6) * (1 - rk); S.add(E.rod, M @ T(*o) @ RX(2.5 * (1 - rk)) @ frame_to(q, (0, py, 0), (0, 0, 1)), obj=52); S.add(E.wrist, M @ T(0, py, 0)) if rk >= 1 else None; stars(S, (0, wy(.2), .5), lt - k - .02, 8, 1.2, .16, .45, 4); stars(S, (0, wy(1.2), .5), lt - k - .30, 8, 1.0, .15, .45, 5)
    behind(S, t, pos=(-1.95, 0, -1.0), yaw=.55, mood="joy", hands=[(.75, 3.1, .5), (-.75, 3.1, .5)] if u < .9 else None); e, a, f = cam(lt, [(0, (3.0, 3.9, 6.9), (-.55, 2.85, 0), 38), (1.9, (2.1, 3.3, 5.8), (-.42, 2.75, 0), 37)]); e, a = shake(e, a, lt, k + .02, .05, .3); return dict(e=e, a=a, f=f)
def bike(S, M, ph):  # a stand with a saddle, handlebar and pedals
    if not hasattr(Wd, "bk"):
        tb = lambda p, r=.07, m="red": sweep(round_path(p, .12, 4), r, 10).mt(m); g = tb([(0, .75, 0), (0, 1.9, -.62), (0, 2.18, -.72)]) + tb([(0, .75, 0), (0, 2.0, .95)]) + tb([(0, 1.75, -.55), (0, 1.95, .92)]) + tb([(0, .75, 0), (0, .15, -.9)]) + tb([(0, 1.9, -.62), (0, .15, -.9)]) + tb([(0, 2.0, .95), (0, .15, 1.25)]) + tb([(-.45, .08, -.9), (.45, .08, -.9)], .08, "dark") + tb([(-.45, .08, 1.25), (.45, .08, 1.25)], .08, "dark") + tb([(0, 2.0, .95), (0, 2.75, .88)], .06, "chrome") + tb([(-.50, 2.86, .62), (-.50, 2.86, .95), (.50, 2.86, .95), (.50, 2.86, .62)], .055, "chrome") + hull([(x * .10, 2.22, .02) for x in (-1, 1)] + [(x * .28, 2.24, -.95) for x in (-1, 1)] + [(x * .24, 2.36, -.92) for x in (-1, 1)] + [(x * .08, 2.32, -.05) for x in (-1, 1)]).mt("dark"); Wd.bk = up(g, 45)
        c = extrude(gearpoly(30, .40, .045), .06, .01).ry(PI / 2).t(.16, 0, 0).mt("chrome") + box(.07, .56, .12, .02, 1).t(.24, .26, 0).mt("steel") + box(.07, .56, .12, .02, 1).t(-.24, -.26, 0).mt("steel") + cyl(.07, .6, n=12).rz(PI / 2).t(.3, 0, 0).mt("steel"); Wd.ck = up(c); Wd.pd = up(box(.32, .07, .24, .02, 1).mt("yellow"))
    S.add(Wd.bk, M); C = M @ T(0, .75, 0) @ RX(ph); S.add(Wd.ck, C)
    for sx, s_ in ((1, 1), (-1, -1)): p = pt(C, (sx * .42, s_ * .5, 0)); S.add(Wd.pd, T(*p) @ RY(math.atan2(M[0, 2], M[2, 2])))
def s4c(S, t, lt):  # like your leg on a pedal
    garage(S, t); ph = 1.2 + 6.4 * lt; yw = 1.20; M = T(-1.12, 0, .2) @ RY(yw); bike(S, M, ph); f = [(sx * .42, .75 + s_ * .5 * math.cos(ph) + .02, s_ * .5 * math.sin(ph), 0, 0) for sx, s_ in ((1, 1), (-1, -1))]
    Wd.R.draw(S, M=M @ T(0, 0, -.40) , crouch=-.86, feet=[(x, y - .0, z + .40, a, b) for x, y, z, a, b in f], hands=[(.50, 2.98, 1.05), (-.50, 2.98, 1.05)], lean=.22, look=(.5, .0), mood="joy", t=t); J = T(1.28, .10, -.7)
    table(S, J, wide=.62); eng(S, ph, J, head=False, camsh=False, fly=False, pot=True); e, a, fo = cam(lt, [(0, (1.5, 3.2, 9.6), (.10, 2.55, 0), 41), (1.5, (1.1, 2.9, 8.8), (.08, 2.50, 0), 41)]); return dict(e=e, a=a, f=fo)
def s4d(S, t, lt):
    garage(S, t); table(S); th = 1.0 + 6.5 * lt; eng(S, th, head=False, camsh=False, fly=False, pot=True); stars(S, (0, wy(0), .7), lt - .24, 8, 1.3, .15, .5, 6); a = (0, wy(.15), 0); az = lerp(1.05, .55, sm(lt, 0, 1.3)); e = orbit(a, 3.3, az, .55); return dict(e=e, a=a, f=36)
# 5 ---------------------------------------------------------------- half a turn and it stops
def th5(t):
    b = w(5, "bang"); h = w(5, "half")
    if t < b: return .10
    u = t - b
    if u < 1.35: x = u / 1.35; return .10 + 3.62 * (1 - (1 - x) ** 2.2)
    v = u - 1.35; return PI + .58 * math.cos(v * 6.5) * math.exp(-v * 2.2)
def s5a(S, t, lt):
    b = w(5, "bang"); u = t - b; garage(S, t); table(S, T(0, -.05 * bump(t, b, .2), 0)); th = th5(t); M, py = eng(S, th, head=False, camsh=False, fly=False, pot=True, fire=(u + .01) / .55 if u > 0 else None, seed=31); puffs(S, (0, wy(1.0), .3), u - .2, 9, .24, .9, .7, 1.1, "smoke", 12); 
    if u > .1: q = np.linspace(1.75, 1.75 - 3.4, 22); X = 1.12; arrow(S, "half", [pt(M, (X + .30, .80 * math.sin(z), .80 * math.cos(z) * 1.0)) for z in q], .055, "arrowy", lin(u, .15, 1.3)) if u < 2.2 else None
    behind(S, t, mood="scared" if 0 < u < .5 else "joy" if u < 1.5 else "worried", hands=[(.8, 3.2, .5), (-.8, 3.2, .5)] if .3 < u < 1.5 else None, look=(.4, .1)); l = max(0, 1 - max(u, 0) / .4) if u > 0 else 0; e, a, f = cam(lt, [(0, (3.0, 3.6, 6.9), (-.40, 2.80, 0), 38), (2.9, (3.1, 3.2, 6.1), (-.35, 2.70, 0), 38)]); e, a = shake(e, a, t, b, .15, .5); return dict(e=e, a=a, f=f, kw=dict(p1=((.2, wy(2.0), .6), (.9 * l, .5 * l, .15 * l), 2.4)), fx=dict(flash=.5 * max(0, 1 - u / .08) if u > 0 else 0))
def s5b(S, t, lt):  # he pokes it
    garage(S, t); table(S); po = abs(math.sin(lt * 5.2)) ** 2; th = PI + .30 * po * math.exp(-lt * .2); eng(S, th, head=False, camsh=False, fly=False, pot=True, t=t); p = pt(M1, (0.0, pin_y(th) + CR, .2)); R = Wd.R; sh = sm(lt, 1.15, 1.45); R.draw(S, pos=(-1.72, 0, .45), yaw=1.05, look=(-.12 - .55 * sh, .04), hands=[(-.0 + .75 * sh, 2.75 - .12 * po + .1 * sh, 1.45 - .85 * sh), (-.62 - .15 * sh, 2.05 + .75 * sh, .7 - .1 * sh)], mood="worried", lean=.14 * (1 - sh), t=t, tilt=.18 * sh)
    e, a, f = cam(lt, [(0, (1.6, 3.0, 5.9), (-.72, 2.85, 0), 38), (1.9, (1.0, 3.0, 5.5), (-.80, 2.95, 0), 38)]); return dict(e=e, a=a, f=f)
# 6 ---------------------------------------------------------------- the heavy wheel
def s6a(S, t, lt):  # he rolls it in
    garage(S, t); table(S); eng(S, PI, head=False, camsh=False, fly=False, pot=True); x = lerp(-5.6, -2.35, outc(lt / 1.6)); r = 1.12 * 1.0; E = Wd.E; M = T(x, r + .02, 1.55) @ RZ(-x / r) @ RY(PI / 2); S.add(E.fly, M); S.add(E.flymark, M)
    st = lt * 8; Wd.R.draw(S, pos=(x - 1.65, 0, 1.45), yaw=1.45, lean=.42, hands=[(.28, 2.05 + .05 * math.sin(st), 1.0), (-.28, 1.85 - .05 * math.sin(st), 1.0)], feet=[(.28, .12 * max(0, math.sin(st)), -.25 + .35 * math.cos(st)), (-.28, .12 * max(0, -math.sin(st)), -.25 - .35 * math.cos(st))], mood="angry", sweat=1.0, t=t, look=(-.25, -.1)); puffs(S, (x - .6, .1, 1.7), (lt * 1.0) % .5 + .05, 4, .14, .5, .2, .6, "smokew", int(lt / .5)); e, a, f = cam(lt, [(0, (-1.6, 2.7, 10.2), (-4.7, 2.2, .8), 40), (1.7, (.4, 2.9, 9.6), (-2.7, 2.35, .6), 40)]); e, a = shake(e, a, lt, 0, .015, 99); return dict(e=e, a=a, f=f)
def s6b(S, t, lt):  # hard to start, harder to stop
    garage(S, t); table(S); hs = w(6, "harder") - t0("6b") - .06; cx = -.97; pos = (cx - .02, 0, -1.72); c = V3(cx, wy(0), 0)
    if lt < hs:
        u = lt / hs; th = PI - .35 * inc(u); eng(S, th, head=False, camsh=False, pot=True); jt = .02 * math.sin(t * 46); Wd.R.draw(S, pos=pos, yaw=.0, lean=.34, hands=[(.20, 3.10 + jt, 1.30 + .2 * inc(u)), (-.20, 3.10 - jt, 1.30 + .2 * inc(u))], feet=[(.3, 0, .15), (-.3, 0, -.45)], mood="angry", sweat=1.0, t=t, look=(-.22, -.42), tilt=.06 * math.sin(t * 38)); puffs(S, (cx, .1, -1.7), lt % .55 + .04, 5, .14, .7, .2, .55, "smokew", int(lt / .55))
        e, a, f = cam(lt, [(0, (-2.9, 3.3, 6.8), (-.92, 2.95, 0), 38), (hs, (-2.5, 3.1, 5.8), (-.92, 3.0, 0), 38)])
    else:
        v = lt - hs; th = PI - .35 + 13.0 * v; eng(S, th, head=False, camsh=False, pot=True); rl = .34; ph = lambda q: 1.9 * inc(min(q, rl) / rl) ** .8; A0 = T(*pos) @ RX(.22); G0 = lambda q: T(*c) @ RX(ph(q)) @ T(*(-c)) @ A0; k = v - rl
        if k <= 0: M = G0(v)
        else: P = G0(rl); m = pt(P, (0, 2.3, 0)); M = T(3.3 * k, 3.4 * k - 5.2 * k * k, 3.6 * k) @ T(*m) @ RX(8.5 * k) @ RZ(2.0 * k) @ T(*(-m)) @ P
        Wd.R.draw(S, M=M, hands=[(.22, 3.15, 1.25), (-.22, 3.15, 1.25)] if k < 0 else [(1.0, 3.3 + .3 * math.sin(t * 30), .3), (-1.0, 3.3 - .3 * math.sin(t * 30), .3)], feet=[(.35 + .2 * math.sin(t * 24), .2, -.3 + .3 * math.sin(t * 21)), (-.35, .2, -.2 - .3 * math.sin(t * 21))], mood="scared", t=t, look=(0, -.15)); puffs(S, (cx, 3.4, .4), k, 8, .18, .8, .3, .6, "smokew", 7)
        e, a, f = cam(v, [(0, (-2.6, 3.6, 7.6), (-.75, 3.1, 0), 40), (1.0, (-2.2, 3.2, 8.6), (-.5, 3.3, 0), 42)]); e, a = shake(e, a, lt, 0, .02, 99)
    return dict(e=e, a=a, f=f)
def s6c(S, t, lt):  # one bang, and the wheel brings the piston back
    garage(S, t); table(S); b = .10; th = .12 + 7.2 * max(0, lt - b); M, py = eng(S, th, head=False, camsh=False, pot=True, fire=(lt - b) / .42 if lt > b else None, seed=5); q = [z for z in np.linspace(1.3, 1.3 - 5.2, 34)]; arrow(S, "wh", [pt(M, (-1.78, .93 * math.sin(z), .93 * math.cos(z))) for z in q], .06, "arrowy", lin(lt, .15, .9)); up_ = sm(lt, w(6, "piston") - t0("6c") - .15, w(6, "up") - t0("6c"))
    e, a, f = cam(lt, [(0, (-3.2, 3.9, 5.4), (-.38, 2.90, 0), 38), (1.9, (-2.6, 3.7, 4.9), (-.32, 3.0, 0), 38)]); e, a = shake(e, a, lt, b, .08, .4); return dict(e=e, a=a, f=f)
def s6d(S, t, lt):
    garage(S, t); table(S); th = 2.0 + 8.0 * lt; eng(S, th, head=False, camsh=False, pot=True); k = w(6, "flywheel") - t0("6d"); a = (-.97, wy(0), 0); stars(S, (-1.2, wy(.2), .9), lt - k, 10, 1.5, .17, .5, 8); az = lerp(-1.15, -.70, sm(lt, 0, 1.4)); e = orbit(a, 3.9, az, .75); Wd.R.draw(S, pos=(.35, 0, -2.1), yaw=-.3, t=t, mood="smug", look=(-.4, .1), hands=[(.35, 2.35, .62), (-.35, 2.2, .66)]); return dict(e=e, a=a, f=38)
def s6e(S, t, lt):  # without it: bang, and silence
    garage(S, t); table(S); po = w(6, "forget") - t0("6e") + .02; b = w(6, "bang") - t0("6e"); si = w(6, "silence") - t0("6e"); fl = lt < po + .18; u = lt - b; th = .10 if u < 0 else (.10 + 3.3 * (1 - (1 - cl(u / .7)) ** 2.2)); th = th if u < .7 else PI + .26 * math.cos((u - .7) * 8) * math.exp(-(u - .7) * 3.5)
    eng(S, th if not fl else .10, head=False, camsh=False, fly=False, pot=True, fire=u / .5 if u > 0 else None, seed=61); E = Wd.E
    if lt < po + .55: k = lt - po - .15; F = M1 @ T(-1.35, 0, 0) @ RX(.1); F = F if k < 0 else T(-7.5 * k, 2.0 * k - 7 * k * k, 1.2 * k) @ F; S.add(E.fly, F); S.add(E.flymark, F); S.add(E.nut, F @ T(-.25, 0, 0))
    puffs(S, (-1.0, wy(0), .2), lt - po - .15, 9, .24, 1.0, .3, .7, "smokew", 17); puffs(S, (0, wy(1.0), .3), u - .15, 8, .2, .7, .8, 1.3, "smoke", 18); tb = lt - si - .10
    if tb > 0: x = -5.0 + 4.6 * tb; r = .55; S.add(Wd.tumble, T(x, r + .30 * abs(math.sin(tb * 5.5)), 2.1) @ RZ(-x / r) @ g3S(r))
    behind(S, t, mood="calm" if u < 0 else "scared" if u < .4 else "tired", look=(.35, .1) if tb < .5 else (.35 - .9 * sm(tb, .5, .8) + 1.3 * sm(tb, 1.0, 1.7) * 0, .12), blink=(t % 1.1) < .12); l = max(0, 1 - max(u, 0) / .4) if u > 0 else 0; e, a, f = cam(lt, [(0, (2.2, 3.7, 7.0), (-.60, 2.75, 0), 38), (3.2, (1.6, 3.2, 8.2), (-.65, 2.45, 0), 38)]); e, a = shake(e, a, lt, b, .14, .4); return dict(e=e, a=a, f=f, kw=dict(p1=((.2, wy(2.0), .6), (.9 * l, .5 * l, .15 * l), 2.4)), fx=dict(flash=.4 * max(0, 1 - u / .08) if u > 0 else 0))
def t0(k): return SC0[k] if k in SC0 else SC0[str(k)]
SC0 = {"0": 0.0, "1": 4.28, "2a": 6.80, "2b": w(2, "bang") - .06, "2c": 9.92, "2d": 11.28, "3a": 13.80, "3b": 16.40, "3c": 17.45, "4a": 20.12, "4b": 22.48, "4c": 24.24, "4d": 25.68, "5a": 27.00, "5b": 29.86, "6a": 31.78, "6b": 33.30, "6c": 35.44, "6d": 37.26, "6e": 38.56, "7a": 41.66}
F1 = [("0", s0), ("1", s1), ("2a", s2a), ("2b", s2b), ("2c", s2c), ("2d", s2d), ("3a", s3a), ("3b", s3b), ("3c", s3c), ("4a", s4a), ("4b", s4b), ("4c", s4c), ("4d", s4d), ("5a", s5a), ("5b", s5b), ("6a", s6a), ("6b", s6b), ("6c", s6c), ("6d", s6d), ("6e", s6e)]
