# sc2.py : mud, screw, street, wall, legs, cement (lines 6 to 10)
from sc1 import *
SC2 = {"6a": w(6, "deep") - .10, "6b": w(6, "so") - .06, "6c": w(6, "and") - .06, "7a": w(7, "a") - .07, "7b": w(7, "too") - .06, "7c": w(7, "too", 2) - .06, "8a": w(8, "but") - .08, "8b": w(8, "theres") - .10, "8c": w(8, "so") - .07, "8d": w(8, "a", 2) - .08, "8e": w(8, "into") - .06, "9a": w(9, "then") - .09, "9b": w(9, "and") - .07, "9c": w(9, "build") - .08, "10a": w(10, "the") - .15, "10b": w(10, "so") - .08}
SC0.update(SC2)
G0 = -4.75                                               # floor inside the shell (his feet)
def boatgoat(S, x, y, t, z=-2.2):
    if not hasattr(Wd, "boat"): Wd.boat = up(hull([(x * 2.1, .75, z * .85) for x in (-1, 1) for z in (-1, 1)] + [(2.7, .95, 0), (-1.5, -.1, .35), (-1.5, -.1, -.35), (1.7, -.1, .3), (1.7, -.1, -.3)]).mt("woodp") + box(4.4, .14, 1.9, .05, 1).t(0, .78, 0).mt("red"), 40); Wd.rod = up(sweep([(0, 0, 0), (1.3, 1.5, 0), (2.2, 2.0, 0), (2.9, 1.9, 0)], [.06, .045, .03, .02], 8).mt("woodd"), 50)
    M = T(x, y + .10 * math.sin(t * 2.3), z) @ RZ(.05 * math.sin(t * 1.9)); S.add(Wd.boat, M, obj=2300); goat().draw(S, M @ T(-.3, .10, 0) @ RY(PI / 2 - .25) @ g3S(.80), t, look=.2 + .2 * math.sin(t * 2), nod=.1); S.add(Wd.rod, M @ T(.9, .9, .3), obj=2301); p = pt(M, (3.8, 2.8, .3)); tube_line(S, "fl", [p, (p[0], y - 1.6, p[2])], .018, "tooth", 2301, 4, 4); return p
def riverbed(S, X, t, cx, surf_=12.0, bed=7.3, boat=0.0):
    x = np.arange(cx - 22, cx + 22.1, 1.0); S.add(edyn("bed", strip(x, 0 * x + bed + .12 * np.sin(x * .9), 0 * x + bed - .75 + .12 * np.sin(x * .6), .03, "bed") + floorstrip(x, 0 * x + bed + .12 * np.sin(x * .9), -14, .03, "bed")), flags=1, obj=2310)
    yw = lambda z: surf_ + .16 * np.sin(x * .8 + t * 2.6 + z) + .08 * np.sin(x * 1.9 - t * 3.7); S.add(up_box("rback", 90, 9, .1, "riverw"), T(cx, surf_ - 4.6, -13.5), flags=1, obj=2311); S.add(edyn("rfront", strip(x, yw(0), 0 * x + bed + .12 * np.sin(x * .9), 0, "riverf")), flags=3, obj=2312); S.add(edyn("rtop", floorstrip(x, yw(0), -14, 0, "riverw")), flags=1, obj=2313)
    for i in range(4): xx = cx - 9 + ((i * 5.3 + t * (1.1 + .3 * i)) % 18); fish(S, T(xx, bed + 1.0 + .95 * i + .15 * math.sin(t * 3 + i), -1.6 - .9 * i) @ g3S(.95 + .15 * (i % 2)), t + i, o=2320 + i)
    for i in range(8): u = (t * .4 + i * .125) % 1; S.add(Wd.sph[1], T(cx - 6 + i * 1.7, bed + .2 + (surf_ - bed) * u, -1.2) @ g3S(.09 + .05 * (i % 3)), mat="tooth", flags=1, obj=2325)
    for i in range(7): xx = cx - 8 + 2.6 * i; S.add(dyn("weed%d" % i, sweep([(xx + .22 * k * math.sin(t * 2 + i + k * .5) * .5, bed + .45 * k, -.8) for k in range(5)], [.10, .09, .07, .05, .02], 6).mt("leaf")), flags=1, obj=2326)
    boatgoat(S, boat, surf_ - .25, t); clouds(S, t, cx, 30)
    for i in range(-4, 5): S.add(Wd.L["tree"][i % 3], T(cx + i * 6.0, surf_ - .1, -22 - 2 * (i % 2)) @ g3S(1.2), flags=1, obj=481)
def garrow(S, k, x0, x1, y, z, m, r=.26, prog=1.0): arrow(S, k, [(x0, y, z), (x1, y, z)], r, m, prog, 2.2)
def section2(S, X, a, t, cx=None, river=False, boat=0.0, **q):
    """the giant under the river"""
    B = Wd.B; W = T(X, 0, 0) @ AX; earth(S, X + .40, top=False, ys=6.65); riverbed(S, X, t, X - 2 if cx is None else cx, boat=boat); B.spin(S, W, a); return W
def chamber(S, X, lev, t, key="cham", m="mudb", x0=-2.45, x1=-.62):
    xs = np.linspace(X + x0, X + x1, 9); yt = lev + .10 * np.sin(xs * 4 + t * 8) * (abs(lev) < 4.4); yt = np.minimum(yt, 4.80); S.add(edyn(key, strip(xs, yt, 0 * xs - 4.82, .02, m) + floorstrip(xs, yt, -4.6, .02, m)), flags=1, obj=2330)
def cheeks(S, k):  # his mouth is full too
    if k <= .02: return
    for sx in (-1, 1): S.add(Wd.sph[2], Wd.R.H @ T(sx * .36, -.20, .46) @ g3S(.24 * k, .21 * k, .20 * k), mat="skin", obj=5012, flags=1, tint=(1.0, .93, .92))
