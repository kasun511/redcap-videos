# sc1.py : lines 0 to 8 : the tower, speed, red light
from dkit import *
SC0 = {"0a": 0.0, "0b": w(0, "even") - .10, "1a": w(1, "drivers") - .12, "1b": w(1, "it") - .10, "1c": w(1, "so") - .10, "2a": w(2, "speed") - .12, "2b": w(2, "you") - .10, "3a": w(3, "the") - .12, "3b": w(3, "a", 2) - .10, "3c": w(3, "a", 3) - .10, "4a": w(4, "it") - .12, "4b": w(4, "so") - .10, "4c": w(4, "that's") - .10, "5a": w(5, "and") - .12, "5b": w(5, "too") - .12, "5c": w(5, "it") - .10,
    "6a": w(6, "now") - .12, "6b": w(6, "the", 2) - .10, "6c": w(6, "and") - .08, "7a": w(7, "red") - .12, "7b": w(7, "click") - .06, "8a": w(8, "and") - .12, "8b": w(8, "it") - .10}
SC.update(SC0); I4 = np.eye(4); SHV = dict(sh=16, sc=(0, 3, 0))
def R_(e, a, f, fx=None, **kw): return dict(e=e, a=a, f=f, fx=fx or {}, kw={**SHV, **kw})
PH = lambda mood="happy", up_=0.0, look=(-.1, .05): dict(hands=[(.30, 2.05, 1.05), (-.62, 2.92 - up_, .42 + .3 * up_)], mood=mood, look=look)
WHEEL = dict(hands=[(.30, 2.05, 1.05), (-.30, 2.05, 1.05)])
def hook_tower(S, t, x, z, yaw, tilt, **q): return tower(S, T(x, 0, z) @ RY(yaw), t, tilt=tilt, **q)
MIN = lambda x, s: s < 0                 # palms only on the far side
def s0a(S, t, lt):  # the giant bends down to the car
    x = 1.0 * lt; road(S, t, 0, pal=lambda x, s: x < -14 or s < 0); g = sm(lt, .15, .8); car(S, T(x, 0, 0), t, gl=1, driver=PH("wow" if lt > .75 else "happy", 0, (.42 * g, -.10 * g)), goat=.5 + .2 * math.sin(t * 3), bob=.4); held(S, 1, RY(PI / 2 + .5), .95)
    M = T(x + .2, 0, 6.0) @ RY(PI - .85); e, m = tower(S, M, t, look=(-.02, -.17), tilt=.40 + .05 * math.sin(lt * 1.7), iris="irisr", lid=.24, brow=.28); gl = pt(T(x, 0, 0), (.9, 3.0, -.1)); beam(S, tuple(m), tuple(gl), .14, .95, "irc")
    e_, a, f = cam(lt, [(0, (x + 18.5, 5.6, -1.2), (x - .5, 4.7, 2.35), 38), (2.6, (x + 16.4, 5.3, -2.0), (x - .5, 4.5, 2.25), 38)]); return R_(e_, a, f, p1=((x + 2, 4, 1), (.30, .10, .35), 5))
def s0b(S, t, lt):  # dark glass, and then not
    x = 7 * lt; road(S, t, x); k = w(0, "dark") - t0("0b"); g = 10 - 9 * sm(lt, k - .05, k + .45); car(S, T(x, 0, 0), t, roll=x, gl=g, driver=PH("happy" if g > 5 else "scared"), goat=True, bob=1); held(S, 1, RY(PI / 2 + .5), .95); y = lerp(4.6, 1.9, sm(lt, k - .05, k + .45))
    if .02 < sm(lt, k - .05, k + .45) < .98: S.add(up_box("scanb", .10, .10, 3.3, "irb"), T(x + 1.62 - (y - 2.16) * .5, y, 0), flags=1, obj=2430); S.add(up_box("scang", .3, .5, 3.5, "irc2"), T(x + 1.70 - (y - 2.16) * .5, y, 0), flags=3, obj=2431)
    e, a, f = cam(lt, [(0, (x + 11.5, 6.0, -3.4), (x - .3, 3.0, -.2), 35), (2.0, (x + 9.6, 5.3, -1.2), (x - .5, 3.05, -.4), 33)]); return R_(e, a, f, sc=(x, 3, 0))
