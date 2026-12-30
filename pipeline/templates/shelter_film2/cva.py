# cover A: 1959. two mugs, two rings, a calendar with 13 crosses and a heart
from props import *
A, B = 0, .1; EXP = .7
def build(f0, f1):
    begin(f0, f1); desk(); dark(.05); area((1.9, 6.7, -1.5), (3.5, 7.4, -2.2), 26); area((2.2, 8.6, -2.0), (3.5, 7.4, -2.3), 9, (1, .55, .45)); lamp(2.1, DY, Z_CEIL - .05, 12); calendar(DY, ZT + .56, .78, .48, marks=[-1.] * 13); mug(DY + .19, XW - .44).scale = (1.7,) * 3; mug(DY - .06, XW - .44).scale = (1.7,) * 3; st = plain("string", (.6, .55, .45), .8); P = [(WX - .02, DY + .7 - i * .07, ZT + 1.02 - .10 * math.sin(i / 20 * math.pi)) for i in range(21)]; add(lambda b: tube(b, P, .002), "string", st, 0)
    for i in range(1, 20, 2): x, y, z = P[i]; add(lambda b: heart(b, .10, .004, (0, 0, -.05)), "hrt", M.red if i % 4 == 1 else M.white, 0, (x - .006, y, z))
    cu = add(lambda b: [setattr(v, "co", Vector((v.co.x * .062, v.co.y * .062, .018 + v.co.z * .018))) for v in bmesh.ops.create_cube(b, size=2.)["verts"]], "cush", paint("velvet", (.20, .02, .05), .9), 0, (XW - .50, DY - .28, ZT)); cu.scale = (1.5,) * 3; cu.modifiers.new("ss", "SUBSURF").render_levels = 3; gold = paint("gold", (.80, .50, .14), .2, 1., .1)
    for k in (-1, 1): add(lambda b: tube(b, ring(.013, (.002 * k, .011 * k, .044)), .0021, True), "ringg", gold, 0, par=cu)
    cuts([(0, [(0, (2.0, 7.42, -2.05), (3.58, 7.40, -2.04), 27), (.1, (2.0, 7.42, -2.05), (3.58, 7.40, -2.04), 27)])], f0, f1); linear()
PTS = dict(a=(0, 0, 0))