# 6 ---------------------------------------------------------------- the mud pushes back
def s6a(S, t, lt):
    k = w(6, "pushes") - t0("6a"); push = outc((lt - k) / .30) if lt > k else 0; X = 3.0 + .35 * lt * (lt < k) + .35 * k * (lt >= k) - 1.25 * push + .10 * math.sin(max(0, lt - k) * 26) * math.exp(-max(0, lt - k) * 4); a = 1.0 * min(lt, k) + .15 * max(0, lt - k); W = section2(S, X, a, t, cx=1.0, boat=-1.6); Wd.B.body(S, W, True, legs=False, motors=False, bulk=False)
    for i, y in enumerate((3.4, .3, -2.8)): p = 1.0 * bump(lt, k - .15 + .05 * i, .5) + .25 * math.sin(t * 12 + i) * (lt > k); x1 = X + 1.25 - .0; garrow(S, "ma%d" % i, x1 + 3.6 - 1.0 * p, x1 + .55 - .5 * p, y, .9, "arrowr", .30, outc((lt - .10 - .06 * i) / .25))
    u = lt - k
    if u > -.1:  # mud shoots through the openings
        for i, (y, z, v) in enumerate([(3.2, -.6, 5.6), (1.1, -.35, 7.0), (-1.0, -.7, 6.4), (2.2, -1.9, 6.2), (-2.6, -.5, 6.0)]):
            g = lin(lt, k - .05 + .05 * i, k + .35 + .05 * i)
            if g > .02: P = [(X - .7 - v * q, y + 1.0 * q - 4.6 * q * q, z) for q in np.linspace(0, .95 * g, 9)]; P = [p for p in P if p[1] > -4.75] or P[:3]; len(P) > 2 and tube_line(S, "mj%d" % i, P, [.26 * (1 + .22 * math.sin(j * 1.3 - t * 26 + i)) for j in range(20)], "mudl", 2340, 20, 9); e_ = P[-1]; puffs_(S, e_, t + i * .1, .30, 6, "mudl", 2341)
        lev = -4.8 + 1.3 * sm(lt, k, k + 1.3); xs = np.linspace(X - 11, X - .6, 22); yt = lev + .16 * np.sin(xs * 1.4 + t * 6); S.add(edyn("flood", strip(xs, yt, 0 * xs - 4.83, .02, "mudb") + floorstrip(xs, yt, -4.6, .02, "mudb")), flags=1, obj=2342)
    sl = 3.4 * outc(max(0, u) / .6); st = t * 26; rc(S, X - 4.3 - sl, G0 + .15 * sm(lt, k, k + .8), -1.1, PI / 2 - .6, t=t, mood="happy" if lt < k - .1 else "scared", hands=[(.60, 2.9 + .12 * math.sin(t * 28), 1.0), (-.55, 2.9 - .12 * math.sin(t * 28), 1.0)] if u > 0 else [(.75, 3.5, .4), (-.6, 1.9, .5)], lean=.22 * (u > 0), feet=[(.30, .16 * max(0, math.sin(st)), -.25 + .3 * math.cos(st)), (-.30, .16 * max(0, -math.sin(st)), -.25 - .3 * math.cos(st))] if u > 0 else None)
    e, a_, f = cam(lt, [(0, (9.5, 6.0, 27.5), (-.3, 2.6, 0), 42), (k, (8.6, 4.6, 25.5), (-.6, 1.3, 0), 42), (2.05, (6.5, 1.4, 22.0), (-1.3, -1.2, 0), 41)]); e, a_ = shake(e, a_, lt, k, .40, .6); return dict(e=e, a=a_, f=f, kw=dict(sh=15, sc=(0, 3, -3), ao=(1.0, 1.0)))
def s6b(S, t, lt):
    X = 2.0; k = w(6, "giant") - t0("6b"); f0, f1 = w(6, "keeps") - t0("6b"), w(6, "mud", 2) - t0("6b") + .10; g = inc((lt + .02) / (k + .02)) if lt < k else 1; W = section2(S, X, .8 + .9 * lt, t, cx=0); B = Wd.B; B.body(S, W, True, legs=False, motors=False, bulk=False); dy = 9.5 * (1 - g) + .18 * bump(lt, k, .16); S.add(B.bhH, T(0, dy, 0) @ W, obj=721); lev = lerp(-4.5, 4.7, sm(lt, f0, f1)); chamber(S, X, lev, t)
    if f0 < lt < f1: [puffs_(S, (X - 1.5, lev + .1, .1), t + i * .13, .30, 6, "mudl", 2341) for i in range(2)]; [tube_line(S, "in%d" % i, [(X - .5, y, -.3), (X - 1.0, y - .1, -.1), (X - 1.4, max(lev, y - 1.8), .0)], [.22 * (1 + .2 * math.sin(j * 1.5 - t * 28)) for j in range(12)], "mudl", 2340, 12, 8) for i, y in enumerate((3.6, .7, -2.0)) if y > lev]
    ck = sm(lt, f0 + .25, f0 + .55); knock = .10 * math.sin(lt * 30) * (k + .1 < lt < f0 + .1); rc(S, X - 4.35, G0, -.9, lerp(PI / 2 - .75, .25, sm(lt, f0 + .1, f0 + .35)), t=t, mood="happy" if lt < f0 + .2 else "calm", look=(.0, -.12), hands=[(.55, 3.05 + knock, .95), (-.7, 1.9, .4)] if lt < f0 + .15 else [(.62, 2.15, .60), (-.62, 2.15, .60)], tilt=.06 * math.sin(t * 7) * ck); cheeks(S, ck * (1 + .06 * math.sin(t * 16)))
    stars(S, (X - 2.6, -4.2, .4), lt - k, 8, 1.7, .22, .45, 3); puffs(S, (X - 2.6, -4.6, .3), lt - k, 9, .28, 1.8, .2, .5, "dustp", 3)
    e, a_, f = cam(lt, [(0, (X - 8.8, 2.2, 18.2), (X - 2.3, .4, -.5), 42), (2.1, (X - 7.8, -.6, 14.4), (X - 2.7, -1.1, -.5), 42)]); e, a_ = shake(e, a_, lt, k, .32, .45); return dict(e=e, a=a_, f=f, kw=dict(sh=13, sc=(0, 1, -3), ao=(1.0, 1.0)))
