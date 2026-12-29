# sc2.py : lines 10 to 23 : how, the myths, inside, the mystery, the answer, the job
from sc1 import *
SC2 = {"10a": w(10, "so") - .10, "10b": w(10, "they", 2) - .08, "10c": w(10, "the", 4) - .08, "11a": w(11, "then") - .10, "11b": w(11, "wet") - .10, "12a": w(12, "and") - .10, "12b": w(12, "but") - .10, "13a": w(13, "now") - .12, "13b": w(13, "the", 2) - .08, "13c": w(13, "on") - .10, "14a": w(14, "a") - .12, "15a": w(15, "and") - .10, "15b": w(15, "a", 3) - .10,
    "16a": w(16, "okay") - .12, "16b": w(16, "you") - .10, "16c": w(16, "wow") - .10, "17a": w(17, "at") - .10, "17b": w(17, "its") - .10, "17c": w(17, "and") - .10, "18a": w(18, "robbers") - .10, "19a": w(19, "but") - .12, "19b": w(19, "in") - .10, "19c": w(19, "and") - .10, "20a": w(20, "nobody") - .10, "20b": w(20, "and") - .10, "21a": w(21, "so") - .12, "21b": w(21, "people") - .12, "22a": w(22, "and") - .12, "23a": w(23, "hello") - .10}
SC.update(SC2); WALK = lambda t, a=.5, f=9: [(.28, .22 * max(0, math.sin(t * f)), a * math.cos(t * f)), (-.28, .22 * max(0, -math.sin(t * f)), -a * math.cos(t * f))]
def s10a(S, t, lt):  # how do you move this
    desert(S, t); giza(S, -30, -130, 1.0, "pyrs" if False else "pyr"); q = .08 * math.sin(t * 14); S.add(L["block"], T(1.0, 1.65, -.6) @ g3S(1.32, 1.5, 1.3), obj=6300); goat(S, 1.0, -.6, t, -.25, 1.0, y=3.28, nod=.12 * math.sin(t * 4)); rc(S, -2.45, .5, .55, 1.0, t=t, mood="worried", look=(.1, -.05), hands=[(.42, 2.72, .82), (-.35, 1.8, .7)], tilt=.12)
    e, a, f = cam(lt, [(0, (0, 5.0, 18.5), (0, 4.3, 0), 42), (1.5, (.2, 4.6, 16.6), (0, 4.0, 0), 42)]); return R_(e, a, f)
def s10b(S, t, lt):  # copper saw and sand
    desert(S, t); giza(S, 34, -150, .9); x = .52 * math.sin(t * 7.5); S.add(L["blockg"], T(0, 1.05, 0) @ g3S(.72, .88, .9), obj=6300); S.add(L["saw"], T(x, 2.36, 0) @ g3S(.74, .8, 1), obj=6301); S.add(up_box("slot", 3.76, .10, .16, "void"), T(0, 2.10, 0), obj=6302, flags=1)
    for i, sx in enumerate((-1, 1)): hz = .95 - sx * x * -1 * -1; Wd.E[i].draw(S, M=T(sx * 3.3, 0, 0) @ RY(-sx * PI / 2), t=t, mood="grit", lean=.14 - .16 * sx * math.sin(t * 7.5), hands=[(.10, 2.15, .93 + sx * x * -1 * -1), (-.10, 2.65, .93 + sx * x)], look=(0, .10), feet=[(.35, 0, .45), (-.35, 0, -.45)])
    fk(S, Wd.E[2], 0, -2.3, 0, 1.0, y=1.0, t=t, mood="happy", hands=[(.42, 2.65, 1.05), (-.42, 2.65, 1.05)], look=(0, .32), lean=.15); S.add(L["jar"], T(0, 4.05, -1.15) @ RX(2.0) @ g3S(.85), obj=6305); pour(S, t, (0, 3.75, -.05), 2.4, .10, 26); S.add(up_box("std", 2.0, 1.0, 1.6, "wood"), T(0, .5, -2.3), obj=6306)
    e, a, f = cam(lt, [(0, (2.0, 5.6, 20.5), (0, 3.7, 0), 43), (2.8, (-.8, 5.0, 17.6), (0, 3.4, 0), 43)]); return R_(e, a, f)
def pour(S, t, p, y1, sp=.1, n=22, m="sandp", k=.10, v=6.0):
    R = random.Random(2); H_ = p[1] - y1
    for i in range(n): u = (t * v / max(H_, .4) * .5 + i / n) % 1; S.add(Wd.sph[0], T(p[0] + R.uniform(-sp, sp), p[1] - H_ * u * u, p[2] + R.uniform(-sp, sp) + .15 * u) @ g3S(k * R.uniform(.7, 1.3)), mat=m, flags=1, obj=6310)
def s10c(S, t, lt):  # close : the sand does the cutting
    desert(S, t, clouds=False); x = 1.0 * math.sin(t * 7.5); S.add(L["blockg"], T(0, -.2, 0) @ g3S(1.6, 1.6, 1.0), obj=6300); d = .22 * lt; S.add(up_box("slot2", 8.4, .9, .17, "void"), T(0, 1.75 - .45 - d * 0, .0), obj=6302, flags=1); S.add(L["saw"], T(x, 2.35 - d, 0) @ g3S(1.4, 1.25, 1.2), obj=6301); R = random.Random(5)
    for i in range(90): xx = R.uniform(-3.8, 3.8); s_ = .45 * math.sin(t * 7.5 + R.uniform(-.4, .4)); S.add(Wd.sph[0], T(xx + s_, 1.80 + .10 * abs(math.sin(t * 15 + i)), R.uniform(.10, .55) * (1 if i % 2 else -1)) @ RY(i + t * 6) @ g3S(R.uniform(.045, .115)), mat="sandp", flags=1, obj=6311)
    pour(S, t, (.2, 5.2, .15), 1.9, .20, 46, k=.09)
    e, a, f = cam(lt, [(0, (1.6, 4.2, 7.4), (0, 2.0, 0), 42), (1.6, (-.4, 3.6, 5.9), (0, 1.9, 0), 42)]); return R_(e, a, f, sh=9)
