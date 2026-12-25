# covers.py : three covers, 1080 x 1920, words in the middle (y 812-1274)
import sys; import film; from film import *; import sc1, sc2; from sc2 import *
def words(im, l1, l2, l3, acc=(1.0, .84, .12), chip=(.86, .13, .12), y0=812, s1=88, s2=150, s3=74, rot=-2.6):
    W_, H_ = 1080, 1920; sf_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); c = cairo.Context(sf_); c.translate(540, 1045); c.rotate(math.radians(rot)); c.translate(-540, -1045); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def fit(s, sz, mx=980):
        e = textpath(c, s, sz); return sz * min(1, mx / e.x_advance)
    def put(s, sz, y, col, ow=.24):
        sz = fit(s, sz); e = textpath(c, s, sz); x = 540 - e.x_advance / 2
        c.move_to(x, y + sz * .06); c.text_path(s); c.set_line_width(sz * ow); c.set_source_rgba(.05, .03, .06, .96); c.stroke_preserve(); c.fill(); c.move_to(x, y); c.text_path(s); c.set_line_width(sz * ow); c.set_source_rgba(.05, .03, .06, 1); c.stroke(); c.move_to(x, y); c.text_path(s); c.set_source_rgb(*col); c.fill(); return sz
    put(l1, s1, y0 + 92, (1, 1, 1)); z = put(l2, s2, y0 + 252, acc, .20); sz = fit(l3, s3, 900); e = textpath(c, l3, sz); w3, h3 = e.x_advance + 70, sz * 1.62; x, y = 540 - w3 / 2, y0 + 312
    for dx, dy, col in ((0, 10, (.05, .03, .06)), (0, 0, chip)):
        r = 22; c.new_path(); c.arc(x + dx + w3 - r, y + dy + r, r, -math.pi / 2, 0); c.arc(x + dx + w3 - r, y + dy + h3 - r, r, 0, math.pi / 2); c.arc(x + dx + r, y + dy + h3 - r, r, math.pi / 2, math.pi); c.arc(x + dx + r, y + dy + r, r, math.pi, 1.5 * math.pi); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_line_width(9); c.set_source_rgb(.05, .03, .06); c.stroke()
    textpath(c, l3, sz); c.move_to(540 - e.x_advance / 2, y + h3 / 2 + sz * .36); c.set_source_rgb(1, 1, 1); c.show_text(l3); a = np.ndarray((H_, W_, 4), "u1", sf_.get_data()); paste(im, a, W_ / 2, H_ / 2); return im
def shade_mid(im):  # a soft dark band so the words stand out
    y = np.arange(1920, dtype="f4"); k = .42 * np.exp(-((y - 1045) / 250) ** 4); im[:] = (im * (1 - k[:, None, None]) + np.array([16, 10, 20], "f4") * k[:, None, None]).astype("u1"); return im
def fin(im, name): brand(im, 1, True, True); cv2.imwrite(name + ".png", im[:, :, ::-1]); cv2.imwrite(name + ".jpg", im[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90]); return im
def A():
    S = Scene(); Wd.C.world(S, 4.0, .4); th = 2.2; B, Me = Wd.C.draw(S, np.eye(4), .32, 1.0, th, mood="joy", look=(.15, -.02), arms=[(.70, 3.55, .55), (-.30, 1.98, .82)])
    for i, (r, ag, dy) in enumerate([(.95, .16, .5), (.80, .42, .9), (1.0, .10, .35), (.85, .30, .75)]): fireball(S, pt(Me, (XS4[i] * 1.0, 4.7 + dy, -.2)), r * 1.05, ag + .06, i + 21, n=13, up_=.6)
    stars(S, pt(Me, (2.6, 5.2, .9)), .16, 7, 1.6, .17, .6, 9); return draw(S, (7.6, 4.0, 6.6), (.72, 1.30, 0), fov=41, sh=8.0, sc=(0, 2, 0))
def Bc():
    S = Scene(); Wd.G.draw(S); table(S, wide=1.38); th = 5.05; eng4(S, th, M4, t=1.0, fire=True, water=1, oil=.8); a0 = pt(M4, (4.25, 0, 0)); handle(S, th); M = T(a0[0] + .05, a0[1], a0[2]) @ RX(th) @ T(0, .48, 0) @ RZ(PI) @ RY(-PI / 2 + .9) @ g3S(.92) @ T(0, -4.0, -.25)
    M = T(1.75, 3.05, 1.6) @ RZ(-.55) @ RY(-.35) @ RX(-.25) @ g3S(1.12) @ T(0, -2.2, 0); Wd.R.draw(S, M=M, t=.4, mood="scared", hands=[(1.05, 3.7, .35), (-1.05, 3.55, .4)], feet=[(.75, .25, .45), (-.65, .55, -.35)], look=(.0, -.05), crouch=.05)
    stars(S, (1.6, 3.6, 1.2), .20, 12, 2.6, .20, .6, 6); q = np.linspace(-.6, 4.4, 40); arrow(S, "cv", [(1.75 + 2.05 * math.cos(z), 3.25 + 2.05 * math.sin(z), 1.1) for z in q], .13, "arrowy", 1.0, 2.2); return draw(S, (3.0, 3.6, 10.6), (1.45, 1.9, 0), fov=42, sh=7.5)
def Cc():
    if not hasattr(Wd, "goat"): Wd.goat = Goat()
    S = Scene(); Wd.G.draw(S); J = T(1.12, .85, -.6) @ RY(-.28) @ RZ(-.18); table(S, J, legs=[.5, -.4, -.6, .4]); eng(S, .9, J, cyc=.9, fire=.22, seed=3); Wd.goat.draw(S, T(-1.32, .85, .9) @ RY(.62) @ RX(-.30) @ g3S(1.38), .3, legs=[-.8, -.6, .9, .7], look=.45, nod=.05); puffs(S, (-1.1, .15, 1.2), .22, 9, .26, 1.6, .1, .6, "smokew", 5); puffs(S, (1.4, .15, .8), .22, 9, .26, 1.6, .1, .6, "smokew", 8)
    Wd.R.draw(S, pos=(-.10, 2.47, -4.6), yaw=.05, t=.4, mood="scared", hands=[(.52, 3.75, .32), (-.52, 3.75, .32)], look=(.15, 0)); return draw(S, (.9, 2.7, 13.0), (.02, 1.75, 0), fov=42, sh=7.5)
if __name__ == "__main__":
    boot(1080, 1920, 2); carinit(); o = "/home/claude/kb/motor/"; r = []
    for f, n, l in ((A, "cover_A", ("YOUR CAR MAKES", "100 EXPLOSIONS", "EVERY SECOND")), (Bc, "cover_B", ("OLD ENGINES COULD", "BREAK YOUR ARM", "WHEN YOU STARTED THEM")), (Cc, "cover_C", ("MY ENGINE THINKS", "IT IS A GOAT", "AND I KNOW WHY"))): im = shade_mid(f().copy()); im = words(im, *l); r.append(cv2.resize(fin(im, o + n), (540, 960), interpolation=cv2.INTER_AREA))
    cv2.imwrite("st/cov.png", np.hstack(r)[:, :, ::-1])
