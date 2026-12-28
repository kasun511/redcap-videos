# dkit.py : the pieces put together for the scenes
from kit import *; import kit, dset; from dset import L, PI, tphoto
AX = RY(-PI / 2)                       # a thing that looks to +Z now looks to -X, at the cars that come
t0 = lambda k: SC[k]; SC = {}
def city(S, t, cx=0.0, side=1, both=True):
    R = random.Random(5)
    for s in ((-1, 1) if both else (-side,)):
        for i in range(16): x = (i - 8) * 17 + R.uniform(-3, 3); z = s * R.uniform(44, 66); S.add(L["bld"][(i * 3 + (s > 0)) % 7], T(x + 17 * round(cx / 17), -.2, z) @ g3S(1, R.uniform(.8, 1.25), 1), flags=1, obj=700 + i + 20 * (s > 0))
    for i in range(12): a = i * TAU / 12 + .26; abs(math.sin(a)) < .72 and S.add(L["bld"][i % 7], T(cx + 135 * math.cos(a), -.2, 105 * math.sin(a) + 14 * math.copysign(1, math.sin(a) + .01)) @ g3S(1.3), flags=1, obj=750 + i)
    S.add(L["spire"], T(cx + 88, -.2, -66), flags=1, obj=780); S.add(L["spire"], T(cx - 80, -.2, -84), flags=1, obj=781)
    for i in range(9): an = i * .7 + .3; S.add(L["cloud"], T(cx + 190 * math.cos(an) + t * .8, 62 + 16 * math.sin(i * 2.1), 190 * math.sin(an)) @ RY(-an + PI / 2) @ g3S(3.0 + math.sin(i)), flags=1, obj=790 + i)
def road(S, t, cx=0.0, cross=None, palms=True, stop=None, glow=False, both=True, pal=None):
    """cross = x of the other road's middle"""
    S.add(L["ground"], T(0, -.16, 0), flags=1, obj=600); S.add(L["road"], T(0, -.05, 0), flags=1, obj=601); b = 4 * round(cx / 4)
    for s in (-1, 1): S.add(L["edge"], T(0, .0, s * 6.9), flags=1, obj=602); S.add(L["walk"], T(0, -.02, s * 11.3), flags=1, obj=603)
    gap = lambda x, r=9.5: cross is not None and abs(x - cross) < r
    for i in range(-14, 15):
        x = b + 6 * i - (b % 6)
        if not gap(x, 10): [S.add(L["dash"], T(x, .0, z), flags=1, obj=604) for z in (-2.3, 2.3)]
    if cross is None: [S.add(L["kerb"], T(b + 40 * i, 0, s * 8.1), flags=1, obj=605) for i in (-1, 0, 1) for s in (-1, 1)]
    else:
        S.add(L["roadx"], T(cross, -.045, 0), flags=1, obj=606); [S.add(L["kerb"], T(cross + d, 0, s * 8.1), flags=1, obj=605) for d in (-27.9, 28.1) for s in (-1, 1)]; [S.add(L["zeb"], T(cross + d, .012, -6.0 + 1.5 * i), flags=1, obj=607) for d in (-9.4, 9.4) for i in range(9)]
        S.add(L["stopg" if glow else "stopl"], T(cross - 12.2, .015, 0), flags=1, obj=608)
    if palms:
        for i in range(-5, 6):
            x = 15 * round(cx / 15) + 15 * i + 5
            if not gap(x, 12): [(pal is None or pal(x, s)) and S.add(L["palm"], T(x, -.1, s * 13.2) @ RY(i * 1.3) @ g3S(1.0 + .1 * (i % 3)), flags=0, obj=620 + (i + 5) * 2 + (s > 0)) for s in ((-1, 1) if both else (-1,))]
    city(S, t, cx)
def belt(S, B, z=-.72, m="beltm", o=6900, k=0):  # over the chest of the one in the seat; B = car matrix
    f = [(-1.45, 3.42, z - .50), (-.93, 3.16, z - .40), (-.72, 2.82, z - .12), (-.70, 2.48, z + .16), (-.92, 2.24, z + .46)]; S.add(dyn("belt%d%s" % (k, m), sweep(resamp(np.array(f), 16), .062, 8).mt(m), 60), B, obj=o)