def s11a(S, t, lt):  # onto the sledge
    desert(S, t); giza(S, -24, -120, 1.0); h = bounce((lt - .15) / .6); S.add(L["sledge"], T(0, -.05 * (h < .05), 0) @ g3S(1.15), obj=6320); S.add(L["block"], T(-.1, .78 + 1.27 + 8 * h, 0) @ RZ(.12 * h) @ g3S(1.15), obj=6300); k = .15 + .3; [puffs(S, (x, .1, 1.8), lt - .45, 8, .5, 2.0, .5, .8, "sandp", int(x + 9)) for x in (-2, 2)]
    tribe(S, [(-2.2, -3.4, .3, 0), (2.4, -3.4, -.3, 1)], t, mood="wow" if lt < .6 else "joy", hands=[(1.2, 3.5, .3), (-1.2, 3.5, .3)] if lt < .6 else None, y=.8 * bump(t, t0("11a") + .45, .35)); goat(S, .2, -3.4, t, 0, .9, y=.8 * bump(t, t0("11a") + .48, .35))
    e, a, f = cam(lt, [(0, (2.6, 5.6, 20.5), (.2, 4.2, 0), 42), (1.6, (1.2, 5.0, 18.5), (.2, 3.7, 0), 42)]); e, a = shake(e, a, t, t0("11a") + .45, .30, .4); return R_(e, a, f)
def s11b(S, t, lt):  # wet sand : half of them can go and have tea
    k = w(11, "half") - t0("11b"); v = 1.7; x = v * lt; desert(S, t); giza(S, 8, -130, 1.0); S.add(L["sledge"], T(x - 3.6, 0, 0), obj=6320); S.add(L["block"], T(x - 3.8, 1.85, 0), obj=6300); u = clamp(lt - k + .1); q = dict(t=t, mood="grit", lean=.38, feet=WALK(t, .55, 8), hands=[(.45, 2.05, .75), (-.25, 1.95, 1.15)], look=(0, -.1))
    sp = up_box("wet", 9.5, .06, 3.4, "sandw"); S.add(sp, T(x + 3.2, .0, 0), obj=605, flags=1)
    for i in range(3): Wd.E[i % 2].draw(S, M=T(x + 4.0 + 2.05 * i, 0, -1.3) @ RY(PI / 2), **q)
    rope(S, "rp1", [(x - .1, .8, 0), (x + 2, 1.55, -.8), (x + 9.6, 2.0, -1.05)], .075)
    # the other half
    if u <= 0: [Wd.E[(i + 1) % 2].draw(S, M=T(x + 4.6 + 2.05 * i, 0, 1.0) @ RY(PI / 2), **q) for i in range(3)]; rope(S, "rp2", [(x - .1, .8, 0), (x + 2, 1.55, .8), (x + 9.8, 2.0, 1.25)], .075)
    else:
        z = 1.0 + 1.7 * outc(u / .6); x2 = v * k; [fk(S, Wd.E[2], x2 + 4.6 + 2.05 * i, z, .1, t=t, y=.9 * bump(u, 0, .4), mood="joy", hands=[(.40, 2.35, .85), (-.6, 1.6, .4)], crouch=.55 * sm(u, .35, .6), feet=[(.35, .0, 1.0), (-.35, .0, 1.0)]) for i in range(3)]; [prop(S, "mug", (x2 + 4.6 + 2.05 * i + .45, 1.75 + .9 * bump(u, 0, .4) , z + .95), k=1.2, o=6980 + i) for i in range(3)]
    fk(S, Wd.E[3], x + .1, .0, PI / 2, .9, y=1.05, t=t, mood="calm", hands=[(.25, 1.9, 1.25), (-.25, 1.9, 1.25)], look=(0, .35), lean=.2); S.add(L["jar"], T(x + 1.15, 2.95, 0) @ RZ(-1.9) @ T(0, -.6, 0) @ g3S(.95), obj=6305); R = random.Random(2)
    for i in range(30): uu = (t * 1.6 + i / 30) % 1; S.add(Wd.drop, T(x + 1.75 + 1.1 * uu + R.uniform(-.1, .1), 2.75 - 2.7 * uu * uu, R.uniform(-.2, .2) * (1 + 2 * uu)) @ g3S(1.0), mat="waterb", flags=1, obj=6312)
    e, a, f = cam(lt, [(0, (x + 2.0, 6.6, 23.5), (x + 1.8, 4.2, 0), 43), (k, (x + 3.0, 6.0, 21), (x + 2.6, 3.8, 0), 43), (3.0, (x2 + 4.2 if u > 0 else x + 3, 5.8, 19.5), (x2 + 3.9 if u > 0 else x + 3, 3.5, -1), 43)]) if False else cam(lt, [(0, (2.2, 6.6, 22.5), (2.0, 4.2, 0), 43), (k, (2.2 + v * k, 6.0, 20.5), (2.0 + v * k, 3.8, 0), 43), (2.95, (6.4 + v * k, 5.8, 19.5), (6.3 + v * k, 3.4, 0), 43)]); return R_(e, a, f, sh=22, sc=(4 + x, 3, 0))
