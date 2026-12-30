# zf: 24.2 to 28.75. a thermometer on the wall climbs
from props import *
A, B = 24.20, 28.75; EXP = .55
def build(f0, f1):
    begin(f0, f1); desk(); dark(.05); lamp(2.1, DY, Z_CEIL - .05, 26); area((2.2, 6.7, -1.7), (3.58, 7.4, -2.1), 9); area((2.4, 8.3, -2.6), (3.58, 7.4, -2.1), 6, (1, .45, .2)); z0 = ZT + .20; H = .92; T0, T1 = z0 + .28, z0 + .62
    add(lambda b: box(b, -.022, 0, -.11, .11, 0, H), "board", paint("enam", (.72, .70, .62), .35, 0, .06), .012, (WX, DY, z0)); ink = plain("ink", (.02, .02, .02), .5)
    add(lambda b: [box(b, -.0245, -.021, .030 if i % 5 else .020, .046, .17 + i * .0232, .1712 + i * .0232 + (.001 if i % 5 else .0025)) for i in range(29)], "tk", ink, 0, (WX, DY, z0)); [text(str(10 + 5 * i), .036, ink, (WX - .024, DY + .076, z0 + .172 + i * .116)) for i in range(6)]; text("°C", .045, ink, (WX - .024, DY - .055, z0 + .855))
    g = plain("tube", (.55, .57, .58), .06); add(lambda b: [cyl(b, (-.030, 0, .10), (-.030, 0, .86), .012, 24)], "tube", g, 0, (WX, DY, z0)); red = glow("merc", (.9, .03, .02), .9); add(lambda b: bmesh.ops.create_uvsphere(b, u_segments=32, v_segments=20, radius=.030, matrix=Matrix.Translation((-.032, 0, .085))), "bulbt", red, 0, (WX, DY, z0)); L = 1.
    c = add(lambda b: cyl(b, (-.034, 0, 0), (-.034, 0, 1.), .0095, 20), "merc", red, 0, (WX, DY, z0 + .10)); lv = lambda c_: .072 + (c_ - 10) / 5 * .116
    for f in range(f0, f1 + 1): t = f / FPS; v = 18.5 + 7.7 * ease((t - 24.9) / 2.6); key(c, f, sc=(1, 1, lv(v)))
    cuts([(24.2, [(24.2, (2.05, 7.9, -2.05), (3.58, 7.42, -1.86), 24), (25.6, (2.35, 7.62, -2.0), (3.58, 7.40, -1.86), 27), (28.75, (2.52, 7.30, -1.92), (3.58, 7.40, -1.83), 28)])], f0, f1); linear()
lv = lambda c_: ZT + .20 + .10 + .072 + (c_ - 10) / 5 * .116
PTS = dict(a=(WX - .03, DY - .10, lv(18.5)), b=(WX - .03, DY - .10, lv(26.2)))
