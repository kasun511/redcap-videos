# pr.py: 71.1 to 80.3 s. a hundred rays, then ten, then one
from sect import *
A, B = 71.08, 80.35; EXP = .42; M1 = -.455
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); section(); yard(.05); sky(40, -118, 4.4, .19); r = random.Random(7); ray = glow("ray", (.35, 1., .10), 22.); sp = glow("spk", (.55, 1., .20), 60.); bm = bmesh.new(); cyl(bm, (0, 0, 0), (0, 0, .24), .0042, 8); o = fin(bm, "r", ray, 0); rm = o.data; bpy.data.objects.remove(o); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.012); o = fin(bm, "s", sp, 0); sm = o.data; bpy.data.objects.remove(o); V = 3.1; n = 0
    for i in range(820):
        t0 = 71.0 + i * .0110; x = r.uniform(-.92, .92); q = r.random(); z1 = -r.uniform(.02, .44) * r.uniform(.6, 1) if q > .10 else (-.47 - r.uniform(0, .43) if q > .011 else -.93 - r.uniform(0, .26)); z0 = 1.15; dx = .10; o = obj("ray", rm, (0, 0, 0)); T = (z0 - z1) / V; f_0, f_1 = int(t0 * FPS), int((t0 + T) * FPS); key(o, f0, hide=t0 * FPS > f0); f_0 > f0 and key(o, f_0, hide=False); y = -.05 - r.uniform(0, .05)
        for f in frames(t0, t0 + T): z = z0 - V * (f / FPS - t0); key(o, f, loc=(x + dx * (z0 - z), y, z), rot=(0, .10, 0), sc=(1, 1, 1))
        if f_1 > f1: continue
        key(o, f_1, hide=True); s = obj("spk", sm, (x + dx * (z0 - z1), y, z1)); key(s, f0, hide=True); key(s, f_1, hide=False); [key(s, f_1 + d, sc=1 - d / 13) for d in (0, 4, 8, 12)]; key(s, f_1 + 12, hide=True)
    o = obj("ray", rm); [key(o, f, loc=(.12, -.06, 1.1 - V * .8 * (f / FPS - 78.1))) for f in frames(78.1, 79.35)]; key(o, f0, hide=True); key(o, int(78.1 * FPS), hide=False); key(o, int(79.35 * FPS), hide=True)
    cuts([(71.08, [(71.08, (.0, -1.75, .52), (0, .4, .02), 22), (72.4, (0, -1.72, -.02), (0, .3, -.22), 23), (74.1, (0, -1.70, -.12), (0, .3, -.30), 23), (75.1, (0, -1.68, -.52), (0, .3, -.66), 23), (76.2, (0, -1.68, -.60), (0, .3, -.72), 23), (77.0, (0, -1.70, -.98), (0, .3, -1.10), 23), (78.1, (0, -1.9, -1.10), (0, .3, -1.22), 22), (80.35, (0, -2.65, -1.25), (0, .4, -1.42), 21)])], f0, f1); linear()
PTS = dict(a0=(-.62, -.10, 0), a1=(-.62, -.10, -.455), a2=(-.62, -.10, Z_ROOF), a3=(-.62, -.10, Z_CEIL), room=(0, -.1, -1.75))
