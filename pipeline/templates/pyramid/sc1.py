# sc1.py : lines 0 to 9 : the hook, the book, three clues, not slaves
from dkit import *
SC0 = {"0a": 0.0, "0b": w(1, "me") - .10, "3a": w(3, "one") - .14, "4a": w(4, "the") - .10, "4b": w(4, "and") - .08, "4c": w(4, "more") - .08, "4d": w(4, "if") - .10, "5a": w(5, "but") - .10, "5b": w(5, "one", 2) - .10, "5c": w(5, "another") - .10, "5d": w(5, "and") - .08, "6a": w(6, "if") - .10,
    "7a": w(7, "clue") - .10, "7b": w(7, "a", 2) - .08, "7c": w(7, "he") - .10, "8a": w(8, "clue") - .10, "8b": w(8, "a", 2) - .08, "8c": w(8, "and") - .10, "9a": w(9, "and") - .10, "9b": w(9, "next") - .10, "9c": w(9, "some") - .10}
SC.update(SC0)
def talk(t, a, b): return (.35 + .55 * abs(math.sin(t * 13))) if a < t < b else 0.0
def jump(t, a, h=.7, d=.42): u = (t - a) / d; return h * 4 * u * (1 - u) if 0 < u < 1 else 0.0
def crowdl(S, c, Ms, **q):  # the same man many times, same pose (cheap crowd)
    for M in Ms: c.draw(S, M=M, **q)
def hookset(S, t, sky=True): desert(S, t); giza(S, -6, -92, 1.0)
UP1 = lambda s: [(.24, 1.95, .62), None] if s > 0 else [None, (-.24, 1.95, .62)]
def s0a(S, t, lt):  # down from the giant to the two who both say yes
    hookset(S, t); al(S, -1.75, 0, t, .32, 1.10, mood="smug", hands=[(.36, .95, .55), (-.36, .95, .55)], look=(.25 * math.sin(t * 3), 0)); fk(S, Wd.E[0], 1.75, -.2, -.34, 1.0, t=t, mood="calm", hands=[(.30, 1.95, .62), (-.30, 1.85, .66)], look=(-.2, 0)); ufo(S, T(-13 + 2 * lt, 16 + .5 * math.sin(t * 2), -30) @ RZ(.18), t)
    e, a, f = cam(lt, [(0, (.6, 7.2, 23), (-.5, 9.2, 0), 50), (1.15, (0, 4.3, 14.6), (0, 4.3, 0), 44)]); return R_(e, a, f)
def s0b(S, t, lt):
    a_, b_ = w(1, "me"), w(2, "us"); hookset(S, t); on = t < b_; al(S, -1.75, 0, t, .20, 1.10, y=jump(t, a_), mood="joy" if on else "wow", mouth=talk(t, a_, a_ + .5), hands=[(.16, 1.0, .72), (-.62, 2.5, .3)] if on else [(.8, .9, .3), (-.8, .9, .3)], look=(0, 0) if on else (.5, 0))
    u = jump(t, b_); hy = 0 if on else 1; tribe(S, [(4.1, -2.3, -.35, 1), (.75, -2.9, -.05, 2)], t, y=jump(t, b_ + .06), mood="calm" if on else "joy", mouth=talk(t, b_, b_ + .55), hands=[(1.25, 3.45, .3), (-1.25, 3.45, .3)] if hy else None)
    fk(S, Wd.E[0], 1.95, -.2, -.24, 1.0, y=u, t=t, mood="calm" if on else "joy", mouth=talk(t, b_, b_ + .55), hands=[(.20, 1.95, .66), (-1.22, 3.45, .3)] if hy else [(.30, 1.95, .62), (-.30, 1.85, .66)], look=(-.5, 0) if on else (0, 0)); ufo(S, T(-11 + 2 * lt, 16 + .5 * math.sin(t * 2), -30) @ RZ(.18), t)
    e, a, f = cam(lt, [(0, (-1.0, 3.8, 11.6), (-1.0, 3.6, 0), 42), (.55, (-.8, 3.8, 11.6), (-.8, 3.6, 0), 42), (.95, (.9, 4.1, 14.6), (.9, 3.8, 0), 42), (1.5, (.7, 4.1, 14.2), (.7, 3.8, 0), 42)]); e, a = shake(e, a, t, a_ + .42, .10, .3); e, a = shake(e, a, t, b_ + .42, .14, .3); return R_(e, a, f)
