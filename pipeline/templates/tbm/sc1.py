# sc1.py : from the grave to the elephants (lines 0 to 5)
from props import *; import kit
SC0 = {"0a": 0.0, "0b": w(0, "on") - .10, "1a": 3.42, "1b": w(1, "trains") - .06, "1c": w(1, "but") - .08, "1d": w(1, "lets") - .10, "2a": w(2, "start") - .10, "2b": w(2, "until") - .06, "3a": w(3, "so") - .05, "3b": w(3, "that") - .06, "3c": w(3, "a", 2) - .06, "4a": w(4, "now") - .08, "4b": w(4, "so") - .06, "4c": w(4, "with") - .04, "5a": w(5, "teeth") - .10, "5b": w(5, "steel") - .07, "5c": w(5, "the") - .12, "5d": w(5, "each") - .08, "5e": w(5, "until") - .06}
t0 = lambda k: SC0[k]
def sunny(**k): return dict(**k)
def segm(L_, r, z, m):  # liquid in a round hole, up to the height L_
    L_ = max(-r + .05, min(r - .05, L_)); a = math.asin(L_ / r); A = np.linspace(-PI - a, a, 40); P = [(r * math.cos(q), r * math.sin(q)) for q in A]; xe = r * math.cos(a); X = np.linspace(xe, -xe, 14)[1:-1]; return P, X
def pool(S, k, lev, t, r=RH - .02, z=-.03, z1=-1.4, m="wetc", amp=.07):
    P, X = segm(lev, r, z, m); P = P + [(x, lev + amp * math.sin(x * 2.1 + t * 5) + amp * .6 * math.sin(x * 4.3 - t * 7)) for x in X]; n = len(P); tr = tri2(P); V = [(x, y, z) for x, y in P]; F = [(a, b, c) for a, b, c in tr]; top_ = [P[39]] + P[40:] + [P[0]]; o = len(V); V += [(x, y, z) for x, y in top_] + [(x, y, z1) for x, y in top_]; k_ = len(top_)
    for i in range(k_ - 1): F += [(o + i, o + i + 1, o + k_ + i + 1), (o + i, o + k_ + i + 1, o + k_ + i)]
    S.add(edyn(k, G(V, F).mt(m)), flags=1, obj=590)
def tube_line(S, key, P, r, m, obj=None, n=30, nn=11): S.add(dyn(key, sweep(resamp(P, n), r, nn).mt(m), 55), flags=1, obj=obj)
def mixer(S, M, t):
    S.add(L["mixer"], M, obj=491); S.add(L["drum"], M @ T(.85, 2.45, 0) @ RZ(-PI / 2 + .20) @ RY(t * 2.2), obj=492)
    for x in (-2.9, 1.0, 2.25):
        for z in (-.75, .75): S.add(Wd.L["bwheel"], M @ T(x, .52, z) @ RX(PI / 2), obj=493)
def grave(S, x, y, z, yaw=0.0, sc=1.0, drop=0.0): S.add(Wd.L["gbase"], T(x, y, z) @ RY(yaw) @ g3S(sc), obj=495); S.add(Wd.L["grave"], T(x, y + 1.35 * sc + drop, z) @ RY(yaw) @ g3S(sc), obj=496)
PX = -1.75                                              # the pipe into the ground
def hookset(S, t, lev, hose=1.0, bus=True, a=None, pour=1.0):
    """street with the mixer truck, the grave, the pipe and the giant in its concrete box"""
    front(S, tomb=6.2); groundtop(S); street(S, t, cx=0, bus=(13.5 - 7.0 * t) if bus else None, clock=4.1, tilt=0); clouds(S, t); mixer(S, T(-6.4, YS - .13, -3.0), t)
    S.add(up_disc("tback", 5.05, "concb"), AZ @ T(0, -2.0, 0), flags=1); a = .30 + .55 * t - .045 * t * t if a is None else a; B = Wd.B; B.spin(S, T(0, 0, -.62) @ AZ, a); pool(S, "pool", lev, t)
    # pipe through the soil, cut open
    if not hasattr(Wd, "pipeH"): Wd.pipeH = up(cut(tube(.40, .52, 5.6, 22, *HALF), "gray", "cutm"), 34); Wd.funnel = up(lathe([(.42, 0), (.95, .75), (1.02, .75), (.52, -.05)], 30, loop=True).mt("tooth_y"), 40)
    S.add(Wd.pipeH, T(PX, 3.9, .06), obj=498, flags=1); S.add(Wd.funnel, T(PX, YS + .55, -.35) @ g3S(.75), obj=499)
    if pour > .02: top_ = YS + .9; xs = [PX + .02 * math.sin(t * 30 + i) for i in range(7)]; tube_line(S, "stream", [(xs[i], top_ + (lev - .2 - top_) * i / 6, -.05 - .10 * (i > 3)) for i in range(7)], [.20 * pour * (1 + .16 * math.sin(i * 2.1 - t * 28)) for i in range(30)], "wetc", 497); puffs_(S, (PX, lev + .05, .02), t, .26 * pour)
def puffs_(S, c, t, r, n=6, m="wetc", obj=591):  # splashes that keep going
    for i in range(n): u = (t * 2.6 + i / n) % 1; a = i * 2.4; S.add(Wd.sph[1], T(c[0] + math.cos(a) * r * 2.6 * u, c[1] + (1.2 * u - 1.9 * u * u) * r * 3.2, c[2] + .10 * math.sin(a)) @ g3S(max(.01, r * .55 * (1 - u))), mat=m, obj=obj, flags=1)
_ud = {}
def up_disc(k, r, m):
    if k not in _ud: _ud[k] = up(cyl(r, .06, n=60).mt(m))
    return _ud[k]
def hosegrip(S, p, d, t, back=(-3.0, YS + 3.0, -3.0)):  # the hose from the truck to his hands
    p = np.asarray(p, float); d = unit(d); S.add(L["hose"], frame_to(p - d * .30, p + d), obj=5008, flags=1); q = p - d * .55; tube_line(S, "hosel", [q, q - d * .6 + V3(-.1, .10, -.1), V3(-1.6, YS + .55, -1.7), V3(-2.4, YS + 1.1, -2.6), back], .115, "rubber", 5009, 40)
# 0 ---------------------------------------------------------------- the grave and the giant under it
def s0a(S, t, lt):
    lev = -3.6 + 1.30 * lt; hookset(S, t, lev); grave(S, 1.95, YS, -.75, -.12); hh = [(-.95, 2.45 + .05 * math.sin(t * 22), .55), (-.55, 2.75 + .05 * math.sin(t * 22 + 1), .55)]; rc(S, .10, YS, -.55, -.62, t=t, mood="joy", look=(-.25, .20 + .05 * math.sin(t * 6)), hands=[(-.30, 2.95, .62), (-.80, 2.62, .78)], lean=.10); p = (hp(0) + hp(1)) / 2; hosegrip(S, p, V3(PX, YS + 1.15, -.35) - p, t); add_drop(S, p, t)
    e, a, f = cam(lt, [(0, (1.7, 7.4, 31), (.10, 3.05, 0), 39), (2.2, (.6, 6.2, 27.0), (.02, 3.05, 0), 38.5)]); e, a = shake(e, a, t, 0, .012, 99); return dict(e=e, a=a, f=f, kw=dict(sh=17, sc=(0, 6, -3), ao=(1.0, 1.0)))
def add_drop(S, p, t): q = V3(PX, YS + 1.15, -.35); tube_line(S, "arcs", [p + (q - p) * u + V3(0, .30 * u * (1 - u) * 4 * .5, 0) for u in np.linspace(.12, 1, 8)], [.105 * (1 + .18 * math.sin(i * 1.7 - t * 30)) for i in range(16)], "wetc", 497, 16)
def s0b(S, t, lt):  # on purpose
    see, hide = .30, .60; k = sm(lt, hide, hide + .26); lk = sm(lt, see - .06, see + .10); hookset(S, t, -.9 + .3 * lt, bus=False, pour=1 - sm(lt, see, see + .2)); grave(S, 1.80, YS, -.95, -.18); yaw = lerp(-.62, .12, lk); Bm = T(.15, YS, -.55) @ RY(yaw) @ g3S(K); iv = np.linalg.inv(Bm)
    A_ = V3(-.62, YS + 1.20, .06); B_ = V3(-.62, YS + 1.15, -.62); C_ = V3(.10, YS + .95, -1.02); p = (1 - k) ** 2 * A_ + 2 * k * (1 - k) * B_ + k * k * C_; f = V3(PX, YS + 1.15, -.35); d = unit(lerp(unit(f - A_), V3(-.10, -1, -.15), k)); h0, h1 = pt(iv, p + V3(.05, 0, .02)), pt(iv, p - d * .28)
    Wd.R.draw(S, M=Bm, t=t, mood="joy" if lt < see else "wow" if lt < hide + .1 else "smug", look=(lerp(-.25, .10, lk), lerp(.20, .0, lk)), hands=[h0, h1], lean=.10 * (1 - k), sq=1 + .05 * math.sin(lt * 30) * math.exp(-max(0, lt - see) * 9) * (lt > see)); S.add(L["hose"], frame_to(p - d * .30, p + d), obj=5008, flags=1); q = p - d * .55; tube_line(S, "hosel", [q, q - d * .5 + V3(-.35, .05, -.25), V3(-1.5, YS + .45, -1.8), V3(-2.4, YS + 1.1, -2.6), V3(-3.0, YS + 3.0, -3.0)], .115, "rubber", 5009, 40)
    if lt < see + .05: add_drop(S, p, t)
    if lt > hide + .2: drops(S, p + d * .45, t, 3, .5, -.2, "wetc", .8, 2, .03, 5.0, YS)
    e, a, f = cam(lt, [(0, (1.75, 10.7, 9.4), (.72, 10.25, -.6), 36), (1.3, (1.35, 10.5, 8.0), (.66, 10.25, -.6), 35)]); return dict(e=e, a=a, f=f, kw=dict(sh=7, sc=(0, 9.5, -1)))
