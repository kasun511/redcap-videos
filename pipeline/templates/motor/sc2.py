# sc2.py : from the old smoke to the brakes
import sc1
from sc1 import *
def gas(S, M, yc, mat_, k, t, top=ROOF, n=12, seed=3, r=(.13, .21), obj=3160):
    """soft balls that fill the space over the piston"""
    if k <= .02: return
    q = random.Random(seed); g = max(.05, top - yc)
    for i in range(n): a = q.uniform(0, TAU); rd = q.uniform(.02, .34); rr = q.uniform(*r) * k; s = min(1, g / .5); S.add(Wd.sph[1], M @ T(rd * math.sin(a + t * 1.2), yc + g * ((i * .618) % 1 * .84 + .08), rd * math.cos(a + t * 1.2)) @ g3S(rr, rr * (.35 + .65 * s), rr), obj=obj, mat=mat_, flags=1)
INP = [(-1.45, 3.75, .10), (-1.42, 3.25, .12), (-1.15, 3.03, .14), (-.72, 3.0, .16), (-.38, 2.88, .16), (-.44, 2.58, .22), (-.36, 2.20, .26), (-.15, 1.85, .28)]
OUTP = [(.12, 1.85, .28), (.36, 2.25, .26), (.45, 2.58, .22), (.38, 2.88, .16), (.72, 3.0, .16), (1.15, 3.03, .14), (1.42, 2.75, .05)]
def chaik(P, n=3):
    P = np.asarray(P, float)
    for _ in range(n): A, B = P[:-1] * .75 + P[1:] * .25, P[:-1] * .25 + P[1:] * .75; Q = np.empty((2 * len(A), 3)); Q[0::2] = A; Q[1::2] = B; P = np.r_[P[:1], Q, P[-1:]]
    return P
INP, OUTP = chaik(INP), chaik(OUTP)
wp = lambda P, M=M1: [pt(M, p) for p in P]
UPY = 1.95
def crate(S, x, z): S.add(up_box("crate", 1.9, UPY, 1.2, "wood"), T(x, UPY / 2, z - .1))
def over(S, t, x=-.15, z=-1.62, **k): crate(S, x, z); q = dict(pos=(x, UPY, z), yaw=.10, t=t); q.update(k); return Wd.R.draw(S, **q)
# 7 ---------------------------------------------------------------- old smoke, two doors
def s7a(S, t, lt):
    garage(S, t); table(S); f = w(7, "full") - t0("7a"); th = 2.6 + .5 * sm(lt, 0, .8); M, py = eng(S, th, head=False, camsh=False, pot=True, smoke=sm(lt, .15, f + .1) * 1.05, t=t); puffs(S, (0, wy(.95), .45), (lt * .9) % .9 + .1, 7, .20, .9, -.1, .9, "smoke", int(lt * .9 / .9) + 3, (.2, -.6, 1)); sp = w(7, "smoke") - t0("7a"); wv = math.sin(lt * 17)
    behind(S, t, mood="worried", look=(.05 + .1 * wv * .3, .0), hands=[(.42 + .30 * wv, 3.35, .98), (-.72, 1.9, .3)], tilt=-.1, lean=-.06); e, a, f = cam(lt, [(0, (2.3, 3.7, 6.6), (-.52, 3.0, 0), 37), (2.0, (1.7, 3.6, 5.6), (-.42, 3.12, 0), 36)]); return dict(e=e, a=a, f=f)
def s7b(S, t, lt):
    garage(S, t); table(S); E = Wd.E; a1, a2, rf = (w(7, k) - t0("7b") for k in ("two", "doors", "roof")); new = lt > rf + .02; dh = 2.6 * bounce((lt - rf + .22) / .5) if lt > rf - .22 else 9
    if not new: M, py = eng(S, PI, head=False, camsh=False, pot=True, smoke=1.0, t=t)
    else: M, py = eng(S, PI, camsh=False, chain=False, smoke=1.0, t=t, dhead=0, head=False, pipes=False)
    if dh < 8: Mh = M @ T(0, dh, 0); S.add(E.head, Mh); S.add(E.plug, Mh @ T(0, 2.56, 0))
    for i, (tm, x) in enumerate(((a1, -.235), (a2, .235))):
        u = lt - tm + .04
        if 0 < u and not new: S.add(up_box("hole", .01, .01, .01, "dark") if False else holem(), M @ T(x, ROOF + .012, 0)); puffs(S, pt(M, (x, ROOF + .1, 0)), u, 5, .10, .4, .9, .7, "smoke", 30 + i); sparks(S, pt(M, (x, ROOF + .05, .1)), u, 12, 3.0, .35, 9 + i)
        if 0 < u < .9: S.add(discm(), M @ T(x * (1 + 2.2 * u), ROOF + .05 + 3.6 * u - 5.5 * u * u, .5 * u) @ RX(u * 11) @ RZ(u * 6))
    puffs(S, (0, wy(1.9), .2), lt - rf - .0, 12, .30, 1.2, .3, .6, "smokew", 35); hp = [(.55, 3.15, .95), (-.55, 3.15, .95)] if lt < rf else [(.8, 3.5, .5), (-.8, 3.5, .5)]; behind(S, t, mood="wow" if lt < rf else "joy", hands=hp); e, a, f = cam(lt, [(0, (1.7, 6.3, 4.6), (-.25, 3.85, 0), 37), (1.6, (1.9, 5.4, 5.2), (-.25, 3.75, 0), 37)]); e, a = shake(e, a, lt, rf + .03, .08, .35); return dict(e=e, a=a, f=f)
def holem():
    if not hasattr(Wd, "hol"): Wd.hol = up(cyl(.175, .015, n=26).mt("eye")); Wd.dis = up(cyl(.17, .05, .01, 26).mt("enamel"))
    return Wd.hol
