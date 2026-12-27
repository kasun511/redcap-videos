# covers.py : three covers, 1080 x 1920, words in the middle (y 812-1274).   python3 covers.py [size]
import sys; import film; from film import *; import sc1, sc2, sc3; from sc1 import *; from sc2 import *; from sc3 import *
def words(im, l1, l2, l3, acc=(1.0, .84, .12), chip=(.86, .13, .12), y0=812, s1=92, s2=170, s3=78, rot=-2.4, dark=(.05, .03, .06)):
    W_, H_ = 1080, 1920; sf_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); c = cairo.Context(sf_); c.translate(540, 1045); c.rotate(math.radians(rot)); c.translate(-540, -1045); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def fit(s, sz, mx=960): e = textpath(c, s, sz); return sz * min(1, mx / e.x_advance)
    def put(s, sz, y, col, ow=.24):
        sz = fit(s, sz); e = textpath(c, s, sz); x = 540 - e.x_advance / 2
        c.move_to(x, y + sz * .06); c.text_path(s); c.set_line_width(sz * ow); c.set_source_rgba(*dark, .96); c.stroke_preserve(); c.fill(); c.move_to(x, y); c.text_path(s); c.set_line_width(sz * ow); c.set_source_rgba(*dark, 1); c.stroke(); c.move_to(x, y); c.text_path(s); c.set_source_rgb(*col); c.fill(); return sz
    put(l1, s1, y0 + 92, (1, 1, 1)); z = put(l2, s2, y0 + 258, acc, .20); sz = fit(l3, s3, 880); e = textpath(c, l3, sz); w3, h3 = e.x_advance + 76, sz * 1.60; x, y = 540 - w3 / 2, y0 + 318
    for dx, dy, col in ((0, 10, dark), (0, 0, chip)):
        r = 22; c.new_path(); c.arc(x + dx + w3 - r, y + dy + r, r, -math.pi / 2, 0); c.arc(x + dx + w3 - r, y + dy + h3 - r, r, 0, math.pi / 2); c.arc(x + dx + r, y + dy + h3 - r, r, math.pi / 2, math.pi); c.arc(x + dx + r, y + dy + r, r, math.pi, 1.5 * math.pi); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_line_width(9); c.set_source_rgb(*dark); c.stroke()
    textpath(c, l3, sz); c.move_to(540 - e.x_advance / 2, y + h3 / 2 + sz * .36); c.set_source_rgb(1, 1, 1); c.show_text(l3); a = np.ndarray((H_, W_, 4), "u1", sf_.get_data()).copy(); k = im.shape[0] / H_; k != 1 and (a := cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)); paste(im, a, im.shape[1] / 2, im.shape[0] / 2); return im
def shade_mid(im, q=.36):  # a soft dark band so the words stand out
    h = im.shape[0]; y = np.arange(h, dtype="f4") * 1920 / h; k = q * np.exp(-((y - 1045) / 255) ** 4); im[:] = (im * (1 - k[:, None, None]) + np.array([16, 10, 20], "f4") * k[:, None, None]).astype("u1"); return im
def eyes(S, y, sc_=1.12, look=(-.10, .50), sad=.62, x0=1.95, z=.42, tear=False):
    for i, x in enumerate((-x0, x0)):
        E = T(x, y, z) @ g3S(sc_); S.add(P3["geye"], E, obj=2650 + i); S.add(P3["gpup"], E @ T(look[0], look[1], .22) @ g3S(1.25), obj=2650 + i); sad < .97 and S.add(lid(i, 1, sad), E @ T(0, 0, .30) @ RZ(.30 * (1 if i == 0 else -1)), obj=2652 + i, flags=1)
    if tear: S.add(Wd.sph[2], T(x0 + .75, y - 1.95, z + .5) @ g3S(.36, .48, .24), mat="water", flags=1, obj=2660); S.add(Wd.sph[2], T(x0 + .75, y - 1.55, z + .5) @ g3S(.17, .36, .16), mat="water", flags=1, obj=2660)
def A(t=.4):  # the grave, and the sad giant looks up
    S = Scene(); boot3(); front(S, tomb=6.2); groundtop(S); street(S, t, cx=0, bus=5.9, clock=-5.4, tilt=0); clouds(S, t); S.add(up_disc("tback", 5.05, "concb"), AZ @ T(0, -2.0, 0), flags=1); Wd.B.spin(S, T(0, 0, -.62) @ AZ, .30); eyes(S, -.62, 1.22, (-.02, .46), .50, 2.05, tear=True)
    grave(S, 2.35, YS, -.55, -.10, 1.32); k_ = K * 1.42; rc(S, -.55, YS, .35, .22, k_, t=t, mood="worried", look=(.16, -.06), hands=[(.42, 2.35, 1.05), (-.42, 2.30, 1.05)], tilt=.10); S.add(Wd.L["flowers"], T(-.28, YS + 1.72, 1.10) @ RZ(-.25) @ g3S(.95), obj=2622); goat().draw(S, T(-3.35, YS, .1) @ RY(.75) @ g3S(1.0), t, look=-.1, nod=.05)
    return draw(S, (.6, 7.0, 29.5), (.0, 5.35, 0), fov=37.5, sh=17, sc=(0, 6, -3), ao=(1.0, 1.0), p1=((0, -.4, 3.2), (.40, .32, .16), 5.0))
