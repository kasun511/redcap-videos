# ze: 19.75 to 24.25. the phone is dead, the radio talks
from props import *
A, B = 19.75, 24.25; EXP = .55
def build(f0, f1):
    begin(f0, f1); radio(); dark(.05); L = lamp(2.1, DY, Z_CEIL - .05, 20); area((2.0, 6.6, -1.6), (3.5, 7.5, -2.5), 12)
    p = add(lambda b: box(b, -.005, .005, -.040, .040, 0, .165), "phone", M.blk, .004, (XW - .56, DY - .52, ZT + .004)); p.rotation_euler = (0, math.radians(16), 0); sc = glow("scr", (.35, .55, .9), 3.); e = sc.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; add(lambda b: box(b, -.0062, -.0052, -.036, .036, .008, .157), "screen", sc, 0, par=p); ic = glow("icon", (1., .10, .06), 7.); ie = ic.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; wh = glow("iw", (.9, .95, 1.), 6.); we = wh.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    add(lambda b: [box(b, -.0070, -.0062, .020 - i * .014 - .004, .020 - i * .014 + .004, .070, .070 + .012 + .011 * i) for i in range(4)], "barsp", wh, 0, par=p); add(lambda b: cyl(b, (-.0076, .030, .062), (-.0076, -.034, .122), .0022, 8), "slash", ic, 0, par=p); boxes("stand", [(XW - .555, XW - .515, DY - .56, DY - .48, ZT, ZT + .05)], M.wood, .004)
    for q, a, b_ in ((e, 3., .0), (ie, 7., 0.), (we, 6., 0.)):
        for t, k in ((f0 / FPS, 1), (20.80, 1), (20.84, .2), (20.90, .8), (20.98, 0), (f1 / FPS, 0)): q.default_value = b_ + (a - b_) * k; q.keyframe_insert("default_value", frame=int(t * FPS))
    le = M.led2.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for f in range(f0, f1 + 1, 2): t = f / FPS; le.default_value = 1.5 + (6.5 * (.45 + .55 * abs(noise.noise(Vector((t * 7, 0, 0))) * 2)) if t > 21.3 else 0); le.keyframe_insert("default_value", frame=f)
    cuts([(19.75, [(19.75, (2.50, 6.95, -2.26), (3.05, 6.87, -2.44), 30), (21.0, (2.44, 6.98, -2.28), (3.05, 6.88, -2.44), 30), (21.9, (2.28, 7.22, -2.12), (3.4, 7.30, -2.37), 25), (24.25, (2.52, 7.32, -2.24), (3.4, 7.30, -2.37), 27)])], f0, f1); linear()
PTS = dict(ph=(XW - .56, DY - .52, ZT + .19), ra=(XW - .3, DY - .1, ZT + .33))
