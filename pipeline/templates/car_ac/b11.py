# in the cold part: the spray boils and takes the heat with it
from ac import *
from tl import S, E_
A, B = E_("b11"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    W = 46; Zs = (-9.5, 0, 9.5)
    for z in Zs: bx("ft", (-W / 2, W / 2, -3.4, 3.4, z - 1.7, z + 1.7), T.xl, .9)
    bm = bmesh.new(); n = 34
    for z in Zs[:-1] + (-19, 9.5):
        z0, z1 = z + 1.75, z + 7.75; L = [(bm.verts.new((-W / 2 + W * i / n, -3.3, z0 if i % 2 else z1)), bm.verts.new((-W / 2 + W * i / n, 3.3, z0 if i % 2 else z1))) for i in range(n + 1)]; [bm.faces.new((p, q, s, r)) for (p, q), (r, s) in zip(L, L[1:])]
    me = bpy.data.meshes.new("f"); bm.to_mesh(me); bm.free(); me.materials.append(T.alu); o = obj("f", me); so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = .07; R = random.Random(6); bub = xray("bub", (.85, .96, 1.), 1., .10, 1.3)
    for j, z in enumerate(Zs):
        s = 1 if j % 2 == 0 else -1; flow([(-s * W / 2, 0, z - .7), (0, 0, z - .7), (s * W / 2, 0, z - .7)], 90, T.liq if j == 2 else T.cold, 4.2, .28, 1.0, 20 + j, None, None, False, 14, 3, .5)
        for i in range(80):   # bubbles: born on the warm wall, grow, rise, join the gas
            x0 = R.uniform(-22, 22); t0 = S(85) - .6 + R.uniform(0, 5.6); d = R.uniform(.6, 1.1); y = R.uniform(-3.0, .5); rr_ = R.uniform(.5, 1.15); o = obj("bb", bead(1., (0, 0, 0), bub, 3)); rising = R.uniform(1.8, 2.4)
            for f in range(max(a, int(t0 * FPS) - 1), min(b, int((t0 + d) * FPS) + 1) + 1, 2): u = (f / FPS - t0) / d; key(o, f, loc=(x0 + s * 3.2 * u, y, z - 1.35 + rising * ei(u) * 1.05), sc=max(.001, rr_ * ease(u * 1.6) * (1 if u < .92 else 0)), hide=not 0 < u < 1)
            if not o.animation_data: o.hide_render = True
    for i in range(40):   # the heat of the air goes in through the fins
        x, k = R.uniform(-20, 20), R.randrange(3); z = Zs[k]; up = R.choice((-1, 1)); flow([(x + R.uniform(-2, 2), -14, z + up * 5.5), (x, -4, z + up * 4.2), (x, -2, z + up * 2.6), (x + .5, -1, z + up * .9)], 3, T.hot, 1.7, .24, .5, 60 + i, None, None, True, 3, 3)
    key3((0, 0, 0), 46, 1.1); alight((-12, -26, 4), (0, 0, 0), 10, 3.4, (.50, .80, 1.), 4); bokeh(0, 70, 2, 44, 50, 46, (1., 3.), 19, 2.3)
    c1 = S(89); cuts([(A, [(A, (-20, -28, 13), (-3, 0, 3), 42), (c1, (-9, -25, 7), (0, 0, 1), 44)]), (c1, [(c1 + .01, (-7, -14.5, 3.2), (-1, 0, .3), 48), (B, (4, -14, 2), (2.5, 0, .2), 50)])], a, b); focus([(A, (-3, -3, 4)), (c1 - .02, (-1, -3, 2)), (c1, (-1, -2.5, .4)), (B, (2, -2.5, .3))], 2.4); linear()