def Bc(t=1.2):  # the race
    S = Scene(); boot3(); front(S, m="rockw", mi="rockin", top=False, ys=24.0, dn=-7.0); S.add(up_box("pitf", 60, .4, 50, "b_path"), T(0, -5.8, 22), flags=0); z = 1.3; W = T(0, 0, z) @ AZ; Wd.B.spin(S, W, .62); Wd.B.body(S, W, False, motors=False, legs=False); q = random.Random(8); eyes(S, 2.35, 1.12, (.0, -.40), .60, 1.95, z=z + 1.02)
    for i in range(26): an = q.uniform(0, TAU); r = q.uniform(5.0, 7.0); s_ = q.uniform(.35, 1.0); S.add(L["chunk"][i % 7], T(r * math.cos(an), max(-5.3, r * math.sin(an)), q.uniform(.6, 3.6)) @ RX(i) @ RZ(i * 2) @ g3S(s_), flags=0, obj=2200 + i)
    for i in range(7): an = i * TAU / 7 + .4; puffs(S, (5.1 * math.cos(an), 4.9 * math.sin(an), .8), .20, 6, .7, 2.2, .3, .85, "dustg", 30 + i, (math.cos(an), math.sin(an) * .7, .5))
    snail(S, T(-1.0, -5.6, 9.4) @ RY(-.36) @ g3S(1.10), t); Bm = T(-1.25, -5.6 + 3.05, 9.15) @ RY(.62) @ g3S(K * 1.0); rc(S, 2.75, -5.6, 8.6, -.45, K * 1.08, t=t, mood="joy", hands=[(.85, 3.9, .3), (-.85, 3.7, .35)], look=(-.2, .0)); S.add(P3["flag"], T(3.9, -5.6, 7.2) @ RY(-.2) @ g3S(1.12), obj=2531)
    return draw(S, (1.0, -1.6, 27.5), (.05, -.10, 0), fov=39, sh=14, sc=(0, 0, 5), ao=(1.0, 1.0))
def Cc(t=1.0):  # locked in
    S = Scene(); boot3(); X = 5.4; xr = X - 7.19 - .75; section(S, X, .4, jack=.75, xr=xr, t=t, rings=12, cx=X - 6, grout=True, st=dict(bus=2.0, clock=X - 9)); xl = X - 7.6; ML = T(xl, 1.95, 1.6) @ RZ(-.10) @ g3S(1.75); S.add(P3["lock"], ML, obj=2590); S.add(P3["shack"], ML @ T(0, 1.05, 0), obj=2591)
    stars(S, (xl, 2.6, 2.6), .22, 12, 3.6, .40, .55, 4); rc(S, X - 5.7, -9.3, 6.0, -.10, K * 2.55, t=t, mood="scared", look=(-.04, -.10), hands=[(1.02, 4.05, .30), (-1.02, 4.05, .30)]); mole(S, T(X - 9.25, -7.9, 5.0) @ RY(.40) @ g3S(1.40), t, wave=1.0, look=(0, -.1))
    return draw(S, (X - 1.5, 1.2, 27.0), (X - 6.4, .35, 0), fov=40, sh=15, sc=(0, 0, 0), ao=(1.0, 1.0))
CV = ((A, "cover_A", ("THEY BURIED", "THIS GIANT", "UNDER LONDON"), {}), (Bc, "cover_B", ("THIS GIANT MACHINE IS", "SLOWER", "THAN A SNAIL"), dict(acc=(.45, 1.0, .42), chip=(.93, .42, .10), s2=200)), (Cc, "cover_C", ("IT LOCKED", "ITSELF IN", "AND IT IS STILL THERE"), dict(acc=(1.0, .84, .12), chip=(.10, .38, .80), s2=180)))
if __name__ == "__main__":
    k = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0; boot(int(1080 * k), int(1920 * k), 2); r = []
    for f, n, l, q in CV:
        im = shade_mid(f().copy()); im = words(im, *l, **q); brand(im, k, True, True)
        if k == 1: cv2.imwrite(n + ".jpg", im[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
        r.append(cv2.resize(im, (720, 1280), interpolation=cv2.INTER_AREA))
    cv2.imwrite("st/cov.png", np.hstack(r)[:, :, ::-1])