def s6c(S, t, lt):
    X = 2.6; k = w(6, "just") - t0("6c"); W = section2(S, X, 1.6 + .5 * lt, t, cx=.5, boat=-2.4 + .3 * lt); B = Wd.B; B.body(S, W, True, legs=False, motors=True); chamber(S, X, 4.8, t); j = .16 * math.sin(t * 15)
    for i, y in enumerate((3.5, .2, -3.1)): garrow(S, "ma%d" % i, X + 4.9 + j, X + 1.35 + j, y, .9, "arrowr", .32, 1); garrow(S, "mb%d" % i, X - 5.6 - j, X - 2.0 - j - .25, y, 1.0, "arrowb", .32, outc((lt - .05 - .07 * i) / .22))
    rc(S, X - 4.6, G0, -.5, -.15, t=t, mood="joy" if lt > k + .1 else "calm", look=(.05, -.05), hands=[(.80, 3.55, .55), (-.62, 1.85, .45)] if lt > k + .1 else [(.62, 1.9, .5), (-.62, 1.9, .5)]); lt < k and cheeks(S, 1 - sm(lt, k - .2, k))
    e, a_, f = cam(lt, [(0, (X - 10.5, 2.2, 24.5), (X - 2.2, -.6, 0), 43), (1.75, (X - 8.8, 1.0, 22.8), (X - 2.0, -1.2, 0), 43)]); e, a_ = shake(e, a_, t, 0, .02, 99); return dict(e=e, a=a_, f=f, kw=dict(sh=15, sc=(0, 2, -3), ao=(1.0, 1.0)))
# 7 ---------------------------------------------------------------- the long screw
def belt(S, x0, x1, y, z, t, v=2.4, lumps=True, k="belt"):
    n = x1 - x0; S.add(up_box("blt%d" % round(n), n, .14, 1.7, "belt"), T((x0 + x1) / 2, y, z), obj=2350); S.add(up_box("blf%d" % round(n), n, .22, .16, "rail"), T((x0 + x1) / 2, y - .22, z + .85), obj=2351); S.add(up_box("blf%d" % round(n), n, .22, .16, "rail"), T((x0 + x1) / 2, y - .22, z - .85), obj=2351)
    if not hasattr(Wd, "roll"): Wd.roll = up(cyl(.17, 1.72, .02, 14).rx(PI / 2).t(0, 0, -.86).mt("steel") + cyl(.05, 1.74, n=8).rx(PI / 2).t(.09, .0, -.87).mt("dark"), 45); Wd.bleg = up(box(.18, 3.6, .18).t(0, -2.0, .7).mt("whd") + box(.18, 3.6, .18).t(0, -2.0, -.7).mt("whd"))
    for i in range(int(n / 1.1)): S.add(Wd.roll, T(x0 + .6 + i * 1.1, y - .26, z) @ RZ(t * v / .17), obj=2352)
    for i in range(int(n / 4.4) + 1): S.add(Wd.bleg, T(x0 + 1.0 + i * 4.4, y, z), obj=2353)
    if lumps:
        for i in range(int(n / .62)): x = x1 - ((i * .62 + t * v) % n); q = 1 if x < x1 - .5 else 0; q and S.add(Wd.B.lump[i % 5], T(x, y + .24, z + .28 * math.sin(i * 2.7)) @ RY(i) @ g3S(.38 + .10 * math.sin(i * 1.9), .27, .38), mat="mudl", obj=2354, flags=1)
def s7a(S, t, lt):
    X = 3.0; W = T(X, 0, 0) @ AX; B = Wd.B; earth(S, X + .4); groundtop(S); B.spin(S, W, .7 * lt); B.body(S, W, True, legs=False, motors=False); chamber(S, X, 4.8, t); f_ = 5.6 * lt; B.screw(S, T(X, 0, 0), f_); xr = X - 12.4
    for k in range(5): S.add(B.ringH[k % 2], T(X - 9.6 - k * LR, 0, 0) @ AX, obj=500 + k)
    belt(S, X - 27, X - 11.6, -1.35, -1.15, t, 2.6); end = B.sB + V3(X, 0, 0)
    for i in range(4): u = (t * 2.4 + i / 4) % 1; S.add(B.lump[i], T(end[0] - .5 - .5 * u, end[1] - .2 - 2.2 * u * u, -1.15 + .2 * math.sin(i * 2)) @ RZ(u * 4 + i) @ g3S(.42), mat="mudl", obj=2355, flags=1)
    hit = 1.18; hx = X - 13.6; v = lt - hit; rc(S, hx, G0 + .55, -.2 + .5, .25, t=t, mood="joy" if v < 0 else "flat", look=(.35 if v < 0 else .0, -.25 if v < 0 else .0), hands=[(.78, 3.7 + .12 * math.sin(t * 10), .4), (-.65, 1.9, .45)] if v < 0 else [(.72, 1.75, .4), (-.72, 1.75, .4)], sq=1 - .12 * bump(v, 0, .16)); H_ = pt(Wd.R.H, (0, .80, 0))
    if v > -.4: yy = H_[1] + .04 + (22 * v * v if v < 0 else 0); s_ = 1 + .4 * bump(v, 0, .15); S.add(B.lump[2], T(H_[0], yy, H_[2]) @ g3S(.40 * s_, .26 / s_, .40 * s_), mat="mudl", obj=2356)
    v > 0 and [S.add(Wd.sph[1], T(H_[0] + .33 * math.sin(i * 2.4), H_[1] - .10 - .35 * min(1, v * (1 + i * .3)), H_[2] + .33 * math.cos(i * 2.4)) @ g3S(.07, .13, .07), mat="mudl", obj=2356, flags=1) for i in range(5)]
    e, a_, f = cam(lt, [(0, (X - 5.6, -.6, 12.0), (X - 2.7, -2.0, -1), 41), (.95, (X - 9.4, .8, 12.4), (X - 8.2, -.6, -1), 41), (1.9, (X - 11.6, .4, 11.6), (X - 13.0, -1.6, -.6), 41)]); return dict(e=e, a=a_, f=f, kw=dict(sh=12, sc=(X - 7, 0, -2), ao=(.9, 1.0)))