def s12a(S, t, lt):  # up the ramp
    z = -70; desert(S, t); S.add(L["pyrs"][2], T(0, 0, z), flags=1, obj=620); S.add(L["rampS"], T(0, 0, z), flags=1, obj=621); sl = 30.0 / 91.0; sl = (HT / NC * 14) / (118 - BASE * (1 - 14 / NC) / 2); an = math.atan(sl); u = .18 + .045 * lt
    def at(zz, x=0): return T(x, (48 - zz) * sl + .02, zz)                     # the ramp goes from z = 48 (floor) back to the wall
    zc = 36 - 2.6 * lt; M = at(zc) @ RX(an) @ RY(PI / 2); S.add(L["sledge"], M, obj=6320); S.add(L["block"], M @ T(0, 1.85, 0), obj=6300); q = dict(t=t, mood="grit", lean=.42, feet=WALK(t, .5, 8), hands=[(.45, 2.05, .75), (-.25, 1.95, 1.15)])
    for i in range(4): [Wd.E[(i + (sx > 0)) % 3].draw(S, M=at(zc - 6.0 - 2.5 * i, sx * 1.2) @ RY(PI) @ g3S(.95), **q) for sx in (-1, 1)]
    rope(S, "rp3", [tuple(pt(at(zc - 3.4), (0, .9, 0))), tuple(pt(at(zc - 8), (0, 1.9, 0))), tuple(pt(at(zc - 14), (0, 2.0, 0)))], .08); [Wd.E[3].draw(S, M=at(zc + 4.2, sx * .9) @ RY(PI) @ g3S(.95), t=t, mood="calm", lean=.45, feet=WALK(t, .5, 8), hands=[(.4, 2.1, 1.25), (-.4, 2.1, 1.25)]) for sx in (-1, 1)]; rc(S, 3.55, zc + 4.5, PI - .5, .95, y=pt(at(zc + 4.5), (0, 0, 0))[1], t=t, mood="happy", look=(.3, -.1)) if False else None
    e, a, f = cam(lt, [(0, (10, 14, 58), (0, 10, 18), 46), (2.4, (15, 21, 62), (0, 14, 6), 48)]); return R_(e, a, f, sh=60, sc=(0, 10, 10))
def s12b(S, t, lt):  # which kind ? the same pyramid, three different ramps, one after the other
    desert(S, t); k = w(12, "nobody") - t0("12b"); z = -74; q_ = .36; i = int(lt / q_); n = ("rampS", "rampZ", "rampR")[i % 3]; g = back((lt - i * q_) / .22, 1.3) if lt < k + 1.2 or True else 1; S.add(L["pyrs"][2], T(0, 0, z) @ g3S(.62), flags=1, obj=620); S.add(L[n], T(0, 0, z) @ g3S(.62) @ g3S(1, max(g, .03), 1), flags=1, obj=630 + i % 3)
    lt > k and S.add(L["q"], T(0, 26 + .8 * math.sin(t * 4), z + 20) @ RY(.5 * math.sin(t * 2)) @ g3S(5.0 * back((lt - k) / .35)), obj=640); sh_ = sm(lt, k, k + .25); rc(S, -1.35, 3.6, .1, 1.0, t=t, mood="calm" if lt < k else "flat", hands=[(lerp(.8, 1.15, sh_), lerp(1.6, 2.5, sh_), .55), (-lerp(.8, 1.15, sh_), lerp(1.6, 2.5, sh_), .55)], look=(.25 * math.sin(t * 5), 0), tilt=.14 * sh_); goat(S, 1.7, 4.0, t, -.2, .95, look=.3 * math.sin(t * 5 + 1))
    e, a, f = cam(lt, [(0, (.8, 8.4, 22.5), (0, 8.0, -40), 50), (2.4, (-.4, 9.2, 23.5), (0, 8.0, -40), 50)]); return R_(e, a, f, sh=62, sc=(0, 5, -40))
def tomb(S, t, op, back_=True): S.add(L["tdoor"], T(0, 0, -6), obj=6400, flags=1); S.add(L["slab"], T(4.6 * op, 0, -5.3), obj=6401); S.add(up_box("cliff", 60, 30, 6, "lime"), T(0, 15, -10.3), flags=1, obj=6402)
def flame(S, p, t, k=1.0): fl = 1 + .13 * math.sin(t * 17 + p[0]); prop(S, "torch", (p[0], p[1], p[2]), k=k, o=6970); S.add(Wd.sph[1], T(p[0], p[1] + 2.0 * k, p[2]) @ g3S(.32 * fl * k, .55 * fl * k, .32 * fl * k), obj=6971, mat="fire", heat=.35, flags=1)
def s13a(S, t, lt):  # a mummy opens the door
    k = w(13, "myths") - t0("13a") - .1; desert(S, t); tomb(S, t, sm(lt, .15, k)); u = sm(lt, k - .05, k + .5); lt > k - .05 and fk(S, Wd.MUM, 0, -7.4 + 5.0 * u, 0, 1.18, t=t, mood="scared" if False else "wow", hands=[(.45, 2.7, 1.25), (-.45, 2.7, 1.25)], feet=WALK(t, .3, 9), tilt=.10 * math.sin(t * 4)); flame(S, (-4.6, 3.2, -3.2), t); flame(S, (4.6 + 3, 3.2, -3.2), t)
    al(S, 2.35, 1.4, t, -2.4 if lt < k + .1 else -.4, 1.0, y=jump(t, t0("13a") + k + .1, .9, .4), mood="scared", hands=[(.95, 2.3, .2), (-.95, 2.3, .2)], sweat=1); e, a, f = cam(lt, [(0, (-1.2, 4.4, 15.5), (0, 4.6, -3), 46), (1.4, (.2, 4.0, 13.0), (0, 4.1, -3), 46)]); return R_(e, a, f, base=NIGHT, p1=((-4.5, 5.5, -1), (.55, .30, .10), 10), p2=((0, 5, -1.5), (.12, .24, .10), 9))
