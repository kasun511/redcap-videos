# sc2.py : lines 9 to 16 : phone, belt, report, fine
from sc1 import *
SC2 = {"9a": w(9, "now") - .12, "9b": w(9, "but") - .10, "9c": w(9, "the", 2) - .10, "9d": w(9, "you", 2) - .12, "10a": w(10, "then") - .12, "10b": w(10, "it") - .10, "11a": w(11, "the") - .12, "11b": w(11, "a", 2) - .10, "11c": w(11, "so") - .10, "12a": w(12, "now") - .12, "12b": w(12, "adds") - .10, "12c": w(12, "and", 2) - .10, "13a": w(13, "but") - .12, "13b": w(13, "so") - .10, "14a": w(14, "and") - .12, "14b": w(14, "yes") - .10,
    "15a": w(15, "for") - .12, "15b": w(15, "twelve") - .12, "15c": w(15, "and") - .10, "16a": w(16, "so") - .12, "16b": w(16, "phone") - .12, "16c": w(16, "and") - .10}
SC.update(SC2)
def s9a(S, t, lt):  # he looks at the black window and sees nothing
    k = w(9, "dark") - t0("9a"); road(S, t, 0, pal=MIN); car(S, T(0, 0, 0), 0, roll=0, gl=10, inside=False, bob=0); lk = .22 * math.sin(max(0, lt - k) * 4); B = T(-.1, 0, 3.55) @ RY(PI - .35 if lt > .1 else PI - .6) @ g3S(1.0); Wd.off.draw(S, M=T(.4 + .3 * math.sin(lt * 1.6), 0, 3.5) @ RY(PI - .62), t=t, mood="worried", hands=[(.42, 3.55, .72), (-.42, 3.55, .72)], lean=.10, look=(lk, .0))
    for i in range(3): g = pop(lt, k + .25 * i, .25); g > .02 and g3 and S.add(up_q(), T(-2.6 + 2.5 * i, 6.3 + .25 * math.sin(t * 3 + i) + (.5 if i == 1 else 0), 2.0) @ RY(.05) @ RZ(.18 * (1 - i)) @ g3S(.9 * g), obj=2700 + i)
    e, a, f = cam(lt, [(0, (3.8, 4.4, 17.5), (.1, 3.6, 0), 38), (2.6, (1.6, 4.1, 15.0), (.0, 3.8, 0), 38)]); return R_(e, a, f, sc=(0, 3, 2), sh=10)
def up_q():  # a round question mark
    if not hasattr(Wd, "qm"): Wd.qm = up(sweep([(.55 * math.cos(a) * -1, .45 + .55 * math.sin(a), 0) for a in np.linspace(-.1, PI + .5, 14)] + [(.08, -.28, 0), (0, -.62, 0)], .17, 12).mt("yellow") + ball(.21, 14, 9).t(0, -1.10, 0).mt("yellow"), 50)
    return Wd.qm
def s9b(S, t, lt):  # infrared goes in
    k = w(9, "infrared") - t0("9b"); u = outc((lt - k + .05) / .4); g = 10 - 9.0 * sm(lt, k + .25, k + .75); x = 5 * lt; road(S, t, x, pal=lambda xx, s: s > 0 and xx < x); car(S, T(x, 0, 0), t, roll=x, gl=g, driver=PH("happy", .55, (-.12, .22)), goat=True); held(S, 1, RY(PI / 2) @ RX(-.25), .95); _, ml = tower(S, T(x + 7.6, 0, 6.6) @ RY(-PI / 2 - .75 + .45), t, look=(-.06, -.17), iris="irisp" if lt > k - .1 else "iris", lid=.1, tilt=.10)
    if u > .03: tg = V3(x + .4, 3.2, 0); beam(S, tuple(ml), tuple(lerp(V3(*ml), tg, u)), .18, .18 + 1.6 * u, "irc2"); [S.add(up_c("iw", .07, 1, "irb"), frame_to(lerp(V3(*ml), tg, v) - V3(0, 0, .3 + v), lerp(V3(*ml), tg, v) + V3(0, 0, .3 + v)) @ g3S(1, .6 + 2 * v, 1), flags=1, obj=2411) for v in [((t * 1.5 + i / 4) % 1) * u for i in range(4)]]
    e, a, f = cam(lt, [(0, (x + 20.5, 7.4, -13.5), (x + 3.6, 4.6, 2.6), 43), (3.0, (x + 19.5, 7.0, -13.0), (x + 3.4, 4.5, 2.5), 42)]); return R_(e, a, f, sc=(x + 4, 3, 2), sh=14)
