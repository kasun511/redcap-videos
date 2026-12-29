# sB.py: top of the unfinished pyramid. Four men push a block along its course until it sits exactly in its slot.
from man import *
SKINS = [(.27, .125, .06), (.16, .072, .035), (.32, .155, .078)]
FPS = 30; T0 = 0; DUR = 5.0
def path(t):                                   # x of the block's left edge -> slot at 0. steady push, slow down, touch, stop
    v, tb = .62, 3.1; te = 4.0                 # speed, start of braking, contact
    a = v / (te - tb); d = v * (te - tb) / 2
    if t < tb: return -(d + v * (tb - t))
    if t < te: return -(a * (te - t) ** 2 / 2)
    return 0.
def build(fr0, fr1, step=1):
    reset(); st = stone(); S = [rock(f"blk{i}", C - .012, C - .012, H - .006, i, st) for i in range(7)]; r = random.Random(4); wo = wood()
    def put(x, y, z, j=.012): o = obj("b", S[r.randrange(7)], (x, y, z), r.choice([0, math.pi])); return o
    # finished course under our feet (its top is z=0), then the steps of the face going down towards the camera side
    for k in range(1, 9):
        for ix in range(-11, 11):
            for iy in range(-1, 11):
                if k > 1 and iy > 1 : continue
                put((ix + .5 + ((iy * 7 + k * 3) % 5) * .2) * C, (iy - (k - 1) * .62) * C, -k * H)
    # the course being laid: rows behind are done, our row is done on the right
    for ix in range(-14, 14):
        for iy in range(2, 11): put((ix + .5 + (.5 if iy % 2 == 0 else .18)) * C, iy * C, 0)
    for ix in range(1, 11): put((ix + .5) * C, 1 * C, 0)
    blk = obj("mover", S[3], (0, C, 0))
    for f in range(fr0, fr1 + 1): blk.location = (path(f / FPS) + .5 * C, C, 0); blk.keyframe_insert("location", frame=f)
    Man.load(SKINS)
    men = []
    for i, (y, b, ph, dx) in enumerate([(-.42, 0, 0, 0), (.02, 1, .37, .1), (.45, 2, .71, .02)]): men.append((Man(b, cap=b != 1), y, Gait(0, .34, ph, back=-.0), dx))
    for f in range(fr0, fr1 + 1):
        t = f / FPS; x = path(t); face = x + .006
        for m, y, g, dx in men:
            bx = x - .86 - dx; ft = g.feet(bx); go = ease((4.0 - t) / .5); wy = C + y
            feet = [((a, wy + (.10 if i == 0 else -.10), m.ank + z), h) for i, (a, z, h) in enumerate(ft)]
            brea = .006 * math.sin(t * 9 + y * 7); hz_ = .62 + .1 * (y > .3) + .05 * dx * 10
            hands = [(face - .045, wy + .17, hz_ - .06), (face - .045, wy - .17, hz_ - .06)]
            m.pose(f, (bx, wy, 0), 0, (.26, .0, .80 + brea + .012 * math.sin((bx / .34) * math.pi * 2)), .78, feet, hands, head=-.35, palm=1, curl=.12, twist=.05 * math.sin(bx / .34 * math.pi))
            m.log = (m.miss, m.hmiss)
    print("reach errors (m):", [tuple(round(q, 3) for q in m.log) for m, *_ in men])
    desert(); far_pyramid(330, 900, -28, 230, 146, .5)
    chips(70, (-4, 4), (-1.4, .5), 0, mat=st)
    sun_sky(33, -62); c = cam(27)
    for f in range(fr0, fr1 + 1):
        t = f / FPS; u = ease(t / DUR); look(c, (-1.7 + 1.35 * u, -2.9 + .2 * u, 2.45 - .25 * u), (-.6 + 1.0 * u, 1.25, .5), f)
if __name__ == "__main__":
    a = [int(x) for x in sys.argv[2:4]]; build(*a); s = render_set(spp=int(sys.argv[4]) if len(sys.argv) > 4 else 20); s.frame_start, s.frame_end = a; import time
    for f in [int(q) for q in sys.argv[5].split(",")] if len(sys.argv) > 5 else range(a[0], a[1] + 1):
        s.frame_set(f); s.render.filepath = f"{sys.argv[1]}_{f:04d}.png"; q = time.time(); bpy.ops.render.render(write_still=True); print("frame", f, round(time.time() - q, 1), "s", flush=True)