def discm(): holem(); return Wd.dis
def s7c(S, t, lt):  # in: air and petrol
    garage(S, t); table(S); d = 1.6; u = sm(lt, .05, 1.45); th = 2 * PI + PI * u; M, py = eng(S, th, camsh=False, chain=False, cyc=th, lifts=(.24 * math.sin(PI * cl(lt / 1.6)) ** .5, 0), t=t); gas(S, M, py + CR, "water", .55 * sm(lt, .5, 1.3), t, n=9)
    for i in range(3): q = (lt * .95 + i / 3) % 1; arrow(S, "in%d" % i, wp(INP), .042, "arrowb", cl(q * 1.4), 2.2, tail=cl(q * 1.4 - .42))
    pe = w(7, "petrol") - t0("7c") - .15
    for i in range(7):
        q = (lt - pe) * 1.5 - i * .13
        if 0 < q < 1: P = resamp(np.array(wp(INP)), 30); S.add(Wd.E.drop, T(*(P[int(q * 29)] + V3(0, 0, .05))) @ g3S(.75), mat="petrol", flags=1)
    e, a, f = cam(lt, [(0, (.2, 4.7, 4.3), (-.12, wy(2.55), 0), 36), (1.7, (.5, 4.3, 3.7), (-.05, wy(2.25), 0), 36)]); return dict(e=e, a=a, f=f)
def s7d(S, t, lt):  # out: the smoke
    garage(S, t); table(S); u = sm(lt, .0, 1.0); th = PI + PI * u; M, py = eng(S, th, camsh=False, chain=False, cyc=th, lifts=(0, .24 * math.sin(PI * cl(.12 + lt / 1.25)) ** .5), smoke=1.0 * (1 - .75 * sm(lt, .2, 1.0)), t=t)
    for i in range(3): q = (lt * 1.25 + i / 3) % 1; arrow(S, "ou%d" % i, wp(OUTP), .042, "arrowg", cl(q * 1.4), 2.2, tail=cl(q * 1.4 - .42))
    for i in range(2): puffs(S, pt(M, (1.62, 1.5, -1.7)), (lt + i * .3) % .9 + .02, 6, .22, .9, .6, .9, "smoke", i + int((lt + i * .3) / .9) * 3, (.6, .1, -.5))
    e, a, f = cam(lt, [(0, (.9, 4.4, 4.2), (.12, wy(2.4), 0), 36), (1.2, (1.5, 4.5, 4.2), (.22, wy(2.5), 0), 36)]); return dict(e=e, a=a, f=f)
def s7e(S, t, lt):
    garage(S, t); table(S); q = lt * 9.0; li, le = .24 * max(0, math.sin(q)), .24 * max(0, -math.sin(q)); M, py = eng(S, PI, camsh=False, chain=False, lifts=(li, le), t=t, pipes=True); stars(S, (0, wy(3.35), .1), lt - w(7, "valves") + t0("7e"), 7, 1.3, .10, .45, 41); e, a, f = cam(lt, [(0, (.9, 4.6, 3.3), (0, wy(3.0), 0), 33), (1.3, (.35, 4.7, 3.0), (0, wy(3.05), 0), 33)]); return dict(e=e, a=a, f=f)
# 8 ---------------------------------------------------------------- the bar full of bumps
def s8a(S, t, lt):
    garage(S, t); table(S); q = lt * 11; li, le = .22 * max(0, math.sin(q)), .22 * max(0, -math.sin(q)); M, py = eng(S, PI, camsh=False, chain=False, lifts=(li, le), t=t); crate(S, -.15, -1.75); hx = [pt(M, (x, ROOF + 1.28 - l, 0)) for x, l in ((.235, le), (-.235, li))]; P = (-.10, 2.42, -1.42); B = np.linalg.inv(T(*P) @ RY(.12)); h = [tuple(pt(B, hx[0] + V3(.06, .10, -.05))), tuple(pt(B, hx[1] + V3(-.06, .10, -.05)))]
    Wd.R.draw(S, pos=P, yaw=.12, hands=h, mood="worried", look=(.05 + .30 * math.sin(lt * 6), .24), lean=.16, t=t, tilt=.1); e, a, f = cam(lt, [(0, (1.6, 5.6, 6.9), (-.10, 5.05, 0), 38), (1.0, (1.1, 5.5, 6.2), (-.08, 5.10, 0), 38)]); return dict(e=e, a=a, f=f)
def s8b(S, t, lt):
    garage(S, t); table(S); do = w(8, "does") - t0("8b"); ba = w(8, "bar") - t0("8b"); th = 5.2 * lt; dc = 2.2 * bounce((lt + .05) / .42); eng(S, th, cyc=th + 1.0, dcam=dc, t=t, chain=True); stars(S, (.75, wy(3.8), .3), lt - .20, 8, 1.1, .15, .4, 44)
    e, a, f = cam(lt, [(0, (3.6, 3.2, 3.6), (.55, wy(.9), 0), 36), (ba - .1, (3.3, 5.3, 3.4), (.45, wy(3.3), 0), 35), (2.4, (1.3, 5.6, 3.1), (.02, wy(3.55), 0), 32)]); return dict(e=e, a=a, f=f)
# 9 ---------------------------------------------------------------- it runs, and it jumps
def jolt(th): return max(0, math.sin((th % (4 * PI)) / 1.25)) ** 2 if (th % (4 * PI)) < 1.25 * PI else 0
def s9a(S, t, lt):
    garage(S, t); th = 13 * lt + .2; j = jolt(th); J = T(0, .05 * j, 0) @ RZ(.012 * j); table(S, J); c = th % (4 * PI); eng(S, th, J, cyc=th, fire=c / (PI * 1.05) if c < PI * 1.05 else None, seed=int(th / (4 * PI)), t=t)
    for i in range(3): u = (lt + i * .28) % .84; puffs(S, (1.25, wy(1.5), -1.3), u, 5, .2, .9, .9, .8, "smoke", i + 3 * int((lt + i * .28) / .84), (.8, .3, -.2))
    behind(S, t, mood="joy", hands=[(.8, 3.45 + .15 * math.sin(t * 18), .5), (-.8, 3.45 - .15 * math.sin(t * 18), .5)]); e, a, f = cam(lt, [(0, (2.7, 4.3, 8.2), (-.42, 3.15, 0), 40), (1.3, (2.2, 4.1, 7.2), (-.35, 3.25, 0), 39)]); return dict(e=e, a=a, f=f)
def cyc9(t):  # crank angle that follows the four words
    K = [(w(9, "in") - .06, 2 * PI), (w(9, "squeeze") - .06, 3 * PI), (w(9, "bang") - .02, 4 * PI), (w(9, "out") - .04, 5 * PI), (w(9, "out") + .58, 6 * PI)]
    if t <= K[0][0]: return 2 * PI - .15 * (K[0][0] - t)
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: u = (t - a) / (b - a); return x + (y - x) * ((1 - (1 - u) ** 2.4) if x == 4 * PI else u * u * (3 - 2 * u))
    return 6 * PI