# 1 ---------------------------------------------------------------- what it does
def pit(S, y=-5.6, z1=40): S.add(up_box("pitf", 60, .4, 50, "b_path"), T(0, y - .2, 22), flags=0); 
def rockwall(S, hole=True, m="rockw", mi="rockin", inside=9.0): front(S, m=m, mi=mi, top=False, ys=22.0, dn=-5.7, inside=inside)
def s1a(S, t, lt):
    br = .20; u = lt - br; rockwall(S); pit(S); z = -1.2 + (1.0 * sm(lt, 0, br)) + 3.0 * outc(u / .9) * (u > 0); a = 2.2 * t; B = Wd.B; W = T(0, 0, z) @ AZ; B.spin(S, W, a); B.body(S, W, False, motors=False, legs=False)
    if u < 0:
        S.add(up_disc("plug", 5.1, "rockw"), AZ @ T(0, .05 * lt, 0), flags=1); q = random.Random(2)
        for i in range(9): an = i * TAU / 9 + .2; P = [(r * math.cos(an + .25 * math.sin(r * 2 + i)), r * math.sin(an + .25 * math.sin(r * 2 + i)), .16) for r in np.linspace(.3, .5 + 4.6 * lin(lt, -.1, br), 9)]; S.add(dyn("ck%d" % i, sweep(P, .07, 6).mt("black")), flags=1, obj=700)
    if u > 0:
        q = random.Random(5)
        for i in range(34): an = q.uniform(0, TAU); r = 5.0 * math.sqrt(q.random()); v = V3(math.cos(an) * q.uniform(5, 13), math.sin(an) * q.uniform(4, 9) + 3.0, q.uniform(7, 15)); p = V3(r * math.cos(an), r * math.sin(an), .4) + v * u - V3(0, 13 * u * u, 0); s_ = q.uniform(.25, .85) * (1 if i > 5 else 1.25); p[1] = max(p[1], -5.4 + s_ * .3); S.add(L["chunk"][i % 7], T(*p) @ RX(u * q.uniform(3, 9) + i) @ RZ(u * 4 + i * 2) @ g3S(s_), flags=0, obj=2200 + i)
        for i in range(6): an = i * TAU / 6 + .4; puffs(S, (4.9 * math.cos(an), 4.6 * math.sin(an) - .6, .6), u + .05, 6, .75, 2.8, .5, .85, "dustg", 30 + i, (math.cos(an), math.sin(an) * .7, .5))
    rn = sm(lt, br - .05, br + .1); st = t * 16; rc(S, 2.0 + .9 * lt, -5.6, 5.0 + 7.2 * max(0, u) , lerp(PI - .5, .15, rn), 1.0 * K * 1.25, t=t, mood="wow" if lt < br else "scared", lean=.25 * rn, hands=[(.85, 3.5 + .25 * math.sin(st), .3), (-.85, 3.5 - .25 * math.sin(st), .3)] if rn > .5 else None, feet=[(.30, .30 * max(0, math.sin(st)), .45 * math.cos(st)), (-.30, .30 * max(0, -math.sin(st)), -.45 * math.cos(st))] if rn > .5 else None)
    e, a_, f = cam(lt, [(0, (2.6, -3.4, 25.5), (0, .1, 0), 36), (1.0, (3.4, -3.2, 27.5), (.1, .1, 0), 37)]); e, a_ = shake(e, a_, lt, br, .55, .6); return dict(e=e, a=a_, f=f, kw=dict(sh=13, sc=(0, 0, 4), ao=(1.0, 1.0)), fx=dict(flash=max(0, 1 - abs(u) / .07) * .35 if u > 0 else 0))
def cell(cx, cy, r, h, m, n=56):
    A = np.linspace(0, TAU, n, endpoint=False) + TAU / n / 2; V = [(cx + r * math.cos(a), cy + r * math.sin(a), 0) for a in A]
    for a in A: c, s = math.cos(a), math.sin(a); k = max(abs(c), abs(s)); V.append((cx + h * c / k, cy + h * s / k, 0))
    for q in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4): i = int(np.argmin(np.abs(A - q))); V[n + i] = (cx + math.copysign(h, math.cos(q)), cy + math.copysign(h, math.sin(q)), 0)
    return G(V, sum([[(i, (i + 1) % n, n + (i + 1) % n), (i, n + (i + 1) % n, n + i)] for i in range(n)], [])).mt(m)
def twoholes(S, m="b_brick"):
    if not hasattr(Wd, "th"):
        g = cell(0, 5.3, 4.3, 5.3, m) + cell(0, -5.3, 4.3, 5.3, m); R = lambda a, b, y0, y1: G([(a, y0, 0), (b, y0, 0), (b, y1, 0), (a, y1, 0)], [(0, 1, 2), (0, 2, 3)]).mt(m); g = g + R(-20, -5.3, -16, 16) + R(5.3, 20, -16, 16) + R(-5.3, 5.3, 10.6, 16) + R(-5.3, 5.3, -16, -10.6); Wd.th = up(g, 40, False); Wd.thr = up((tube(3.75, 4.55, .9, 60, b=.10).rx(PI / 2).t(0, 0, -.2)).mt("conc"), 34); Wd.thi = up(tube(3.9, 4.3, 22, 48).rx(PI / 2).t(0, 0, -22).mt("concb"), 34)
    S.add(Wd.th, flags=1, obj=400)
    for y in (5.3, -5.3): S.add(Wd.thr, T(0, y, 0), obj=403); S.add(Wd.thi, T(0, y, 0), flags=1, obj=404)
def s1b(S, t, lt):  # trains, then water
    twoholes(S); u = lt; z = -20 + 27.5 * outc(u / .42); S.add(L["metro"], T(0, 5.15 + .05 * math.sin(t * 40) * (u < .5), z) @ RZ(.012 * math.sin(t * 50) * (u < .5)) @ g3S(1.02), obj=2100); k = w(1, "water") - t0("1b") - .10; v = lt - k
    for i in range(4): S.add(up_box("sleep", 3.0, .2, .5, "b_dark"), T(0, 1.75, -1.5 - 2.2 * i), flags=1, obj=405)
    S.add(up_box("dark1", 9, 9, .1, "black"), T(0, 5.3, -21.5), flags=1); S.add(up_box("dark1", 9, 9, .1, "black"), T(0, -5.3, -21.5), flags=1)
    if v > 0:
        g = outc(v / .40); zf = -16 + 21.5 * g; dr = 5.0 * inc((v - .16) / .75); P = [(0, -5.5, -18), (0, -5.5, -8), (0, -5.5, min(zf, -1))]
        if zf > 0: P += [(0, -5.7 - .10 * dr, zf * .5), (0, -6.6 - .9 * dr, zf), (0, -8.6 - 2.6 * dr, zf + 1.4)]
        n = 26; rr = [3.45 * (1 + .035 * math.sin(i * 1.9 - t * 22)) for i in range(n)]; S.add(dyn("gush", sweep(resamp(P, n), rr, 26).mt("riverw"), 60), flags=1, obj=2110); q = random.Random(3); E = resamp(P, n)
        for i in range(34): j = min(n - 1, 11 + int(q.random() * 15)); a = q.uniform(0, TAU); c = E[j]; rr_ = 3.45; S.add(Wd.sph[1], T(c[0] + rr_ * math.cos(a) * .97, c[1] + rr_ * math.sin(a) * .97 + .1 * math.sin(t * 20 + i), c[2] + .5) @ g3S(q.uniform(.25, .75) * (.8 + .2 * math.sin(t * 25 + i * 2))), mat="tooth", flags=1, obj=2112)
        M = T(.15 + .5 * math.sin(v * 7), -3.9 + 1.2 * bump(v, .05, .55) - dr * .7, zf + .2) @ RZ(.16 * math.sin(v * 9)) @ RX(.15) @ g3S(1.05); S.add(L["ring_float"], M @ T(0, 1.55, 0) @ g3S(1.35), obj=2120); Wd.R.draw(S, M=M, t=t, mood="joy", hands=[(1.15, 3.6 + .2 * math.sin(t * 18), .4), (-1.15, 3.6 - .2 * math.sin(t * 18), .4)], look=(0, .05), feet=[(.4, .5, .9), (-.4, .5, .9)], crouch=.2)
    e, a, f = cam(lt, [(0, (5.6, 1.2, 26.5), (.1, .15, 0), 43), (1.4, (4.4, .4, 25.5), (.05, -.35, 0), 43)]); e, a = shake(e, a, lt, .22, .25, .5); return dict(e=e, a=a, f=f, kw=dict(sh=15, sc=(0, 0, 0), ao=(1.0, 1.0)))
