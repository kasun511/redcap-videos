# zb: 2.95 to 6.8. 1959, two people, two mugs, a calendar with 14 days
from props import *
A, B = 2.95, 6.80; EXP = .55
def build(f0, f1):
    begin(f0, f1); desk(); dark(.05); area((1.9, 6.9, -1.45), (3.5, 7.4, -2.3), 20); lamp(2.1, DY, Z_CEIL - .05, 16); calendar()
    put(mug(DY + .10), 3.55); put(mug(DY - .055), 3.95, dur=.4); st = plain("string", (.6, .55, .45), .8); P = [(WX - .02, DY + 1.0 - i * .1, ZT + 1.12 - .12 * math.sin(i / 20 * math.pi)) for i in range(21)]; add(lambda b: [cyl(b, p, q, .002, 6) for p, q in zip(P, P[1:])], "string", st, 0)
    for i in range(1, 20, 2): x, y, z = P[i]; o = add(lambda b: heart(b, .085, .004, (0, 0, -.045)), "hrt", M.red if i % 4 == 1 else M.white, 0, (x - .006, y, z)); [key(o, f, rot=(math.radians(7) * math.sin(f / FPS * 2.2 + i), 0, 0)) for f in frames(f0 / FPS, f1 / FPS)]
    cu = add(lambda b: [setattr(v, "co", Vector((v.co.x * .062, v.co.y * .062, .018 + v.co.z * .018))) for v in bmesh.ops.create_cube(b, size=2.)["verts"]], "cush", paint("velvet", (.20, .02, .05), .9), 0, (XW - .42, DY - .21, ZT)); gold = paint("gold", (.80, .50, .14), .2, 1., .1)
    for k in (-1, 1): add(lambda b: tube(b, ring(.013, (.002 * k, .011 * k, .044)), .0021, True), "ringg", gold, 0, par=cu)
    cu.modifiers.new("ss", "SUBSURF").render_levels = 3; put(cu, 4.75)
    cuts([(2.95, [(2.95, (1.95, 7.75, -1.92), (3.6, 7.42, -2.02), 27), (4.6, (2.25, 7.55, -2.08), (3.6, 7.36, -2.12), 29), (6.8, (2.50, 7.40, -2.25), (3.5, 7.34, -2.36), 31)])], f0, f1); linear()
PTS = dict(cal=(WX, DY, ZT + .9))