def s3a(S, t, lt):  # Red Cap comes up between them with the magnifying glass
    hookset(S, t); up_ = back(lt / .42, 1.3); lk = .75 * math.sin(clamp(lt - .5) * 2.4); c_ = w(3, "let") ; go = sm(t, c_ - .1, c_ + .3)
    al(S, -2.5, -.5, t, .42, 1.05, mood="worried", sweat=1.0, hands=[(.5, .7, .4), (-.5, .7, .4)], look=(.25, 0)); fk(S, Wd.E[0], 2.55, -.6, -.42, .95, t=t, mood="smug", hands=[(.30, 1.9, .62), (-.30, 1.8, .66)], look=(-.2, 0))
    rc(S, 0, 1.7, -.05, 1.0, y=-4.6 * (1 - up_), t=t, mood="smug" if go < .5 else "joy", look=(lk * (1 - go), 0), hands=[(.55, 2.62, 1.05 + .25 * go), (-.72, 1.6, .3)]); p = Wd.R.hp[0]; prop(S, "glassm", (p[0], p[1] + 1.35, p[2] + .05), RZ(-.12), .86); lt < .6 and puffs(S, (0, .1, 2.1), lt, 10, .4, 1.6, .4, .8, "sandp", 3)
    goat(S, -.2, 5.2 - 0, t, 2.2, .62, look=.3 * math.sin(t * 4)) if False else None
    e, a, f = cam(lt, [(0, (.4, 4.3, 18.2), (0, 4.0, 0), 42), (1.6, (0, 4.1, 16.4), (0, 3.9, 0), 42), (3.05, (-.2, 4.0, 14.0), (0, 3.8, 0), 42)]); return R_(e, a, f)
def clamp(x): return max(0.0, x)
def s4a(S, t, lt):  # the book falls out of the sky, a saucer comes out
    desert(S, t); giza(S, 30, -150, .9); h = bounce(lt / .55); y = 2.0 + 9 * h; k = w(4, "nineteen") - t0("4a"); prop(S, "book", (0, y, 0), RY(-.22 + .5 * h) @ RX(-.10), 1.25); u = back((lt - .7) / .5) if lt > .7 else 0
    if u > 0: ufo(S, T(.3 + .5 * math.sin(t * 1.6), 5.4 + 1.0 * u + .18 * math.sin(t * 4), .2) @ RZ(.14 * math.sin(t * 2.2)) @ g3S(.40 * u), t, pilot=dict(mood="joy", hands=[(.8, 2.1, .3), (-.8, 1.9, .3)]))
    puffs(S, (0, .2, .8), lt - .28, 12, .5, 2.6, .4, .9, "sandp", 4); rc(S, 2.75, -.7, -.45, .86, t=t, mood="wow" if lt < 1.8 else "smug", look=(-.2, -.18)); goat(S, -2.5, .2, t, .75, .92, look=-.2, nod=-.2 + .05 * math.sin(t * 5))
    e, a, f = cam(lt, [(0, (.3, 5.2, 16.5), (0, 4.9, 0), 42), (1.6, (.1, 4.9, 15.4), (0, 4.6, 0), 42), (4.0, (-.7, 4.6, 13.6), (0, 4.2, 0), 41)]); e, a = shake(e, a, t, t0("4a") + .28, .22, .4); return R_(e, a, f)
def s4b(S, t, lt):  # look at this thing
    desert(S, t); giza(S, 0, -72, 1.25); rc(S, -.9, 0, PI - .15, t=t, look=(0, -.55), hands=[(1.05, 2.8, .2), None] if lt > .55 else None); goat(S, 1.5, .1, t, PI + .2, .92, nod=-.5)
    e, a, f = cam(lt, [(0, (.2, 1.5, 9.5), (0, 3.6, 0), 56), (1.5, (.5, 1.2, 11.0), (0, 14.5, -20), 62)]); return R_(e, a, f)
def s4c(S, t, lt):  # stones rain down, course after course
    desert(S, t); n = int(clamp(lt * 1.0) * 14) ; z = -70; n = min(n, NC); [S.add(L["course"][i], T(0, 0, z), flags=1, obj=620) for i in range(max(0, min(n, NC)))]
    for i in range(n, min(NC, n + 5)): u = (i / 14 + .0 - lt) / .62; S.add(L["course"][i], T(0, 34 * clamp(u) ** 1.5 + .0, z) @ RY(.25 * clamp(u)), flags=1, obj=621)
    R = random.Random(8)
    for i in range(54):
        T_ = R.uniform(.1, 2.2); x, zz = R.uniform(-34, 34), R.uniform(-12, 26); y = 75 * (1 - (lt - T_ + .55) / .55); y > 0 and y < 78 and S.add(L["block"], T(x, y + 1.1, z + 40 + zz) @ RY(i) @ RX(t * 3 + i), obj=6300, flags=1); puffs(S, (x, .3, z + 40 + zz), lt - T_, 6, .9, 3.0, .6, .7, "sandp", i)
    rc(S, 0, 8, PI, 1.0, t=t, mood="wow", hands=[(.7, 3.55, .1), (-.7, 3.55, .1)], look=(0, -.4), crouch=.25); e, a, f = cam(lt, [(0, (3, 4, 25), (0, 13, -30), 60), (2.3, (-6, 9, 36), (0, 18, -30), 60)]); e, a = shake(e, a, t, t0("4c") + .4, .25, 2.4); return R_(e, a, f, sh=70, sc=(0, 5, -35))