def traffic(S, t, x0, v=11, n=5, z=(-4.6, 0, 4.6), gap=17):
    for i in range(n): c = ("caro", "carw", "carb", "cary", "carg")[i % 5]; x = x0 + i * gap * .62 + v * t * (1 + .12 * (i % 3)); car(S, T(x, 0, z[i % 3]), t, c, roll=x, gl=8, o=5 + i, inside=False, plate=False)
def s1a(S, t, lt):  # Al Burj
    road(S, t, 0, pal=lambda x, s: s < 0 or x > 16)
    for i in range(6): x = -60 + i * 15 + 17 * lt; car(S, T(x, 0, -4.6 if i % 2 else 0), t, ("caro", "carw", "carb", "cary")[i % 4], roll=x, gl=8, o=5 + i, inside=False, plate=False)
    tower(S, T(4, 0, 10.6) @ RY(-PI / 2 - .30), t, look=(.14 * math.sin(lt * 2.4), -.06), sq=1 + .05 * bump(lt, .1, .4)); u = lt / max(1.6, kit.SLEN); e = (lerp(-13, -15, u), lerp(1.6, 4.4, u), lerp(16.5, 11.0, u)); return R_(e, (3.4, 6.3, lerp(10.2, 9.0, u)), 46, sh=20, sc=(2, 3, 5))
def s1b(S, t, lt):  # four things
    road(S, t, 0, pal=lambda x, s: s < 0 or x > 8); ks = [w(1, q) - t0("1b") for q in ("speed", "phone", "seat", "red")]; last = max([i for i, k in enumerate(ks) if lt > k - .1], default=-1); pos = [(-2.45, 10.0), (2.45, 10.0), (-2.45, 5.9), (2.45, 5.9)]; M = T(0, 0, 10.6) @ RY(-PI / 2); lk = (0, 0) if last < 0 else (.17 * np.sign(pos[last][0]), .14 if pos[last][1] > 7 else -.16); tower(S, M, t, look=lk, sq=1 + .03 * math.sin(t * 5))
    for i, (px, py) in enumerate(pos):
        g = pop(lt, ks[i] - .10)
        if g <= .02: continue
        Q = M @ T(px, py + .10 * math.sin(t * 3 + i), 2.0) @ RY(-.10 * np.sign(px)) @ g3S(.98 * g); S.add(L["bub"], Q, obj=2440 + i, flags=1); q = Q @ T(0, 0, .25); lt - ks[i] < .5 and stars(S, tuple(pt(Q, (0, 0, .2))), lt - ks[i] + .08, 6, 1.9, .20, .45, i)
        if i == 0: S.add(L["dial"], q @ g3S(.98), obj=2450); S.add(L["needle"], q @ RZ(1.2 - 2.3 * outc((lt - ks[0]) / .7) + .06 * math.sin(t * 30)), obj=2451)
        elif i == 1: S.add(L["phone"], q @ RZ(-.2 + .10 * math.sin(t * 22)) @ g3S(1.75), obj=2452)
        elif i == 2: S.add(L["blt"], q @ g3S(.95), obj=2453)
        else: light(S, q @ T(0, 0, .1) @ g3S(.60), "r", t, 9, arm=False)
    e, a, f = cam(lt, [(0, (-23.5, 8.4, 8.6), (0, 7.2, 10.6), 37), (4.0, (-21.2, 7.6, 11.6), (0, 7.2, 10.6), 37)]); return R_(e, a, f, sc=(0, 4, 10), sh=9)