def tent(S, t): desert(S, t); S.add(up_box("tf", 26, .1, 18, "nemb"), T(0, .02, -2), flags=1, obj=6409); S.add(up_box("tb", 30, 16, .3, "linen2"), T(0, 8, -9), flags=1, obj=6410); [S.add(up_box("tp", .3, 16, .3, "woodd"), T(x, 8, -8.7), flags=1, obj=6411) for x in (-9, -3, 3, 9)]; prop(S, "table", (4.6, 0, -4.4), k=1.0, o=6960); prop(S, "jar", (4.0, 2.13, -4.2), k=.9, o=6961); prop(S, "lampb", (0, 9.2, -3), RZ(PI), .9, o=6962); prop(S, "lampg", (0, 9.2, -3), RZ(PI), .9, o=6963, flags=3); S.add(Wd.sph[1], T(0, 8.3, -3) @ g3S(.22), mat="lampy", flags=1, obj=6964)
def s13b(S, t, lt):  # a doctor checks the people from the tomb
    tent(S, t); ta = .22 * math.sin(t * 6); fk(S, Wd.EXP, 1.25, -.4, -.28, 1.0, t=t, mood="wow" if lt < 1 else "happy", mouth=.55 if lt < 1.4 else 0, look=(-.15, 0)); fk(S, Wd.DOC, -1.45, .5, .62, 1.0, t=t, mood="calm", hands=[(.45, 2.35, 1.45 + .3 * ta), (-.5, 1.9, .8)], look=(.15, 0)); p = Wd.DOC.hp[0]; prop(S, "glassm", (p[0], p[1] + 1.05, p[2]), RY(.6), .72)
    u = back((lt - 1.3) / .4, 1.2) if lt > 1.3 else 0; fk(S, Wd.MUM, 3.6 - .75 * u, -3.0, -.35, 1.05, t=t, mood="worried", hands=[(.3, 2.1, .8), (-.3, 2.1, .8)], tilt=.18 * u, look=(-.25, 0)); e, a, f = cam(lt, [(0, (.8, 4.6, 17.0), (.2, 4.2, 0), 42), (3.6, (-.4, 4.3, 13.8), (.1, 3.9, 0), 42)]); return R_(e, a, f)
def s13c(S, t, lt):  # seventy candles
    tent(S, t); k = w(13, "seventy") - t0("13c"); prop(S, "table", (0, 0, 1.6), g3S(.72, .8, 1), o=6965); C = T(0, 1.70, 1.7); S.add(L["cake"], C @ g3S(.80, .72, .80), obj=6966); g = back((lt - k + .55) / .35) if lt > k - .55 else 0; g > .02 and S.add(L["n70"], C @ T(0, 1.10, .1) @ g3S(.92 * g), obj=6967); [g > .5 and S.add(Wd.sph[1], C @ T(x, 2.20, .1) @ g3S(.11, .19, .11), mat="fire", heat=.3, flags=1, obj=6968) for x in (-.5, .5)]
    fk(S, Wd.EXP, 0, -1.0, 0, 1.12, y=1.15, t=t, mood="joy", hands=[(1.2, 3.3, .4), (-1.2, 3.3, .4)]); fk(S, Wd.DOC, -2.6, -1.8, .3, .95, t=t, mood="happy"); fk(S, Wd.MUM, 2.6, -1.8, -.3, .95, t=t, mood="joy", hands=[(.25, 2.4 + .15 * math.sin(t * 16), .85), (-.25, 2.4 - .15 * math.sin(t * 16), .85)]); stars(S, (0, 5.4, 2), lt - k, 16, 4.2, .26, 1.0, 4)
    e, a, f = cam(lt, [(0, (.8, 5.0, 16.5), (0, 4.0, 0), 42), (1.9, (-.2, 4.7, 13.8), (0, 3.9, 0), 42)]); return R_(e, a, f)
def s14a(S, t, lt):  # where are the wires ?
    k = w(14, "wires") - t0("14a"); desert(S, t); giza(S, 6, -100, 1.0, more=False); lk = .6 * math.sin(clamp(lt - 1.1) * 4); gx = clamp(lt - 1.1); rc(S, -1.3, 0, .25, t=t, mood="happy" if lt < 1.1 else "worried", hands=[(.85, 2.75, .9), (-1.0, 2.0, .5)], look=(lk, .1 * (lt > 1.1))); p = Wd.R.hp[0]; prop(S, "plug", (p[0], p[1] + .45, p[2] + .1), RZ(-.1), 1.0, o=6951); rope(S, "cab", [(p[0], p[1] + .1, p[2]), (p[0] + .7, p[1] - 1.3, p[2] + .3), (2.0, .25, 1.6), (2.35, .3, .6)], .06); prop(S, "lampn", (2.4, .0, .3), k=1.15, o=6952); prop(S, "lampb", (2.4, 1.65, .3), k=1.25, o=6953); prop(S, "lampg", (2.4, 1.65, .3), k=1.25, o=6954, flags=3); goat(S, 3.9, -2.4, t, -.7, .95, look=.3 * math.sin(t * 3))
    e, a, f = cam(lt, [(0, (1.5, 5.4, 18.5), (.4, 7.4, 0), 46), (2.6, (.0, 4.4, 14.6), (.4, 4.6, 0), 46)]); return R_(e, a, f)
def s15a(S, t, lt):  # the razor blade under the pyramid
    desert(S, t); giza(S, -36, -140, .8); prop(S, "table", (0, 0, 0), o=6960); prop(S, "cpyro", (0, 2.13, 0), RY(.35 + .3 * lt), 1.0, o=6961); prop(S, "blade", (0, 3.0 + .10 * math.sin(t * 3), 0), RY(t * 1.8) @ RX(.5), .72, o=6962); stars(S, (0, 3.0, .3), (lt * 1.0) % 1.0, 5, 1.7, .16, 1.0, int(lt)); al(S, 1.9, -2.7, t, -.35, 1.12, mood="happy", hands=[(.45, 1.5, .8), (-.45, 1.5, .8)], look=(-.1, .25)); rc(S, -1.8, -2.7, .35, 1.0, t=t, mood="flat", look=(.1, .22), hands=[(.30, 1.95, .62), (-.30, 1.85, .66)])
    e, a, f = cam(lt, [(0, (.4, 6.0, 15.0), (0, 3.9, 0), 42), (2.4, (-.3, 5.2, 12.2), (0, 3.6, 0), 42)]); return R_(e, a, f)