def mixb(a, b, u): return {k: tuple(lerp(x, y, u) for x, y in zip(a[k], b[k])) for k in a if k in b}
def s4d(S, t, lt):  # one stone, one more, day and night
    ang = lt * 2.6; dn = .5 + .5 * math.cos(ang); N_ = {**DAY, "sky": (.60, .66, .80)}; base = mixb(NIGHT, N_, sm(dn, .12, .52)); desert(S, t); S.add(L["pyrs"][3], T(0, -34, -58), flags=1, obj=620); top = -34 + 18 * HT / NC
    for i, (nm, off, r) in enumerate((("sun", 0, 9), ("moon", PI, 7))): aa = ang + off; S.add(L[nm], T(27 * math.sin(aa), 26 + 34 * math.cos(aa), -170) @ g3S(r), flags=1, obj=780 + i)
    q = lt / .40; n = int(q)
    for i in range(min(n + 1, 12)): u = q - i; x = -6.0 + 3.6 * (i % 4); y = 2.3 * (i // 4); h = 0 if u > 1 else 13 * (1 - (u / 1.0) ** 2); S.add(L["block"], T(x, top + 1.1 + y + h, -24), obj=6300 + i); 1 < u < 2.6 and puffs(S, (x, top + y + .1, -22.4), (u - 1) * .40, 6, .35, 1.6, .2, .55, "sandp", i)
    C = T(0, top + 13.4, -30) @ g3S(3.0); S.add(L["wclock"], C, obj=2300); S.add(L["whand"], C @ RZ(-lt * 9.5), obj=2301); S.add(L["whandh"], C @ RZ(-lt * 9.5 / 12 - .6), obj=2302)
    fk(S, Wd.E[1], -3.3, -18.5, .35, .9, y=top, t=t, mood="tired", sweat=1, look=(.2, -.2), crouch=.15); goat(S, 3.2, -18.8, t, -.6, .9, y=top, nod=.25 * math.sin(t * 3))
    e, a, f = cam(lt, [(0, (1.6, top + 6.2, 4.5), (0, top + 6.6, -25), 46), (4.4, (-1.8, top + 7.6, 6.5), (0, top + 7.2, -25), 46)]); return R_(e, a, f, base=base, sh=30, sc=(0, top + 4, -24))
def s5a(S, t, lt):  # clue one : mistakes
    desert(S, t); S.add(L["meid"], T(-62, 0, -128) @ g3S(.8), flags=1, obj=620); S.add(L["bentl"], T(8, 0, -150) @ g3S(.8), flags=1, obj=621); S.add(L["bentt"], T(8, 0, -150) @ g3S(.8), flags=1, obj=621); S.add(L["redp"], T(78, 0, -150) @ g3S(.8), flags=1, obj=622); m_ = t > w(5, "mistakes") - .1
    x = -1.2; rc(S, x, 0, .18, 1.0, t=t, mood="smug" if not m_ else "joy", hands=[(.62, 2.6, 1.15), (-.85, 1.75, .35)], look=(.1, 0)); p = Wd.R.hp[0]; prop(S, "glassm", (p[0], p[1] + 1.3, p[2]), RZ(-.12), .84)
    al(S, 2.4, -.6, t, -.45, 1.05, mood="smug" if not m_ else "scared", hands=[(.42, .92, .66), (-.42, .92, .66)], look=(-.2, 0)); A_ = T(2.4, 0, -.6) @ RY(-.45) @ g3S(1.05); tr = A_ @ T(0, .72, .80)
    b_ = w(5, "mistakes") + .1
    if t < b_: S.add(L["trophy"], tr, obj=6960)
    else: u = t - b_; S.add(L["trophb"][0], tr, obj=6960); y = 1.1 + 2.2 * u - 7 * u * u; S.add(L["trophb"][1], A_ @ T(.9 * u + .1, max(y, -.2), 1.0 + .7 * u) @ RZ(-min(u * 5, 1.9)), obj=6961); stars(S, pt(tr, (0, .8, .2)), u, 8, 1.2, .16, .6, 5)
    e, a, f = cam(lt, [(0, (1.2, 4.6, 16), (.4, 4.3, 0), 43), (2.4, (-.3, 4.3, 14.4), (.5, 4.0, 0), 43)]); return R_(e, a, f)
def s5b(S, t, lt):  # Meidum : the outside slides down
    k = w(5, "lost") - t0("5b") - .05; z = -84; desert(S, t); u = lt - k
    if u < 0: S.add(L["meid0"], T(.25 * math.sin(t * 60) * sm(lt, .25, k), 0, z), flags=1, obj=620)
    else:
        S.add(L["meid"], T(0, 0, z), flags=1, obj=620)
        for j in range(4):
            for i in (0, 1): d = i * .16 + .05 * j; v = clamp(u - d); s_ = 15 * v * v; M = T(0, 0, z) @ RY(j * PI / 2 + PI / 4 * 0) @ T(0, -s_ * 1.25, s_ * .85) @ T(0, 0, 33) @ RX(.16 * v * v) @ T(0, 0, -33); s_ < 46 and S.add(L["shell"][i], M, flags=1, obj=621)
        for i in range(6): puffs(S, (-34 + 13.5 * i, 2, z + 40), u - .25 - .07 * (i % 3), 9, 6.0, 15, 9, 1.9, "sandp", i)
    rx = 9 * clamp(lt - k - .1); rc(S, 1.1 + .1 * rx, 4.5, .3 if u > 0 else PI - .3, 1.0, t=t, mood="scared" if u > 0 else "calm", hands=[(1.2, 3.5, .3 * math.sin(t * 20)), (-1.2, 3.5, -.3 * math.sin(t * 20))] if u > 0 else None, look=(0, -.35 if u < 0 else 0), feet=[(.3, .3 * clamp(math.sin(t * 18)), .5 * math.sin(t * 18)), (-.3, .3 * clamp(-math.sin(t * 18)), -.5 * math.sin(t * 18))] if u > 0 else None); goat(S, -1.6 - .1 * rx, 4.8, t, PI + .2 if u < 0 else -.2, .92, walk=1 if u > 0 else 0)
    e, a, f = cam(lt, [(0, (.5, 5.2, 15.5), (0, 13, -40), 58), (k, (.3, 5.2, 16.5), (0, 14, -40), 58), (2.8, (0, 6.4, 19.5), (0, 14, -40), 58)]); e, a = shake(e, a, t, t0("5b") + k + .2, .5, 1.4); return R_(e, a, f, sh=80, sc=(0, 10, -60))
def s5c(S, t, lt):  # the Bent Pyramid : too steep, then flatter
    z = -84; desert(S, t); k = w(5, "changed") - t0("5c"); S.add(L["bentl"], T(0, 0, z), flags=1, obj=620); g = sm(lt, .15, .6) * (1 - sm(lt, k, k + .3)); g > .02 and S.add(L["bents"], T(0, 27.2, z) @ g3S(1, g, 1) @ T(0, -27.2, 0), flags=3, obj=622); d = lt - k - .25
    if d > 0: h = bounce(d / .7); S.add(L["bentt"], T(0, 46 * h, z) @ RY(.4 * h), flags=1, obj=621); [puffs(S, (-20 + 8 * i, 27, z + 22), d - .35, 6, 2.2, 6, 2, 1.0, "sandp", i) for i in range(6)]
    fk(S, Wd.E[2], -2.5, 4.4, PI - .5 if lt < k else -.1, t=t, mood="worried" if lt < k + .5 else "smug", look=(0, -.4) if lt < k else (0, 0), hands=[(.62, 3.7, -.1), None], tilt=.12 * math.sin(t * 3)); fk(S, Wd.E[0], .1, 4.0, PI + .3 if lt < k + .3 else .2, t=t, mood="wow" if lt < k + .3 else "happy", look=(0, -.35) if lt < k + .3 else (0, 0), hands=None if lt < k + .3 else [(.95, 2.9, .5), (-.95, 2.9, .5)]); prop(S, "papyr", (2.6, 1.9, 4.6), RY(-.3) @ RX(-.15) @ RZ(.1), .9)
    e, a, f = cam(lt, [(0, (.5, 5.0, 17.6), (0, 14, -40), 58), (3.5, (-.3, 5.6, 19.2), (0, 13.5, -40), 57)]); e, a = shake(e, a, t, t0("5c") + k + .6, .30, .5); return R_(e, a, f, sh=80, sc=(0, 10, -60))
def s5d(S, t, lt):  # the Red Pyramid : it worked
    z = -92; desert(S, t); k = w(5, "one", 4) - t0("5d"); S.add(L["redp"], T(0, 0, z), flags=1, obj=620); hh = [(1.22, 3.5, .25), (-1.22, 3.5, .25)]; tribe(S, [(-3.3, -1.4, .2, 0), (-1.5, 1.2, .05, 1), (1.4, .9, -.05, 2), (3.3, -1.3, -.2, 3)], t, mood="calm" if lt < k - .2 else "joy", hands=None if lt < k - .2 else hh, y=0 if lt < k - .2 else .45 * abs(math.sin(t * 7.5)))
    for i in range(5): stars(S, (-26 + 13 * i, 30 - abs(i - 2) * 9, z + 30), lt - k - .1 * i, 9, 8, 1.6, .9, i)
    e, a, f = cam(lt, [(0, (-1.2, 3.6, 13.2), (0, 9, -30), 56), (2.3, (.8, 4.6, 16.0), (0, 10.0, -30), 56)]); return R_(e, a, f, sh=60, sc=(0, 6, -40))
STAR = [(random.Random(i).uniform(-1, 1), random.Random(i + 900).uniform(-.75, .95), random.Random(i + 500).uniform(.5, 1.5)) for i in range(150)]
def space(S, t, d=170): [S.add(Wd.star, T(x * 90, y * 130, -d) @ RZ(i + t * .4) @ g3S(r * (.62 + .35 * math.sin(t * 4 + i))), flags=1, obj=500, mat='cakew') for i, (x, y, r) in enumerate(STAR)]
SPC = dict(s0=(.03, .03, .12), s1=(.13, .10, .32), Lc=(1.0, .96, 1.0), L=(-.5, .7, .6), sky=(.48, .50, .85), gnd=(.35, .30, .55), fog=(0, 0))
def s6a(S, t, lt):  # flies between the stars ... and meets the moon
    k = w(6, "practice") - t0("6a") + .02; space(S, t); mx, my = 4.1, 2.9; S.add(L["moon"], T(mx + .5 * bump(lt, k, .4), my, -3) @ g3S(2.9), flags=1, obj=780)
    u = clamp(lt / k); x = lerp(-8, -.75, 1 - (1 - min(u, 1)) ** 1.4) if lt < k else -.75 - .9 * outc((lt - k) / .5); y = 1.0 + 1.5 * math.sin(lt * 2.4) * (lt < k) + (.0 if lt < k else 0); y0 = 1.0 + 1.5 * math.sin(k * 2.4); y = y if lt < k else y0; r = -.20 + .1 * math.cos(lt * 2.4) if lt < k else .5 * math.exp(-(lt - k) * 3) * math.cos((lt - k) * 22) + .2
    ufo(S, T(x, y - 1.2, 0) @ RZ(r) @ RX(.16) @ g3S(.50), t, pilot=dict(mood="smug" if lt < k else "scared", hands=[(.85, 1.9, .3), (-.85, 1.4, .4)] if lt < k else [(.8, 2.4, .2), (-.8, 2.4, .2)], look=(.35, 0) if lt < k else (0, 0))); stars(S, (1.6, y0 - .4, 2), lt - k, 14, 4.2, .42, .8, 3)
    e, a, f = cam(lt, [(0, (-1.5, 2.0, 21), (-1.0, .9, 0), 46), (k, (.8, 1.8, 19.5), (.6, .7, 0), 46), (k + .8, (.4, 1.6, 18.0), (.3, .5, 0), 46)]); e, a = shake(e, a, t, t0("6a") + k, .45, .5); return R_(e, a, f, base=SPC, sh=14, sc=(0, 1, 0))
def s7a(S, t, lt):  # clue two : a diary
    desert(S, t); giza(S, -34, -130, .8); k = w(7, "a") - t0("7a"); o = sm(lt, k - .1, k + .35); rc(S, -1.5, 0, .15, t=t, mood="joy" if lt > k else "smug", hands=[(1.15, 2.9, .75), (.35, 1.7, .95)], look=(.25, 0)); prop(S, "papyr", (1.55, 3.9, 1.25), RY(-.12) @ RZ(-.03), 1.0) if o >= 1 else S.add(L["papyr"], T(1.55, 5.45, 1.25) @ RY(-.12) @ g3S(1, max(o, .06), 1) @ T(0, -1.55, 0), obj=6950)
    goat(S, 3.0, 2.2, t, -.95, 1.02, nod=-.18 + .1 * math.sin(t * 14) * (lt > k + .3)); al(S, -3.6, -3.2, t, .4, 1.0, mood="worried", sweat=1)
    e, a, f = cam(lt, [(0, (.6, 4.5, 16.5), (.3, 4.1, 0), 42), (1.8, (.7, 4.2, 14.4), (.4, 3.9, 0), 42)]); return R_(e, a, f)
def river(S, t, z=0, x=0, w_=1.0):
    S.add(L["nile"], T(0, .02, z) @ g3S(1, 1, w_), flags=1, obj=602)
    R = random.Random(3)
    for i in range(46): a = R.uniform(-46, 46); b = R.uniform(-32, 32) * w_; S.add(L["rip"], T(x + ((a - x * 0 - t * 1.6 * (1 + i % 3) * .5 + 46) % 92) - 46, .16, z + b) @ g3S(.8 + .5 * (i % 3)), flags=1, obj=603)
def banks(S, x0, z, n=10, sd=1):
    R = random.Random(sd)
    for i in range(n): xx = x0 + (i - n / 2) * 9 + R.uniform(-3, 3); S.add(L["palm"], T(xx, -.1, z - R.uniform(2, 9)) @ RY(i) @ g3S(R.uniform(.9, 1.4)), obj=640 + i, flags=1); S.add(L["reed"], T(xx + 3, 0, z + 1.2) @ g3S(1.3), obj=660 + i, flags=1); S.add(L["reed"], T(xx - 2, 0, z + 1.5), obj=660 + i, flags=1)
def boat(S, t, x, z, stone="blockw", n=2, k=1.0):
    B = T(x, .10 + .10 * math.sin(t * 2.1), z) @ RZ(.025 * math.sin(t * 1.7)) @ g3S(k); S.add(L["boat"], B, obj=2500); [S.add(L[stone], B @ T(1.6 + 3.6 * i, 1.75, 0), obj=2501 + i) for i in range(n)]; return B
def s7b(S, t, lt):  # Merer writes
    desert(S, t); river(S, t, -8); banks(S, 0, -46, 9); giza(S, 22, -165, .8, more=False); B = boat(S, t, 1.5, -1.0, n=1); M_ = Wd.E[3]; wr = .16 * math.sin(t * 9); j = .10 * math.sin(t * 2.3)
    fk_M = B @ T(-4.4, .75, .3) @ RY(.42); M_.draw(S, M=fk_M, t=t, mood="calm" if lt < 2.0 else "happy", look=(.12 * math.sin(t * 2), .30 if lt < 2.0 else 0), hands=[(.62, 2.02, .92), (-.05 + wr, 2.35 + j, 1.08)]); S.add(L["papyr"], fk_M @ T(.28, 2.05, 1.12) @ RX(-1.05) @ g3S(.52), obj=6950); S.add(L["brush"], fk_M @ T(-.05 + wr, 2.36 + j, 1.14) @ RZ(.4) @ g3S(.9), obj=6951)
    e, a, f = cam(lt, [(0, (-1.2, 6.0, 12.0), (-2.4, 4.4, 0), 42), (3.4, (-2.8, 5.6, 8.6), (-2.7, 4.2, 0), 42)]); return R_(e, a, f)
def s7c(S, t, lt):  # white stone, by boat
    desert(S, t); river(S, t, 0, w_=1.0); banks(S, 0, -38, 12, 2); z = -130; S.add(L["pyrs"][3], T(-6, 0, z), flags=1, obj=620); S.add(L["rampS"], T(-6, 0, z), flags=1, obj=621); x = -7 + 3.6 * lt
    for j, (dx, dz, kk) in enumerate(((0, 0, 1.0), (15, -13, 1.0), (-13, -24, 1.0))):
        B = boat(S, t + j, x + dx, dz, n=2, k=kk) if j == 0 else (S.add(L["boat"], T(x + dx, .1, dz), obj=2510 + j), S.add(L["blockw"], T(x + dx + 1.6, 1.85, dz), obj=2520 + j), T(x + dx, .1, dz))[-1]
        sw = math.sin(t * 3.2); q = dict(t=t, mood="grit" if False else "happy", lean=.18 * sw, hands=[(.35, 2.0 + .1 * sw, .85 + .25 * sw), (-.35, 2.1 + .1 * sw, .85 + .25 * sw)], feet=[(.3, .2, .3), (-.3, .2, .3)]); c_ = Wd.E[j if j < 3 else 0]
        for i, xx in enumerate((-6.4, -4.6, -2.8)): c_.draw(S, M=B @ T(xx, .55 + .08 * i * 0, .9) @ RY(.0) @ g3S(.80), **q); S.add(L["oar"], B @ T(xx + .1, 2.3, 1.9) @ RX(-.62 + .12 * sw) @ RZ(.35 * sw) @ T(0, -2.6, 0), obj=2530)
        if j == 0: Wd.E[3].draw(S, M=B @ T(7.6, 1.75, 0) @ RY(.5) @ g3S(.9), t=t, mood="joy", hands=[(.95, 3.2, .5), (-.6, 1.9, .5)])
    e, a, f = cam(lt, [(0, (-1, 8.5, 25), (-1, 7.5, -10), 47), (4.1, (3.0, 10.5, 29), (2.5, 9.5, -10), 47)]); return R_(e, a, f, sh=45, sc=(0, 3, -8))
CUTB = dict(sh=75, sc=(0, 22, 0), s0=(.24, .58, .90), s1=(1.0, .92, .74), Lc=(1.10, 1.02, .86), L=(-.35, .55, .85), gnd=(.62, .50, .36), fog=(0, 0))
def s8a(S, t, lt):  # up into the pyramid, above the king's room
    k = w(8, "high") - t0("8a"); cut(S, t, void=0); p = Wd.PT["five"]; q = Wd.PT["king"]; g = .5 + .5 * math.sin(t * 7)
    lt > k + .7 and S.add(dyn("ring", sweep([(p[0] + 4.6 * math.cos(a), p[1] - 2.4 + 5.2 * math.sin(a), 1.4) for a in np.linspace(0, TAU * sm(lt, k + .7, k + 1.3), 40)], .34 + .06 * g, 8, capr=True).mt("red"), 50), flags=1, obj=2600)
    e, a, f = cam(lt, [(0, (0, 30, 150), (0, 25, 0), 46), (k, (0, 30, 138), (0, 26, 0), 46), (k + 1.3, (p[0] - 1, p[1] - 1, 46), (p[0] - .5, p[1] - 3.5, 0), 44), (3.4, (p[0], p[1] - 1, 36), (p[0], p[1] - 3.5, 0), 44)]); return R_(e, a, f, base=CUTB)
def s8b(S, t, lt):  # red paint
    S.add(L["rroom"], flags=1, obj=600); k = w(8, "friends") - t0("8b"); u = sm(lt, .1, 1.5); prop(S, "paint", (0, 3.95, -2.66), k=1.42); wd = 6.0; x = -3.0 + wd * u
    u < 1 and S.add(up_box("cover", 1.0, 3.1, .05, "lime"), T((x + 3.05) / 2, 3.95, -2.60) @ g3S(max(.01, 3.05 - x), 1, 1), obj=6951, flags=1)
    ys = 3.95 + .55 * math.sin(lt * 15); M_ = T(min(x + 1.2, 4.2), 0, -.35); done = lt > k - .1
    if not done: fk(S, Wd.E[1], min(x + 1.0, 4.4), -.6, PI + .15, t=t, mood="calm", hands=[(.62 + .0, ys, 1.25), (-.7, 1.5, .3)], look=(.1, -.05)); p = Wd.E[1].hp[0]; prop(S, "brush", (p[0], p[1] + .1, p[2] - .3), RX(-1.2), 1.2)
    else: [fk(S, Wd.E[c_], x_, 1.0, -x_ * .12, .72, t=t, mood="joy", hands=[(1.1, 2.6, .5), (-1.1, 2.6, .5)], y=.25 * abs(math.sin(t * 7 + x_))) for x_, c_ in ((1.95, 1), (-1.95, 0))]
    for sx in (-1, 1): fl = 1 + .12 * math.sin(t * 17 + sx); prop(S, "torch", (sx * 6.2, 3.0, -1.9), RZ(sx * .15), 1.0, o=6970); S.add(Wd.sph[1], T(sx * 6.05, 5.0, -1.85) @ g3S(.34 * fl, .55 * fl, .34 * fl), obj=6971, mat="fire", heat=.35, flags=1)
    e, a, f = cam(lt, [(0, (-1.6, 4.4, 9.4), (-1.2, 4.2, -2), 46), (1.6, (.8, 4.4, 9.6), (.3, 4.2, -2), 46), (4.1, (0, 4.2, 12.6), (0, 3.7, -2), 46)]); return R_(e, a, f, base={**INS, "Lc": (.92, .76, .56)}, sh=14, p1=((-5.6, 5, 0), (.32, .17, .05), 8), p2=((5.6, 5, 0), (.32, .17, .05), 8))
def s8c(S, t, lt):  # the king himself
    desert(S, t); giza(S, 0, -88, 1.0, "pyrw", more=False); u = back(lt / .35, 1.4); Wd.K.draw(S, M=T(0, .9, 0) @ g3S(1.05) @ g3S(1, u, 1), t=t, mood="smug", hands=[(.32, 1.95, .62), (-.32, 1.90, .66)]); S.add(up_box("ped", 4.2, 1.0, 3.2, "granite"), T(0, .45, 0), obj=6960); tribe(S, [(-2.9, 1.2, 1.2, 0), (2.9, 1.2, -1.2, 1)], t, lean=.85, crouch=.35, hands=[(.5, .9, 1.3), (-.5, .9, 1.3)], look=(0, .3)); stars(S, (0, 5.2, .5), lt - .25, 14, 4.0, .30, .9, 6)
    e, a, f = cam(lt, [(0, (0, 2.8, 15.5), (0, 4.6, 0), 46), (1.4, (.4, 2.6, 13.4), (0, 4.4, 0), 46)]); return R_(e, a, f)
def s9a(S, t, lt):  # not slaves
    desert(S, t); giza(S, -20, -110, 1.0); k = w(9, "slaves") - t0("9a"); sh_ = .35 * math.sin(lt * 11) * (lt > .3); tribe(S, [(-2.3, -.8, .18, 1), (2.3, -.8, -.18, 2)], t, mood="angry" if lt < k else "smug", hands=[(.30, 1.95, .62), (-.30, 1.85, .66)], look=(sh_, 0)); fk(S, Wd.E[0], 0, .5, 0, t=t, mood="flat", hands=[(.30, 1.95, .62), (-.30, 1.85, .66)], look=(-sh_, 0))
    e, a, f = cam(lt, [(0, (0, 4.1, 15.8), (0, 4.0, 0), 43), (1.5, (0, 4.0, 14.0), (0, 3.8, 0), 43)]); return R_(e, a, f)
def oven(S, t, x, z): S.add(L["oven"], T(x, 0, z), obj=6500); fl = 1 + .2 * math.sin(t * 15 + x); S.add(Wd.sph[1], T(x, .42, z + 1.55) @ g3S(.40, .42 * fl, .14), mat="fire", heat=.3, flags=1, obj=6501); [S.add(Wd.sph[1], T(x + .5 * math.sin(i + t), 2.9 + 1.9 * ((t * .5 + i / 5) % 1) * 2, z - .1) @ g3S(.18 + .55 * ((t * .5 + i / 5) % 1)), mat="smokew", flags=1, obj=6502 + i) for i in range(5)]
def s9b(S, t, lt):  # the town with the bakeries
    desert(S, t); giza(S, -26, -150, 1.0); [S.add(L["hut"], T(x, 0, z) @ RY(r) @ g3S(s_), obj=6400 + i) for i, (x, z, r, s_) in enumerate(((-12, -9, .25, 1.0), (11.5, -10, -.3, 1.05), (-19, -26, .1, 1.1), (1, -27, 0, 1.15), (20, -27, -.1, 1.1), (-8, -42, 0, 1.2), (12, -44, 0, 1.2)))]; palms(S, [(-6.5, -17), (6.5, -18), (17, -16)])
    oven(S, t, -3.6, -4.2); oven(S, t, 3.9, -4.6); prop(S, "table", (0, 0, 1.1), k=1.0, o=6960); [prop(S, "loaf" if i % 2 else "loafs", (-2.4 + 1.2 * i, 2.13, 1.1 + .3 * (i % 2)), k=.85, o=6962) for i in range(5)]; h = .35 * abs(math.sin(t * 5))
    fk(S, Wd.E[3], .2, -.9, 0, t=t, mood="joy", hands=[(.75, 2.5 + h, .75), (-.75, 2.5 + h, .75)]); prop(S, "loafs", (.2, 3.0 + h * 1.7 + .5 * h, .05), RZ(t * 2 * 0), 1.35, o=6966); fk(S, Wd.E[2], -3.6, -.6, .6, t=t, mood="happy", mouth=.4 * abs(math.sin(t * 9)), hands=[(.25, 2.45, .72), (-.6, 1.6, .4)]); p = Wd.E[2].hp[0]; prop(S, "loaf", (p[0], p[1], p[2] + .15), k=.6, o=6967)
    gx = 4.3 - 1.0 * sm(lt, 1.7, 2.2); goat(S, gx, 1.2, t, -1.35, .98, nod=-.12 + .1 * math.sin(t * 12) * (lt > 2.1))
    e, a, f = cam(lt, [(0, (7, 12, 24), (0, 4.5, -8), 48), (1.4, (2.2, 6.4, 15.0), (0, 3.8, -2), 46), (3.1, (.6, 5.0, 14.0), (0, 3.5, 0), 44)]); return R_(e, a, f, sh=30, sc=(0, 3, -6))
def s9c(S, t, lt):  # their own tombs
    desert(S, t); giza(S, 4, -140, 1.1, more=False); [S.add(L["ttomb"], T(x, 0, z) @ RY(r), obj=6400 + i) for i, (x, z, r) in enumerate(((-5.4, -5, .25), (.6, -6.2, 0), (6.6, -5.2, -.2), (-9.5, -15, .2), (-2.6, -16, 0), (4.4, -16, -.1), (11, -15, -.1)))]; tribe(S, [(-2.2, .4, PI - .2, 0), (1.9, .5, PI + .15, 2)], t, look=(0, .32), hands=[(.12, 1.9, .72), (-.12, 1.9, .72)]); prop(S, "loaf", (.5, 0, -2.9), k=.8); prop(S, "jar", (1.5, 0, -2.8), k=.8, o=6952)
    e, a, f = cam(lt, [(0, (-2.6, 6.2, 14.5), (0, 4.0, -6), 47), (2.1, (1.4, 5.0, 12.6), (0, 3.9, -6), 47)]); return R_(e, a, f, base=EVE, sh=26, sc=(0, 2, -6))
F1 = [(k, globals()["s" + k]) for k in SC0]