def s1c(S, t, lt):  # Red Cap has a look
    road(S, t, 0, pal=lambda x, s: s < 0 or x > 8); M = T(0, 0, 10.6) @ RY(-PI / 2); tower(S, M, t, look=(.16, .02 + .02 * math.sin(t * 7)), lid=.12 + .2 * bump(lt, .8, .3)); S.add(L["ladder"], M @ T(2.35, 0, 1.6) @ RX(.0) @ g3S(1, .86, 1), obj=2460); rk = M @ T(2.45, 4.35, 2.30) @ RY(-PI / 2 + .62) @ g3S(1.0); hm = pt(np.linalg.inv(rk), pt(M, (1.62, 7.15, 2.35))); Wd.R.draw(S, M=rk, t=t, mood="wow", hands=[tuple(hm), (-.45, 1.9, .75)] if hm[0] > 0 else [(.45, 1.9, .75), tuple(hm)], look=(.15, -.04), lean=.10); S.add(L["mag"], M @ T(1.18, 7.62, 2.35) @ RZ(.75 + .06 * math.sin(t * 4)) @ g3S(1.15), obj=2461)
    e, a, f = cam(lt, [(0, (-17.5, 8.3, 10.0), (-.6, 6.9, 11.8), 34), (1.6, (-14.8, 7.9, 9.2), (-.7, 7.1, 11.9), 34)]); return R_(e, a, f, sc=(0, 5, 11), sh=9)
# 2, 3 -------------------------------------------------------------- laser
TX, TZ = 0.0, 10.6
def pulses(S, src, tgt, t, period=.36, tof=.22, m1="laser", m2="lasb", back_=True, o=2400):
    """flashes that go out (red) and come back (blue)"""
    n = int(t / period)
    for j in range(max(0, n - 3), n + 1):
        u = (t - j * period) / tof
        if 0 <= u <= 1: pulse(S, lerp(V3(*src), V3(*tgt), u), tgt, m=m1, o=o + 4 * (j % 4))
        elif back_ and 1 < u <= 2: pulse(S, lerp(V3(*tgt), V3(*src), u - 1), src, m=m2, o=o + 4 * (j % 4) + 2)
        if 1 <= u < 1.6: S.add(Wd.star, T(*tgt) @ RY(-PI / 2) @ RZ(j) @ g3S(.55 * (1 - (u - 1) / .6)), flags=1, obj=o + 20)
def s2a(S, t, lt):  # over the shoulder of the tower
    x = -46 + 9 * lt; road(S, t, -22, pal=lambda x, s: s < 0 or x < -9); car(S, T(x, 0, 0), t, roll=x, gl=2, driver=WHEEL, goat=True); e_, m = tower(S, T(TX, 0, TZ) @ RY(-PI / 2 - .10), t, look=(-.12, -.05)); k = w(2, "tiny") - t0("2a"); lt > k and pulses(S, m, (x + 4.1, 1.5, .4), lt - k, .30, .26)
    e, a, f = cam(lt, [(0, (9.5, 12.6, 12.4), (-14, 3.4, 4.2), 48), (3.0, (8.6, 12.4, 11.0), (-15, 3.0, 3.8), 46)]); return R_(e, a, f, sc=(-14, 3, 3), sh=26)
def s2b(S, t, lt):  # he looks for it
    x = 11 * lt; road(S, t, x); car(S, T(x, 0, 0), t, roll=x, gl=1, driver=dict(hands=[(.30, 2.05, 1.05), (-.42, 3.62, .72)], mood="wow", look=(.45 * math.sin(lt * 5), -.05)), goat=.6 * math.sin(lt * 5 + 1)); pulses(S, (x + 26, 6.2, 10), (x + 4.0, 1.9, .9), lt + .3, .24, .20)
    e, a, f = cam(lt, [(0, (x + 11.5, 4.8, -7.4), (x + .9, 2.8, -.5), 37), (1.6, (x + 11.8, 4.6, -4.4), (x + .6, 2.8, -.5), 36)]); return R_(e, a, f, sc=(x, 3, 0))