def s7bc(S, t, lt, up_=False):
    X = 1.4; k = (w(7, "fast") if not up_ else w(7, "slow")) - t0("7c" if up_ else "7b"); m_ = (w(7, "sinks") if not up_ else w(7, "goes")) - t0("7c" if up_ else "7b"); amt = outc((lt - k - .12) / max(.3, m_ - k + .25)) if lt > k + .12 else 0; ov = .12 * math.exp(-max(0, lt - m_) * 5) * math.cos((lt - m_) * 22) * (lt > m_); A = (2.5 if up_ else -2.5) * (amt + ov); b = lambda x: A * np.exp(-((x + .2) / 4.3) ** 2); v = 16.0 if not up_ else 1.2; B = Wd.B; W = T(X, 0, 0) @ AX
    earth(S, X + .4, bump=b); groundtop(S, bump=b); street(S, t, cx=0, bump=b, bus=(-5.8 + 3.2 * amt) if not up_ else (-1.0 + .9 * math.sin(t * 3.0) * amt), clock=7.5, lamps=True); clouds(S, t); B.spin(S, W, (1.4 if not up_ else .3) * lt); B.body(S, W, True, legs=False); lev = 4.8 if up_ else lerp(4.8, 1.2, amt); chamber(S, X, lev, t); B.screw(S, T(X, 0, 0), v * lt)
    for q in range(4): S.add(B.ringH[q % 2], T(X - 9.6 - q * LR, 0, 0) @ AX, obj=500 + q)
    y = lambda x: YS + float(b(np.array([x]))[0]); s_ = lambda x: math.atan(float((b(np.array([x + .4])) - b(np.array([x - .4])))[0] / .8)); gx = 3.4 - 2.3 * amt if not up_ else .9; goat().draw(S, T(gx, y(gx), -.85) @ RZ(s_(gx)) @ RY(-1.1 if not up_ else -.4) @ g3S(.92), t, look=.1, nod=.05, legs=[.3 * math.sin(t * 20) * amt * (lt < m_ + .2)] * 2 + [0, 0]); rx = 1.0 - .6 * amt if not up_ else -1.3
    rc(S, rx, y(rx), -.65, .15, 1.0 * K * 1.2, t=t, mood="scared" if amt > .1 else "happy", hands=[(.95, 3.3 + .3 * math.sin(t * 17), .3), (-.95, 3.3 - .3 * math.sin(t * 17), .3)] if amt > .05 else [(.8, 3.6, .3), None], roll=s_(rx) * .8)
    for i in range(6): xx = -.2 + (i - 2.5) * 1.0; amt > .1 and S.add(dyn("cg%d" % i, sweep([(xx + .14 * math.sin(j * 2.4 + i), y(xx) - .10 - .24 * j * amt, .03) for j in range(5)], [.06, .05, .04, .03, .012], 6).mt("eye")), flags=1, obj=2360)
    if not up_: amt > .05 and [S.add(B.clods[i % 5], T(-.2 + .5 * math.sin(i * 2.1) + X * .3, 5.4 + 2.2 * (1 - ((t * 1.9 + i * .13) % 1)), .10) @ RZ(i + t * 4) @ g3S(.22), flags=1, obj=2361) for i in range(7)]; [S.add(B.lump[i % 5], T(X - 12.9 - 7 * u, 1.3 + 2.2 * u - 5.0 * u * u, -1.0) @ RZ(u * 5) @ g3S(.5), mat="mudl", flags=1, obj=2362) for i in range(8) for u in [(t * 2.2 + i / 8) % 1]]
    else: garrow(S, "upa", 0, 0, 0, 0, "arrowd") if False else arrow(S, "upa", [(-.2, 5.5, .7), (-.2, 6.3 + 1.9 * amt, .7)], .30, "arrowd", outc((lt - k) / .25) if lt > k else 0, 2.1)
    dl = V3(-.25, YS - .7 + .32 * A, 0); e, a_, f = cam(lt, [(0, (4.8, 11.2, 21.0), tuple(dl + V3(0, .3, 0)), 42), (2.3, (3.4, 11.6 if not up_ else 9.6, 17.5), tuple(dl + V3(0, .4, 0)), 41)]); e, a_ = shake(e, a_, lt, k + .12, .10, 1.4); return dict(e=e, a=a_, f=f, kw=dict(sh=13, sc=(0, 8, -4), ao=(1.0, 1.0)))
def s7b(S, t, lt): return s7bc(S, t, lt)
def s7c(S, t, lt): return s7bc(S, t, lt, True)
# 8 ---------------------------------------------------------------- who pushes, and the wall
def s8a(S, t, lt):  # three small helpers against the giant
    X = 4.6; W, xr = section(S, X, .0, t=t, rings=0, jack=.05, screw=False, legs=False, st=dict(bus=None, clock=1.0)); k = w(8, "thousand") - t0("8a"); q = .5 + .5 * math.sin(t * 20); st = t * 15; x0 = X - 2.75; lean = .42 + .05 * math.sin(t * 20)
    fe = lambda s: [(.30, .10 * max(0, math.sin(st + s)), -.55 + .28 * math.cos(st + s)), (-.30, .10 * max(0, -math.sin(st + s)), -.55 - .28 * math.cos(st + s))]
    rc(S, x0 - 1.42 + .03 * q, G0, -.85, PI / 2 - .12, t=t, mood="angry", lean=lean, hands=[(.52, 2.75, 1.62), (-.52, 2.75, 1.62)], feet=fe(0), look=(-.55 * sm(lt, k + .5, k + .7), .10), sweat=.9); mole(S, T(x0 - 2.75 + .03 * q, G0, -.80) @ RY(PI / 2 - .25) @ RX(.25) @ g3S(.80), t, hands=[(.42, .95, .62), (-.42, .95, .62)]); goat().draw(S, T(x0 - 4.65 + .04 * q, G0, -.80) @ RY(PI / 2 - .1) @ RX(.10) @ g3S(.78), t, look=-.1, nod=.55 + .06 * math.sin(t * 20), legs=[.35 * math.sin(st), -.35 * math.sin(st), -.35 * math.sin(st + 1), .35 * math.sin(st + 1)])
    for i in range(3): u = (t * 2.2 + i / 3) % 1; S.add(Wd.sph[1], T(x0 - 1.9 - 2.0 * i - .5 * u, G0 + .12 + .3 * u, -.4) @ g3S(.16 * (1 - u) + .01), mat="dustp", flags=1, obj=2370)
    e, a_, f = cam(lt, [(0, (x0 + .6, -2.1, 11.0), (x0 - 2.6, -2.85, -.8), 42), (k - .25, (x0 + .9, -1.9, 11.6), (x0 - 2.5, -2.7, -.8), 42), (k + .55, (x0 + 5.0, 1.6, 26.5), (x0 - 2.0, -1.9, 0), 42), (2.2, (x0 + 5.2, 1.6, 27.5), (x0 - 2.0, -1.8, 0), 42)]); return dict(e=e, a=a_, f=f, kw=dict(sh=14, sc=(x0, 1, -3), ao=(.9, 1.0)))
