import sys, time; from kit import *; from land import *
boot(540, 960, 2); B = Wd.B
def one(): # front view, hook idea
    S = Scene(); front(S, tomb=6.4); groundtop(S); street(S, 0, bus=-3.0, clock=6.5); clouds(S, 0); B.spin(S, AZ, .3); Wd.L and S.add(Wd.L["gbase"], T(1.9, YS, -.75)); S.add(Wd.L["grave"], T(1.9, YS + 1.35, -.75)); Wd.R.draw(S, M=T(-.3, YS, -.7) @ RY(.5) @ g3S(.586), t=.3, mood="worried", capoff=None); return draw(S, (1.5, 6.5, 31), (0, 2.3, 0), fov=38, sh=16, sc=(0, 6, -3), ao=(1.0, 1.0))
def two(): # side section
    S = Scene(); X = 4.0; earth(S, X + .4); groundtop(S); street(S, 0, cx=-3, bus=-8, cab=3, clock=2); W = T(X, 0, 0) @ AX; B.spin(S, W, .5); B.body(S, W, True, jack=.6); B.screw(S, T(X, 0, 0), 1.0)
    for k in range(4): S.add(B.ringH[k % 2], T(X - 7.2 - .6 - k * LR, 0, 0) @ AX)
    Wd.R.draw(S, M=T(X - 6.3, -4.1, -1.9 + 1.0) @ RY(.6) @ g3S(.586), t=.3, mood="happy"); return draw(S, (9, 5.5, 30), (-2.5, 1.0, 0), fov=40, sh=16, sc=(-2, 3, -3), ao=(1.0, 1.0))
def three(): # wheel three quarter
    S = Scene(); B.spin(S, AZ @ np.eye(4), .2); B.body(S, AZ, False); return draw(S, (9, 5, 13), (0, 0, -2.6), fov=44, sh=9, sc=(0, 0, -3), ao=(.8, 1.0))
def four(): # inside, looking forward
    S = Scene(); W = T(0, 0, 0) @ AX; B.body(S, W, False, jack=1.2)
    for k in range(6): S.add(B.ringF[k % 2], T(-8.2 - k * LR, 0, 0) @ AX, flags=1)
    B.erector(S, W, 2.2, .7, 3); Wd.R.draw(S, M=T(-13.5, -4.1, .8) @ RY(PI / 2) @ g3S(.586), t=.3, mood="happy"); return draw(S, (-19.5, -.6, .3), (-6, -.2, 0), fov=62, sh=9, sc=(-10, 0, 0), ao=(.8, 1.0), p1=((-13, 3.2, 1.5), (.9, .75, .5), 6.0), Lc=(.75, .72, .66), sky=(.55, .58, .68), gnd=(.42, .38, .38))
R = []; 
for f in (one, two, three, four): t0 = time.time(); R.append(f()); print(f.__name__, round(time.time() - t0, 2), "s", draw.tris)
cv2.imwrite("st/t1.png", np.hstack(R)[:, :, ::-1])