def s3a(S, t, lt):  # it jumps back
    road(S, t, 0); k = w(3, "hits") - t0("3a"); s = lt - k; car(S, T(-4.1, 0, 0), t * .0, roll=0, gl=3, driver=dict(WHEEL, mood="wow" if s > 0 else "calm"), goat=True, bob=.2); src = V3(14, 5.6, 6); tg = V3(.12, 1.62, .4); kb = w(3, "jumps") - t0("3a")
    if s < 0: u = cl(1 + s / .55); pulse(S, lerp(src, tg, u), tg, .22, "laser", l=1.4)
    else:
        u = cl((lt - max(kb, k + .12)) / .75); pulse(S, lerp(tg, src, u) if u > 0 else tg + V3(.3, .1, .1), src, .22, "lasb", l=1.4 if u > 0 else .5); stars(S, tuple(tg + V3(.2, 0, 0)), s, 12, 2.0, .30, .5, 2); s < .22 and S.add(Wd.sph[2], T(*tg) @ g3S(.7 * math.sin(PI * s / .22) + .01), mat="laserg", flags=3, obj=2432)
    e, a, f = cam(lt, [(0, (8.6, 3.2, -7.6), (-1.0, 2.2, .2), 38), (2.4, (10.2, 3.8, -5.0), (-.4, 2.5, .3), 40)]); e, a = shake(e, a, lt, k, .10, .3); return R_(e, a, f)
def dist(S, t, lt, X, key, m):  # far or close: the length of the way
    road(S, t, -14, pal=lambda x, s: x < -10); car(S, T(X, 0, 0), t, roll=lt * 3, gl=3, driver=WHEEL, goat=True, bob=.6); _, ml = tower(S, T(TX, 0, TZ) @ RY(-PI / 2 - .10), t, look=(-.12, -.10 if X > -20 else -.02)); tg = (X + 4.1, 1.7, .5); d = np.linalg.norm(np.array(ml) - tg); tof = .75 * d / 38; pulses(S, ml, tg, lt + .05, max(.3, tof * 2 + .1), tof)
    g = outc((lt - .12) / .5); arrow(S, key, [(-1.8, .35, 3.2), (lerp(-1.8, X + 5.2, max(g, .15)), .35, 3.2)], .28, m, 1.0, 2.1, obj=2433)
def s3b(S, t, lt): dist(S, t, lt, -44, "far", "arrowr"); e, a, f = cam(lt, [(0, (15.5, 14.5, 3.2), (-16, 1.5, 3.2), 46), (2, (13.5, 13.0, 2.4), (-17, 1.6, 2.6), 45)]); return R_(e, a, f, sc=(-16, 3, 3), sh=28)
def s3c(S, t, lt): dist(S, t, lt, -15.5, "near", "arrowg2"); e, a, f = cam(lt, [(0, (14.5, 12.5, 4.2), (-10, 1.9, 4.4), 45), (2, (12.4, 11.0, 5.0), (-10, 2.0, 4.2), 45)]); return R_(e, a, f, sc=(-8, 3, 4), sh=22)
# 4 ---------------------------------------------------------------- again and again
def s4a(S, t, lt):  # from the sky: hit, hit, hit
    x = -30 + 9.5 * lt; road(S, t, -10, pal=lambda x, s: s > 0); car(S, T(x, 0, 0), t, roll=x, gl=4, driver=WHEEL); _, ml = tower(S, T(6, 0, TZ) @ RY(-PI / 2 - .15), t, look=(-.10, -.14)); pulses(S, ml, (x + 4.1, 1.7, .5), lt, .24, .13); P = .30
    for j in range(int(lt / P) + 1): xj = -30 + 9.5 * j * P + 4.3; S.add(up_box("mk", .30, .06, 3.6, "lineg"), T(xj, .03, 0), flags=1, obj=2434)
    e, a, f = cam(lt, [(0, (-12, 29, -17), (-19.5, .6, 1.0), 44), (2, (-6, 26, -17), (-13.5, .6, 1.4), 44)]); return R_(e, a, f, sc=(-10, 2, 3), sh=24)