def s15b(S, t, lt):  # a patent. almost a joke
    k = w(15, "joke") - t0("15b"); desert(S, t); giza(S, 30, -140, .8); lg = lt > k - .15; sh_ = .10 * abs(math.sin(t * 15)) * lg; fk(S, Wd.MAN, -1.35, 0, .2, 1.0, y=sh_, t=t, mood="smug" if not lg else "laugh", mouth=0 if not lg else .8, hands=[(1.0, 2.75, .8), (-.9, 1.8, .4)] if not lg else [(1.0, 2.75, .8), (-.35, 1.75, .8)], lean=-.12 * lg); prop(S, "patent", (1.25, 3.4 + sh_, .95), RY(-.12) @ RZ(.03 * math.sin(t * 9) * lg), .98); goat(S, 2.6, -1.6, t, -.5, 1.0, y=sh_ * 1.5, nod=-.25 * lg); rc(S, -3.1, -2.2, .4, .95, t=t, mood="flat" if not lg else "laugh", hands=None if lg else [(.18, 3.05, .82), (-.7, 1.5, .3)])
    e, a, f = cam(lt, [(0, (.5, 4.6, 16.0), (0, 4.0, 0), 42), (3.8, (-.3, 4.2, 13.0), (0, 3.7, 0), 42)]); return R_(e, a, f)
def s16a(S, t, lt):  # to the way in
    p = Wd.PT["ent"]; cut(S, t); e, a, f = cam(lt, [(0, (0, 30, 150), (0, 24, 0), 46), (.5, (-8, 28, 130), (-6, 22, 0), 46), (1.45, (p[0] + 2, p[1] + 1.0, 17), (p[0] + 3.5, p[1] - 1.2, 0), 46)]); return R_(e, a, f, base=CUTB)
def s16b(S, t, lt):  # crawling
    S.add(L["tunnel"], T(0, 0, -20), flags=1, obj=600); z = -1.0 - 1.2 * lt; wb = math.sin(t * 8); y0 = -.62
    M = T(0, y0, z) @ RY(0); Wd.R.draw(S, M=T(0, y0 + .05 * abs(wb), z) , t=t, lean=1.12, crouch=.30, look=(0, -.95), mood="grit" if lt > .6 else "worried", sweat=1, hands=[(.62, .85, 1.75 + .35 * wb), (-.62, .85, 1.75 - .35 * wb)], feet=[(.35, .55, -.9 + .3 * wb), (-.35, .55, -.9 - .3 * wb)]); goat(S, .3, z - 3.4, t, 0, .86, walk=.7)
    for i in range(6): puffs(S, (-1.4 + .56 * i, 3.6, z + 1.5 - i % 3), (lt * 1.3 + i * .3) % 1.6, 2, .10, .3, -2.4, 1.4, "sandp", i)
    e, a, f = cam(lt, [(0, (.7, 2.2, 7.6), (0, 1.75, -1), 50), (2.0, (-.5, 2.0, 5.0), (0, 1.7, -3), 50)]); return R_(e, a, f, base=INS, sh=9, sc=(0, 2, 0), p1=((0, 3, 2.6), (.24, .17, .09), 9))
def s16c(S, t, lt):  # wow : the Grand Gallery
    S.add(L["gallery"], T(0, 0, -10), flags=1, obj=600); rc(S, -.55, 1.5, PI + .1, 1.0, t=t, look=(0, -.55 * sm(lt, .1, .6)), hands=[(1.2, 3.0, .4), (-1.2, 3.0, .4)] if lt > .4 else None); goat(S, 1.05, 1.9, t, PI - .2, .9, nod=-.5)
    e, a, f = cam(lt, [(0, (.2, 2.2, 7.0), (0, 3.2, -4), 58), (.8, (.3, 2.0, 9.5), (0, 7.6, -6), 66), (3.2, (-.3, 3.0, 12.5), (0, 8.4, -8), 66)]); return R_(e, a, f, base={**INS, "Lc": (.92, .80, .62)}, sh=22, sc=(0, 8, -4), p1=((0, 5, -2), (.20, .14, .07), 16), p2=((0, 9, -18), (.30, .21, .10), 20))
def s17a(S, t, lt):  # up the gallery to the king's room
    p, q = Wd.PT["K1"], Wd.PT["king"]; cut(S, t); u = sm(lt, .0, 1.2); g = (lerp(p[0], q[0], u), lerp(p[1] + 1, q[1], u), 1.5); S.add(Wd.sph[2], T(*g) @ g3S(.75 + .12 * math.sin(t * 12)), mat="spark", flags=1, obj=2600)
    e, a, f = cam(lt, [(0, (p[0] + 6, p[1] + 5, 58), (p[0] + 7, p[1] + 5, 0), 44), (1.6, (q[0], q[1] + .5, 24), (q[0], q[1] + .2, 0), 44)]); return R_(e, a, f, base=CUTB)
def s17b(S, t, lt):  # the granite comes down the river
    desert(S, t); river(S, t, 0); banks(S, 0, -38, 12, 5); x = -4 + 3.0 * lt; [S.add(L["dunes"], T(60 * i - 30, 0, -84) @ g3S(.5, 1.0, .5), flags=1, obj=630 + i) for i in range(-2, 3)]; B = boat(S, t, x, 0, "blockg", 1); sw = math.sin(t * 3.0)
    for i, xx in enumerate((-6.4, -4.4)): Wd.E[0].draw(S, M=B @ T(xx, .55, .9) @ g3S(.85), t=t, mood="tired", lean=.18 * sw, hands=[(.35, 2.0 + .1 * sw, .85 + .25 * sw), (-.35, 2.1 + .1 * sw, .85 + .25 * sw)], sweat=1); S.add(L["oar"], B @ T(xx + .1, 2.3, 1.9) @ RX(-.62 + .12 * sw) @ RZ(.35 * sw) @ T(0, -2.6, 0), obj=2530)
    rc(S, 0, 0, 0, 1.0) if False else Wd.R.draw(S, M=B @ T(5.6, .95, .2) @ RY(.35) @ g3S(.95), t=t, mood="tired", look=(0, .15), hands=[(.4, 2.6, .8), (-.7, 1.6, .4)]); Wd.goat.draw(S, B @ T(7.6, 1.7, 0) @ RY(PI / 2) @ g3S(.8), t, nod=.2 * math.sin(t * 3), angry=0)
    e, a, f = cam(lt, [(0, (2.6, 8.5, 26), (-.2, 6.0, -4), 46), (3.0, (10.4, 7.4, 23), (7.2, 5.6, -4), 46)]); return R_(e, a, f, sh=30, sc=(x, 3, 0))