def cabin(S, t):
    S.add(up_box("cw", 16, 14, .3, "skini"), T(0, 4, -3.2), flags=1); S.add(up_box("cf", 16, .3, 12, "deck"), T(0, -.15, 0))
    if not hasattr(Wd, "cab_"):
        g = sum([box(.12, 14, .12).t(x, 4, -3.0).mt("gray") for x in (-6, -3, 3, 6)], 0) + sweep(round_path([(-6, 6.9, -2.7), (-2.2, 6.9, -2.7), (-2.2, 5.9, -2.7), (6, 5.9, -2.7)], .5), .17, 12).mt("teal") + sweep(round_path([(-6, 6.3, -2.7), (-2.8, 6.3, -2.7), (-2.8, .2, -2.7)], .5), .14, 12).mt("motor") + sum([box(1.5, 2.0, .3, .06, 1).t(x, 3.1, -2.95).mt("whd") for x in (3.4,)], 0) + torus(1.05, .17, 36, 10).rx(PI / 2).t(-.1, 8.1, -2.95).mt("tooth_y"); Wd.cab_ = up(g, 34); Wd.port = up(cyl(1.0, .1, n=36).rx(PI / 2).mt("mudb"), 34)
    S.add(Wd.cab_, flags=1, obj=2130); S.add(Wd.port, T(-.1, 8.1, -3.02), flags=1, obj=2131)
    for i, x in enumerate((-4.4, 4.4)): S.add(L["dial"], T(x, 7.4 - .2 * i, -2.95) @ g3S(1.4), obj=2132); S.add(L["needle"], T(x, 7.4 - .2 * i, -2.75) @ RZ(.8 * math.sin(t * 3 + i) + .1 * math.sin(t * 23)) @ g3S(1.4), obj=2133)
    for i in range(3): on = (int(t * 5) + i) % 3 == 0; S.add(L[("btr", "bty", "btg")[i]], T(3.0 + .42 * i, 3.6, -2.75), obj=2134, tint=(1, 1, 1) if on else (.55, .55, .55))
def s1c(S, t, lt):  # the lever for backwards
    cabin(S, t); sn = w(1, "only") - t0("1c") + .02; go = w(1, "forward") - t0("1c"); C = T(0, 1.55, 1.0); S.add(L["panel"], C, obj=2140); u = lt - sn; pull = sm(lt, .06, sn); jt = .05 * math.sin(t * 55) * pull * (u < 0); an = .10 + .55 * pull + jt; Pv = pt(C, (.0, 1.12, 0)); lk = sm(lt, sn + .42, sn + .58)
    if u < 0: Q = T(*Pv) @ RZ(an) @ g3S(.95)
    else: g = outc(u / .30); Q = T(lerp(Pv[0], -1.42, g), Pv[1] + lerp(0, .55, g) + .5 * bump(u, 0, .4), Pv[2] + .10) @ RZ(lerp(.65, .12, g) + .10 * math.sin(u * 9) * math.exp(-u * 3)) @ g3S(.95)
    S.add(L["boot_"], T(*Pv), obj=2141); S.add(L["lever"], Q, obj=2142); u > 0 and S.add(L["stub"], T(*Pv) @ RZ(.35), obj=2143); X = lerp(.35, -.35, pull) - .15 * outc(u / .3) * (u > 0); Bm = T(X, .80, -.75) @ RY(-.08); iv = np.linalg.inv(Bm); h1, h0 = pt(iv, pt(Q, (0, 2.05, 0)) + V3(-.05, 0, -.10)), pt(iv, pt(Q, (0, 1.35, 0)) + V3(.10, 0, -.10))
    if u > .1: h1 = pt(iv, pt(Q, (0, 1.0, 0)) + V3(-.02, 0, -.10)); h0 = lerp(h0, V3(.72, 2.9, .75), sm(u, .1, .4))
    Wd.R.draw(S, M=Bm, t=t, mood="angry" if u < 0 else "wow" if lk < .5 else "worried", hands=[h0, h1], roll=.26 * pull * (u < 0) + (.40 * bump(u, 0, .5) if u > 0 else 0), look=(lerp(-.45, .06, lk), .12 - .12 * lk), tilt=.12 * lk, sweat=.8 * pull * (u < 0)); stars(S, Pv + V3(0, .3, .2), u, 9, 1.5, .20, .5, 4); sparks(S, Pv + V3(0, .2, .1), u, 12, 4, .45, 3, (0, 1, .3))
    if lt > go - .1: k = .5 + .5 * math.sin((lt - go) * 24); arrow(S, "fw", [(.30 + .16 * k, 3.35, 2.0), (1.22 + .16 * k, 3.35, 2.0)], .17, "arrowg2", outc((lt - go + .1) / .22), 2.2)
    e, a, f = cam(lt, [(0, (.6, 4.9, 12.2), (-.05, 3.85, 0), 39), (1.7, (.1, 4.6, 10.2), (-.10, 3.85, 0), 38)]); e, a = shake(e, a, lt, sn, .22, .4); return dict(e=e, a=a, f=f, kw=dict(sh=7.5, sc=(0, 3, 0)))
def shov(S, tip, grip, M=None, obj=5020, up_v=(0, 0, 1)): S.add(L["shovel"], (np.eye(4) if M is None else M) @ frame_to(tip, grip, up_v), obj=obj)
def s1d(S, t, lt):  # let's dig one
    field(S, t); k = w(1, "dig", 2) - t0("1d") + .10; dg = sm(lt, k - .16, k); u = lt - k; k2 = k + .62; dg2 = sm(lt, k2 - .14, k2); lift = sm(lt, k + .16, k + .42) * (1 - dg2); B = T(.0, 0, 0) @ RY(-.18); up0 = (V3(-.75, 1.9, .55), V3(-.95, 4.9, -.35)); dn = (V3(.10, -.55, 1.35), V3(-.05, 2.75, .75)); lf = (V3(.75, 1.05, 1.7), V3(-.60, 2.85, .15))
    a_, b_ = lerp(up0[0], dn[0], dg), lerp(up0[1], dn[1], dg); a_, b_ = lerp(a_, lf[0], lift), lerp(b_, lf[1], lift); d = b_ - a_; h1, h0 = a_ + d * .50, a_ + d * .82; h0, h1 = (h1, h0) if dg < .5 else (h0, h1); jump = .35 * bump(lt, k - .22, .22) + .35 * bump(lt, k2 - .20, .20)
    Wd.R.draw(S, M=B @ T(0, jump, 0), t=t, mood="happy" if lt < k else "joy", hands=[h0, h1], lean=.24 * dg * (1 - lift * .7), look=(.05, .10 * dg), feet=[(.34, 0, .05), (-.30, 0, -.1)]); shov(S, a_, b_, B @ T(0, jump, 0)); pop_ = [clods(S, u - o, pt(B, (.1, .05, 1.4)), 13, 5.0, (.15, 1, .35), .55, 11, .24, 3 + i, .95, 0) for i, o in enumerate((0, .62))]
    if u > 0: S.add(Wd.sph[2], T(*pt(B, (.1, -.06, 1.35))) @ g3S(.55 + .3 * (u > .62), .12, .42 + .2 * (u > .62)), mat="top", flags=1, obj=2150); [S.add(Wd.B.clods[i % 5], T(*pt(B, (1.1 + .32 * math.sin(i * 2.2), .06 + .10 * (i % 2), 1.6 + .35 * math.cos(i * 1.7)))) @ RY(i) @ g3S(.24 * pop(lt, k + .5 + .02 * i, .15)), flags=1, obj=2151) for i in range(7) if lt > k + .5 + .02 * i]
    if hasattr(Wd, "goat") or True: goat().draw(S, T(2.9, 0, -3.6) @ RY(-.75) @ g3S(1.05), t, look=-.15, nod=.12 * math.sin(t * 5))
    e, a, f = cam(lt, [(0, (-1.9, 1.35, 8.6), (.25, 2.45, 0), 43), (1.9, (-.8, 2.0, 9.4), (.35, 2.25, 0), 42)]); e, a = shake(e, a, lt, k, .06, .3); return dict(e=e, a=a, f=f)
# 2 ---------------------------------------------------------------- the shovel tunnel
HY = 3.15; hr = 1.72                                      # surface and radius of the small tunnel
def smalltun(S, X, t, bump=None, xh=-9.0, cap=True, lights=True, hole=hr, **k):
    earth(S, X, hole=hole, ys=HY, xh=xh, bump=bump, stones=False, cap=cap, **k); groundtop(S, bump=bump, grassy=True, ys=HY); clouds(S, t, X, 24)
    for i, (x, y, r, m) in enumerate([(-6.5, -4.4, .5, 0), (-2.8, -5.6, .62, 1), (1.6, -4.1, .42, 2), (4.2, -6.4, .6, 3), (5.6, -3.4, .35, 4), (-.4, 2.55, .22, 5), (3.4, 2.7, .3, 0), (7, 1.0, .5, 2), (-4.6, 2.6, .28, 1), (8.6, -4.6, .55, 0)]): S.add(Wd.B.rocks[m], T(x, y, -r * .3) @ RZ(i) @ g3S(r, r * .72, r * .5), flags=1, obj=402)
    S.add(Wd.L["bone"], T(-4.0, -3.6, .02) @ RZ(.4) @ g3S(.75), flags=1, obj=403); S.add(Wd.L["skull"], T(2.9, -5.0, .0) @ RZ(-.25) @ g3S(.95), flags=1, obj=404); S.add(Wd.L["chest"], T(-1.0, -7.6, -.1) @ RZ(.12) @ g3S(1.0), flags=1, obj=405)
    for i in range(-3, 4): S.add(Wd.L["tree"][i % 3], T(i * 6.4 + 2.5, HY, -13 - 2 * (i % 2)) @ g3S(1.0), flags=1, obj=481)
    b = bump or (lambda x: 0 * x)
    for i in range(-16, 17): x = i * .9 + .3 * math.sin(i * 3.3); S.add(Wd.L["tuft"], T(x, HY + float(b(np.array([x]))[0]), -.06) @ g3S(.9 + .3 * math.sin(i)), flags=1, obj=406)