def s4b(S, t, lt):  # how far, how long
    k1, k2 = w(4, "far") - t0("4b"), w(4, "long") - t0("4b"); v = 2.6; x = v * lt; road(S, t, 0, pal=MIN); D = 7.0
    for i in range(1): S.add(L["ruler"], T(4.2, .06, 3.4) @ g3S(.62, 1, 1), flags=1, obj=2435)
    car(S, T(x, 0, 0), t, roll=x, gl=2, driver=WHEEL, goat=True); xa, xb = 4.2, 4.2 + x; arrow(S, "mv", [(xa, .9, 3.3), (max(xb, xa + .7), .9, 3.3)], .17, "arrowy", 1.0, 2.1, obj=2436); S.add(up_box("mk2", .14, 2.6, .14, "lineg"), T(xa, 1.3, 3.3), flags=1, obj=2437)
    g = pop(lt, k2 - .32); g > .02 and (S.add(L["watch"], T(x + 1.5, 7.2, .4) @ RZ(.05 * math.sin(t * 9)) @ g3S(1.65 * g), obj=2438), S.add(L["hand_"], T(x + 1.5, 7.2, .4) @ RZ(-lt * 3.2) @ g3S(1.65 * g), obj=2439))
    e, a, f = cam(lt, [(0, (5.5, 4.6, 26.0), (2.4, 3.6, 0), 38), (3.4, (x + 3.6, 5.4, 25.0), (x + 1.5, 4.6, 0), 38)]); return R_(e, a, f, sc=(x, 3, 0))
def s4c(S, t, lt):  # the speed
    x = 13 * lt; road(S, t, x); k = w(4, "speed") - t0("4c"); car(S, T(x, 0, 0), t, roll=x, gl=2, driver=dict(WHEEL, mood="worried"), goat=.4); g = pop(lt, .02, .3); Q = T(x + 1.3, 6.9, 0) @ RY(PI / 2 - .30) @ g3S(1.75 * g + .01); S.add(L["dial"], Q, obj=2450); S.add(L["needle"], Q @ RZ(1.9 - 3.1 * outc(lt / max(.3, k + .15)) + .05 * math.sin(t * 40)), obj=2451); stars(S, (x + 1.8, 7.2, 0), lt - k, 9, 3.0, .32, .5, 5)
    e, a, f = cam(lt, [(0, (x + 18.5, 5.4, 5.4), (x + .4, 4.5, 0), 37), (1.2, (x + 16.0, 4.8, 4.0), (x + .4, 4.6, 0), 38)]); return R_(e, a, f, sc=(x, 3, 0))
# 5 ---------------------------------------------------------------- braking at the tower
def s5a(S, t, lt):
    k = w(5, "braking") - t0("5a"); v = 15; x = -26 + v * min(lt, k) + (lambda u: v * u - .5 * 9.5 * u * u if u < v / 9.5 else v * v / 19)(max(0, lt - k)); br = lt > k and lt < k + v / 9.5; road(S, t, x); car(S, T(x, 0, 0), t, roll=-26 + v * min(lt, k), gl=1, driver=dict(hands=[(.30, 2.15, 1.05), (-.30, 2.15, 1.05)], mood="grit" if br else "smug", lean=.18 if br else -.05), goat=True, pitch=-.055 * br); tower(S, T(9, 0, TZ) @ RY(-PI / 2 - .2), t, look=(-.10, -.12), lid=.25)
    if br: [puffs_(S, (x + dx, .3, z), t, 7, .55, "smokew", 2470 + i, (-1, .25, 0)) for i, (dx, z) in enumerate(((-2.6, 1.7), (2.5, 1.7), (-2.6, -1.7)))]
    if lt > k: xs = -26 + v * k - 2.6; [S.add(up_box("skid", 1, .03, .5, "blk"), T((xs + x - 2.6) / 2, .02, z) @ g3S(max(.05, x - 2.6 - xs), 1, 1), obj=2475) for z in (-1.5, 1.5)]
    e, a, f = cam(lt, [(0, (x + 13.0, 4.2, -9.5), (x + 1.5, 3.0, .8), 42), (2.2, (x + 12.0, 3.2, -10.5), (x + 2.2, 3.2, 1.4), 44)]); return R_(e, a, f, sc=(x, 3, 2), sh=18)