def s8b(S, t, lt):  # the wall is mud
    X = 9.0; W, xr = section(S, X, 0, t=t, rings=0, jack=.05, screw=False, legs=False, land_=False); k = w(8, "hold") - t0("8b"); u = lt - k; x0 = X - 14.2; br = outc(max(0, u) / .25); Bm = T(x0, -5.05, .3) @ RY(.12) @ g3S(K); h0, h1 = V3(.46 + .30 * br, 2.02 + .35 * br, 1.05), V3(-.46 - .30 * br, 2.02 + .35 * br, 1.05); Wd.R.draw(S, M=Bm, t=t, mood="happy" if lt < k - .15 else "worried", hands=[h0, h1], look=(0, .22 if lt < k + .35 else .0), tilt=.12 * sm(lt, k + .35, k + .5))
    c = pt(Bm, (0, 2.12, 1.15))
    if u < 0: S.add(Wd.B.lump[1], T(*c) @ g3S(.44 + .02 * math.sin(t * 9), .36, .36), mat="mudl", obj=2380); [S.add(Wd.sph[1], T(c[0] + .28 * math.sin(i * 2.3), c[1] - .3 - .8 * ((t * 1.3 + i * .27) % 1) ** 2, c[2] + .2) @ g3S(.05, .085, .05), mat="mudl", flags=1, obj=2381) for i in range(5)]
    else:
        for i in range(12): q = random.Random(i); d = V3(q.uniform(-1, 1) * 1.2, q.uniform(-.2, 1.2), q.uniform(-.2, .9)); p = V3(*c) + d * min(u, .6) - V3(0, 5.5 * u * u, 0); p[1] = max(p[1], -4.98); S.add(Wd.B.lump[i % 5], T(*p) @ g3S(.17 + .05 * (i % 3), (.17 if p[1] > -4.9 else .08), .17), mat="mudl", obj=2380, flags=1)
        for s in (0, 1): p = pt(Bm, (h0, h1)[s]); S.add(Wd.B.lump[s], T(p[0], p[1] + .09, p[2] + .02) @ g3S(.15, .09, .15), mat="mudl", obj=2382, flags=1)
    for i in range(6): uu = (t * .7 + i * .17) % 1; S.add(Wd.sph[1], T(x0 - 3 + i * 1.3, 4.6 - 9.4 * uu * uu, -.6) @ g3S(.08, .12, .08), mat="mudl", flags=1, obj=2383)
    e, a_, f = cam(lt, [(0, (x0 + 1.8, -2.9, 8.4), (x0 + .05, -3.35, .3), 40), (1.4, (x0 + 1.0, -3.1, 6.6), (x0 + .02, -3.45, .3), 39)]); return dict(e=e, a=a_, f=f, kw=dict(sh=9, sc=(x0, -2, -1), ao=(.8, 1.0)))
def segfly(S, x, rot, T0, lt, key=0, d=.24, obj=500, fromz=7.0):
    """the pieces of a half ring fly in one after another; T0 = landing times"""
    P = Wd.B.segH[rot]
    for i, m in enumerate(P):
        v = lt - T0[min(i, len(T0) - 1)]
        if v < -d: continue
        g = 1.0 if v > 0 else 1 - (-v / d) ** 2; S.add(m, T(x, 0, fromz * (1 - g) + .0) @ RX(-.9 * (1 - g)) @ AX, obj=obj)
def s8c(S, t, lt):
    X = 6.0; xr = X - 7.19 - 2.15; W, _ = section(S, X, 0, xr=xr, t=t, rings=5, screw=False, st=dict(bus=-8 + 1.5 * lt)); n = len(Wd.B.segH[1]); T0 = [.36 + .30 * i for i in range(n)]; k0 = int(round(xr / LR)); segfly(S, xr + LR, (k0 + 1) % 2, T0, lt)
    for i, q in enumerate(T0): 0 < lt - q < .4 and (puffs(S, (xr + 1, 4.4 * math.sin(1.35 - .95 * i), .4), lt - q, 6, .24, 1.1, .1, .4, "dustg", 10 + i))
    done = lt > T0[-1]; rc(S, xr + 3.6, G0, -.7, -PI / 2 + .95, t=t, mood="joy" if done else "wow", look=(.05, -.25 + .1 * math.sin(t * 5)), hands=[(.85, 3.6 + .1 * math.sin(t * 12), .4), (-.85, 3.6 - .1 * math.sin(t * 12), .4)] if done else [(.72, 2.0, .5), (-.72, 2.0, .5)]); e, a_, f = cam(lt, [(0, (xr + 6.5, 1.6, 21.0), (xr + 1.4, -1.6, -1), 41), (1.8, (xr + 5.0, .6, 17.6), (xr + 1.6, -1.9, -1), 41)])
    for q in T0: e, a_ = shake(e, a_, lt, q, .10, .25)
    return dict(e=e, a=a_, f=f, kw=dict(sh=13, sc=(xr + 1, 1, -3), ao=(.9, 1.0)))