def s9c(S, t, lt):  # click: the camera's picture
    k = .12; M = T(0, 0, 0); road(S, t, 0, pal=lambda x, s: s < 0 or x > 8); Tm = T(0, 0, 10.6) @ RY(-PI / 2); tower(S, Tm, t, look=(.0, -.12), iris="irisp", lid=.0, sq=1 + .05 * bump(lt, k, .3)); g = outc((lt - k) / .28); g > .03 and photo(S, "phone", Tm @ T(0, lerp(6.1, 3.9, g), lerp(1.3, 3.3, g)) @ RX(-.05) @ RZ(.07 * math.sin(t * 3)) @ g3S(.98 * g))
    e, a, f = cam(lt, [(0, (-19.0, 7.0, 9.0), (0, 6.0, 10.6), 37), (1.2, (-17.0, 6.6, 10.0), (0, 5.8, 10.6), 36)]); return R_(e, a, f, dict(flash=.8 * math.exp(-max(0, lt - k) * 11) * (lt > k)), sc=(0, 4, 9), sh=10)
def s9d(S, t, lt):  # he sees nothing
    x = 9 * lt; road(S, t, x); car(S, T(x, 0, 0), t, roll=x, gl=0, driver=PH("joy", .5, (.0, .14)), goat=.75); held(S, 1, RY(PI / 2) @ RX(-.2), .95); e, a, f = cam(lt, [(0, (x + 6.6, 4.2, -2.6), (x - .9, 3.15, -.5), 32), (1.2, (x + 5.8, 4.0, -1.8), (x - .9, 3.2, -.5), 32)]); return R_(e, a, f, sc=(x, 3, 0), sh=8)
# 10, 13 : the room with the computer
RM = dict(L=(-.35, .75, .75), sh=12, sc=(0, 5, 0), s0=(.16, .20, .32), s1=(.24, .29, .42), sky=(.62, .66, .82), gnd=(.44, .42, .50))
def room(S, t): S.add(L["room"], np.eye(4), flags=1, obj=2710)
def monitor(S, n, t, M, scan=None, box_=None, bm="trk"):
    photo_boot(); S.add(L["mon"], M, obj=2711); S.add(L["ph_" + n], M @ T(0, 0, .32) @ g3S(1.58), obj=2712, flags=1)
    if scan is not None: S.add(up_box("sl", 6.6, .10, .06, "trk"), M @ T(0, 3.2 - 6.4 * scan, .42), flags=1, obj=2713); S.add(up_box("sg", 6.6, .9, .04, "scg"), M @ T(0, 3.2 - 6.4 * scan + .5, .40), flags=3, obj=2714)
    if box_: (cx, cy, hw, hh, g) = box_; g > .02 and S.add(dyn("mb", sum([sweep([(sx * hw * g_, sy * (hh * g_ - .55), 0), (sx * hw * g_, sy * hh * g_, 0), (sx * (hw * g_ - .55), sy * hh * g_, 0)], .075, 8) for g_ in (1.5 - .5 * g,) for sx in (-1, 1) for sy in (-1, 1)], 0).mt(bm), 50), M @ T(cx, cy, .48), flags=1, obj=2715)