def car(S, M, t, c="car", roll=None, gl=2, driver=None, goat=False, bob=1.0, steer=0.0, pitch=0.0, o=0, lx=0.0, plate=True, inside=True, beltm=None, gbelt=False, sg=None):
    """gl 0 (clear) .. 10 (black). driver = dict for Red Cap. returns the body matrix"""
    B = M @ T(0, .025 * bob * math.sin(t * 19 + o), 0) @ RZ(pitch + .006 * bob * math.sin(t * 14 + o)); A = lambda m, Q, k=0, **q: S.add(m, Q, obj=1000 + o * 40 + k, **q); A(L["b_" + c], B, 0)
    for x in (2.55, -2.55):
        for z in (-1, 1): W_ = M @ T(x, .86, z * 1.52) @ RY((0 if z > 0 else PI) - (steer if x > 0 else 0)) @ RX(PI / 2) @ RY((M[0, 3] if roll is None else roll) / .86 * z); A(L["wheel"], W_, 1); A(L["cap_"], W_ @ T(0, .24, 0), 2)
    plate and (A(L["platef"], B @ T(4.17, 1.02, 0) @ RY(PI / 2), 3), A(L["platef"], B @ T(-4.20, 1.02, 0) @ RY(-PI / 2), 3))
    if inside:
        A(L["inside"], B, 4); A(L["swheel"], B @ T(.52, 2.80, -.72) @ RZ(1.05) @ RY(steer * 3), 5)
        if driver is not None:
            d = dict(hands=[(.30, 2.05, 1.05), (-.30, 2.05, 1.05)], mood="happy"); d.update(driver); bk = d.pop('blk', 0); (Wd.RB if bk else Wd.R).draw(S, M=B @ T(-1.22, .98, -.72) @ RY(PI / 2) @ g3S(.72), t=t, feet=[(.25, .3, .6), (-.25, .3, .6)], **d); beltm and belt(S, B, -.72, beltm, 6900 + o)
        if goat is not False: Wd.goat.draw(S, B @ T(-1.35, 1.35, .74) @ RY(PI / 2) @ g3S(.80), t, look=goat if goat is not True else .0, nod=.05 * math.sin(t * 9), angry=0.4)
    g = int(round(cl(gl, 0, 10))); s2 = g if sg is None else int(round(cl(sg, 0, 10))); fl = lambda v: 1 if v >= 10 else 3
    A(L["ws"], B, 8, mat="gl%d" % g, flags=fl(g)); A(L["sides"], B, 9, mat="gl%d" % s2, flags=fl(s2)); return B
def phone(S, p, rot=np.eye(4), k=1.0, o=6950): S.add(L["phone"], T(*p) @ rot @ g3S(k), obj=o)
def held(S, i=0, rot=None, k=.85, up_=.18, o=6950):  # phone in the hand i of Red Cap
    p = Wd.R.hp[i]; S.add(L["phone"], T(p[0], p[1] + up_, p[2]) @ (RY(-PI / 2 + .15) if rot is None else rot) @ g3S(k), obj=o)
def tower(S, M, t, look=(0, 0), lid=0.0, iris="iris", win=1.0, tilt=0.0, sq=1.0, o=0, brow=0.0, wink=0.0):
    """M puts it on the ground looking to +Z. lid 0 open .. 1 closed"""
    B = M @ RX(tilt) @ g3S(1 / math.sqrt(sq), sq, 1 / math.sqrt(sq)); A = lambda m, Q, k, **q: S.add(m, Q, obj=2000 + 20 * o + k, **q); A(L["tower"], B, 0); E = []
    for i, x in enumerate((-.60, .60)):
        Q = B @ T(x, 7.35, 1.02) @ g3S(.92); A(L["teye"], Q, 1 + i); A(L[iris], Q @ T(cl(look[0], -.2, .2), cl(look[1], -.2, .2), .16), 3 + i); l = max(lid, wink if i else 0, .97 if (t + 1.3) % 3.7 < .12 else 0)
        if l > .03: y = .74 - 1.38 * l; pts = [(.71 * math.cos(a), max(y, .71 * math.sin(a))) for a in np.linspace(math.asin(cl(y / .71, -1, 1)), PI - math.asin(cl(y / .71, -1, 1)), 22)]; A(dyn("lid%d%d" % (o, i), extrude(pts, .34, .03).t(0, 0, .22).mt("sil"), 40), Q @ RZ(brow * (1 if i else -1)), 5 + i)
        E.append(pt(Q, (0, 0, .3)))
    A(L["win3"], B @ T(0, 6.15, 1.06), 7); return (np.array(E[0]) + E[1]) / 2, pt(B, (0, 6.15, 1.2))
def light(S, M, on="r", t=0, o=0, arm=True):
    arm and S.add(L["pole"], M, obj=2300 + o); H = M @ (T(-4.7, 7.1, .1) if arm else np.eye(4)); S.add(L["tl"], H, obj=2301 + o)
    for y, n in ((1.05, "r"), (0, "y"), (-1.05, "g")): lit = on == n; S.add(L["disc"], H @ T(0, y, .44), mat="L" + n + ("" if lit else "o"), obj=2302 + o, flags=1 if lit else 0); lit and n != "y" and S.add(Wd.sph[2], H @ T(0, y, .5) @ g3S(.80 + .05 * math.sin(t * 9), .80, .3), mat="L" + n + "g", obj=2303 + o, flags=3)
    return H
def pulse(S, p, q, r=.13, m="laser", o=2400, l=.9):  # a flash of light at p on the way to q
    p, q = V3(*p), V3(*q); d = unit(q - p); a, b = p - d * l / 2, p + d * l / 2; S.add(up_c("pu" + m, r, 1.0, m), frame_to(a, b) @ g3S(1, l, 1), flags=1, obj=o); S.add(up_c("pg" + m, r * 2.4, 1.0, m + "g"), frame_to(a - d * .15, b) @ g3S(1, l * 1.25, 1), flags=3, obj=o + 1)