IN = dict(Lc=(.86, .82, .74), sky=(.62, .65, .74), gnd=(.48, .44, .43), ao=(.8, 1.0))
def insideset(S, t, jack=2.2, rings=7, x1=-9.2):
    """full rings, looking forward from inside; front edge of the last ring at x1"""
    B = Wd.B; W = AX; B.body(S, W, False, jack=jack)
    for k in range(rings): S.add(B.ringF[k % 2], T(x1 - k * LR, 0, 0) @ AX, flags=1, obj=500 + k)
    S.add(up_box("walk", 30, .16, 3.0, "deck"), T(x1 - 14.2, -3.55, 0), obj=2390); [S.add(up_box("walkr", 30, .10, .12, "rail"), T(x1 - 14.2, -3.42, z), obj=2391) for z in (-1.5, 1.5)]
    for k in range(6): S.add(up_box("tl", .9, .16, .22, "lampw"), T(x1 - 2.2 - 3.2 * k, 3.35, 2.25), flags=1, obj=2392)
    tube_line(S, "cable", [(x1 - 24, 1.9, 3.75), (x1 - 12, 1.75, 3.75), (x1 - .4, 1.9, 3.75)], .10, "red", 2393, 14, 8); tube_line(S, "cable2", [(x1 - 24, 1.55, 3.85), (x1 - 12, 1.4, 3.85), (x1 - .4, 1.55, 3.85)], .10, "teal", 2394, 14, 8); return W
def ang(i): a0, a1 = Wd.B.segA[i]; return (a0 + a1) / 2
ORD = [(1, 0), (2, 0), (0, 0)]
RT = math.radians(270 - 348)
def s8d(S, t, lt):
    B = Wd.B; W = insideset(S, t); Yr = -9.2; seq = [3, 4, 5]; d = .53; n = min(len(seq) - 1, int(lt / d)); rot = RT; placed = [0, 1, 2] + seq[:n]; u = (lt - n * d) / d; tg = ang(seq[n]) + rot; pv = (ang(seq[n - 1]) if n else ang(2)) + rot; turn = sm(u, .0, .55); reach = sm(u, .52, .80); done = u > .82; phi = lerp(pv, tg, turn)
    for i in placed + ([seq[n]] if done else []): S.add(B.seg[i], T(Yr + LR, 0, 0) @ AX @ RY(rot), obj=560 + i)
    B.erector(S, W, phi, reach * (1 - .0 * (u > .85)), None if done else seq[n], y=-8.2 + .0); v = lt - n * d - .82 * d
    if v > 0: p = pt(AX, (4.4 * math.sin(tg), -8.2, 4.4 * math.cos(tg))); puffs(S, p, v, 7, .26, 1.2, .0, .35, "dustg", n); stars(S, p, v, 6, 1.0, .20, .35, n)
    rc(S, -12.0, -3.47, 1.05, -PI / 2 - .35 if int(lt * 1.6) % 4 == 3 else PI / 2 + .35, t=t, mood="happy", look=(.2 * math.sin(t * 3), -.3), hands=[(.85, 3.55 + .12 * math.sin(t * 9), .55), (-.75, 3.0 + .12 * math.sin(t * 9 + 2), .75)])
    e, a_, f = cam(lt, [(0, (-19.8, -1.0, -1.2), (-6, .20, .0), 62), (1.8, (-18.3, -.8, -.6), (-6, .15, 0), 61)]); e, a_ = shake(e, a_, lt, n * d + .82 * d, .10, .25); return dict(e=e, a=a_, f=f, kw=dict(sh=9, sc=(-11, 0, 0), p1=((-14, 3.0, 1.9), (.75, .62, .40), 6.0), **IN))
def s8e(S, t, lt):  # the last piece is a wedge
    B = Wd.B; W = insideset(S, t); k = w(8, "ring") - t0("8e") + .05; [S.add(B.seg[i], T(-7.2, 0, 0) @ AX @ RY(RT), obj=560 + i) for i in range(6)]; g = inc((lt + .10) / (k + .10)) if lt < k else 1; dx = 3.6 * (1 - g); S.add(B.seg[6], T(-7.2 + dx, .9 * (1 - g) * -1, 0) @ AX @ RY(RT), obj=566); B.erector(S, W, 1.25 + .15 * lt, 0, None, y=-6.4); v = lt - k; p = (-8.4, 4.2, 0); puffs(S, p, v, 12, .24, 1.9, -.6, .5, "dustg", 5); stars(S, p, v, 12, 2.4, .30, .5, 5); clods(S, v, (-8.6, 4.0, 0), 9, 1.6, (-.6, -.3, 0), .9, 9, .10, 5, .9, -3.45, B.rocks, "conc2")
    jp = .55 * bump(v, .10, .42); rc(S, -11.4, -3.47 + jp, .95, PI / 2 + .25 if v < .08 else -PI / 2 - .30, t=t, mood="wow" if v < 0 else "joy", look=(0, -.42 if v < .08 else -.05), hands=[(.9, 3.75, .45), (-.9, 3.75, .45)] if v > .05 else [(.62, 3.0, .8), (-.62, 3.0, .8)])
    e, a_, f = cam(lt, [(0, (-19.6, -1.6, -.9), (-7.0, .55, 0), 62), (k, (-18.2, -1.7, -.6), (-7.0, .80, 0), 60), (1.25, (-17.8, -1.7, -.5), (-7.0, .70, 0), 60)]); e, a_ = shake(e, a_, lt, k, .24, .4); return dict(e=e, a=a_, f=f, kw=dict(sh=9, sc=(-9, 0, 0), p1=((-13, 3.0, 1.9), (.75, .62, .40), 6.0), **IN))