def s10a(S, t, lt):
    room(S, t); k = w(10, "checks") - t0("10a"); M = T(0, 6.6, -3.5); monitor(S, "phone", t, M, scan=(lt * .75) % 1 if lt < k + .35 else None, box_=(.55, .35, .85, 1.05, pop(lt, k + .30, .25)), bm="trkr"); S.add(L["desk"], T(0, -1.2, .5) @ g3S(1), obj=2716); [S.add(up_box("srv", 2.4, 9, 2.0, "blk"), T(s * 6.2, 4.5, -5), obj=2717) for s in (-1, 1)]; [S.add(Wd.sph[1], T(s * 6.2 - .8 + .4 * (i % 5), 1.2 + .8 * (i // 5), -3.95) @ g3S(.09), mat="tick" if (i * 7 + int(t * 6)) % 5 else "lineg", flags=1, obj=2718) for s in (-1, 1) for i in range(45)]
    e, a, f = cam(lt, [(0, (3.0, 6.2, 15.5), (0, 6.0, -3.5), 36), (2.0, (-1.5, 6.6, 12.0), (0, 6.3, -3.5), 36)]); return R_(e, a, f, **RM)
def s10b(S, t, lt):  # the wall of examples
    room(S, t); ks = w(10, "hand") - t0("10b"); it = [("phone", 1), ("banana", 0), ("text", 1), ("belt", 0), ("text", 1), ("phone", 1), ("banana", 0), ("phone", 1), ("belt", 0), ("text", 1), ("phone", 1), ("banana", 0)]; dy = -.55 * lt
    for i, (n, ok) in enumerate(it):
        c, r_ = i % 3, i // 3; M = T((c - 1) * 3.45, 11.6 - 3.5 * r_ + dy, -4.5) @ RZ(.02 * (-1) ** i) @ g3S(.70); photo(S, n, M, o=2500 + 2 * i); g = pop(lt, .15 + .11 * i, .22); g > .02 and S.add(L["tick" if ok else "cross"], M @ T(1.45, -1.45, .55) @ g3S(1.55 * g), flags=1, obj=2560 + i)
    v = sm(lt, ks - .5, ks + .1); rcs(S, 1.55, .5, 4.2, -.5, .95, t=t, mood="wow", look=(-.35, -.25), hands=[(.62, 1.9, .5), (-.6, 3.4, .7)]); p = Wd.R.hp[1]; S.add(L["banana"], T(p[0], p[1] + .2, p[2] + .1) @ RZ(.4) @ g3S(1.15), obj=6951)
    e, a, f = cam(lt, [(0, (-2.5, 7.0, 17.0), (.1, 6.0, -4), 38), (3.4, (1.2, 6.0, 14.6), (.1, 5.4, -4), 39)]); return R_(e, a, f, **RM)
# 11 ---------------------------------------------------------------- the belt
def s11a(S, t, lt):
    k = w(11, "line") - t0("11a"); x = 6 * lt; road(S, t, x); on = lt > k - .05; car(S, T(x, 0, 0), t, roll=x, gl=0, driver=dict(hands=[(.52, 1.75, .95), (-.52, 1.75, .95)], mood="happy"), goat=.55, beltm="beltg" if on else "beltm"); on and lt - k < .5 and stars(S, (x + .1, 3.2, -.7), lt - k + .05, 7, 1.0, .16, .4, 4); u = lin(lt, .3, k)
    if 0 < u < 1: S.add(up_box("scanb", .10, .10, 3.3, "irb"), T(x + 1.62 - (1.9 - 1.9 * u) * .5, 4.1 - 1.9 * u, 0), flags=1, obj=2430)
    e, a, f = cam(lt, [(0, (x + 9.4, 5.2, 1.6), (x - .6, 3.0, -.3), 34), (3.0, (x + 6.2, 5.5, -1.5), (x - .8, 3.05, -.6), 32)]); return R_(e, a, f, sc=(x, 3, 0), sh=8)
BLK = dict(tint=(.30, .24, .20))
def s11b(S, t, lt):  # black on black
    x = 6 * lt; road(S, t, x); k = w(11, "hard") - t0("11b"); car(S, T(x, 0, 0), t, roll=x, gl=0, driver=dict(hands=[(.52, 1.75, .95), (-.52, 1.75, .95)], mood="smug" if lt < k else "calm", blk=1), goat=.6, beltm="beltm"); M = T(x + .55, 6.4, -.5); g = pop(lt, k - .35, .25); g > .02 and S.add(up_q(), T(x + 1.3, 4.95, .75) @ RY(PI / 2 + .1) @ RZ(.1 * math.sin(t * 6)) @ g3S(.62 * g), obj=2700)
    e, a, f = cam(lt, [(0, (x + 6.6, 5.6, -1.9), (x - .8, 3.15, -.55), 32), (2.2, (x + 5.9, 5.7, -.6), (x - .8, 3.2, -.55), 32)]); return R_(e, a, f, sc=(x, 3, 0), sh=8)
def s11c(S, t, lt):  # three angles
    k = w(11, "three") - t0("11c"); road(S, t, 0); car(S, T(0, 0, 0), t, roll=lt * 5, gl=0, driver=dict(WHEEL, mood="wow", look=(.25 * math.sin(lt * 6), -.1), blk=1), goat=True, beltm="beltg" if lt > k + .75 else "beltm", bob=.4); tg = V3(-.6, 3.1, -.7)
    for i, (az, h) in enumerate(((.46, 4.6), (0.02, 6.3), (-.46, 4.6))):
        c = V3(5.6 * math.cos(az) - .6, h, 5.6 * math.sin(az) - .4); g = pop(lt, k - .25 + .22 * i, .25)
        if g > .02: S.add(L["camb"], frame_cam(c, tg - c) @ g3S(.85 * g), obj=2720 + i); g > .8 and beam(S, tuple(c + unit(tg - c) * .9), tuple(tg), .12, .60, "irc", "b3%d" % i, 2724 + i)
    e, a, f = cam(lt, [(0, (16.5, 7.4, -8.0), (1.2, 4.0, -.3), 38), (2.0, (18.5, 8.8, -4.0), (1.2, 4.1, -.3), 36)]); return R_(e, a, f, sc=(1, 3, 0), sh=10)
# 12 ---------------------------------------------------------------- the report
def s12a(S, t, lt):  # the plate
    k = w(12, "number") - t0("12a"); x = 4 * lt; road(S, t, x); car(S, T(x, 0, 0), t, roll=x, gl=3, driver=WHEEL, goat=True, bob=.5); g = pop(lt, k - .3, .25); u = lin(lt, .25, k + .2); 0 < u < 1 and (S.add(up_box("sp", .05, .62, .07, "trk"), T(x + 4.26, 1.02, 1.0 - 2.0 * u), flags=1, obj=2730)); boxl(S, T(x + 4.2, 1.02, 0), (.12, .34 * (1.5 - .5 * g), .98 * (1.5 - .5 * g)), "trk", .035, "bp", 2731) if g > .02 else None
    e, a, f = cam(lt, [(0, (x + 14.0, 4.4, -4.0), (x + 2.0, 2.2, 0), 36), (2.4, (x + 11.4, 2.4, -1.0), (x + 3.0, 1.65, 0), 28)]); return R_(e, a, f, sc=(x, 3, 0), sh=9)
def s12b(S, t, lt):  # time and place
    ka, kb = w(12, "time") - t0("12b"), w(12, "place") - t0("12b"); road(S, t, 0, pal=lambda x, s: s < 0 or x > 8); Tm = T(0, 0, 10.6) @ RY(-PI / 2); tower(S, Tm, t, look=(0, -.18), lid=.1); F_ = Tm @ T(0, 4.1, 3.4) @ RZ(.03 * math.sin(t * 3)) @ g3S(1.12); S.add(L["folder"], F_, obj=2740); photo_boot(); S.add(L["ph_phone"], F_ @ T(-.55, .60, .20) @ g3S(.36), obj=2741, flags=1); S.add(L["platef"], F_ @ T(.0, -1.25, .22) @ g3S(1.25), obj=2742)
    a_ = back(lin(lt, ka - .30, ka)) if lt > ka - .3 else 0; b_ = back(lin(lt, kb - .30, kb)) if lt > kb - .3 else 0; a_ > .02 and (S.add(L["watch"], F_ @ T(.85, .95 + 2.5 * (1 - min(1, a_)), .32) @ g3S(.50 * a_), obj=2743), S.add(L["hand_"], F_ @ T(.85, .95, .32) @ RZ(-t * 2) @ g3S(.50 * a_), obj=2744)); b_ > .02 and S.add(L["pin"], F_ @ T(.85, -.35 + 2.5 * (1 - min(1, b_)), .55) @ g3S(.62 * b_), obj=2745)
    for k in (ka, kb): lt > k and stars(S, tuple(pt(F_, (.85, .9 if k == ka else -.3, .6))), lt - k, 6, 1.1, .20, .4, 7)
    e, a, f = cam(lt, [(0, (-15.0, 6.6, 8.4), (0, 5.1, 10.6), 37), (1.7, (-13.4, 6.0, 11.2), (0, 5.0, 10.6), 37)]); return R_(e, a, f, sc=(0, 4, 9), sh=9)
def s12c(S, t, lt):  # off it goes
    k = w(12, "sends") - t0("12c"); road(S, t, 30, pal=lambda x, s: s < 0 or x > 12); S.add(L["hq"], T(42, -.1, 24) @ RY(-PI / 2 - .5) @ g3S(1.35), obj=2750); hq = V3(41, 17, 22); M = T(0, 0, TZ) @ RY(PI / 2 + .3); tower(S, M, t, look=(0, .12), sq=1 + .08 * bump(lt, k - .15, .3)); u = lin(lt, k, k + 1.35); p0 = V3(1.2, 9.6, 11.2); p = lerp(p0, hq, u) + V3(0, 9 * u * (1 - u) * 1.3, 0); S.add(L["folder"], T(*p) @ RY(-PI / 2 - .35) @ RZ(.3 * math.sin(t * 9)) @ g3S(lerp(.55, 1.0, u)), obj=2740)
    if u > .06: P = [tuple(lerp(p0, hq, v) + V3(0, 11.7 * v * (1 - v), 0)) for v in np.linspace(0, u, 14)]; S.add(dyn("trl", sweep(P, np.linspace(.03, .16, 14), 8).mt("lasb"), 50), flags=1, obj=2751)
    lt > k + 1.35 and stars(S, tuple(hq), lt - k - 1.35, 10, 5, .8, .5, 3)
    for i, z in enumerate((21, 27)): S.add(L["bluel"], T(35, 13.2, z - 1) @ g3S(1.0), obj=2752 + i, mat="iris" if int(t * 6 + i) % 2 else "irisr", flags=1)
    e, a, f = cam(lt, [(0, (-13.5, 7.2, 3.0), (7, 9.0, 14.5), 47), (2.6, (-10.5, 9.0, 1.5), (18, 9.6, 17.5), 45)]); return R_(e, a, f, sc=(6, 4, 12), sh=20)
# 13 ---------------------------------------------------------------- the officer
def s13a(S, t, lt):  # that is a banana
    room(S, t); k = w(13, "wrong") - t0("13a"); M = T(0, 6.6, -3.5) @ RZ(.02 * math.sin(max(0, lt - k) * 30) * math.exp(-max(0, lt - k) * 5)); monitor(S, "banana", t, M, box_=(.55, .42, .85, 1.05, pop(lt, .12, .25)), bm="trkr"); g = pop(lt, k - .10, .25); g > .02 and S.add(L["cross"], M @ T(-1.0, -1.35, .7) @ g3S(1.9 * g), flags=1, obj=2760); S.add(L["desk"], T(0, -1.2, .5), obj=2716)
    e, a, f = cam(lt, [(0, (-2.6, 7.0, 13.0), (.2, 6.6, -3.5), 35), (1.8, (.8, 6.8, 9.0), (.35, 6.7, -3.5), 34)]); return R_(e, a, f, **RM)
def s13b(S, t, lt):  # a person decides
    room(S, t); k = w(13, "videos") - t0("13b"); kf = w(13, "fine") - t0("13b"); tw = int(max(0, lt) / 1.1) % 2; M = T(2.2, 8.0, -4.2) @ RY(-.30); monitor(S, "text" if tw == 0 else "phone", t, M @ g3S(.86), box_=((.75, -.45, .9, .95) if tw == 0 else (.55, .35, .85, 1.05)) + (1.0,)); S.add(L["desk"], T(0, 0, 2.2), obj=2716); pr = bump(lt, kf - .12, .30); S.add(L["btn"], T(-.1, 2.68, 3.1), obj=2761); S.add(L["btng"], T(-.1, 2.74 - .14 * pr, 3.1), obj=2762); S.add(L["btn"], T(-1.95, 2.68, 3.1), obj=2763); S.add(L["btnr"], T(-1.95, 2.74, 3.1), obj=2764)
    up_ = 1 - sm(lt, kf - .35, kf - .02) + sm(lt, kf + .2, kf + .5); O_ = T(-1.3, .85, -.2) @ RY(.22); hd = pt(np.linalg.inv(O_), (-.1, 3.10 + .35 * up_ - .10 * pr, 3.0)); Wd.off.draw(S, M=O_, t=t, mood="calm", look=(.42 * (up_ > .5), -.18 if up_ > .5 else .25), hands=[(cl(hd[0], .2, 1.2), hd[1], min(1.25, hd[2])), (-.72, 2.0, .9)], lean=.10 + .12 * (1 - up_)); lt > kf and stars(S, (-.1, 3.4, 3.1), lt - kf, 8, 1.4, .22, .45, 2)
    e, a, f = cam(lt, [(0, (4.0, 7.2, 17.5), (.95, 5.4, -.5), 40), (3.6, (1.4, 6.6, 15.5), (.75, 5.1, -.5), 40)]); return R_(e, a, f, **{**RM, "sc": (0, 4, 1)})
# 14 ---------------------------------------------------------------- ding
def s14a(S, t, lt):
    k = w(14, "ding") - t0("14a"); v = lt - k; road(S, t, 0, pal=MIN); wob = .10 * math.sin(v * 45) * math.exp(-max(0, v) * 3.5) * (v > 0); M = T(0, 4.3 + .12 * math.sin(t * 2), 4) @ RY(.10 * math.sin(t * 1.3)) @ RZ(wob) @ g3S(1.42); S.add(L["phoneb"], M, obj=2770); g = back(lin(v, -.05, .28)) if v > -.05 else 0; g > .02 and S.add(L["msg"], M @ T(0, 0, .22) @ g3S(min(1.02, g)), flags=1, obj=2771); v > 0 and [S.add(dyn("rg%d" % i, torus(1.0, .06, 40, 8).rx(PI / 2).mt("lineg"), 50), M @ T(0, 0, -.2) @ g3S(1.6 + 2.2 * ((v * 1.4 + i * .5) % 1)), flags=1, obj=2772 + i) for i in range(2) if v < 1.4]
    e, a, f = cam(lt, [(0, (3.0, 4.8, 18.5), (0, 4.6, 4), 36), (2.4, (-1.2, 4.6, 15.5), (0, 4.55, 4), 36)]); return R_(e, a, f, sc=(0, 3, 3), sh=9)
def s14b(S, t, lt):  # that phone
    road(S, t, 0, pal=lambda x, s: s < 0 or x > 10); k = w(14, "that") - t0("14b"); tower(S, T(4.2, 0, 9.6) @ RY(-PI / 2 - .05), t, look=(.12, -.16), lid=.30, tilt=.22 + .05 * math.sin(t * 2)); R = rcs(S, -1.6, .1, 9.9, -PI / 2 + .10, 1.12, t=t, mood="scared" if lt > k - .1 else "worried", look=(-.25, .22 if lt < k + .1 else -.02), hands=[(.60, 1.9, .45), (-.46, 2.62, .98)], sweat=1.0); p = Wd.R.hp[1]; S.add(L["phone"], T(p[0], p[1] + .30, p[2]) @ RY(-PI / 2 + .75) @ RZ(.05 * math.sin(t * 40)) @ g3S(1.35), obj=6950)
    e, a, f = cam(lt, [(0, (-15.0, 5.0, 11.8), (0, 4.9, 9.8), 37), (1.6, (-12.0, 4.7, 12.4), (0, 4.9, 9.8), 37)]); return R_(e, a, f, sc=(0, 4, 9), sh=9)
# 15 ---------------------------------------------------------------- the price
def s15a(S, t, lt):  # 1,000 dirhams
    road(S, t, 0, pal=MIN); k = w(15, "thousand") - t0("15a"); car(S, T(-1.2, 0, 0), 0, roll=0, gl=3, bob=0); rcs(S, .4, 0, 4.6, .12, 1.12, t=t, mood="worried", look=(-.1, -.3), hands=[(.70, 3.15, .55), (-.70, 3.15, .55)], sweat=.7); q = random.Random(4)
    for i in range(12): u = lt - (k - .45) - .06 * i; u > 0 and S.add(L["note"], T(.4 + (1.2 + .8 * u) * math.sin(i * 2.4) * outc(u * 1.4), 4.8 + 3.2 * u + .3 * math.sin(i), 4.8 + .9 * math.cos(i * 2.4) * outc(u * 1.4)) @ RY(q.uniform(-.7, .7)) @ RZ(q.uniform(-.8, .8) + math.sin(t * 5 + i) * .3) @ g3S(.85), obj=2780 + i)
    e, a, f = cam(lt, [(0, (3.4, 4.6, 20.0), (.2, 4.6, 3), 38), (2.4, (1.4, 4.8, 17.6), (.3, 4.9, 3), 38)]); return R_(e, a, f, dict(lab=[lab("1,000 dirhams", (540, 560), 116, a=cl((lt - k + .05) / .12))]) if lt > k - .05 else None, sc=(0, 3, 3), sh=11)
def s15b(S, t, lt):  # twelve black points
    road(S, t, 0, pal=MIN); car(S, T(-1.2, 0, 0), 0, roll=0, gl=3, bob=0); n = 0
    for i in range(12):
        u = (lt - .05 - .075 * i) / .42; c, r_ = i % 4, i // 4
        if u > 0: n += 1; S.add(L["bpt"], T(-1.25 + .84 * c, .36 + .70 * r_ + 6.5 * bounce(u), 6.4 - .1 * r_) @ g3S(.84), obj=2790 + i)
    rcs(S, .1, 0, 4.2, .05, 1.12, t=t, mood="scared", look=(0, .18), hands=[(.62, 3.3, .60), (-.62, 3.3, .60)], sweat=1.0); e, a, f = cam(lt, [(0, (-2.4, 4.4, 18.5), (.1, 3.5, 4), 37), (1.4, (-.6, 4.0, 16.6), (.1, 3.4, 4), 37)]); e, a = shake(e, a, lt, .5, .05, .5); return R_(e, a, f, None, sc=(0, 3, 4), sh=10)
def s15c(S, t, lt):  # and up goes the car
    road(S, t, 0, pal=MIN); k = w(15, "car") - t0("15c"); y = 5.2 * inc(min(1, max(0, lt - .25) / 1.7)) + .5 * max(0, lt - .1); M = T(-.4, y, 0) @ RZ(.05 * math.sin(t * 3)) @ RY(.12 * math.sin(t * 2)); car(S, M, 0, roll=0, gl=1, goat=True, bob=0); [S.add(L["sling"], M @ T(x, .62, 0), obj=2800) for x in (-1.6, 1.6)]; hk = pt(M, (0, 7.2, 0)); [S.add(dyn("rp%d%d" % (x > 0, z > 0), sweep([tuple(pt(M, (x, .7, z * 2.0))), tuple(hk)], .06, 8).mt("orange")), obj=2801) for x in (-1.6, 1.6) for z in (-1, 1)]; S.add(L["hook"], T(hk[0] - .3, hk[1] + .9, hk[2]) @ g3S(1.0), obj=2802); S.add(up_c("cab", .06, 1, "blk"), T(hk[0] - .3, hk[1] + 1.2, 0) @ g3S(1, 30, 1), obj=2803)
    rcs(S, 1.0, 0, 5.2, PI - .5 if lt < 1.0 else -.1, 1.12, t=t, mood="scared" if lt < 1.0 else "worried", look=(0, -.35 if lt < 1.0 else .1), hands=[(.66, 3.85, .4), (-.66, 3.85, .4)] if lt < 1.0 else [(.62, 1.7, .3), (-.62, 1.7, .3)]); kk = w(15, "thirty") - t0("15c")
    e, a, f = cam(lt, [(0, (4.6, 4.2, 25.0), (0, 4.2, 1), 38), (2.6, (2.0, 5.2, 26.0), (.1, 5.9, 1), 40)]); return R_(e, a, f, dict(lab=[lab("30 days", (540, 470), 150, a=cl((lt - kk) / .12))]) if lt > kk else None, sc=(0, 4, 3), sh=13)
# 16 ---------------------------------------------------------------- the best trick
def s16a(S, t, lt):  # belt on
    k = w(16, "belt") - t0("16a") + .14; road(S, t, 0); u = sm(lt, k - .55, k); car(S, T(0, 0, 0), 0, roll=0, gl=0, driver=dict(hands=[(.30, 2.05, 1.05), tuple(lerp(V3(-.62, 2.9, .30), V3(.42, 1.75, .62), u))], mood="calm" if lt < k else "joy", look=(-.2 * (1 - u), .1)), goat=.6, beltm="beltg" if lt > k else None, bob=0); g = lt > k
    if not g and lt > .15: h = np.linalg.inv(np.eye(4)) @ np.append(Wd.R.hp[1], 1); S.add(dyn("bs", sweep([(-1.45, 3.42, -1.22), tuple(lerp(V3(-1.45, 3.42, -1.22), h[:3], .5) + V3(.12, 0, 0)), tuple(h[:3])], .06, 8).mt("beltm"), 60), obj=6905)
    g and stars(S, (-.4, 2.6, -.4), lt - k, 9, 1.4, .22, .5, 3); e, a, f = cam(lt, [(0, (7.6, 4.8, -2.6), (-.7, 3.1, -.6), 33), (2.4, (6.4, 4.3, -1.0), (-.8, 3.05, -.6), 32)]); return R_(e, a, f, sh=8)
def s16b(S, t, lt):  # phone down
    road(S, t, 0); k = w(16, "down") - t0("16b"); u = sm(lt, .0, k + .15); car(S, T(0, 0, 0), 0, roll=0, gl=0, driver=dict(hands=[(.30, 2.05, 1.05), tuple(lerp(V3(-.62, 2.9, .5), V3(-1.05, 1.95, 1.15), u))], mood="happy", look=(-.3, .12)), goat=-.35, beltm="beltg", bob=0); p = Wd.R.hp[1]; S.add(L["phone"], T(p[0] + .1, p[1] + .12 * (1 - u) + .05, p[2]) @ RY(PI / 2) @ RX(-1.35 * u) @ g3S(.95), obj=6950); lt > k + .15 and stars(S, tuple(p), lt - k - .15, 7, 1.0, .18, .4, 6)
    e, a, f = cam(lt, [(0, (6.8, 5.0, 2.2), (-.5, 3.0, -.2), 35), (1.2, (6.2, 5.2, 1.2), (-.4, 2.9, -.2), 35)]); return R_(e, a, f, sh=8)
def s16c(S, t, lt):  # and stop on red; the tower is happy
    k = w(16, "red") - t0("16c"); xc = -26.5 + 9.6 * outc(lt / 1.15); road(S, t, -8, cross=0, pal=lambda x, s: s < 0 or x < -40); light(S, T(9.4, 0, 9.4) @ RY(-PI / 2), "r", t); car(S, T(xc, 0, 0), t, roll=xc, gl=0, driver=dict(WHEEL, mood="joy", look=(.35 * sm(lt, k, k + .4), -.12)) if lt < k + .3 else dict(hands=[(.30, 2.05, 1.05), (-.78, 3.2 + .12 * math.sin(t * 12), .5)], mood="joy", look=(.0, -.1)), goat=True, beltm="beltg", bob=.25 if lt > 1.1 else 1)
    M = T(-18.6, 0, 6.7) @ RY(PI / 2 + .20); tower(S, M, t, look=(.0, -.14), wink=.95 * bump(lt, k + .35, .45), sq=1 + .04 * math.sin(t * 6) * (lt > k), tilt=.16); e, a, f = cam(lt, [(0, (9.5, 4.4, 1.0), (-17, 4.4, 2.7), 41), (2.6, (8.6, 5.0, 1.6), (-17, 4.7, 2.6), 42)]); return R_(e, a, f, sc=(-16, 3, 3), sh=16)
F2 = [(k, globals()["s" + k]) for k in SC2]
