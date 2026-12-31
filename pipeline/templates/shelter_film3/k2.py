# k2: 92.6 to 94.9. inside: sparks, and every screen is dead
from f0 import *
A, B = 92.60, 94.92; EXP = .5; T0 = 93.18
def build(f0, f1):
    begin(f0, f1); bounce(); desk(); dark(.05); L = lamp(2.1, DY, Z_CEIL - .05, 18); a_ = area((1.9, 6.8, -1.5), (3.3, 7.4, -2.4), 12); le = em(M.lamp); K = [(92.6, 1), (T0, 1), (T0 + .03, 2.2), (T0 + .08, .1), (T0 + .14, .9), (T0 + .22, 0), (95, 0)]; fade(L, [(t, 18 * k) for t, k in K]); fade(a_, [(t, 12 * k + 1.0) for t, k in K]); keyv(le, [(t, 26 * k) for t, k in K]); mo = area((1.4, 8.6, -1.4), (3.3, 7.4, -2.5), 3.4, (.5, .66, 1.), .6)
    sp = glow("spk", (.70, .85, 1.), 30.); r = random.Random(3)
    for n, (kind, y, x) in enumerate((("phone", 7.80, XW - .47), ("laptop", 7.42, XW - .33), ("gps", 7.05, XW - .47))):
        t = T0 + .02 + .07 * n; e, s, w, r_ = dev(kind, y, x); keyv(em(s), [(92.6, 1.5), (t, 1.5), (t + .03, 9), (t + .07, .1), (t + .12, 4), (t + .2, 0), (95, 0)]); keyv(em(w), [(92.6, 4), (t, 4), (t + .1, 0), (95, 0)])
        for c in [q for q in e.children_recursive if q.name.startswith("sl")]: key(c, f0, hide=True)
        for i in range(12):                              # small lightning lines over the case
            P = [Vector((x - .07 + r.uniform(-.02, .02), y + r.uniform(-.13, .13), ZT + r.uniform(.02, .2)))]; [P.append(P[-1] + Vector((r.uniform(-.012, .012), r.uniform(-.04, .04), r.uniform(-.035, .035)))) for _ in range(6)]; o = add(lambda b: tube(b, P, .0011, n=5), "arc", sp, 0); a = t + r.uniform(0, .42); key(o, f0, hide=True); key(o, int(a * FPS), hide=False); key(o, int(a * FPS) + r.choice([2, 3, 4]), hide=True)
        for i in range(30): o = obj("sprk", ball(sp, 6), (0, 0, -9)); k = r.uniform(.0008, .002); a = t + r.uniform(0, .10); v = (-r.uniform(.1, .7), r.uniform(-.8, .8), r.uniform(.2, 1.4)); key(o, f0, hide=True); key(o, int(a * FPS), hide=False); [key(o, f, loc=(x - .05 + v[0] * u, y + v[1] * u, max(ZT + .002, ZT + .10 + v[2] * u - 4.9 * u * u)), sc=k * max(.05, 1 - u / .7), hide=u > .7) for f in frames(a, a + .75) for u in [f / FPS - a]]
        sm = puffm("smk%d" % n, (.55, .55, .56), .34); puffs(sm, 22, t + .15, 94.9, 1.5, lambda u, a, q, x=x, y=y: (x - .02 + .03 * q[0] * a, y + .05 * q[1] * (1 + a), ZT + .14 + .26 * a), .010, .075, seed=n + 5, step=3)
    cuts([(92.6, [(92.6, (2.05, 7.42, -2.10), (3.25, 7.42, -2.40), 25), (94.92, (2.30, 7.38, -2.16), (3.25, 7.40, -2.40), 26)])], f0, f1); linear()
PTS = dict(a=(3.2, 7.4, -2.1))