def dig(S, X, t, ph, mood="happy", y=-1.70, **q):
    """Red Cap digs to the right. ph 0..1 : stab, pull, throw"""
    B = T(X - 1.62, y, -.62) @ RY(PI / 2 - .55) @ g3S(K); st = sm(ph, 0, .22) * (1 - sm(ph, .42, .66)); th = sm(ph, .42, .66) * (1 - sm(ph, .84, 1.0)); r0 = (V3(.35, 1.9, 1.05), V3(-.25, 2.5, -1.35)); r1 = (V3(.45, 1.75, 2.35), V3(-.10, 2.35, -.15)); r2 = (V3(1.3, 3.5, .3), V3(-.75, 2.3, .65)); a = r0[0] + (r1[0] - r0[0]) * st + (r2[0] - r0[0]) * th; b = r0[1] + (r1[1] - r0[1]) * st + (r2[1] - r0[1]) * th; d = b - a; Wd.R.draw(S, M=B, t=t, mood=mood, hands=[a + d * .42, a + d * .80], lean=.10 + .20 * st - .16 * th, look=(.15 * th, .06), crouch=.12 + .06 * st, twist=.35 * th, **q); shov(S, a, b, B)
    return B
def s2a(S, t, lt):
    X = .6 + .85 * 1.85 * lt / max(1.85, kit.SLEN); smalltun(S, X, t); P = .60; n = int(lt / P); ph = (lt / P) % 1; dig(S, X, t, ph, "joy")
    for i in range(max(0, n - 2), n + 1): u = lt - (i * P + .56 * P); clods(S, u, (X - 1.5, .1, -.2), 9, 4.6, (-1, .95, .35), .30, 9, .17, i + 7, .9, -1.55)
    for i in range(int(6 + lt * 9)): x = X - 3.0 - (i % 7) * .32 - .1 * math.sin(i); S.add(Wd.B.clods[i % 5], T(x, -1.58 + .13 * (i // 7) * (1 - abs((i % 7) - 3) / 4.5), -.5 - .25 * math.sin(i * 2.1)) @ RY(i) @ g3S(.22), flags=1, obj=2151)
    S.add(L["lantern"], T(X - 3.6 - .3, -1.72, -1.0) @ g3S(.9), obj=2160); gx = X - 1.3 + .25 * math.sin(t * 1.3); goat().draw(S, T(gx, HY, -.62) @ RY(1.15) @ g3S(.72), t, look=.1, nod=.45 + .10 * math.sin(t * 9), legs=[.1 * math.sin(t * 4), -.1 * math.sin(t * 4), 0, 0])
    e, a, f = cam(lt, [(0, (X - 2.0 + 3.4, 2.1, 12.2), (X - 1.9, .80, 0), 41), (1.9, (X - 2.0 + 2.2, 1.7, 10.8), (X - 1.7, .75, 0), 40)]); return dict(e=e, a=a, f=f, kw=dict(sh=8, sc=(X - 1, 1.5, -1), p1=((X - 3.8, -1.0, -.4), (.55, .42, .18), 2.6)))
XC = .6 + .85 * 1.85 - 1.6                              # where he gets buried
def s2b(S, t, lt):
    c = w(2, "falls") - t0("2b") - .06; u = lt - c; X = XC + 1.6; f_ = outc(u / .22) if u > 0 else 0; D = 1.9 * f_; b = lambda x: -D * np.exp(-((x - XC) / 1.75) ** 2) + .16 * f_ * np.exp(-((np.abs(x - XC) - 2.6) / .7) ** 2)
    if u < .10: smalltun(S, X, t, bump=b if u > 0 else None)
    else: smalltun(S, XC - 2.2, t, bump=b, cap=True)
    sq = 1.0; gy = HY + (float(b(np.array([XC]))[0]) if u > 0 else 0); by = 1.0 * bounce(u / .55) * (u > .12)
    if u < .10:
        lk = sm(lt, .10, .25); rc(S, X - 1.62, -1.70, -.62, PI / 2 - .95, t=t, mood="worried" if lt < c - .15 else "scared", look=(.0, -.42 * lk), hands=[(.62, 2.6, .5), (-.55, 2.9, .45)] if lt < c - .12 else [(.8, 3.9, .3), (-.8, 3.9, .3)], lean=-.05); shov(S, (XC + .55, -1.65, -.9), (XC + 1.0, .25, -1.0)); goat().draw(S, T(XC + .15, HY - 5 * max(0, u), -.62) @ RY(1.15) @ g3S(.72), t, look=.1, nod=.25)
        q = random.Random(4)
        for i in range(15): a_ = q.uniform(0, max(.01, c)); v = lt - a_; x = XC + q.uniform(-1.5, 1.4); 0 < v < .55 and S.add(Wd.B.clods[i % 5], T(x, 1.5 - 9 * v * v, -.3 + q.uniform(-.4, .3)) @ g3S(q.uniform(.06, .16)), flags=1, obj=2152)
        for i in range(5): x = XC - 1.3 + .62 * i; h = lin(lt, .05 + .08 * i, .35 + .08 * i); h > 0 and S.add(dyn("rc%d" % i, sweep([(x + .16 * math.sin(k * 2.6 + i), 1.66 + k * .30 * h, .03) for k in range(5)], [.055, .045, .035, .025, .012], 6).mt("eye")), flags=1, obj=2153)
    else:  # only the head is left, and the goat stands on it
        rc(S, XC, gy - 1.62, -.55, .10, t=t, mood="tired" if u > .5 else "scared", look=(.06 * math.sin(t * 6), .0), hands=[(1.15, 3.35 + .2 * math.sin(t * 12) * (u > .5), .1), (-.5, 1.6, .2)], soot=.0, sq=1 - .10 * bump(u, .30, .16)); goat().draw(S, T(XC, gy - 1.62 + 4.12 * K - .06 + by * 1.5, -.60) @ RY(1.25 + .1 * math.sin(t * 3)) @ g3S(.62), t, look=.5 * sm(u, .55, .8), nod=.05, legs=[.12 * math.sin(t * 8), 0, 0, .1])
        for i in range(12): a_ = i * TAU / 12; S.add(Wd.B.clods[i % 5], T(XC + 1.0 * math.cos(a_), gy + .14 + .10 * math.sin(i * 2), -.35 + .5 * math.sin(a_)) @ RY(i) @ g3S(.20 + .05 * (i % 3)), flags=1, obj=2151)
    puffs(S, (XC, HY - .9, .2), u, 16, .42, 2.6, .5, .62, "dustp", 5, (0, .5, .5), 2.2); clods(S, u, (XC, HY - .5, .1), 14, 5.0, (0, 1, .4), .8, 11, .22, 6, 1.0)
    e, a, f = cam(lt, [(0, (XC + 2.4, 1.9, 11.0), (XC - .1, .80, 0), 40), (c, (XC + 2.0, 2.2, 10.6), (XC, .95, 0), 40), (c + .4, (XC + 1.5, 3.3, 10.2), (XC, 2.0, 0), 38), (1.95, (XC + 1.1, 3.4, 9.2), (XC, 2.35, 0), 37)]); e, a = shake(e, a, lt, c, .35, .5); return dict(e=e, a=a, f=f, kw=dict(sh=8, sc=(XC, 2, -1)))
# 3 ---------------------------------------------------------------- the steel tube and the clam
def tubeS(S, xr, r=0.0): S.add(L["tubeH"], T(xr - 4.6, 0, 0) @ AX, obj=2170)
def s3a(S, t, lt):
    k = w(3, "steel") - t0("3a") + .02; X = 1.9 + .55 * max(0, lt - k - .55); sl = 1 - outc((lt - k + .34) / .34); xr = X - .05 - 9.5 * sl if lt > k - .34 else -20; smalltun(S, X, t, hole=1.84); u = lt - k; xr > -14 and tubeS(S, xr); kn = sm(lt, k + .30, k + .42); ta = .12 * math.sin((lt - k) * 38) * kn * (lt < k + .75)
    rc(S, X - 1.9, -1.62, -.55, PI / 2 - 1.05 + .35 * sm(lt, k + .75, k + .9), t=t, mood="worried" if u < 0 else "joy", look=(-.2 + .1 * kn, -.10 - .28 * kn * (lt < k + .8)), hands=[(.70, 3.85 + ta, .35), (-.7, 1.9, .4)] if u > .2 else [(.7, 3.6, .3), (-.7, 3.6, .3)], crouch=.10 + .16 * bump(u, -.02, .25)); shov(S, (X - .75, -1.60, -1.0), (X - .35, .40, -1.15))
    q = random.Random(9)
    for i in range(16):
        a_ = k + .18 + .045 * i; v = lt - a_
        if v > 0: x = X - 4.1 + 3.8 * q.random(); r1 = 1.95; y = max(1.86, 3.0 - 8 * v * v) + (.22 * bump(v, .36, .25)); s_ = q.uniform(.10, .24); S.add(Wd.B.clods[i % 5], T(x, y + s_ * .5, -.10 - .4 * q.random()) @ RZ(v * 3 + i) @ g3S(s_), flags=1, obj=2154)
    if u > 0: S.add(edyn("gapd", strip(np.linspace(X - 4.6, X, 9), np.linspace(X - 4.6, X, 9) * 0 + 1.84 + .42, np.linspace(X - 4.6, X, 9) * 0 + 1.80, .01, "top")), flags=1, obj=407) if False else None
    stars(S, (X, 1.7, .3), u, 7, 1.4, .18, .45, 3); stars(S, hp(0) + V3(0, .1, .1), (lt - k - .32) % .17 + .01 if k + .32 < lt < k + .75 else 0, 4, .5, .09, .16, int(lt * 20))
    gx = X - 2.0; goat().draw(S, T(gx, HY, -.62) @ RY(1.15 + .3 * math.sin(t * 2)) @ g3S(.72), t, look=.1, nod=.5 * sm(lt, k, k + .2)); S.add(L["lantern"], T(X - 4.0, -1.62, -.9) @ g3S(.85), obj=2160)
    e, a, f = cam(lt, [(0, (X + .6, 2.0, 11.4), (X - 1.8, .75, 0), 41), (2.05, (X + .3, 1.6, 9.9), (X - 1.75, .70, 0), 40)]); e, a = shake(e, a, lt, k, .16, .4); return dict(e=e, a=a, f=f, kw=dict(sh=8, sc=(X - 1, 1.5, -1), p1=((X - 4.0, -.9, -.4), (.5, .38, .16), 2.4)))
def worm(S, X, t, y=0.0, happy=True, r=1.0, len_=16, key="worm"):
    """the shipworm, head at X, body to the left"""
    n = 40; x = np.linspace(X - len_, X - .55 * r, n); ph = x * 1.7 - t * 5; P = np.c_[x, y + .10 * np.sin(x * .9 + t * 2), 0 * x - .55 * r]; rr = r * (.80 + .07 * np.sin(ph)); S.add(dyn(key, sweep(P, rr, 22).mt("worm"), 60), flags=1, obj=2180); g = .5 + .5 * math.sin(t * 24); H_ = T(X - .85 * r, y + .10 * math.sin(X * .9 + t * 2), -.55 * r) @ RZ(.06 * math.sin(t * 24)) @ g3S(r)
    S.add(L["wshell"], H_ @ RY(.20 * g) @ RX(t * 0) @ AX, obj=2181); e = H_ @ T(.05, .62, .78) @ RY(.12)
    for i, dx in enumerate((-.24, .28)): S.add(L["weye"], e @ T(dx, .05 * i, .0) @ RY(.25) @ g3S(1.0, 1.0 if (t + .3) % 2.1 > .12 else .12, 1), obj=2182)
def planks_(S, X, t, r=1.12):
    earth(S, X, hole=r, m="woodh", mi="woodhin", top=False, ys=2.35, stones=False, deep=-24)
    for y in (2.35,): S.add(up_box("wtop", 90, .02, 14, "woodp"), T(0, y, -7), flags=1)
def s3b(S, t, lt):
    X = .4 + 1.15 * lt; planks_(S, X, t); worm(S, X, t); q = random.Random(int(t * 12))
    for i in range(22): u = (lt * 2.3 + i / 22) % 1; q = random.Random(i + int(lt * 2.3 + i / 22) * 31); d = V3(-.35 + q.uniform(-.7, .3), q.uniform(.1, 1.0), q.uniform(.4, 1.5)); p = V3(X, q.uniform(-.7, .7), .05) + d * 2.6 * u - V3(0, 4.2 * u * u, 0); S.add(Wd.B.clods[i % 5], T(*p) @ RX(i + u * 6) @ RZ(u * 9) @ g3S(.10 * q.uniform(.6, 1.4) * (1 - u * .5)), mat="woodp", flags=1, obj=2185)
    # water over the plank and small fish
    S.add(up_box("wat0", 120, 40, .1, "riverw"), T(0, 22.3, -14.2), flags=1); bub(S, t, X)
    e, a, f = cam(lt, [(0, (X + 2.2, 2.1, 9.4), (X - .95, .25, 0), 39), (1.6, (X + .9, 1.5, 7.7), (X - .80, .22, 0), 38)]); e, a = shake(e, a, t, 0, .012, 99); return dict(e=e, a=a, f=f, kw=dict(sh=7, sc=(X - 1, 0, 0), s0=(.33, .70, .93), s1=(.33, .70, .93)))
def fish(S, M, t, c="motor", o=2190):
    if not hasattr(Wd, "fish"): Wd.fish = up(ball(.5, 20, 12).sc(1.25, .72, .42).mt("motor") + hull([(-.55, 0, 0), (-1.0, .36, 0), (-1.0, -.36, 0), (-.55, 0, .05), (-1.0, .36, .04), (-1.0, -.36, .04)]).mt("yellow") + sum([ball(.10, 10, 6).t(.36, .10, z * .17).mt("tooth") + ball(.05, 8, 5).t(.41, .10, z * .235).mt("eye") for z in (-1, 1)], 0) + hull([(-.1, .3, 0), (.25, .3, 0), (-.25, .62, 0), (-.1, .3, .04), (.25, .3, .04), (-.25, .62, .04)]).mt("yellow"), 45)
    S.add(Wd.fish, M @ RY(.25 * math.sin(t * 14)), obj=o, flags=1, mat=-1)
def bub(S, t, X, y0=2.4, n=10, z=-3.0):
    for i in range(n): u = (t * .35 + i * .137) % 1; S.add(Wd.sph[1], T(X - 5 + i * 1.15 + .2 * math.sin(t * 4 + i), y0 + 5.0 * u, z + .5 * math.sin(i)) @ g3S(.10 + .06 * (i % 3)), mat="tooth", flags=1, obj=2191)
    for i in range(3): fish(S, T(X - 3.2 + 2.6 * i + (1.2 * t % 3), 3.6 + .85 * i + .12 * math.sin(t * 3 + i), -2.5 - i) @ g3S(.75 + .15 * i), t + i, o=2192 + i)
def sea(S, t, y=0.0, k="sea", z1=9.0):
    x = np.linspace(-26, 26, 40); z = np.concatenate([np.linspace(z1, -8, 14), np.linspace(-11, -60, 8)]); V = [(a, y + .20 * math.sin(a * .75 + t * 3.0 + b * .4) + .13 * math.sin(a * 1.7 - t * 4.1 + b), b) for b in z for a in x]; n = len(x); F = []
    for i in range(len(z) - 1):
        for j in range(n - 1): a, b = i * n + j, (i + 1) * n + j; F += [(a, a + 1, b + 1), (a, b + 1, b)]
    f = [(a, y + .20 * math.sin(a * .75 + t * 3.0 + z1 * .4) + .13 * math.sin(a * 1.7 - t * 4.1 + z1), z1) for a in x]; o = len(V); V += f + [(a, y - 30, z1) for a in x]; F += sum([[(o + j, o + n + j, o + n + j + 1), (o + j, o + n + j + 1, o + j + 1)] for j in range(n - 1)], []); S.add(edyn(k, G(V, F).mt("riverw")), flags=1, obj=2200)
    for i in range(16): a = (i * 3.7 + t * 1.3) % 44 - 22; b = 6 - (i * 5.3) % 16; S.add(up_box("foam", 1.1, .05, .12, "tooth"), T(a, y + .20 * math.sin(a * .75 + t * 3.0 + b * .4) + .13 * math.sin(a * 1.7 - t * 4.1 + b) + .03, b), flags=1, obj=2201)
def ship(S, M, t, holes=True):
    for n in ("ship", "mast"): S.add(L[n], M, obj=2210)
    S.add(L["sail1"], M @ T(-.6, 4.1, 0) @ g3S(1 + .06 * math.sin(t * 5), 1, 1), obj=2211); S.add(L["sail2"], M @ T(3.1, 3.6, 0) @ g3S(1 + .06 * math.sin(t * 5 + 1), 1, 1), obj=2212)
HOL = [(-3.4, .95), (-2.5, .05), (-1.6, .75), (-.7, -.10), (.1, .60), (1.0, -.15), (1.8, .70), (2.7, .05), (3.3, .95), (-3.2, -.45), (-.3, -.75), (1.5, -.80), (-2.0, -.65)]
def s3c(S, t, lt):  # a clam that eats ships
    k = w(3, "eats") - t0("3c"); sk = sm(lt, .05, 1.75); M = T(-.2, .55 - 2.6 * sk ** 1.3, 0) @ RY(-.42) @ RZ(.05 * math.sin(t * 3) - .30 * sk) @ RX(.05 * math.sin(t * 2.3)); sea(S, t); clouds(S, t, 0, 20); ship(S, M, t); q = random.Random(6)
    for i, (x, y) in enumerate(HOL):
        z = float(np.interp(x, [-4.2, -1.5, 1.5, 3.8], [1.95, 2.15, 2.05, 1.35])) * math.sqrt(max(.05, 1 - (max(0, .55 - y) / 3.0) ** 2)); s_ = pop(lt, .02 + .05 * i, .18)
        if s_ > 0:
            H_ = M @ T(x, y, z) @ RX(PI / 2 + .12) @ g3S(.8 * s_ * (1 + .3 * (i % 3) / 2)); S.add(L["hole"], H_, obj=2213, flags=1); p = pt(H_, (0, .1, 0)); d = (M @ np.array([0, .25, 1, 0]))[:3]
            if p[1] > -.1 and i % 2 == 0 and lt > .3: tube_line(S, "jet%d" % i, [p + d * u * 1.7 - V3(0, 2.2 * u * u, 0) for u in np.linspace(0, 1, 7)], [.13 * (1 + .2 * math.sin(j - t * 30)) for j in range(12)], "riverw", 2214, 12, 8)
    # the captain goes down with it
    C = M @ T(-3.3, 1.45, .2) @ RY(.42) @ g3S(.82); Wd.R.draw(S, M=C, t=t, mood="flat" if lt > .5 else "wow", look=(.05, .10), hands=[(.62, 1.7, .3), (-.42, 4.05, .55)])
    for i in range(5): u = (lt * 1.2 + i * .2) % 1; S.add(Wd.sph[1], T(-3.5 + i * 1.7, .1 + .5 * u, 2.6 + .3 * math.sin(i)) @ g3S(.22 * (1 - u) + .03), mat="tooth", flags=1, obj=2215)
    if lt > k: u = lt - k; y = -1.5 + 2.2 * outc(u / .3); wormup(S, (1.55, y, 6.2), t, lt)
    e, a, f = cam(lt, [(0, (3.6, 4.4, 19.5), (-.1, 3.6, 0), 42), (1.85, (2.7, 3.0, 17.0), (.1, 2.5, 0), 42)]); return dict(e=e, a=a, f=f, kw=dict(sh=11, sc=(0, 3, 0)))
def wormup(S, p, t, lt):
    x, y, z = p; P = [(x + .5, y - 5.0, z), (x + .25, y - 2.2, z), (x, y - .4, z)]; S.add(dyn("wup", sweep(resamp(P, 20), [.62 * (1 + .06 * math.sin(i * 1.1 - t * 6)) for i in range(20)], 20).mt("worm"), 60), flags=1, obj=2180); H_ = T(x, y - .35, z) @ RZ(.10 * math.sin(t * 6)) @ g3S(.78); g = .5 + .5 * math.sin(t * 24); S.add(L["wshell"], H_ @ RY(PI / 2 + .3), obj=2181)
    for i, dx in enumerate((-.26, .26)): S.add(L["weye"], H_ @ T(dx, .62, .80) @ g3S(1.05), obj=2182)
# 4 ---------------------------------------------------------------- mud from the front, then the wheel
def mudplug(S, xf, X, t, r=1.62, key="plug"):
    """mud inside the tube between xf (round front, left) and X"""
    pr = [(0, 0)]; 
    for u in np.linspace(.06, 1, 9): pr.append((r * math.sin(u * PI / 2) * (1 + .03 * math.sin(u * 7 + t * 9)), 1.25 * (1 - math.cos(u * PI / 2)) + .10 * math.sin(u * 9 - t * 7) * (1 - u)))
    q_ = max(1.4, X - xf); pr += [(r, q_), (0, q_)]; g = lathe(pr, 22, *HALF); S.add(dyn(key, G(g.v, g.f).mt("mudb").rz(-PI / 2).t(xf, 0, .03), 60), obj=2220, flags=1)
def s4a(S, t, lt):
    X = 2.6; smalltun(S, X, t, hole=1.84, cap=False, zr=.06); tubeS(S, X); k = w(4, "comes") - t0("4a"); go = sm(lt, k - .10, k + 1.35); xf = X - .15 - 2.9 * go; mudplug(S, xf, X + .02, t); puff_ = puffs_(S, (xf + .3, .3, .1), t, .34, 9, "mudl", 2221); rx = min(X - 1.75, xf - .62); slip = go > .12
    Bm = T(rx, -1.62 + .02, -.50) @ RY(PI / 2 - .75 if not slip else PI / 2 - .55) @ RX(-.42 * sm(go, .1, .35)) @ g3S(K)
    Wd.R.draw(S, M=Bm, t=t, mood="happy" if lt < k - .02 else "scared", hands=[(.62, 2.75 + .12 * math.sin(t * 30), 1.05), (-.55, 2.75 - .12 * math.sin(t * 30), 1.05)] if slip else [(.7, 1.8, .5), (-.6, 1.9, .5)], look=(.05, .0), feet=[(.36, .05 + .22 * max(0, math.sin(t * 24)), .75 + .25 * math.cos(t * 24)), (-.30, .05 + .22 * max(0, -math.sin(t * 24)), .75 - .25 * math.cos(t * 24))] if slip else None, crouch=.25 * go)
    clods(S, lt - k, (xf, .4, .1), 12, 3.4, (-1, .5, .5), .6, 8, .16, 5, 1.1, -1.5, mat_="mudl"); gx = X - 2.0; goat().draw(S, T(gx, HY, -.62) @ RY(1.15) @ g3S(.72), t, look=.4, nod=.55)
    e, a, f = cam(lt, [(0, (X + .9, 1.8, 11.4), (X - 1.6, .70, 0), 41), (1.95, (X - .6, 1.5, 10.0), (X - 2.5, .60, 0), 40)]); e, a = shake(e, a, lt, k, .06, 1.2); return dict(e=e, a=a, f=f, kw=dict(sh=8, sc=(X - 1, 1.5, -1)))
WK = 1.93 / 5.06                                        # the small version of the wheel
def s4b(S, t, lt):
    X = 2.6; k = w(4, "close") - t0("4b") + .06; u = lt - k; g = inc((lt + .10) / (k + .10)) if lt < k else 1; smalltun(S, X, t, hole=1.84, cap=False, zr=.06 * (u < 0)); tubeS(S, X); xf = X - 3.05 + 1.75 * outc(u / .35) * (u > 0); mudplug(S, xf, X + .02, t); p0, p1 = V3(X + 5.2, 3.4, 10.5), V3(X + .55, 0, 0); p = lerp(p0, p1, g) + V3(0, 1.0 * math.sin(PI * g), 0); W = T(*p) @ RY(-1.0 * (1 - g)) @ RZ(-.5 * (1 - g)) @ AX @ g3S(WK); Wd.B.spin(S, W, 9 * t + 2)
    rx = X - 3.85; rc(S, rx, -1.62, -.5, PI / 2 - .8, t=t, mood="scared" if u < 0 else "joy", hands=[(.75, 3.4, .5), (-.7, 3.4, .5)] if u < .1 else [(.75, 3.9, .4), (-.7, 1.9, .4)], look=(0, -.05), crouch=.12 * bump(u, 0, .3))
    clods(S, u, (X + .2, .5, .5), 22, 7.0, (.1, .7, 1), .9, 11, .26, 8, .9, mat_="mudl"); stars(S, (X + .3, .8, 1.2), u, 11, 2.6, .28, .5, 5); goat().draw(S, T(X - 2.0, HY + .5 * bump(u, 0, .3), -.62) @ RY(1.15) @ g3S(.72), t, look=.4, nod=.1)
    e, a, f = cam(lt, [(0, (X + 1.6, 1.9, 12.6), (X - 1.6, .70, 0), 42), (1.1, (X + 2.6, 1.7, 11.0), (X - 1.45, .50, 0), 41)]); e, a = shake(e, a, lt, k, .42, .5); return dict(e=e, a=a, f=f, kw=dict(sh=8, sc=(X - 1, 1.5, -1)))
def s4c(S, t, lt):  # as big as the tunnel
    front(S, m="soil", top=False, ys=22.0, dn=-5.7); pit(S); B = Wd.B; ld = sm(lt, 0, 1.6); a = .10 + .15 * lt + .55 * ld * lt; W = T(0, 0, .35) @ AZ; S.add(up_disc("mback", 4.9, "mudb"), AZ @ T(0, -1.0, 0), flags=1); B.spin(S, W, a); big = w(4, "big") - t0("4c"); s_ = K * 1.0
    rc(S, 1.75, -5.6, 5.2, PI + .22 - 2.75 * sm(lt, 1.05, 1.30), s_ * 1.0, t=t, mood="joy", look=(.0, -.45 * (1 - sm(lt, 1.05, 1.3))), hands=[(1.25, 3.3 + .1 * math.sin(t * 9), .1), (-1.25, 3.3 - .1 * math.sin(t * 9), .1)], lean=-.08); mole(S, T(-2.3, -5.6, 5.0) @ RY(PI - .5) @ g3S(.72), t, wave=1.0, look=(0, -.35))
    for i, (x, y) in enumerate([(-4.6, 4.6), (4.7, 4.4)]): S.add(up_box("lbeam", 1.2, .5, .5, "whd"), T(x * 1.32, y * 1.32, .6), obj=2230); S.add(up_disc("lflo", .42, "lampw"), T(x * 1.32, y * 1.32, .95) @ AZ, obj=2231)
    stars(S, (3.0 * math.cos(a * 1 + 1), 3.0 * math.sin(a + 1), 1.0), (lt * 1.6) % .9, 3, .8, .16, .8, int(lt * 1.6), 0)
    e, a_, f = cam(lt, [(0, (-2.6, -4.7, 17.0), (.05, .3, 0), 53), (1.85, (2.2, -4.0, 20.5), (.0, -.05, 0), 47)]); return dict(e=e, a=a_, f=f, kw=dict(sh=12, sc=(0, 0, 4), ao=(1.0, 1.0)))
# 5 ---------------------------------------------------------------- teeth, discs, elephants
def ribbon(P, w_, th, m="mudl"):  # a flat band along points in x,y
    P = np.asarray(P, float); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; n = np.c_[-d[:, 1], d[:, 0]] * th / 2; V = []; F = []; k = len(P)
    for (x, y), (nx, ny) in zip(P, n): V += [(x - nx, y - ny, -w_), (x + nx, y + ny, -w_), (x + nx, y + ny, w_), (x - nx, y - ny, w_)]
    for i in range(k - 1):
        for j in range(4): a, b = i * 4 + j, i * 4 + (j + 1) % 4; F += [(a, b, b + 4), (a, b + 4, a + 4)]
    F += [(0, 2, 1), (0, 3, 2), (4 * k - 4, 4 * k - 3, 4 * k - 2), (4 * k - 4, 4 * k - 2, 4 * k - 1)]; return G(V, F).mt(m)
def s5a(S, t, lt):  # teeth peel the mud like butter
    if not hasattr(Wd, "bar5"): Wd.bar5 = up(box(60, 1.5, 3.4, .10, 1).t(0, 3.75, -.2).mt("wh1") + box(60, .5, 3.6, .08, 1).t(0, 2.85, -.2).mt("wh2"), 34); Wd.tk = up(hull([(-.95, 2.7, -1.1), (.25, 2.7, -1.1), (-.95, 2.7, 1.1), (.25, 2.7, 1.1), (-.55, -.30, -1.0), (-.55, -.30, 1.0), (.18, -.62, -1.0), (.18, -.62, 1.0)]).mt("tooth_y") + sum([cyl(.17, .14, .03, 12).rx(PI / 2).t(-.42, y, 1.02).mt("dark") for y in (1.55, 2.3)], 0), 30)
    v = 3.2 * lt; P_ = 3.3; cut_ = -.62; X = np.arange(-14, 14.01, .25); tx = [i * P_ for i in range(-3, 4)]; yt = np.zeros(len(X)); 
    for x0 in tx: yt = np.where((X <= x0) & (X > x0 - P_), cut_ * (1 - .92 * np.clip((x0 - X) / P_, 0, 1) ** 3), yt)
    q = X + v * 0; z1 = 1.5; V = strip(X, yt, 0 * X - 12, z1, "mudb") + floorstrip(X, yt, -7, z1, "mudb"); S.add(edyn("mb5", G(V.v + (0, 0, 0), V.f, V.m)), flags=0, obj=2240); S.add(Wd.bar5, T(0, 0, 0), obj=2241); S.add(up_box("mbk", 60, 30, .2, "soilin"), T(0, 0, -7.2), flags=1, obj=2246)
    for i, x0 in enumerate(tx):
        S.add(Wd.tk, T(x0, 0, 0), obj=2242); th = 3.6 + 5.0 * lt + .5 * math.sin(i * 2); r0 = .50 + .17 * th / 3; A = np.linspace(0, th, 34); rr = np.maximum(.16, r0 - (r0 - .16) * A / (th + 1.2)); cx, cy = x0 + .30 + .12, cut_ + .10 + r0; S.add(dyn("cur%d" % i, ribbon(np.c_[cx + rr * np.sin(A), cy - rr * np.cos(A)], .92, .17), 60), obj=2243)
        for j in range(5): u = (t * 1.9 + j * .2 + i * .37) % 1; S.add(Wd.B.clods[j], T(x0 + .9 + 1.5 * u, .2 + 1.8 * u - 3.4 * u * u, 1.2 + .5 * math.sin(j * 2)) @ RX(u * 9 + j) @ g3S(.13 * (1 - u * .4)), mat="mudl", flags=1, obj=2244)
    for i in range(9): x = ((i * 3.1 - v * 1.0) % 28) - 14; S.add(Wd.B.rocks[i % 6], T(x, -2.0 - (i * 1.37 % 3.4), z1 - .05) @ RZ(i) @ g3S(.24 + .1 * (i % 3), .2, .16), flags=1, obj=2245)
    e, a, f = cam(lt, [(0, (2.9, 3.6, 14.0), (1.7, .45, 0), 42), (1.1, (2.1, 3.0, 12.0), (1.9, .45, 0), 42)]); e, a = shake(e, a, t, 0, .035, 99); return dict(e=e, a=a, f=f, kw=dict(sh=8, sc=(0, 1, 0)))
def rockface(S, X):
    if not hasattr(Wd, "rface"):
        R_ = sorted({round(r, 2) for _, r in Wd.B.D}); pr = [(0, 0)]
        for r in R_: pr += [(r - .10, 0), (r, .16), (r + .10, 0)]
        pr += [(5.06, 0), (5.06, -6)]; pr2 = [(r, y) for r, y in pr if r >= 0]; g = lathe(pr2 + [(0, -6)], 60, *HALF); Wd.rface = up(cut(g, "rockw", "rockw"), 25); Wd.rins = up(halfpipe(RH, -12, 0, "rockin"), 40, False)
    S.add(Wd.rface, T(X, 0, .03) @ RZ(PI / 2), flags=1, obj=2250)
def s5b(S, t, lt):  # discs roll over the rock
    k = .30; g = 1 - outc((lt + .12) / (k + .12)); X = 0.0; W = T(X - .05 - 1.35 * g, 0, 0) @ AX; a = -2.1 * lt - .2; B = Wd.B; earth(S, X + .40, hole=RH, top=False, m="rockw", mi="rockin", ys=24, stones=False, cap=False); B.spin(S, W, a); B.body(S, W, True, legs=False, motors=False); rockface(S, X + .50); u = lt - k + .08
    if u > 0:
        for i, (q, r) in enumerate(B.D):
            an = a + q; p = pt(W, (r * math.sin(an), .46, r * math.cos(an)))
            if p[2] > -.6 and i % 2 == 0: j = int((t + i * .13) / .22); puffs(S, p, (t + i * .13) % .22 * 2.4 + .02, 3, .15, .6, .1, .5, "dustg", 60 + (i * 7 + j) % 40, (.1, .3, 1)); sparks(S, p, (t + i * .07) % .3, 4, 4.0, .28, i + j, (-.2, .4, 1), .7)
        clods(S, (lt * 1.0) % .5 + .02, (X + .4, 1.5, .4), 10, 4, (-.2, .3, 1), .8, 9, .22, int(lt * 2), .5, meshes=B.rocks)
    e, a_, f = cam(lt, [(0, (7.6, 3.4, 12.6), (-.1, 1.4, .4), 41), (1.8, (6.0, 2.8, 8.6), (-.2, 1.9, .8), 40)]); e, a_ = shake(e, a_, t, t0("5b") + k, .05, 99); return dict(e=e, a=a_, f=f, kw=dict(sh=9, sc=(0, 1, 0)))
def picnic(S, t): field(S, t); S.add(L["tab"], T(0, 2.45, 0), obj=2260)
def s5c(S, t, lt):  # no cutting: the pizza is stone
    field(S, t); S.add(L["tab"], T(0, 1.75, .35), obj=2260); S.add(L["pizza"], T(.1, 1.88, .45) @ RY(.4), obj=2261); k = w(5, "cut") - t0("5c") - .02; u = lt - k; sw = lerp(-1.0, .85, sm(lt, .02, k)); C = T(sw, 2.82, .85); Bm = T(-.10, .35, -1.55); iv = np.linalg.inv(Bm)
    if u < 0: Q = C @ RZ(-.62 + .03 * math.sin(t * 60)) @ RX(-.30); S.add(L["cutter"], Q @ RZ(-sw * 2), obj=2263); S.add(L["cuth"], Q, obj=2264); hd = pt(Q, (0, 1.65, 0)); sparks(S, (sw, 2.24, .9), (t % .16) + .02, 9, 3.4, .2, int(t / .16), (-.6, 1, .5))
    else:
        Q = T(.85, 2.95 + .12 * outc(u * 4), .85) @ RZ(-.62) @ RX(-.30); S.add(L["cuth"], Q, obj=2264); hd = pt(Q, (0, 1.65, 0)); fl = V3(.85 - 1.9 * u, 2.9 + 7.4 * u - 7.0 * u * u, 1.0 + 4.6 * u); S.add(L["cutter"], T(*fl) @ RY(u * 9) @ RX(u * 14) @ g3S(1.0, .86, 1.0), obj=2263); stars(S, (.85, 2.6, 1.0), u, 8, 1.4, .18, .45, 4)
    h0 = pt(iv, hd + V3(.02, -.05, -.05)); Wd.R.draw(S, M=Bm, t=t, mood="happy" if lt < k - .30 else "angry" if u < 0 else "wow", hands=[h0, (-.72, 2.35 + .05 * math.sin(t * 50) * (u < 0), .95)], look=(.14 * sw, .16 if u < .12 else -.12), lean=.08, capoff=False, hair=True, sweat=.7 * (lt > .4) * (u < 0)); S.add(L["chef"], Wd.R.H @ T(0, .27, -.03) @ RX(-.12) @ g3S(1.46, 1.05, 1.46), obj=5017)
    e, a, f = cam(lt, [(0, (1.3, 5.6, 9.8), (.05, 3.10, -.4), 42), (1.45, (.8, 5.0, 8.6), (.10, 3.25, -.4), 41)]); e, a = shake(e, a, lt, k, .10, .3); return dict(e=e, a=a, f=f)
def pressdisc(S, x, y, z=0.0, s=1.9): S.add(Wd.B.disc, T(x, y, z) @ RX(PI / 2) @ g3S(s), obj=2270); S.add(up_box("fork", .22, 1.35, .16, "whd"), T(x, y + .55, z + .30), obj=2271); S.add(up_box("fork", .22, 1.35, .16, "whd"), T(x, y + .55, z - .30), obj=2271); S.add(up_box("plat", 3.2, .28, 2.0, "wh1"), T(x, y + 1.36, z), obj=2272)
def s5d(S, t, lt):  # four elephants on one disc
    field(S, t); T4 = [w(5, "presses") - t0("5d") - .10, w(5, "weight") - t0("5d") - .02, w(5, "four") - t0("5d") - .06, w(5, "elephants") - t0("5d") + .04]; n = sum(lt > q for q in T4); sq = sum(.10 * math.exp(-(lt - q) * 7) * math.cos((lt - q) * 30) for q in T4 if lt > q); dn = .035 * n; S.add(L["rockslab"], T(0, 0, 0) @ g3S(1.35, 1.25, 1.25), obj=2273); y0 = .95 + .80 - dn; pressdisc(S, 0, y0); H_ = 2.36
    for i, q in enumerate(T4):
        v = lt - q
        if v < -.42: continue
        yy = y0 + 1.50 + H_ * i; fall = 0 if v > 0 else 42 * v * v; s_ = 1 - sq * (.8 if v > 0 else 0) - (.12 * bump(v, 0, .2)); wob = .035 * math.sin(t * 5 + i) * n; S_ = T(wob * (i + 1) * .5, yy + fall - .10 * i * (1 - s_) * H_, 0) @ RY((0, PI, 0, PI)[i] * 1.0 + .22 * (-1) ** i) @ RZ(wob * .5) @ g3S(1 / math.sqrt(s_), s_, 1 / math.sqrt(s_)); elephant(S, S_, t, i, .75 if i == 3 or v < .3 else .15, 1.0)
        puffs(S, (0, yy - .1, .4), v, 9, .32, 2.0, .1, .6, "smokew", 20 + i)
    k = lin(lt, T4[0], T4[3] + .5)
    for i in range(5): a = i * 1.26 + .3; P = [(r * math.cos(a + .3 * math.sin(r * 3 + i)), .955 - .02 * r, r * 1.0 * math.sin(a + .3 * math.sin(r * 3 + i))) for r in np.linspace(.15, .2 + 1.9 * k, 7)]; k > .05 and S.add(dyn("cr%d" % i, sweep(P, [.055, .05, .045, .04, .03, .02, .01], 6).mt("black")), flags=1, obj=2274)
    rc(S, -2.55, 0, 1.7, .55, 1.0, t=t, mood="joy" if n < 2 else "wow", look=(.35, -.12 - .11 * n), hands=[(.75, 2.0, .4), (-.75, 3.2 + .3 * bump(lt, .1, .4), .3)] if n < 3 else [(.62, 3.6, .55), (-.62, 3.6, .55)]); mole(S, T(2.55, 0, 2.2) @ RY(-.6) @ g3S(1.15), t, look=(0, -.45)); 
    e, a, f = cam(lt, [(0, (3.6, 3.0, 14.0), (-.1, 3.1, 0), 41), (.9, (3.4, 4.2, 18.5), (0, 4.5, 0), 40), (2.55, (2.2, 5.4, 24.5), (.05, 6.0, 0), 38)])
    for q in T4: e, a = shake(e, a, lt, q, .22, .35)
    return dict(e=e, a=a, f=f, kw=dict(sh=12, sc=(0, 5, 0)))
def s5e(S, t, lt):  # the rock between two discs pops off
    S.add(up_box("bk5", 40, 40, .2, "skini"), T(0, 8, -7.5), flags=1, obj=2287)
    p_ = w(5, "pops") - t0("5e") + .12; u = lt - p_; cr = lin(lt, .05, p_); q = random.Random(4); n = 41; xs = np.linspace(-14, 14, n); chip = abs(xs) < 1.95; D = lambda x: .95 * np.sqrt(np.clip(1 - (x / 1.95) ** 2, 0, 1)) * (1 + .12 * np.sin(x * 5)); yt = np.where((np.abs(xs) < 1.95) & (u > 0), -D(xs), 0.0) if True else 0
    xx = np.concatenate([np.linspace(-14, -2, 7), np.linspace(-1.95, 1.95, 25), np.linspace(2, 14, 7)]); yt = np.where(np.abs(xx) < 1.95, -D(xx) * (u > 0), 0.0); S.add(edyn("rk", strip(xx, yt, 0 * xx - 16, 1.2, "rockw") + floorstrip(xx, yt, -9, 1.2, "rockw")), flags=0, obj=2280)
    for sx in (-1, 1):
        y = 1.42 - .07 * cr + .02 * math.sin(t * 60) * (u < 0); S.add(Wd.B.disc, T(sx * 2.05, y + .02, .1) @ RZ(PI / 2) @ RY(-1.6 * lt) @ g3S(3.5), obj=2281); S.add(up_box("axle", 1.5, .55, .55, "gray"), T(sx * 2.05, y, .1), obj=2282); S.add(up_box("hsg", .36, 2.7, 1.3, "wh1"), T(sx * 2.85, y + 1.0, .1), obj=2283); S.add(up_box("hsg", .36, 2.7, 1.3, "wh1"), T(sx * 1.25, y + 1.0, .1), obj=2283); S.add(up_box("hst", 2.6, 6.0, 2.0, "wh2"), T(sx * 2.05, y + 5.2, .1), obj=2284); arrow(S, "pr%d" % sx, [(sx * 2.05, 7.2 + .22 * math.sin(t * 14), 1.7), (sx * 2.05, 4.9 + .22 * math.sin(t * 14), 1.7)], .22, "arrowr", 1, 2.1)
    for i, (a0, l) in enumerate([(-.62, 2.0), (-.95, 1.35), (-1.5, 1.7), (-2.1, 1.35)]):
        for sx in (-1, 1): g = cr * l * 1.05; P = [(sx * (2.05 - math.cos(a0) * r - .06 * math.sin(r * 6 + i)), math.sin(a0) * r * (1 if i else .74), 1.24) for r in np.linspace(.05, max(.1, g), 8)]; u < 0 and S.add(dyn("cc%d%d" % (i, sx), sweep(P, np.linspace(.075, .02, 8), 6).mt("black")), flags=1, obj=2285)
    if not hasattr(Wd, "chip"): X_ = np.linspace(-1.9, 1.9, 13); Wd.chip = up(hull([(x, 0, z) for x in X_ for z in (-1.4, 1.15)] + [(x, -float(D(np.array([x]))[0]), z) for x in X_ for z in (-1.4, 1.15)]).mt("rock"), 25)
    if u > 0:
        p = V3(.5 * u, 15.0 * u - 3.0 * u * u, 1.2 + 1.6 * u); S.add(Wd.chip, T(*p) @ RX(-u * 6) @ RZ(u * 2.6), obj=2286); clods(S, u, (0, -.3, 1.2), 18, 7, (0, 1, .7), .7, 12, .22, 4, 1.0, meshes=Wd.B.rocks); puffs(S, (0, -.2, 1.3), u, 12, .36, 2.4, .6, .7, "dustg", 7, (0, 1, .6)); stars(S, (0, .4, 1.6), u, 9, 2.4, .26, .5, 8)
    um = u - .66
    if um > 0: g = outc(um / .24); mole(S, T(0, -3.25 + 1.95 * g + .10 * bump(um, .24, .16), .25) @ RY(.12 * math.sin(t * 5)) @ g3S(1.12), t, look=(.10 * math.sin(t * 6), -.30), wave=0.0); clods(S, um, (0, -.75, .9), 12, 3.6, (0, 1, .7), .9, 9, .15, 12, .8, meshes=Wd.B.rocks)
    e, a, f = cam(lt, [(0, (1.7, 3.4, 13.5), (0, 1.3, 0), 41), (p_, (1.0, 2.9, 11.2), (0, 1.05, 0), 40), (1.8, (.6, 3.3, 12.0), (0, 1.5, 0), 41)]); e, a = shake(e, a, lt, p_, .30, .45); return dict(e=e, a=a, f=f, kw=dict(sh=8, sc=(0, 1.5, 0)))
F1 = [("0a", s0a), ("0b", s0b), ("1a", s1a), ("1b", s1b), ("1c", s1c), ("1d", s1d), ("2a", s2a), ("2b", s2b), ("3a", s3a), ("3b", s3b), ("3c", s3c), ("4a", s4a), ("4b", s4b), ("4c", s4c), ("5a", s5a), ("5b", s5b), ("5c", s5c), ("5d", s5d), ("5e", s5e)]