def s9b(S, t, lt):
    garage(S, t); table(S); c = cyc9(t); b = w(9, "bang") - .02; u = t - b; M, py = eng(S, c, cyc=c, fire=u / .55 if 0 < u < .55 else None, seed=91, t=t); s = c / PI; yc = py + CR
    if s < 4: gas(S, M, yc, "water", .75 * sm(s, 2.25, 2.95) * (1 if s < 3 else 1 - .28 * (s - 3)), t, n=12)
    if 2.02 < s < 3.0:
        for i in range(2): q = (s - 2.0) * 1.35 - i * .42; arrow(S, "in%d" % i, wp(INP), .042, "arrowb", cl(q * 1.4), 2.2, tail=cl(q * 1.4 - .45)) if q > 0 else None
    if 3.05 < s < 3.98: [arrow(S, "sq%d" % i, wp([(x, .55, .62), (x, 1.05 + .3 * (s - 3), .62)]), .05, "arrowy", 1.0, 2.0) for i, x in enumerate((-.25, .25))]
    if s > 4.95:
        gas(S, M, yc, "smoke", 1.0 * (1 - .5 * sm(s, 5.2, 6)), t, n=11, r=(.15, .24))
        for i in range(2): q = (s - 5.0) * 1.35 - i * .42; arrow(S, "ou%d" % i, wp(OUTP), .042, "arrowg", cl(q * 1.4), 2.2, tail=cl(q * 1.4 - .45)) if q > 0 else None
    l = max(0, 1 - u / .4) if u > 0 else 0; e, a, f = cam(lt, [(0, (1.1, 4.2, 4.5), (0, wy(1.95), 0), 38), (2.5, (.75, 4.0, 4.1), (0, wy(1.98), 0), 38)]); e, a = shake(e, a, t, b, .12, .4); return dict(e=e, a=a, f=f, kw=dict(p1=((.1, wy(2.0), .7), (.9 * l, .5 * l, .15 * l), 2.0)), fx=dict(flash=.4 * max(0, 1 - u / .08) if u > 0 else 0))
class Goat:
    def __init__(s):
        U = up; s.body = U(ball(.62, 30, 18).sc(.82, .88, 1.38).mt("goat"), 60); s.leg = U(sweep([(0, 0, 0), (0, -.45, .03), (0, -.86, 0)], [.15, .11, .085], 11).mt("goat") + cyl(.10, .16, .02, 12, .085).t(0, -1.02, 0).mt("goat2"), 60); s.neck = U(sweep([(0, 0, 0), (0, .55, .30)], [.32, .24], 14).mt("goat"), 60)
        s.head = U(hull([(x * .20, y, z) for x in (-1, 1) for y, z in ((.20, -.16), (-.20, -.14), (.17, .12), (-.22, .10))] + [(x * .13, y, .52) for x in (-1, 1) for y in (-.02, -.22)]).mt("goat"), 24); s.horn = U(sweep([(0, 0, 0), (.05, .28, -.06), (.12, .46, -.24), (.18, .46, -.46)], [.085, .075, .055, .02], 10).mt("goat2"), 60); s.ear = U(ball(.17, 12, 8).sc(1.3, .35, .6).mt("goat"), 60); s.beard = U(lathe([(0, 0), (.10, 0), (.0, -.36)], 10).mt("goat2") if False else lathe([(0, -.36), (.10, 0), (0, .02)], 10).mt("goat2"), 60)
        s.eye = U(ball(.085, 14, 9).mt("yellow"), 60); s.pup = U(box(.09, .028, .02).mt("eye")); s.brow = U(box(.20, .05, .06, .02, 1).mt("goat2")); s.tail = U(sweep([(0, 0, 0), (0, .20, -.14)], [.09, .03], 8).mt("goat"), 60); s.nos = U(ball(.03, 8, 5).mt("eye"), 60)
    def draw(s, S, M, t, kick=0.0, legs=(0, 0, 0, 0), look=0.0, nod=0.0):
        A = lambda m, Q, k=0: S.add(m, M @ Q, obj=6000 + k); A(s.body, T(0, 1.36, 0)); i = 0
        for z in (.52, -.55):
            for x in (.27, -.27): A(s.leg, T(x, 1.05, z) @ RX(legs[i]), 1 + i); i += 1
        A(s.neck, T(0, 1.62, .55), 0); H_ = T(0, 2.28, .92) @ RY(look) @ RX(nod); A(s.head, H_, 7); A(s.tail, T(0, 1.65, -.80) @ RX(.4 * math.sin(t * 15)), 8); A(s.beard, H_ @ T(0, -.22, .34), 9)
        for x in (1, -1): A(s.horn, H_ @ T(x * .11, .18, -.02) @ g3S(x, 1, 1), 10); A(s.ear, H_ @ T(x * .30, .08, -.08) @ RZ(-x * .35), 11); A(s.eye, H_ @ T(x * .185, .06, .16), 12); A(s.pup, H_ @ T(x * .262, .06, .19) @ RY(x * 1.2), 13); A(s.brow, H_ @ T(x * .19, .155, .20) @ RY(x * 1.1) @ RZ(x * -.42), 14); A(s.nos, H_ @ T(x * .06, -.08, .53), 15)