def kroom(S): S.add(L["kroom"], flags=1, obj=600); S.add(L["sark"], T(0, 0, -2.6), obj=6300)
KB = {**INS, "Lc": (.98, .86, .70), "sky": (.56, .44, .42)}
def s17c(S, t, lt):  # empty
    kroom(S); k = w(17, "empty") - t0("17c"); lk = sm(lt, .7, 1.2); rc(S, -2.2, .6, PI - .5 if lt < k else .15, 1.0, t=t, lean=.25 * lk * (lt < k), mood="flat", look=(0, .35 * lk) if lt < k else (0, 0), hands=[(1.1, 2.35, .6), (-1.1, 2.35, .6)] if lt > k else None)
    if lt < k: p = Wd.R.hp[0]; prop(S, "flash", (p[0] + .2, p[1] + .3, p[2] - .3), RY(PI - .5) @ RX(.2), 1.0)
    u = back((lt - k - .05) / .32, 1.6) if lt > k + .05 else 0; u > 0 and goat(S, .9, -2.6, t, -.1, 1.0, y=-1.4 + 2.35 * u, nod=.08 * math.sin(t * 9)); e, a, f = cam(lt, [(0, (3.5, 8.6, 17.5), (0, 4.4, -2.5), 46), (1.6, (1.0, 8.0, 12.8), (0, 2.6, -2.6), 46), (3.2, (.2, 6.2, 12.4), (-.3, 2.9, -2.4), 46)]); return R_(e, a, f, base=KB, sh=16, sc=(0, 3, -2), p1=((0, 6, 0), (.42, .30, .16), 12))
def s18a(S, t, lt):  # robbers on tiptoe
    kroom(S); x = 6.5 - 3.4 * lt; st_ = .12 * abs(math.sin(t * 6)); q = dict(mood="smug", feet=WALK(t, .5, 6), look=(.5 * math.sin(t * 3), 0)); R = (0,)
    fk(S, Wd.E[0], x - 1.3, .8, -PI / 2 + .35, 1.0, y=st_, t=t, hands=[(.75, 2.6, .7), (-.3, 2.4, .9)], **q); p = Wd.E[0].hp[0]; flame(S, (p[0], p[1] - .7, p[2] + .1), t, .8); fk(S, Wd.E[1], x + 2.0, .6, -PI / 2 + .35, 1.0, y=st_, t=t, lean=.25, hands=[(.45, 2.6, .35), (-.35, 2.7, .55)], **q); S.add(L["sack"], T(x + 3.0, 1.75 + st_, .3) @ RZ(-.35) @ g3S(1.05), obj=6952); [S.add(Wd.star, T(x + 3.2 + .8 * clamp((t * 1.5 + i / 3) % 1), 1.9 - 1.8 * ((t * 1.5 + i / 3) % 1) ** 2, .6) @ RZ(i + t * 5) @ g3S(.16), mat="gold", flags=1, obj=6953) for i in range(3)]
    e, a, f = cam(lt, [(0, (1.2, 4.6, 16.0), (.8, 4.0, -1), 46), (2.9, (-.6, 4.2, 14.4), (-.4, 3.7, -1), 46)]); lp = (float(p[0]), 4.4, 2.0); return R_(e, a, f, base={**INS, "Lc": (.42, .42, .60), "sky": (.26, .22, .34)}, sh=16, sc=(0, 3, -1), p1=(lp, (1.0, .58, .20), 9))
def s19a(S, t, lt):  # one real mystery
    desert(S, t); giza(S, 0, -92, 1.0, more=False); k = w(19, "mystery") - t0("19a"); g = back((lt - k + .15) / .4) if lt > k - .15 else 0; g > .02 and S.add(L["q"], T(0, 22 + .7 * math.sin(t * 4), -34) @ RY(.6 * math.sin(t * 2.2)) @ g3S(6.0 * g), obj=640); rc(S, -1.4, 0, PI - .2, t=t, look=(0, -.35)); goat(S, 1.3, .2, t, PI + .1, .95, nod=-.35)
    e, a, f = cam(lt, [(0, (.4, 3.4, 13.0), (0, 8.5, -20), 56), (2.2, (0, 4.0, 15.6), (0, 9.6, -20), 56)]); return R_(e, a, f, base=EVE)
def s19b(S, t, lt):  # muons from above go through the stone
    desert(S, t); giza(S, 0, -92, 1.0, more=False); k = w(19, "looked") - t0("19b"); R = random.Random(9)
    if lt > k - .5:
        for i in range(130):
            u = (lt * 1.15 + R.random()) % 1; x = R.uniform(-46, 46); z_ = R.uniform(-66, -20); y = 82 * (1 - u) - 2; p_ = V3(x + 9 * u, y, z_); S.add(L["muon"], frame_to(p_, p_ + V3(-.11, 1, 0)) @ g3S(1.5, 5.5, 1.5), flags=1, obj=650)
    S.add(L["det"], T(1.75, 2.35, .4) @ RY(-.35) @ g3S(.92), obj=6300); fl = int(t * 9) % 5
    for i in range(5): S.add(Wd.sph[0], T(1.75, 2.35, .4) @ RY(-.35) @ g3S(.92) @ T(-1.6 + .8 * i, .5 * math.sin(i * 2.4 + int(t * 4)), 1.42) @ g3S(.17 * (1.4 if fl == i else 1)), mat="lampy", flags=1, obj=6301)
    fk(S, Wd.DOC, -1.9, .3, .35, 1.0, t=t, mood="calm" if lt < k else "wow", hands=[(1.0, 2.5, .8), (-.7, 1.7, .5)], look=(.1, 0)); e, a, f = cam(lt, [(0, (.6, 4.6, 14.5), (0, 5.0, -5), 50), (2.0, (.3, 4.8, 15.5), (0, 8.8, -20), 56), (4.4, (-.2, 5.4, 18.0), (0, 10.4, -20), 57)]); return R_(e, a, f, base=EVE)