def puffs_(S, c, t, n, r, m, o, d=(0, 1, 0)):  # smoke that keeps coming
    for i in range(n): u = (t * 1.6 + i / n) % 1; p = V3(*c) + V3(*d) * 3.2 * u + V3(.25 * math.sin(i * 2.4), .9 * u, .5 * math.cos(i * 1.7) * u); S.add(Wd.sph[1], T(*p) @ g3S(r * (.35 + 1.1 * u) * (1 - inc((u - .5) / .5) if u > .5 else 1) + .01), obj=o, mat=m, flags=1)
def s5b(S, t, lt):  # the tower says no
    road(S, t, 0, pal=lambda x, s: s < 0 or x > 6); sh_ = .17 * math.sin(lt * 15) * (1 - sm(lt, .7, 1.0)); M = T(0, 0, TZ) @ RY(-PI / 2 + sh_); tower(S, M, t, look=(-.4 * sh_, -.05), lid=.42, brow=-.12, tilt=.06); e, a, f = cam(lt, [(0, (-13.5, 7.0, 7.6), (0, 6.9, 10.6), 34), (1.0, (-11.0, 7.3, 8.8), (0, 7.1, 10.6), 34)]); return R_(e, a, f, sc=(0, 5, 10), sh=9)
def s5c(S, t, lt):  # 75 metres
    k = w(5, "seventy") - t0("5c"); X = -58 + 6 * lt; road(S, t, -24, pal=lambda x, s: s < 0 or x < -12); car(S, T(X, 0, 1.0), t, roll=X, gl=4, driver=WHEEL); _, ml = tower(S, T(0, 0, 9.6) @ RY(-PI / 2 - .12), t, look=(-.12, 0)); beam(S, tuple(ml), (X + 4, 1.4, .3), .10, 2.4, "laserg", "far75"); pulses(S, ml, (X + 4, 1.7, .4), lt, .30, .26); g = outc((lt - k + .25) / .6); g > .05 and arrow(S, "d75", [(-1.5, .5, -4.4), (lerp(-1.5, -50, g), .5, -4.4)], .42, "arrowy", 1.0, 2.2, obj=2433)
    e, a, f = cam(lt, [(0, (19.0, 17.0, 5.6), (-24, .5, 2.2), 44), (2.6, (22.0, 19.5, 5.2), (-24, .0, 1.8), 44)]); return R_(e, a, f, dict(lab=[lab("75 m", (620, 800), 170, a=cl((lt - k) / .12))]) if lt > k else None, sc=(-22, 3, 2), sh=34)
# 6, 7, 8 ------------------------------------------------------------ red light.  middle of the junction at x = 0, stop line at -12.2
def junction(S, t, on="r", glow=False, tw=True, look=(-.12, -.10), **q):
    road(S, t, -8, cross=0, glow=glow); light(S, T(9.4, 0, 9.4) @ RY(-PI / 2), on, t); return tower(S, T(-1.5 - 8.2, 0, 11.4) @ RY(-PI / 2 - .25), t, look=look, **q) if tw else (None, None)
def s6a(S, t, lt):
    k = w(6, "red") - t0("6a"); junction(S, t, "y" if lt < k else "r"); xc = -30 + 12 * outc(lt / 1.3); car(S, T(xc, 0, 0), t, "caro", roll=xc, gl=7, o=1); lt > k and stars(S, (8.6, 8.2, 4.7), lt - k, 9, 2.0, .3, .5, 1); e, a, f = cam(lt, [(0, (-7.5, 4.0, 1.0), (9.0, 7.0, 4.6), 33), (1.5, (-4.5, 4.6, 2.0), (9.2, 7.1, 4.7), 31)]); return R_(e, a, f, sc=(4, 4, 4), sh=18)