def up_c(k, r, h, m):
    if not hasattr(Wd, "_c"): Wd._c = {}
    if k not in Wd._c: Wd._c[k] = up(sweep([(0, 0, 0), (0, h * .5, 0), (0, h, 0)], r, 10).mt(m), 60)
    return Wd._c[k]
def beam(S, a, b, r0, r1, m="irc", key="bm", o=2410):  # a cone of light
    S.add(dyn(key, sweep([a, tuple(lerp(V3(*a), V3(*b), .5)), b], [r0, (r0 + r1) / 2, r1], 22, capr=False).mt(m), 60), flags=3, obj=o)
def boxl(S, M, a, m="trk", r=.05, key="bx", o=2420, br=.28):  # tracking frame: the corners of a box with half sizes a
    g = 0
    for x in (-1, 1):
        for y in (-1, 1):
            for z in (-1, 1): c = V3(x * a[0], y * a[1], z * a[2]); g = sum([sweep([tuple(c), tuple(c - V3(*(np.eye(3)[i] * [x, y, z][i] * a[i] * 2 * br)))], r, 6) for i in range(3)], 0) + g
    S.add(dyn(key, g.mt(m), 60), M, flags=1, obj=o)
def rcs(S, x, y, z, yaw, k=1.0, **q): return Wd.R.draw(S, M=T(x, y, z) @ RY(yaw) @ g3S(k), **q)
def lab(s, p, size=120, col=(1, .84, .16), a=1.0): return (s, p, size, col, a)      # word in the picture; p = world point or (px, py) of 1080 x 1920
def photo_boot():
    """pictures 'taken' by the camera: drawn once with our own set"""
    if hasattr(Wd, "ph"): return
    Wd.ph = 1; W0, H0 = g3.W, g3.H; k = W0
    def shot(f, e, a, fov, ir=True, **kw):
        S = Scene(); f(S); im = draw(S, e, a, fov=fov, sh=8, sc=(0, 2.5, 0), **kw).copy(); y = (H0 - k) // 2; im = im[y:y + k, :k]
        if ir: g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY); g = cv2.convertScaleAbs(g, alpha=1.12, beta=-6); im = cv2.merge([cv2.convertScaleAbs(g, alpha=.93), cv2.convertScaleAbs(g, alpha=.94), g])
        return im
    I = np.eye(4); cab = ((9.2, 5.6, -.9), (-.6, 3.0, -.45), 37)
    def d1(S): road(S, 0); car(S, I, 0, gl=0, driver=dict(hands=[(.30, 2.05, 1.05), (-.62, 2.92, .42)], mood="happy", look=(-.1, .05), blink=False), goat=True); held(S, 1, RY(PI / 2 + .5), .95)
    def d2(S): road(S, 0); car(S, I, 0, gl=0, driver=dict(hands=[(.30, 2.05, 1.05), (-.62, 2.92, .42)], mood="happy", look=(-.1, .05), blink=False), goat=True); p = Wd.R.hp[1]; S.add(L["banana"], T(p[0], p[1] + .16, p[2] - .02) @ RY(PI / 2) @ RZ(1.45) @ g3S(1.05), obj=6951)
    def d3(S): road(S, 0); car(S, I, 0, gl=0, driver=dict(mood="calm", blink=False), goat=True, beltm="beltm")
    def d4(S): road(S, 0); car(S, I, 0, gl=0, driver=dict(hands=[(.30, 2.05, 1.05), (-.34, 2.45, 1.0)], mood="calm", look=(0, .25), blink=False), goat=.4); held(S, 1, RY(PI / 2) @ RX(-.3), .95)
    def d5(S): road(S, 0, cross=0); light(S, T(9.4, 0, 9.4) @ AX, "r")
    def d6(S): road(S, 0, cross=6); car(S, T(-2.2, 0, 0), 0, gl=3, driver=dict(mood="wow", blink=False), goat=True); light(S, T(15.4, 0, 9.4) @ AX, "r")
    def d7(S): road(S, 0); car(S, I, 0, gl=3, driver=dict())
    P = dict(phone=shot(d1, *cab), banana=shot(d2, *cab), belt=shot(d3, *cab), text=shot(d4, *cab), light=shot(d5, (-7, 5.5, 4.4), (9.2, 7.1, 4.6), 24, False), over=shot(d6, (-15, 6.5, -5.5), (-.5, 2.6, .3), 36, False), plate=shot(d7, (9.5, 1.5, -.8), (4.1, 1.08, 0), 23, False))
    for n, im in P.items(): tphoto("ph_" + n, 4.2, im, line=1, kind=2, recv=0); L["ph_" + n] = up(box(4.18, 4.18, .06).mt("ph_" + n), 34); Wd.__dict__["im_" + n] = im
    g3.upload_mats()
def photo(S, n, M, frame="papw", o=2500):
    photo_boot(); S.add(L["frame"], M, obj=o); S.add(L["ph_" + n], M @ T(0, 0, .09), obj=o + 1, flags=1)
