# zl: 55.1 to 61.45. eight bottles: four to drink, four for everything else
from props import *
A, B = 55.10, 61.45; EXP = .55
def build(f0, f1):
    begin(f0, f1); desk(); dark(.05); lamp(2.1, DY, Z_CEIL - .05, 18); area((1.9, 6.9, -1.5), (3.4, 7.4, -2.4), 14); area((2.6, 8.6, -1.9), (3.3, 7.4, -2.4), 5, (.7, .82, 1.)); m = paint("water", (.10, .30, .50), .12, 0, .06); x = XW - .42
    for i in range(8):
        y = DY + .42 - i * .12; o = bottle(x, y, m); put(o, 56.25 + i * .16, (-.5, 0, .10), .36); L = i < 4; y1 = DY + .56 - i * .105 if L else DY - .24 - (i - 4) * .105; t0 = (58.55 if L else 59.35); 
        for f in frames(t0 - .02, t0 + .50): u = ease((f / FPS - t0) / .48); key(o, f, loc=(x, y + (y1 - y) * u, ZT))
    g = mug(DY + .06, XW - .40, M.jug, False); g.location.y = DY + .10; g["dest"] = list(g.location); put(g, 59.0, (0, 0, .5), .4)
    so = add(lambda b: box(b, -.028, .028, -.045, .045, 0, .032), "soap", paint("soap", (.62, .66, .42), .35, 0, .05), .012, (XW - .42, DY - .10, ZT), seg=4); put(so, 59.85, (0, 0, .5), .4)
    tw = add(lambda b: [box(b, -.05, .05, -.07, .07, .022 * i, .022 * i + .019) for i in range(4)], "towel", M.cloth, .008, (XW - .22, DY - .10, ZT), seg=3); put(tw, 60.05, (0, 0, .5), .4)
    cuts([(55.1, [(55.1, (1.95, 7.9, -2.02), (3.3, 7.42, -2.40), 27), (57.4, (1.75, 7.42, -2.10), (3.3, 7.40, -2.34), 23), (58.6, (1.45, 7.41, -2.10), (3.3, 7.40, -2.32), 22), (61.45, (1.58, 7.38, -2.14), (3.3, 7.385, -2.32), 23)])], f0, f1); linear()
PTS = dict(l=(XW - .42, DY + .40, ZT + .32), r=(XW - .42, DY - .40, ZT + .32))