def s19c(S, t, lt):  # there it is
    k = w(19, "hidden") - t0("19c"); g = back((lt - k + .05) / .5, 1.7) if lt > k - .05 else 0; cut(S, t, void=g * (1 + .03 * math.sin(t * 6))); p = Wd.PT["void"]; stars(S, (p[0], p[1], 3), lt - k, 18, 15, 1.3, 1.0, 5); R = random.Random(3)
    for i in range(46): u = (t * .9 + R.random()) % 1; x = R.uniform(-30, 30); y = 74 * (1 - u) - 6; S.add(L["muon"], T(x + 7 * u, y, 2.0 + R.uniform(0, 4)) @ RZ(.1) @ g3S(.8, 3.2, .8), flags=1, obj=650)
    e, a, f = cam(lt, [(0, (0, 32, 135), (0, 28, 0), 46), (k, (p[0] * .5, 32, 112), (p[0] * .5, 29, 0), 46), (3.8, (p[0] + 1, p[1] - 1, 58), (p[0] + 1, p[1] - 5, 0), 46)]); return R_(e, a, f, base=CUTB)
def s20a(S, t, lt):  # nobody has been inside
    S.add(L["gallery"], T(0, 0, -10), flags=1, obj=600) if False else None; cut(S, t, void=1 + .04 * math.sin(t * 6)); p = Wd.PT["void"]; k = w(20, "nobody", 2) - t0("20a"); a26 = math.radians(26.3); R0 = T(p[0], p[1], 1.4) @ RZ(a26)
    M = R0 @ T(-2.1, 1.25, 0) @ RZ(-a26 * 0) @ g3S(.62); Wd.R.draw(S, M=M @ RY(.35), t=t, mood="worried" if lt < k else "flat", hands=[(1.15, 2.55, .5), (-1.15, 2.55, .5)] if lt > k else [(.6, .9, .9), (-.6, 1.4, .5)], look=(0, .35) if lt < k else (0, 0), lean=.35 * (lt < k)); Wd.goat.draw(S, R0 @ T(2.2, 1.25, 0) @ RY(-.5) @ g3S(.60), t, nod=.3 * math.sin(t * 8) * (lt < k), angry=0); S.add(L["q"], T(p[0], p[1] - .05, 2.4) @ RZ(0) @ RY(.5 * math.sin(t * 2.4)) @ g3S(.62 + .04 * math.sin(t * 6)), obj=640)
    e, a, f = cam(lt, [(0, (p[0] + 3, p[1] + 1, 28), (p[0], p[1] - .2, 0), 42), (2.9, (p[0] - 1, p[1] + .6, 21), (p[0], p[1] - .6, 0), 42)]); return R_(e, a, f, base=CUTB, sh=24, sc=(p[0], p[1], 0))
def s20b(S, t, lt):  # a secret in February
    k = w(20, "secret") - t0("20b"); desert(S, t); giza(S, -4, -110, 1.0, more=False); S.add(up_box("stg", 12, 1.0, 8, "wood"), T(0, .5, -4), obj=6300); S.add(L["clothc"], T(0, 1.0, -4.6) @ g3S(.82, .86 + .012 * math.sin(t * 7), .8), obj=6301); C = back((lt - k) / .35) if lt > k else 0; C > .02 and prop(S, "calp", (0, 9.2 + .12 * math.sin(t * 5), -1.6), RY(.35 * math.sin(t * 2.3)), 1.35 * C)
    fk(S, Wd.HAT, 2.35, -.6, PI - .35, 1.0, y=1.0, t=t, hands=[(1.15, 2.9, .5), (-.7, 1.7, .4)], look=(0, -.1)); [fk(S, c_, x, z, PI + r, .85, t=t, look=(0, -.2)) for c_, x, z, r in ((Wd.R, -1.9, 4.4, -.1), (Wd.DOC, 2.0, 4.6, .1))]; g = sm(lt, 1.2, 1.8); goat(S, -3.7 + .3 * g, -1.0, t, 2.6, .95, y=1.0, nod=.15 * g, walk=.4 * g)
    e, a, f = cam(lt, [(0, (.6, 7.0, 20.5), (0, 5.6, -4), 46), (5.4, (-.4, 6.0, 16.8), (0, 5.0, -4), 46)]); return R_(e, a, f, sh=24, sc=(0, 4, -3))
def s21a(S, t, lt):  # so, who ?
    hookset(S, t); k = w(21, "who") - t0("21a"); sh_ = 1 - .35 * sm(lt, k + .3, k + 1.2); al(S, -2.0, 0, t, .35, 1.10 * sh_, mood="sad", hands=[(.2, .75, .5), (-.2, .75, .5)], look=(.2, .2), droop=sm(lt, .2, 1.4), sweat=1); fk(S, Wd.E[0], 1.95, -.2, -.35, t=t, mood="smug", hands=[(.30, 1.95, .62), (-.30, 1.85, .66)], look=(-.15, 0)); rc(S, 0, -1.6, 0, t=t, mood="calm", look=(.6 * math.sin(lt * 3.2), 0), hands=[(1.15, 2.4, .6), (-1.15, 2.4, .6)])
    e, a, f = cam(lt, [(0, (0, 4.5, 17.5), (0, 4.1, 0), 42), (2.4, (0, 4.1, 14.8), (0, 3.8, 0), 42)]); return R_(e, a, f)
