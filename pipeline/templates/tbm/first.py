from kit import *; from land import *
boot(1080, 1920, 2); B = Wd.B
def a():
    S = Scene(); front(S, tomb=6.2); groundtop(S); street(S, 0, bus=-7.4, clock=-1.0, skipx=()); clouds(S, 0); S.add(up(cyl(4.6, .1, n=48).mt('wetc')), AZ @ T(0, -.75, 0), flags=1); B.spin(S, AZ, .30); S.add(Wd.L["gbase"], T(2.6, YS, -.75)); S.add(Wd.L["grave"], T(2.6, YS + 1.35, -.75)); Wd.R.draw(S, M=T(.7, YS, -.65) @ RY(.55) @ g3S(.586), t=.3, mood="worried", look=(.1, .25), hands=[(.45, 1.75, .62), (-.35, 1.7, .62)]); S.add(Wd.L["flowers"], pt(T(.7, YS, -.65) @ RY(.55) @ g3S(.586), (.05, 1.8, .75)) @ np.eye(3) if False else T(1.05, YS + .95, -.35) @ g3S(.75)); return draw(S, (2.0, 8.2, 31), (0.1, 3.0, 0), fov=39, sh=16, sc=(0, 6, -3), ao=(1.0, 1.0))
def b():
    S = Scene(); X = 4.0; earth(S, X + .4); groundtop(S); street(S, 0, cx=-3, bus=-8, cab=3); clouds(S, 0); W = T(X, 0, 0) @ AX; B.spin(S, W, .5); B.body(S, W, True, jack=.6); B.screw(S, T(X, 0, 0), 1.0)
    for k in range(6): S.add(B.ringH[k % 2], T(X - 7.2 - .6 - k * LR, 0, 0) @ AX)
    Wd.R.draw(S, M=T(X - 6.6, -4.3, -1.3) @ RY(.35) @ g3S(.586), t=.3, mood="happy", hands=[(.75, 3.7, .3), None]); return draw(S, (10.5, 6.5, 27), (-1.2, .9, 0), fov=41, sh=16, sc=(-2, 3, -3), ao=(1.0, 1.0))
def c():
    S = Scene(); W = AX; B.body(S, W, False, jack=1.2)
    for k in range(7): S.add(B.ringF[k % 2], T(-8.2 - k * LR, 0, 0) @ AX, flags=1)
    B.erector(S, W, 2.0, .75, 3); Wd.R.draw(S, M=T(-11.6, -4.3, 1.55) @ RY(-PI / 2 - .55) @ g3S(.586), t=.3, mood="joy", look=(.0, -.05), hands=[(.95, 3.5, .35), (-.6, 1.9, .5)]); return draw(S, (-19.6, -.9, -.6), (-6, .15, 0), fov=60, sh=9, sc=(-10, 0, 0), ao=(.8, 1.0), p1=((-13, 3.2, 1.5), (.9, .75, .5), 6.0), Lc=(.80, .77, .70), sky=(.58, .61, .70), gnd=(.44, .40, .40))
R = [f() for f in (a, b, c)]; [brand(r) for r in R]; im = np.hstack([cv2.resize(r, (720, 1280), interpolation=cv2.INTER_AREA) for r in R]); cv2.imwrite("st/first_look.jpg", im[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
