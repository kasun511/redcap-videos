import sys, time; from props import *
boot(540, 960, 2); t = .4
def a():
    S = Scene(); field(S, t); S.add(L["rockslab"], T(0, 0, 0)); S.add(Wd.B.disc, T(0, 1.55, 0) @ RX(PI / 2) @ g3S(1.9)); [elephant(S, T(-.2, 2.3 + 2.35 * i, 0) @ RY(.25 * (-1) ** i), t, i, .6 * (i == 3), 1) for i in range(4)]; rc(S, -2.6, 0, 1.2, .4, 1.0, t=t, mood="wow", look=(.4, -.3)); return draw(S, (3, 5.2, 24), (0, 5.2, 0), fov=38, sh=12, sc=(0, 5, 0))
def b():
    S = Scene(); field(S, t); S.add(L["ship"], T(0, 0, 0)); S.add(L["mast"], T(0, 0, 0)); S.add(L["sail1"], T(-.6, 4.1, 0)); S.add(L["sail2"], T(3.1, 3.6, 0)); return draw(S, (6, 5, 20), (0, 4, 0), fov=42, sh=12, sc=(0, 5, 0))
def c():
    S = Scene(); field(S, t); S.add(L["wshell"], T(-1, 1.2, 1) @ RZ(-PI / 2)); S.add(L["metro"], T(3, 3, -3) @ RY(-.4) @ g3S(.6)); S.add(L["pizza"], T(-1.4, 3.2, 0) @ RX(.7)); S.add(L["cutter"], T(1.2, 1.2, 2)); S.add(L["cuth"], T(1.2, 1.2, 2)); S.add(L["chef"], T(-1.5, 5.2, 0)); S.add(L["shovel"], T(-2.2, .1, 2)); S.add(L["lantern"], T(0, .1, 3)); mole(S, T(1.9, 0, 3.2) @ RY(-.3), t, wave=1); goat().draw(S, T(-.4, 5.0, -1) @ RY(1.1) @ g3S(.7), t); return draw(S, (0, 4, 13), (0, 3, 0), fov=42, sh=9, sc=(0, 3, 0))
def d():
    S = Scene(); field(S, t); S.add(L["panel"], T(0, 2, 0)); S.add(L["boot_"], T(-.3, 2, .2) @ RX(PI / 2)); S.add(L["lever"], T(-.3, 2, .3) @ RX(1.0) @ RZ(.4)); S.add(L["dial"], T(1.6, 4.2, .3)); S.add(L["needle"], T(1.6, 4.2, .45) @ RZ(-.5)); S.add(L["tubeH"], T(-2.4, 6.6, 0) @ AX); S.add(Wd.L["skull"], T(-1.5, .5, 2)); S.add(Wd.L["chest"], T(1.3, .5, 2)); S.add(Wd.L["bone"], T(0, .3, 3)); return draw(S, (0, 5, 14), (0, 4, 0), fov=42, sh=9, sc=(0, 3, 0))
cv2.imwrite("st/t2.png", np.hstack([f() for f in (a, b, c, d)])[:, :, ::-1])
