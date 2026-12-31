# m1: 102.0 to 105.4 the door shuts
from mod import *
A, B = 102.00, 105.40; EXP = .6
def build(f0, f1):
    begin(f0, f1); d = door(104.05); dark(.05); L = lamp(0, 1.4, Z_CEIL - .05, 22, .3); exit_shaft(); area((3.2, -1.2, -1.6), (0, -.6, -2.2), 40, (.75, .85, 1.), .8)
    w = add(lambda b: [tube(b, ring(.17, (0, .13, 0), "y"), .014, True)] + [cyl(b, (0, .13, 0), (.17 * math.cos(p), .13, .17 * math.sin(p)), .011, 10) for p in (.5, 2.59, 4.69)] + [cyl(b, (0, .04, 0), (0, .15, 0), .028, 20)], "wheel2", M.steel, 0, (.48, 0, 1.02), d)
    for f in frames(f0 / FPS, f1 / FPS): key(w, f, rot=(0, -2 * math.pi * 1.25 * ease((f / FPS - 104.15) / .95), 0))
    for z in (.45, 1.02, 1.60):
        b_ = add(lambda b: [box(b, -.02, .20, .055, .085, -.03, .03)], "bolt", M.steel, .006, (.70, 0, z), d); add(lambda b: [box(b, -.035, .0, .05, .10, -.05, .05), box(b, .10, .13, .05, .10, -.05, .05)], "guide", M.dsteel, .004, (.66, 0, z), d)
        for f in frames(f0 / FPS, f1 / FPS): key(b_, f, loc=(.60 + .13 * ease((f / FPS - 104.3) / .7), 0, z))
    cuts([(102.0, [(102.0, (-.28, 1.75, -1.95), (.12, -.4, -2.2), 19), (104.0, (-.22, 1.45, -2.05), (.05, -.4, -2.25), 20), (105.4, (-.05, 1.0, -2.15), (.06, -.4, -2.28), 21)])], f0, f1); linear()
PTS = dict(a=(0, 0, 0))