# 9 ---------------------------------------------------------------- steel legs
def s9a(S, t, lt):
    B = Wd.B; X = 6.0; xr = X - 7.19 - 2.15; k = w(9, "push") - t0("9a"); T0 = [.12 + .075 * i for i in range(14)]; J = [lerp(.55, 2.15, outc((lt - T0[i]) / .30)) if lt > T0[i] else .55 for i in range(14)]; fl = .05 * math.sin(t * 40) * (lt > k); X2 = X + .34 * sm(lt, k, 2.3); W = T(X2, 0, 0) @ AX; J = [j + (X2 - X) + 0 * fl for j in J]; earth(S, X2 + .4); B.spin(S, W, .5 * max(0, lt - k)); B.body(S, W, True, jack=J)
    for i in range(6): S.add(B.ringH[(i + 1) % 2], T(xr - i * LR, 0, 0) @ AX, obj=500 + i)
    for i in range(14):
        v = lt - T0[i] - .16; a = B.jA[i]
        if math.cos(a) < -.05 and 0 < v < .35: p = pt(AX, (4.38 * math.sin(a), 0, 4.38 * math.cos(a))); stars(S, (xr + .15, p[1], p[2] + .3), v, 4, .7, .16, .35, i)
    xf = xr + .02; hip = xf + 1.75; q = sm(lt, k - .3, k); M = T(xr + 1.62, G0 + .30, -.95) @ RY(-PI / 2 + .20) @ g3S(K); ext = .12 * math.sin(t * 22) * (lt > k); Wd.R.draw(S, M=M @ T(0, -.62, 0) @ RX(-.30), t=t, mood="angry" if lt > k else "happy", hands=[(.72, .95, -.72), (-.72, .95, -.72)], feet=[(.30, 1.05 + .0, 2.25 + ext, -1.25), (-.30, .75, 2.35 - ext, -1.25)], crouch=.55, look=(-.45, .0), sweat=.8 * (lt > k))
    S.add(up_box("sbx", 1.0, .75, 1.3, "whd"), T(xr + 2.46, G0 + .35, -1.0), obj=2400)
    e, a_, f = cam(lt, [(0, (xr + 7.4, 1.4, 15.8), (xr + 2.2, -2.0, -2), 41), (2.25, (xr + 5.2, -1.2, 12.6), (xr + 2.0, -3.5, -2), 41)]); e, a_ = shake(e, a_, t, t0("9a") + k, .02, 99); return dict(e=e, a=a_, f=f, kw=dict(sh=11, sc=(xr + 2, -1, -3), ao=(.8, 1.0)))
def stepper(S, X, xr, t, a, cx, **q):
    return section(S, X, a, xr=xr, t=t, rings=9, cx=cx, **q)
def s9b(S, t, lt):
    k = w(9, "takes") - t0("9b") - .10; k1 = w(9, "step") - t0("9b") + .10; g = sm(lt, k, k1); X0 = 4.0; X = X0 + 2.0 * g; xr = X0 - 7.19 - .15; a = 2.6 * g + .15 * lt; stepper(S, X, xr, t, a, X, st=dict(bus=X - 13 + 2.4 * lt, clock=X0 + 4), flow=6 * g)
    if .02 < g < .98: clods(S, (lt * 1.0) % .4 + .02, (X + .4, 0, .5), 12, 5, (.4, .5, 1), .9, 9, .28, int(lt / .4), .45, mat_="mudl")
    st = lt * 11; rc(S, xr + 3.3 + 2.0 * g, G0, -.6, PI / 2 - .55, t=t, mood="joy", hands=[(.62, 2.0 + .5 * math.sin(st) * (0 < g < 1), .5 + .5 * math.sin(st) * (0 < g < 1)), (-.62, 2.0 - .5 * math.sin(st) * (0 < g < 1), .5 - .5 * math.sin(st) * (0 < g < 1))], feet=[(.28, .55 * max(0, math.sin(PI * g)), .05 + .6 * math.sin(PI * g)), (-.28, 0, -.35 * math.sin(PI * g))])
    e, a_, f = cam(lt, [(0, (X0 + 5.5, 3.6, 27.0), (X0 - 3.6, -.9, 0), 42), (1.9, (X0 + 7.6, 3.2, 25.0), (X0 - 1.9, -1.3, 0), 42)]); e, a_ = shake(e, a_, lt, k1, .30, .4); return dict(e=e, a=a_, f=f, kw=dict(sh=15, sc=(X - 3, 2, -3), ao=(1.0, 1.0)))
def s9c(S, t, lt):
    b1, p1, b2, p2 = (w(9, *q) - t0("9c") for q in (("build", 1), ("push", 2), ("build", 2), ("push", 3))); X0 = 5.0; g1, g2 = sm(lt, p1 - .03, p1 + .40), sm(lt, p2 - .03, p2 + .42); X = X0 + 2.0 * (g1 + g2); xr0 = X0 - 7.19 - 2.15; nr = 0; T1 = [b1 + .03 + .07 * i for i in range(5)]; T2 = [b2 + .03 + .07 * i for i in range(5)]; r1, r2 = lt > T1[-1], lt > T2[-1]; xr = xr0 + LR * (int(r1) + int(r2)); k0 = int(round(xr0 / LR)); j = X - 7.19 - xr; pre = (lt > b1 and not r1) or (lt > b2 and not r2); jj = min(j, 2.15); W, _ = section(S, X, 3.0 * (g1 + g2) + .1 * lt, jack=.3 if pre else jj, xr=xr, t=t, rings=9, cx=X, st=dict(bus=X - 10 + 3.0 * lt, clock=X0 + 6), flow=7 * (g1 + g2))
    if pre: segfly(S, xr + LR, (int(round(xr / LR)) + 1) % 2, T1 if not r1 else T2, lt, d=.16, fromz=5.0)
    for q in (p1, p2): v = lt - q; 0 < v < .42 and clods(S, v % .2 + .03, (X + .4, 0, .5), 12, 6, (.4, .5, 1), .9, 9, .28, int(v / .2) + 7, .45, mat_="mudl")
    hop = .5 * (bump(lt, b1, .24) + bump(lt, b2, .24)); up2 = (b1 < lt < p1) or (b2 < lt < p2); rc(S, X - 4.2, G0 + hop, -.6, .30, t=t, mood="joy", hands=[(.85, 3.8, .3), (-.85, 3.8, .3)] if up2 else [(.60, 2.5, 1.0), (-.60, 2.5, 1.0)], lean=0 if up2 else .15)
    e, a_, f = cam(lt, [(0, (X - 15.5, 3.0, 21.0), (X - 5.0, -1.1, -.5), 43), (2.65, (X - 13.5, 2.4, 20.0), (X - 4.9, -1.3, -.5), 43)])
    for q, s_ in ((T1[-1], .14), (p1 + .38, .22), (T2[-1], .14), (p2 + .40, .22)): e, a_ = shake(e, a_, lt, q, s_, .3)
    return dict(e=e, a=a_, f=f, kw=dict(sh=15, sc=(X - 4, 2, -3), ao=(1.0, 1.0)))