def s6b(S, t, lt):  # the line
    k = w(6, "stop") - t0("6b"); junction(S, t, "r", glow=lt > k and (lt - k) % .3 < .2 or lt > k + .6, look=(-.02, -.18)); xc = -28 + 8.2 * outc(lt / 1.6); car(S, T(xc, 0, 0), t, "car", roll=xc, gl=2, driver=dict(WHEEL, mood="calm"), goat=True, bob=.4); ml = (-9.9, 6.2, 10.2); lt > k and beam(S, ml, (-12.2, .1, 0), .10, 2.6, "irc", "ln")
    e, a, f = cam(lt, [(0, (1.0, 2.0, -9.5), (-17.6, 2.2, .0), 40), (2.2, (1.4, 4.6, -10.5), (-17.0, 2.5, .3), 41)]); return R_(e, a, f, sc=(-14, 3, 2), sh=16)
def s6c(S, t, lt):  # a frame around every car
    junction(S, t, "r", look=(-.12, -.10)); ks = [w(6, q) - t0("6c") - .1 for q in ("follows", "every", "car")]
    for i, (c, z, x1, d) in enumerate((("car", 0, -21, 11), ("caro", 4.6, -20, 15), ("cary", -4.6, -30, 13))):
        x = x1 - d * (1 - outc(lt / 2.4)); car(S, T(x, 0, z), t, c, roll=x, gl=5 if i else 2, o=i, driver=WHEEL if i == 0 else None, inside=i == 0); g = pop(lt, ks[i] if i < 3 else 0, .25); g > .02 and boxl(S, T(x, 2.35, z), (4.7 * (1.4 - .4 * g), 2.55 * (1.4 - .4 * g), 2.2 * (1.4 - .4 * g)), "trk", .085, "bx%d" % i, 2420 + i)
    e, a, f = cam(lt, [(0, (-1.5, 21.0, -4.5), (-20.0, .8, -.2), 45), (2.4, (.5, 18.0, -2.5), (-19.6, .8, .0), 45)]); return R_(e, a, f, sc=(-18, 3, 2), sh=22)
def s7a(S, t, lt):  # over the line
    k = w(7, "over") - t0("7a"); xc = -22.5 + 7.8 * (lt / max(.4, k + .55)) ** 1.6; v = xc + 4.1 > -12.0; junction(S, t, "r", glow=False, look=(-.02, -.16), lid=0 if v else .1, iris="irisr" if v else "iris"); car(S, T(xc, 0, 0), t, roll=xc, gl=1, driver=dict(WHEEL, mood="wow" if v else "smug", look=(.0, -.12)), goat=True); boxl(S, T(xc, 2.35, 0), (4.7, 2.55, 2.2), "trkr" if v else "trk", .085, "bx0", 2420)
    e, a, f = cam(lt, [(0, (3.0, 3.6, -11.0), (-16.5, 3.0, .8), 41), (2.4, (1.0, 2.9, -11.5), (-14.6, 3.0, .8), 41)]); return R_(e, a, f, sc=(-14, 3, 2), sh=16)