def s21b(S, t, lt):  # people did. thousands of them
    desert(S, t); z = -96; S.add(L["pyr"], T(0, 0, z - 14), flags=1, obj=620); hop = .45 * abs(math.sin(t * 7)); far = sm(lt, .8, 2.4); q = dict(t=t, mood="joy", hands=[(1.22, 3.5, .25), (-1.22, 3.5, .25)]); R = random.Random(6); n = 0
    M = [[], [], []]
    for r_ in range(9):
        for i in range(-r_ - 2, r_ + 3):
            zz = -3.0 - 4.2 * r_ + R.uniform(-.6, .6); x = 2.9 * i + R.uniform(-.7, .7); M[(i + r_) % 3].append(T(x, hop if (i + r_) % 2 else .45 * abs(math.sin(t * 7 + 1.5)), zz) @ RY(R.uniform(-.25, .25)))
    [crowdl(S, Wd.E[c + (1 if c == 2 else 0)], M[c], **q) for c in range(3)]; kb, kr, kp = [w(21, x_) - t0("21b") for x_ in ("ropes", "bread", "patience")]
    rc(S, 0, 1.0, 0, 1.0, y=hop * .7, t=t, mood="joy", hands=[(1.2, 3.4, .3), (-1.2, 3.4, .3)]); goat(S, 1.9, 1.6, t, -.3, .95, y=hop); fk(S, Wd.K, -2.2, 1.0, .25, .98, y=hop * .6, t=t, mood="happy")
    p = Wd.R.hp[0]; lt > kr and prop(S, "loafs", (p[0], p[1] + .15, p[2] + .1), k=1.25 * back((lt - kr) / .3), o=6966); p = Wd.R.hp[1]; lt > kb and prop(S, up_c("coil", .0, 0, "rope"), (p[0], p[1] + .1, p[2] + .1), RX(PI / 2 - .3), 1.0 * back((lt - kb) / .3), o=6967)
    e, a, f = cam(lt, [(0, (0, 4.4, 14.5), (0, 4.2, 0), 46), (1.0, (.5, 5.0, 16.5), (0, 5.0, -4), 48), (4.8, (3.5, 17, 34), (0, 9.5, -22), 54)]); return R_(e, a, f, sh=60, sc=(0, 5, -22))
def up_c(k, r, h, m):
    if not hasattr(Wd, "_c"): Wd._c = {}
    if k not in Wd._c: Wd._c[k] = up(sum([torus(.62 - .02 * i, .07, 34, 7).t(.03 * (i % 2), .11 * i, 0) for i in range(5)], 0).mt(m), 60)
    return Wd._c[k]
def s22a(S, t, lt):  # and the alien ?
    desert(S, t); giza(S, -18, -120, 1.0); al(S, -.7, 0, t, .15, 1.15, mood="sad", crouch=.38, feet=[(.3, 0, .75), (-.3, 0, .75)], hands=[(.35, .9, .7), (-.35, .9, .7)], droop=.8, look=(.1, .12)); S.add(L["block"], T(-.7, .28, -.6) @ g3S(.62, .32, .62), obj=6300); prop(S, "hire", (2.15, 4.35, .2), RY(-.22) @ RZ(-.04), 1.0); ufo(S, T(-3.5, 1.7, -11) @ RZ(.30) @ g3S(.8), t)
    e, a, f = cam(lt, [(0, (.8, 4.4, 15.4), (.5, 3.6, 0), 42), (1.2, (.5, 4.0, 13.4), (.5, 3.4, 0), 42)]); return R_(e, a, f, base=EVE)
def s23a(S, t, lt):  # he gets the job. the goat gets a ride
    k = w(23, "me") - t0("23a") + .55; desert(S, t); giza(S, -18, -120, 1.0)
    if lt < k: al(S, -1.6, .3, t, .55, 1.12, mood="happy" if lt > .9 else "worried", mouth=talk(t, w(23, "hello"), w(23, "hello") + .5) + talk(t, w(23, "do"), w(23, "me") + .35), hands=[(.55, 1.35, .85), (-.95, 1.9, .5)], look=(.15, -.12)); fk(S, Wd.E[3], 1.75, -.2, -.55, 1.0, t=t, mood="flat" if lt < k - .5 else "smug", hands=[(.30, 1.95, .62), (-.30, 1.85, .66)], look=(-.2, .08)); e, a = (0, 4.4, 14.2), (0, 3.7, 0); f = 42; e, a, f = cam(lt, [(0, (.3, 4.4, 15.6), (0, 3.8, 0), 42), (k, (0, 4.1, 13.6), (0, 3.6, 0), 42)])
    else:
        u = lt - k; x = -2.3 + 1.0 * u; S.add(L["sledge"], T(x - 1.6, 0, 0) @ g3S(.82), obj=6320); S.add(L["block"], T(x - 1.7, 1.52, 0) @ g3S(.82), obj=6300); goat(S, x - 1.7, 0, t, .25, .95, y=2.42, nod=.12 * math.sin(t * 6)); al(S, x + 3.0, .5, t, PI / 2 - .55, 1.05, mood="happy", hat=True, sweat=1, lean=.35, hands=[(.45, 1.35, .75), (-.25, 1.25, 1.0)], feet=WALK(t, .35, 9)); rope(S, "rp9", [(x + .8, .75, .1), (x + 2, 1.0, .4), (x + 3.4, 1.45, .95)], .075); e, a, f = cam(u, [(0, (-.3, 5.0, 21), (-.4, 3.9, 0), 42), (1.6, (.9, 4.8, 20), (.7, 3.8, 0), 42)])
    return R_(e, a, f, base=EVE)
F2 = [(k, globals()["s" + k]) for k in SC2]
