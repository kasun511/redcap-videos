import sys; from dkit import *
boot(540, 960, 2); r = []
def sh(f, e, a, fov=40, **k): S = Scene(); f(S); im = draw(S, e, a, fov=fov, **{**dict(sh=16, sc=(0, 3, 0)), **k}).copy(); r.append(im)
I = np.eye(4)
def a1(S): road(S, 0); car(S, I, 0, gl=1, driver=dict(hands=[(.30, 2.05, 1.05), (-.62, 2.92, .42)]), goat=True, beltm="beltm"); held(S, 1, RY(PI / 2 + .5), .95); tower(S, T(14, 0, 10.5) @ AX, .5)
sh(a1, (13, 7, -9), (1, 3, 0)); sh(a1, (9.5, 5.5, -1.2), (-.6, 3.0, -.4), 34); sh(a1, (-14, 9, -10), (6, 4, 3), 46)
def a2(S): road(S, 0, cross=0, glow=True); light(S, T(9.4, 0, 9.4) @ AX, "r"); car(S, T(-17, 0, 0), 0, gl=9); car(S, T(-25, 0, 4.6), 0, "caro", gl=6, o=1); tower(S, T(-13, 0, 10.5) @ AX, .5, lid=.4)
sh(a2, (-34, 12, -13), (-4, 3, 1), 44)
def a3(S): tower(S, T(0, 0, 0), .5, look=(-.1, -.1), lid=.35, brow=.3); rcs(S, -3.4, 0, .5, .5, t=0); Wd.off.draw(S, M=T(3.4, 0, .5) @ RY(-.4), t=0.); S.add(L["ground"], T(0, -.05, 0), flags=1)
sh(a3, (3, 6, 20), (0, 4.4, 0), 36)
photo_boot(); cv2.imwrite("st/ph.jpg", np.hstack([cv2.resize(Wd.__dict__["im_" + n], (400, 400)) for n in ("phone", "banana", "belt", "text", "light", "over", "plate")])[:, :, ::-1]); cv2.imwrite("st/t1.jpg", np.hstack(r)[:, :, ::-1])