def s9c(S, t, lt):
    if not hasattr(Wd, "goat"): Wd.goat = Goat()
    garage(S, t); ju = w(9, "jumps") - t0("9c") - .34; th = 13 * lt; big = sm(lt, ju - .25, ju + .15); P = .62; q = ((lt - ju) % P) / P; h = 4 * q * (1 - q); c = th % (4 * PI); j = jolt(th); k = int((lt - ju) // P)
    J = T(1.02 * big, .10 * j * (1 - big) + .95 * h * big, -.2) @ RY((-.18 + .22 * (k % 2)) * big) @ RZ(.02 * j + big * .30 * math.cos(q * TAU) * (1 if k % 2 else -1) * .6) @ RX(big * .16 * math.sin(q * TAU)); lg = [big * .5 * math.sin(q * TAU + i) for i in range(4)]; table(S, J, legs=lg); eng(S, th, J, cyc=th, fire=c / (PI * 1.05) if c < PI * 1.05 else None, seed=int(th / (4 * PI)), t=t)
    puffs(S, (.95, .1, .4), (lt - ju) % P + .02, 8, .2, 1.3, .1, .5, "smokew", k + 70) if big > .9 else None
    if big > .02: gx = lerp(-7.5, -1.62, outc((lt - ju + .3) / .55)); q2 = ((lt - ju + .04) % P) / P; h2 = 4 * q2 * (1 - q2); Wd.goat.draw(S, T(gx, .85 * h2, 1.0) @ RY(.62) @ RX(-.34 * math.cos(q2 * TAU)) @ g3S(1.15), t, legs=[-.7 * h2, -.5 * h2, .8 * h2, .6 * h2], look=.35, nod=.25 * math.sin(q2 * TAU)); puffs(S, (gx, .1, 1.0), (lt - ju) % P + .02, 6, .16, .9, .1, .45, "smokew", k + 90)
    Wd.R.draw(S, pos=(-1.55, 0, -2.0) if big < .5 else (-1.35, 2.47, -5.45), yaw=.35 if big < .5 else .12, t=t, mood="joy" if big < .3 else "scared", look=(.3 * math.sin(lt * 9) * big + .15, .05), hands=[(.52, 3.75, .32), (-.52, 3.75, .32)] if big > .3 else [(.7, 2.4, .5), (-.7, 2.4, .5)], sweat=big); e, a, f = cam(lt, [(0, (2.6, 4.2, 8.4), (-.2, 3.0, 0), 40), (ju + .15, (1.0, 3.6, 13.6), (-.10, 3.15, 0), 40), (4.0, (.5, 3.3, 12.8), (-.10, 3.15, 0), 40)]); e, a = shake(e, a, (lt - ju) % P, 0, .05 * big, .3); return dict(e=e, a=a, f=f)
# 10 --------------------------------------------------------------- four of them
K4 = .56; Y4 = YT + 1.66 * K4; M4 = T(-.02, Y4, 0) @ g3S(K4); w4 = lambda y: Y4 + y * K4
def unit4(S, th, M, i, dy, t, fire=True, camsh=True, heat=0.0):
    E = Wd.E; P = M @ T(XS4[i], dy, 0); a = th + THROW[i]; py = pin_y(a % TAU); cyc = (th - FIRE_AT[i]) % (4 * PI); S.add(E.piston, P @ T(0, py, 0), obj=50 + i); S.add(E.rings, P @ T(0, py, 0), obj=60 + i); S.add(E.rod, P @ frame_to((0, RC * math.cos(a), RC * math.sin(a)), (0, py, 0), (0, 0, 1)), obj=70 + i); S.add(E.headc, P); S.add(E.plug, P @ T(0, 2.56, 0)); li, le = E.ventil(cyc); E.valve(S, P, -.235, li, "I"); E.valve(S, P, .235, le, "E")
def s10a(S, t, lt):
    garage(S, t); table(S, wide=1.38); E = Wd.E; f = w(10, "build") - t0("10a"); ts = [f + .02 + .20 * i for i in range(4)]; cd = f + .95; run = w(10, "turns") - t0("10a") - .35; th = 9.5 * max(0, lt - run) ** 1.15 + .0
    if lt < cd + .30:
        for m in (E.crank4, E.sleeve4, E.block4, E.jback, E.case4, E.pan4): S.add(m, M4 if m != E.crank4 else M4 @ RX(th))
        for i in range(4):
            u = (lt - ts[i] + .28) / .50
            if u > 0: dy = 5.5 * bounce(u); unit4(S, th, M4, i, dy, t); stars(S, pt(M4, (XS4[i], 2.6, .5)), lt - ts[i], 5, .7, .11, .35, 50 + i)
        F = M4 @ T(-3.20, 0, 0) @ RX(th); S.add(E.fly, F); S.add(E.flymark, F); u = (lt - cd + .25) / .45
        if u > 0: dy = 4 * bounce(u); Mc = M4 @ T(0, dy, 0); cy = ROOF + 1.32; S.add(E.shaft4, Mc @ T(0, cy, 0)); [S.add(E.cambr, Mc @ T(x, cy, 0)) for x in (-2.6, -1.3, 0, 1.3, 2.6)]; [E.lobes(S, Mc @ T(XS4[i], 0, 0), 0, cy, ((th - FIRE_AT[i]) % (4 * PI)) / 2) for i in range(4)]; S.add(E.spk1, M4 @ T(2.95, 0, 0)); S.add(E.spk2, Mc @ T(2.95, cy, 0)); E.chain(S, M4, 2.95, cy + dy, th)
    else: eng4(S, th, M4, t=t, fire=lt > run)
    over(S, t, mood="joy", hands=[(.85, 3.6, .3), (-.85, 3.6, .3)], look=(.0, .12)); e, a, fo = cam(lt, [(0, (2.6, 5.1, 9.8), (-.10, 3.45, 0), 42), (2.3, (1.5, 4.5, 8.6), (-.05, 3.45, 0), 42)])
    for i in range(4): e, a = shake(e, a, lt, ts[i] + .02, .035, .2)
    return dict(e=e, a=a, f=fo)
def s10b(S, t, lt):
    garage(S, t); table(S, wide=1.38); th = 9.5 * lt + 11; eng4(S, th, M4, t=t); h = (.46, 3.05 + .05 * math.sin(t * 2), .95); over(S, t, mood="smug", hands=[h, (-.7, 2.6, .5)], look=(.12, .05), lean=-.04); p = Wd.R.hp[0]; S.add(Wd.cup, T(p[0] - .02, p[1] - .16, p[2] + .24) @ RY(2.6) @ g3S(.95)); puffs(S, (p[0], p[1] + .30, p[2] + .24), (lt * .8) % .9 + .05, 3, .07, .15, .55, .8, "smokew", int(lt * .8 / .9) + 9)
    i4 = [(th - FIRE_AT[i]) % (4 * PI) for i in range(4)]; k = int(np.argmin(i4)); pr = i4[k] / PI; py = pin_y((th + THROW[k]) % TAU)
    arrow(S, "push", [pt(M4, (XS4[k], py + 1.35, .72)), pt(M4, (XS4[k], py + .62, .72))], .075, "arrowy", 1.0, 2.1); e, a, f = cam(lt, [(0, (-1.7, 4.3, 8.4), (-.12, 3.45, 0), 42), (1.8, (1.2, 4.3, 8.0), (-.05, 3.45, 0), 42)]); return dict(e=e, a=a, f=f)
# 11 --------------------------------------------------------------- too hot
def s11a(S, t, lt):
    garage(S, t); table(S, wide=1.38); th = 7.5 * lt + PI * .35; he = .72 * sm(lt, .3, 2.6); eng4(S, th, M4, t=t, heat=he); l = .45 + .25 * math.sin(t * 9); e, a, f = cam(lt, [(0, (.9, 3.8, 4.9), (.0, w4(1.9), 0), 38), (2.7, (.45, 3.5, 3.0), (-.36, w4(1.95), 0), 36)]); return dict(e=e, a=a, f=f, kw=dict(p1=((0, w4(2.0), .9), (.55 * l * he * 1.6, .22 * l * he * 1.6, .05 * l), 2.4)))
def s11b(S, t, lt):  # the pistons go soft
    garage(S, t); table(S, wide=1.38); me = w(11, "melts") - t0("11b"); k = sm(lt, me - .45, me + 1.0); th = 7.5 * 2.7 + PI * .35 + 5.0 * (lt - .22 * lt * lt if lt < 2.27 else 1.13); eng4(S, th, M4, t=t, heat=.72 + .25 * k, sag=1.25 * k, fire=lt < me + .3)
    for i in range(4):
        py = pin_y((th + THROW[i]) % TAU); q = random.Random(i)
        for j in range(4): u = ((lt - me) * 1.1 + j * .27 + i * .11) % 1; S.add(Wd.E.drop, M4 @ T(XS4[i] + q.uniform(-.38, .38), py - .33 - 1.6 * u * u, .36) @ g3S(1.25 * min(1, u * 5) * k), mat="oil", heat=.55, flags=1) if lt > me - .1 else None
    over(S, t, mood="tired", sweat=1.0, look=(.1, .20), hands=[(.52 + .20 * math.sin(t * 16), 3.25, .75), (-.7, 2.6, .4)], tint=(1, .93, .90), lean=.10); e, a, f = cam(lt, [(0, (.6, 3.8, 5.8), (-.10, w4(1.9), 0), 38), (1.2, (.4, 3.9, 6.8), (-.08, 3.25, 0), 41), (2.6, (.2, 4.0, 7.4), (-.08, 3.40, 0), 42)]); return dict(e=e, a=a, f=f, kw=dict(p1=((0, w4(1.7), 1.0), (.5, .20, .05), 2.6)))
def s11c(S, t, lt):  # water
    garage(S, t); table(S, wide=1.38); wa = w(11, "water") - t0("11c"); ar = w(11, "around") - t0("11c"); wt = sm(lt, wa - .28, wa + .30); th = 6 + 9.0 * lt; he = .95 * (1 - sm(lt, wa - .05, wa + .55)); rd = 1 - bounce((lt - ar + .32) / .55) if lt > ar - .32 else 0; eng4(S, th, M4, t=t, heat=he, water=max(wt, .001), rad=rd if rd > .001 else 0, fire=True, fan=t * 16)
    for i in range(5): a, b = Wd.E.jackx[i]; puffs(S, pt(M4, ((a + b) / 2, 2.62, .1)), lt - wa - .08 * i, 6, .17, .7, 1.3, 1.1, "smokew", 60 + i)
    if rd > .9: [arrow(S, "wt", [pt(M4, p) for p in [(2.75, 3.45, .35), (3.4, 3.55, .35), (4.0, 3.2, .7), (4.6, 3.05, .7)]], .07, "arrowr", lin(lt, ar + .25, ar + .6)), arrow(S, "wb", [pt(M4, p) for p in [(4.6, -.35, .2), (3.9, -.25, .2), (3.45, .65, .2), (2.75, .80, .2)]], .07, "arrowb", lin(lt, ar + .4, ar + .75))]
    e, a, f = cam(lt, [(0, (.8, 3.6, 5.2), (.0, w4(1.7), 0), 38), (ar - .1, (1.8, 3.7, 6.2), (.4, w4(1.7), 0), 39), (1.95, (5.6, 4.1, 9.3), (1.22, w4(1.55), 0), 41)]); return dict(e=e, a=a, f=f)
# 12 --------------------------------------------------------------- dry metal, oil
def s12a(S, t, lt):
    garage(S, t); table(S, wide=1.38); st = w(12, "weld") - t0("12a") + .55; v = lt if lt < st else st; th = 5.5 * v + .35 * math.sin(v * 23) * (1 if lt < st else 0) + 1.0; k = sm(lt, .2, st); eng4(S, th, M4, t=t, hot=[0, 0, .85 * k, 0], water=1, fire=False); i = 2; py = pin_y((th + THROW[i]) % TAU); M = M4 @ T(XS4[i], 0, 0)
    for sx in (-1, 1):
        for q in range(2):
            u = (lt * 3.2 + q * .5 + (.25 if sx > 0 else 0)) % 1 * .34
            if lt < st: sparks(S, pt(M, (sx * .47, py + .1, .22)), u, 9, 2.6, .34, int(lt * 3.2 + q) + 7 * sx, (sx * -.35, .2 - .6 * math.sin(th), 1.0), .7)
    puffs(S, pt(M, (0, py + .5, .3)), lt - st, 9, .18, .7, 1.2, 1.3, "smoke", 77); stars(S, pt(M, (0, py + .2, .6)), lt - st, 7, .9, .13, .45, 78); jit = .012 * math.sin(t * 90) * (lt < st); e, a, f = cam(lt, [(0, (1.5, 3.6, 4.0), (.30, w4(1.8), 0), 37), (3.5, (1.1, 3.4, 2.7), (.36, w4(1.65), 0), 35)]); e, a = shake(e, a, lt, st, .10, .4); return dict(e=(e[0] + jit, e[1] + jit, e[2]), a=a, f=f)
def s12b(S, t, lt):
    garage(S, t); table(S, wide=1.38); oi = w(12, "oil") - t0("12b"); k = sm(lt, .15, oi + .2); th = 3.4 + 8 * max(0, lt - .25); eng4(S, th, M4, t=t, water=1, oil=max(k, .01) * 1.0, fire=False, hot=[0, 0, .85 * (1 - sm(lt, .2, .7)), 0]); q = random.Random(5)
    for i in range(4):  # golden drops thrown up by the crank, a film on the walls
        for j in range(5): u = (lt * 1.9 + j * .21 + i * .13) % 1; a = q.uniform(-.8, .8); S.add(Wd.E.drop, M4 @ T(XS4[i] + a * u * .7, -.7 + 2.6 * u - 1.9 * u * u, .45) @ g3S(.9 * k), mat="oil", flags=1)
        py = pin_y((th + THROW[i]) % TAU)
        for sx in (-1, 1): S.add(up_box("film", .035, 1.0, .10, "oil"), M4 @ T(XS4[i] + sx * .487, .97 + (py - 1.30) / 2, .035) @ g3S(1, max(.02, (py - 1.30)) * k, 1), flags=1)
    h = (-.05, 4.75, .95); C_ = T(h[0] - .75, h[1] - .15, h[2]) @ RZ(-.75 + .02 * math.sin(t * 7)) @ g3S(1.1); S.add(Wd.oilcan, C_); tp = pt(C_, (.79, .84, 0)); P = np.array([(tp[0], tp[1], tp[2]), (tp[0] + .07, tp[1] - .18, tp[2]), (tp[0] + .10, tp[1] - .6, tp[2]), (tp[0] + .10, w4(-1.05), tp[2] - .25)]); S.add(dyn("oils", sweep(resamp(P, 12), .035, 9).mt("oil")), flags=1); e, a, f = cam(lt, [(0, (.8, 3.7, 7.4), (.0, w4(2.05), 0), 41), (1.4, (.4, 3.5, 6.8), (.0, w4(1.95), 0), 41)]); return dict(e=e, a=a, f=f)
# 13 --------------------------------------------------------------- it cannot start itself
def s13a(S, t, lt):
    garage(S, t); table(S, wide=1.38); eng4(S, .9, M4, t=t, fire=False, water=1, oil=.8, bub=False); kn = abs(math.sin(lt * 9)) if lt < .75 else 0; sh = sm(lt, .85, 1.1); Wd.R.draw(S, pos=(-2.05, 0, .95), yaw=1.55 - 1.2 * sh, t=t, mood="worried" if lt < .8 else "tired", hands=[(-.15 + .85 * sh, 2.95 - .3 * sh, .95 + .18 * kn - .5 * sh), (-.62 - .1 * sh, 2.0 + .65 * sh, .5)], look=(-.45 + .2 * sh, .05), tilt=.15 * sh); stars(S, (-1.0, 3.0, .9), (lt * 2.86) % 1 * .35 if lt < .75 else 0, 3, .4, .08, .3, int(lt * 2.86)); e, a, f = cam(lt, [(0, (.2, 3.4, 9.0), (-1.05, 2.75, 0), 41), (1.5, (-.1, 3.4, 8.3), (-1.10, 2.80, 0), 41)]); return dict(e=e, a=a, f=f)
def handle(S, th, M=M4): Q = M @ T(3.32, 0, 0) @ RX(th); S.add(Wd.E.handle, Q); return pt(Q, (.95, .85, 0))
def s13b(S, t, lt):  # the old days
    garage(S, t); table(S, wide=1.38); th = 1.0 + 5.4 * lt + .35 * math.sin(5.4 * lt); eng4(S, th, M4, t=t, fire=False, water=1, oil=.8, bub=False); h = handle(S, th); P = (2.72, 0, -1.12); yw = -.42; B = np.linalg.inv(T(*P) @ RY(yw)); hl = pt(B, h); by = .22 * (h[1] - w4(0)); Wd.R.draw(S, pos=P, yaw=yw, t=t, mood="angry", sweat=1.0, hands=[tuple(hl + V3(.08, .05, 0)), tuple(hl + V3(-.08, -.05, 0))], lean=.34 - .30 * by, crouch=.22 - by * .5, look=(-.15, .02), feet=[(.35, 0, .25), (-.35, 0, -.35)])
    e, a, f = cam(lt, [(0, (4.0, 3.4, 8.8), (1.55, 2.65, 0), 39), (1.9, (4.4, 3.2, 8.2), (1.65, 2.65, 0), 39)]); return dict(e=e, a=a, f=f, fx=dict(sepia=.85))
def s13c(S, t, lt):  # and the engine turns him
    garage(S, t); table(S, wide=1.38); ki = w(13, "engine") - t0("13c") - .10; th = 11 + (.35 * math.sin(lt * 30) * .2 if lt < ki else 15.5 * (lt - ki)); th = th if lt > ki else 11 - .6 * (1 - lt / ki); eng4(S, th, M4, t=t, fire=lt > ki, water=1, oil=.8); h = handle(S, th); a0 = pt(M4, (4.25, 0, 0))
    if lt < ki: P = (2.72, 0, -1.12); yw = -.42; B = np.linalg.inv(T(*P) @ RY(yw)); hl = pt(B, h); Wd.R.draw(S, pos=P, yaw=yw, t=t, mood="wow", hands=[tuple(hl + V3(.08, .05, 0)), tuple(hl + V3(-.08, -.05, 0))], lean=.26, crouch=.16, look=(-.15, .02), feet=[(.35, 0, .25), (-.35, 0, -.35)])
    else:
        lf = .95 * sm(lt, ki, ki + .3); M = T(a0[0] + .05, a0[1], a0[2]) @ RX(th) @ T(0, .48, 0) @ RZ(PI) @ RY(-PI / 2 + .9) @ g3S(.76) @ T(0, -4.0, -.25); Wd.R.draw(S, M=M, t=t, mood="scared", hands=[(.12, 4.02, .28), (-.12, 4.02, .28)], feet=[(.42, .55 + .25 * math.sin(t * 25), .35), (-.42, .55 - .25 * math.sin(t * 25), .1)], look=(0, -.1), crouch=.30); puffs(S, (a0[0], .15, .5), (lt - ki) % .32 + .03, 7, .20, 1.1, .3, .4, "smokew", int((lt - ki) / .32) + 20)
    for i in range(4): q = (lt - ki) * 1.0; stars(S, (a0[0], 2.4, .4), q, 8, 2.3, .16, .7, 33) if i == 0 else None
    e, a, f = cam(lt, [(0, (4.4, 3.2, 8.2), (1.65, 2.65, 0), 39), (ki, (4.6, 3.2, 8.4), (1.75, 2.7, 0), 39), (2.4, (5.4, 3.4, 10.2), (1.95, 2.85, 0), 42)]); e, a = shake(e, a, lt, ki, .10, .9); return dict(e=e, a=a, f=f, fx=dict(sepia=.85))
# 14 --------------------------------------------------------------- motor, key, engine
def s14a(S, t, lt):
    garage(S, t); table(S, wide=1.38); mo = w(14, "motor") - t0("14a"); u = sm(lt, .12, .80); d = 1 - u; en = lt > .86; th = 1.2 + (max(0, lt - .95) * 7.5 if en else 0); eng4(S, th, M4, t=t, fire=False, water=1, oil=.8, starter=((-2.6 * d, 1.6 * d + .9 * math.sin(PI * u), 3.4 * d), 4.9 * (th - 1.2) + 8 * lt * d), ring=True); stars(S, pt(M4, (-3.05, -.85, 1.1)), lt - .82, 9, 1.0, .14, .45, 81); sparks(S, pt(M4, (-3.05, -.70, 1.0)), (lt - .95) % .3 if en else 0, 8, 2.2, .28, int(lt * 3), (-.4, .6, .8))
    e, a, f = cam(lt, [(0, (-4.3, 3.2, 6.4), (-1.15, 2.25, .2), 38), (1.8, (-3.7, 2.7, 4.9), (-1.25, 2.15, .3), 36)]); return dict(e=e, a=a, f=f)
def s14b(S, t, lt):  # the key
    Wd.C.world(S, 0, 0) if False else garage(S, t); k = w(14, "key") - t0("14b") - .06; a_ = -1.15 * back((lt - k) / .22) if lt > k else 0; C = T(0, 3, 0); pn = C @ RX(-.12)
    S.add(up_box("dash", 6.2, 4.4, .4, "car"), pn @ T(0, .2, -.42)); S.add(up_box("dash2", 6.4, .22, .7, "carin"), pn @ T(0, 2.3, -.3)); 
    for i, (x, r) in enumerate(((-.95, .55), (.95, .55))): S.add(dialm(), pn @ T(x, 1.30, -.22) @ RX(PI / 2)); S.add(up_box("needle", .06, .42, .05, "red"), pn @ T(x, 1.30, -.10) @ RZ(1.9 - (3.2 * sm(lt, k + .1, k + .4) + .1 * math.sin(t * 40) * (lt > k + .2))) @ T(0, .20, 0))
    S.add(Wd.E.lock, pn @ T(0, -.10, -.20) @ g3S(1.35)); K = pn @ T(0, -.10, 0) @ RZ(a_); S.add(Wd.E.key, K @ T(0, 0, 1.30) @ RY(PI / 2) @ g3S(1.0)); S.add(Wd.R.hand, K @ T(.02, -.12, 1.88) @ g3S(1.9)); S.add(Wd.R.hand, K @ T(.20, .10, 1.42) @ RX(1.2) @ g3S(.62, 1.15, .62)); S.add(Wd.R.hand, K @ T(-.20, .06, 1.42) @ RX(1.2) @ g3S(.62, 1.15, .62)); sl = [pt(K, (.04, -.25, 2.10)), pt(pn, (.55, -.95, 2.9)), pt(pn, (1.3, -2.1, 3.9))]; S.add(Wd.R.cuff, frame_to(sl[0], sl[1]) @ g3S(2.1)); S.add(dyn("sleeve", sweep(resamp(sl, 14), np.linspace(.30, .46, 14) * (.9 + .16 * np.abs(np.sin(np.linspace(0, 1, 14) * PI * 3))), 18).mt("suit")), flags=0); stars(S, pt(pn, (0, -.1, .4)), lt - k, 9, 1.5, .16, .45, 85)
    S.add(up_box("tag", .06, .46, .30, "red"), pt_m(K, (0, -.62, 1.35)) @ RX(.3 * math.sin(t * 9))); e, a, f = cam(lt, [(0, (4.6, 4.3, 5.6), (.12, 3.12, 1.05), 38), (.86, (4.0, 4.0, 5.2), (.10, 3.10, 1.05), 38)]); return dict(e=e, a=a, f=f, kw=dict(sc=(0, 3, 0), sh=5))
def pt_m(M, p): q = pt(M, p); return T(*q)
def dialm():
    if not hasattr(Wd, "dial"): Wd.dial = up(cyl(.60, .08, .02, 40).mt("white") + torus(.60, .06, 40, 8).t(0, .05, 0).mt("chrome") + sum([box(.04, .03, .12).t(0, .09, .48).ry(i * .42 - 1.9).mt("dark") for i in range(10)], 0))
    return Wd.dial
FROM = dict(front=(0, .5, 6.5), head=(0, 1, 6.5), pan=(0, -4, 2.5), cover=(0, 6.5, 0), ex=(5.5, 1, 5), **{"in": (0, 5, -6)}, filter=(-1, 7, 1), leads=(-6, 5, 1), dip=(-3, 6, 3))
def s14c(S, t, lt):
    garage(S, t); table(S, wide=1.38); en = w(14, "engine") - t0("14c"); o = ["pan", "front", "head", "cover", "in", "ex", "filter", "leads", "dip"]; dc = {}; cl_ = False
    for i, k in enumerate(o): u = sm(lt, .05 + i * .055, .33 + i * .062); d = (1 - u) ** 1.0; f = FROM[k]; dc[k] = tuple(x * d for x in f)
    al = lt > .92; th = 10 * lt; eng4(S, th, M4, t=t, covers=1.0 if al else .5, dcov=dc, water=1, oil=.8, starter=((0, 0, 0), 5 * th), rad=1.0, fire=not al, fan=t * 18, bub=False); E = Wd.E
    stars(S, (0, 3.6, 1.0), lt - .95, 14, 2.6, .20, .65, 90); puffs(S, (0, 2.6, 1.0), lt - .93, 12, .22, 2.0, .2, .5, "smokew", 91); over(S, t, x=-.45, z=-2.2, pos=(-.45, 2.85, -2.2), mood="joy", hands=[(.95, 3.9 + .12 * math.sin(t * 16), .2), (-.95, 3.9 - .12 * math.sin(t * 16), .2)], look=(.10, .05)); e, a, f = cam(lt, [(0, (3.6, 5.0, 10.6), (.12, 3.65, 0), 42), (.9, (3.0, 4.7, 9.9), (.08, 3.72, 0), 42), (1.8, (1.6, 4.4, 9.5), (.02, 3.78, 0), 42)]); e, a = shake(e, a, lt, .93, .09, .35); return dict(e=e, a=a, f=f)
# 15 --------------------------------------------------------------- no brakes
def s15a(S, t, lt):  # through the closed door
    G_ = Wd.G; G_.draw(S, t=t); hit = .26
    if not hasattr(Wd, "fac"): Wd.fac = up(box(4.7, 9.6, .4).t(-6.95, 4.6, 7.2).mt("b_brick") + box(4.7, 9.6, .4).t(6.95, 4.6, 7.2).mt("b_brick") + box(9.2, 3.2, .4).t(0, 7.8, 7.2).mt("b_brick") + box(9.6, .34, .6).t(0, 6.25, 7.25).mt("b_beam") + box(.34, 6.4, .6).t(-4.65, 3.1, 7.25).mt("b_beam") + box(.34, 6.4, .6).t(4.65, 3.1, 7.25).mt("b_beam")); Wd.brd = up(box(1.12, 6.0, .16, .02, 1).mt("b_mint")); Wd.bit = up(box(.5, 1.4, .12, .02, 1).mt("b_mint"))
    S.add(Wd.fac, flags=1); q = random.Random(4); z = lerp(-6, 21, lin(lt, 0, 1.28)); u = lt - hit
    for i in range(8):
        x = -3.95 + i * 1.13
        if u < 0: S.add(Wd.brd, T(x, 3.05, 7.2), flags=0)
        else:
            for j in range(4): v = V3(x * .9 + q.uniform(-2, 2), q.uniform(1.5, 6.5), q.uniform(6, 15)); p = V3(x, .8 + j * 1.45, 7.3) + v * u + V3(0, -6.5 * u * u, 0); S.add(Wd.bit, T(*p) @ RX(u * q.uniform(-9, 9)) @ RZ(u * q.uniform(-7, 7)), flags=1)
    puffs(S, (0, 1.8, 8.0), u, 16, .75, 4.0, .8, 1.1, "smokew", 95)
    if u > -.1: x = 14 * lt; Wd.C.draw(S, T(.2, .25 * math.sin(PI * cl(u / .9)) , z - 1.5) @ RY(-PI / 2) @ RZ(.10 * math.sin(PI * cl(u / .8))), t, x, 12 * lt, covers=1.0, mood="scared", mouth=.8, fire=False, look=(-.1, 0), arms=[(.75, 3.6, .3), (-.75, 3.6, .3)])
    e, a, f = cam(lt, [(0, (3.4, 2.9, 19.5), (.2, 3.0, 7.0), 42), (1.3, (4.6, 2.5, 20.5), (.3, 2.5, 11.0), 44)]); e, a = shake(e, a, lt, hit, .22, .6); return dict(e=e, a=a, f=f, kw=dict(sc=(0, 2.5, 9), sh=11))
def s15b(S, t, lt):  # back on the road: the last picture is the first one again
    k = t - DUR; x = 15 * k; Wd.C.world(S, x, t); th = .55 + 11.5 * k; pp = lt - .82; cov = 1.0 if pp < 0 else 0; wob = (1 - sm(k, -.5, 0)); B, Me = Wd.C.draw(S, T(0, .10 * wob * abs(math.sin(t * 8)), .55 * wob * math.sin(t * 5.0)) @ RY(.10 * wob * math.cos(t * 5.0)), t, x / .84, th, covers=cov, mood="scared" if k < -.22 else "joy", mouth=.9 if k < -.4 else 0, look=(.12 * math.sin(t * 2) * (k > -.1) + .25 * wob, 0), arms=[(.62, 3.65, .35), (-.62, 3.65, .35)] if k < -.55 else [(.30, 1.98, .82), (-.30, 1.98, .82)])
    if pp >= 0:
        for kk, f0 in (("cover", (0, 7, -3)), ("front", (1, 3, 9)), ("head", (2, 5, 8)), ("filter", (-2, 10, -2)), ("ex", (4, 2, 9)), ("in", (0, 8, -9)), ("leads", (-4, 8, 2))):
            D = V3(*f0) * pp * 2.2 + V3(0, -9 * pp * pp, 0); m = dict(cover=Wd.E.vcover, front=Wd.E.front4, head=Wd.E.headf, filter=Wd.E.filter, ex=Wd.E.exman, leads=Wd.E.leads, **{"in": Wd.E.inman})[kk]; Q = Me @ T(*D) @ T(0, 2.5, 0) @ RX(pp * 5 * (1 if kk in ("cover", "in") else -1)) @ RZ(pp * 3) @ T(0, -2.5, 0); S.add(m, Q @ T(0, 4.86, -1.2) if kk == "filter" else Q, flags=1) if pp < .75 else None
        for i in range(4):
            c = (th - FIRE_AT[i]) % (4 * PI)
            if c < PI * 1.3: fireball(S, pt(Me, (XS4[i], 4.55, -.15)), .66, .10 + c / (PI * 1.3) * .88, i + 11, n=9, up_=.9)
        puffs(S, pt(Me, (0, 3.0, .6)), pp, 14, .45, 2.6, .8, .7, "smokew", 97)
    e, a, f = cam(lt, [(0, (9.8, 2.6, 5.2), (.7, 2.4, 0), 41), (max(.4, DUR - t0("15b")), (8.8, 5.0, 7.1), (.68, 2.66, 0), 39)]); e, a = shake(e, a, t, 0, .02, 99) if k > -.05 else shake(e, a, lt, 0, .03, 99); return dict(e=e, a=a, f=f, kw=dict(sh=8.0, sc=(0, 2, 0)))
SC2 = {"7a": 41.66, "7b": 43.72, "7c": 45.30, "7d": 46.94, "7e": 48.08, "8a": 49.36, "8b": 50.26, "9a": 52.66, "9b": 53.86, "9c": 56.46, "10a": 60.48, "10b": 62.78, "11a": 64.54, "11b": 67.22, "11c": 69.86, "12a": 71.78, "12b": 75.28, "13a": 76.68, "13b": 78.20, "13c": 80.06, "14a": 82.54, "14b": 84.40, "14c": 85.28, "15a": 87.06, "15b": 88.32}
F2 = [("7a", s7a), ("7b", s7b), ("7c", s7c), ("7d", s7d), ("7e", s7e), ("8a", s8a), ("8b", s8b), ("9a", s9a), ("9b", s9b), ("9c", s9c), ("10a", s10a), ("10b", s10b), ("11a", s11a), ("11b", s11b), ("11c", s11c), ("12a", s12a), ("12b", s12b), ("13a", s13a), ("13b", s13b), ("13c", s13c), ("14a", s14a), ("14b", s14b), ("14c", s14c), ("15a", s15a), ("15b", s15b)]