# 10 --------------------------------------------------------------- the gap and the cement
def gapset(S, X, t, xg0=None):
    if not hasattr(Wd, "bed_"): Wd.bed_ = up(box(1.5, .22, .9, .05, 1).t(0, .22, 0).mt("woodd") + box(1.4, .22, .85, .09, 2).t(0, .40, 0).mt("white") + box(.95, .24, .92, .10, 2).t(.22, .46, 0).mt("red") + box(.36, .20, .6, .09, 2).t(-.48, .60, 0).mt("tooth") + box(.10, .8, .9, .03, 1).t(-.78, .40, 0).mt("woodd"), 40)
    B = Wd.B; W = T(X, 0, 0) @ AX; earth(S, X + .4); groundtop(S); B.body(S, W, True, jack=1.2, motors=False, bulk=False); xr = X - 7.19 - 1.2
    for i in range(12): S.add(B.ringH[i % 2], T(xr - i * LR, 0, 0) @ AX, obj=500 + i)
    return X + TAIL
def s10a(S, t, lt):
    X = 8.0; xt = gapset(S, X, t); k = w(10, "bigger") - t0("10a"); xm = xt - 2.1; g = lin(lt, 0, 1); M = T(xm, RR1 + .02, -.05) @ RY(.10) @ g3S(.255); by = .0; mole(S, M @ T(0, 0, 0), t, wave=1.0 * (lt > .5), look=(.1 * math.sin(t * 3), -.02)); S.add(L["lantern"], T(xm - .55, RR1 + .02, -.12) @ g3S(.26), obj=2160)
    S.add(Wd.bed_, T(xm + .62, RR1 + .02, -.18) @ g3S(.36), obj=2410); pu = .5 + .5 * math.sin(t * 9); a0 = outc((lt - k + .25) / .25) if lt > k - .25 else 0
    for sx, y0, y1 in ((1, RR1 + .22, RH - .02), (-1, RH - .24, RR1 + .03)): arrow(S, "gp%d" % sx, [(xm - 1.05, y0 - sx * .0, .16), (xm - 1.05, y1 - sx * .10, .16)], .028, "arrowr", a0, 2.4)
    e, a_, f = cam(lt, [(0, (xm + 2.6, 6.6, 13.0), (xm - .2, 4.1, 0), 40), (.65, (xm + 1.1, 5.4, 5.4), (xm + .02, 4.86, 0), 36), (1.9, (xm + .8, 5.3, 4.5), (xm + .02, 4.87, 0), 35)]); return dict(e=e, a=a_, f=f, kw=dict(sh=6, sc=(xm, 4, -1), ao=(.35, 1.0), near=.05))
def cemfront(S, xf, xt, t):  # wet cement in the gap from the tail (right) to xf
    ys = np.linspace(RR1 + .01, RH - .01, 9); u = (ys - ys[0]) / (ys[-1] - ys[0]); xs = xf - .32 * np.sin(np.pi * u) - .05 * np.sin(u * 9 + t * 11); V = [(x, y, .015) for x, y in zip(xs, ys)] + [(xt + .02, y, .015) for y in ys] + [(x, y, -1.2) for x, y in zip(xs, ys)]; F = sum([[(i, 9 + i, 10 + i), (i, 10 + i, i + 1), (i, i + 1, 19 + i), (i, 19 + i, 18 + i)] for i in range(8)], []); S.add(edyn("cem", G(V, F).mt("wetc")), flags=1, obj=2420)
def s10b(S, t, lt):
    X = 8.0; xt = gapset(S, X, t); k = w(10, "cement") - t0("10b") - .12; xm0 = xt - 2.1; g = max(0, lt - k + .15); xf = xt - 2.6 * g - .1 * g * g; run = max(0, lt - k - .0); xm = min(xm0 - 0 * run, xf - .55); st = t * 30; M = T(xm, RR1 + .02 + .05 * abs(math.sin(st * .5)) * (xm < xm0), -.05) @ RY(.15 if xm >= xm0 else -PI / 2 + .75) @ g3S(.255); cemfront(S, xf, xt, t); mole(S, M, t, wave=0.0, look=(.5 if xm >= xm0 else 0, 0), hands=[(.6, 1.3 + .25 * math.sin(st), .45), (-.6, 1.3 - .25 * math.sin(st), .45)] if xm < xm0 or lt > k else None)
    bx = min(xm0 + .62, xf - .15) if xf < xm0 + .9 else xm0 + .62; xf < xm0 + .3 or S.add(Wd.bed_, T(xm0 + .62, RR1 + .02, -.18) @ g3S(.36), obj=2410); 
    for i in range(6): u = (t * 2.4 + i / 6) % 1; S.add(Wd.sph[1], T(xf - .15 - .5 * u, RR1 + .1 + .30 * math.sin(i * 1.9) ** 2 + .15 * u, .05) @ g3S(.035 * (1 - u) + .004), mat="wetc", flags=1, obj=2421)
    ge = max(0, (kit.SLEN or 1.8) - k + .15); xe = xt - 2.6 * ge - .1 * ge * ge - .55; e, a_, f = cam(lt, [(0, (xm0 + 1.3, 5.4, 5.0), (xm0 + .45, 4.86, 0), 36), (k + .1, (xm0 + .9, 5.4, 5.0), (xm0 + .2, 4.86, 0), 36), (kit.SLEN or 1.8, (xe + 1.15, 5.5, 5.6), (xe + .72, 4.80, 0), 37)]); return dict(e=e, a=a_, f=f, kw=dict(sh=6, sc=(xm0 - 1, 4, -1), ao=(.35, 1.0), near=.05))
F2 = [("6a", s6a), ("6b", s6b), ("6c", s6c), ("7a", s7a), ("7b", s7b), ("7c", s7c), ("8a", s8a), ("8b", s8b), ("8c", s8c), ("8d", s8d), ("8e", s8e), ("9a", s9a), ("9b", s9b), ("9c", s9c), ("10a", s10a), ("10b", s10b)]