def s7b(S, t, lt):  # three pictures
    ks = [w(7, q, n) - t0("7b") for q, n in (("light", 2), ("car", 2), ("number", 1))]; k0 = .06; junction(S, t, "r", look=(0, -.1), iris="irisr"); car(S, T(-14.2, 0, 0), 0, roll=0, gl=1, driver=dict(WHEEL, mood="scared", look=(0, -.1)), goat=True, bob=0); fl = 0
    for i, (k, n) in enumerate(zip(ks, ("light", "over", "plate"))):
        g = outc((lt - k + .16) / .24); fl = max(fl, .75 * math.exp(-max(0, lt - k + .16) * 13) * (lt > k - .16))
        if g > .02: a_ = (-.10, .08, -.05)[i]; py = (8.3, 5.35, 2.35)[i]; px = (-1.05, 1.0, -.95)[i]; E_ = V3(-3.6, 5.4, -14.0); F_ = unit(V3(-13.2, 5.35, 0) - E_); Rr = unit(np.cross(F_, (0, 1, 0))); c = E_ + F_ * 8.6 + Rr * px * .70 + V3(0, (py - 5.35) * .62, 0); Mp = frame_cam(c, -F_) @ RZ(a_) @ g3S(.44 * lerp(1.7, 1, g)); photo(S, n, Mp, o=2500 + 3 * i)
    fl = max(fl, .85 * math.exp(-max(0, lt - k0) * 11) * (lt > k0)); e = (-3.6 + .25 * lt, 5.4, -14.0); return R_(e, (-13.2, 5.35, 0), 42, dict(flash=fl), sc=(-14, 3, 2), sh=16)
def frame_cam(c, n):  # matrix of a card at c that looks along n
    n = unit(V3(*n)); x = unit(np.cross((0, 1, 0), n)); y = np.cross(n, x); m = np.eye(4); m[:3, 0] = x; m[:3, 1] = y; m[:3, 2] = n; m[:3, 3] = c; return m
def s8a(S, t, lt):  # racing on green
    x = -40 + 21 * lt; junction(S, t, "g", look=(-.16 + .30 * lin(x, -26, 6), -.10), lid=.2); car(S, T(x, 0, 0), t, roll=x, gl=1, driver=dict(WHEEL, mood="joy", look=(-.1, 0)), goat=True, pitch=.03, bob=1.6); puffs_(S, (x - 4.2, .7, .6), t, 9, .42, "smokew", 2471, (-1.3, .1, 0)); [S.add(up_box("spd", 3.2, .07, .07, "tooth"), T(x - 6 - (i * 1.7 % 5) - 2 * ((t * 5 + i * .3) % 1), 1.2 + .55 * i, 1.9 if i % 2 else -1.9), flags=1, obj=2472) for i in range(6)]
    e, a, f = cam(lt, [(0, (5.0, 2.6, -11.5), (0, 0, 0), 42), (1.0, (6.0, 2.4, -12.5), (0, 0, 0), 44)]); a = (x - 1.0, 3.2, .4); return R_(e, a, f, sc=(x, 3, 2), sh=20)
def s8b(S, t, lt):  # oh
    x = 24 * lt; k = w(8, "speed") - t0("8b"); road(S, t, x); car(S, T(x, 0, 0), t, roll=x, gl=0, driver=dict(WHEEL, mood="joy" if lt < k - .1 else "worried", look=(-.35 if lt > k - .35 else 0, -.05), sweat=float(lt > k)), goat=.5, bob=1.2); boxl(S, T(x, 2.35, 0), (4.7, 2.55, 2.2), "trk" if lt < k else "trkr", .085, "bx0", 2420); M = T(x + 12.5 - 6.5 * lt, 0, 10.2) @ RY(-PI / 2 - .35); tower(S, M, t, look=(-.10, -.12), iris="iris" if lt < k else "irisr", lid=.2)
    e, a, f = cam(lt, [(0, (x + 15.5, 5.6, -9.0), (x + 1.6, 3.6, .9), 42), (1.8, (x + 15.0, 5.0, -7.6), (x + 1.2, 3.6, 1.1), 42)]); return R_(e, a, f, sc=(x + 2, 3, 2), sh=16)
F1 = [("0a", s0a), ("0b", s0b), ("1a", s1a), ("1b", s1b), ("1c", s1c), ("2a", s2a), ("2b", s2b), ("3a", s3a), ("3b", s3b), ("3c", s3c), ("4a", s4a), ("4b", s4b), ("4c", s4c), ("5a", s5a), ("5b", s5b), ("5c", s5c), ("6a", s6a), ("6b", s6b), ("6c", s6c), ("7a", s7a), ("7b", s7b), ("8a", s8a), ("8b", s8b)]
