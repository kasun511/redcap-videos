# e1: 39.0 to 45.25. breath turns into water on the wall
from props import *
A, B = 39.00, 45.26; EXP = .6
def build(f0, f1):
    begin(f0, f1); dark(.05); lamp(2.1, DY, Z_CEIL - .05, 18); area((3.0, 6.3, -1.45), (3.6, 7.5, -2.1), 9, (1, .85, .65), .25); area((3.1, 8.5, -1.7), (3.6, 7.4, -2.0), 5, (.7, .82, 1.), .3); r = random.Random(6)
    m, t_, s_ = nt("dropw"); s_.inputs["Base Color"].default_value = (.20, .20, .19, 1); s_.inputs["Roughness"].default_value = .02; s_.inputs["Coat Weight"].default_value = 1.; s_.inputs["Specular IOR Level"].default_value = 1.; wet = plain("wetc", (.27, .255, .23), .16); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1.); me = bpy.data.meshes.new("drop"); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth()
    for i in range(950):
        y, z = DY + r.uniform(-.55, .55), -2.05 + r.uniform(-.75, .75); k = r.uniform(.0018, .0065) * (1 + .8 * (r.random() < .12)); t0 = 37.9 + 4.2 * r.random() ** 1.3; o = obj("dr", me, (WX + .003, y, z))
        for f in range(f0, min(f1, int((t0 + 2.2) * FPS)) + 1, 6): u = ease((f / FPS - t0) / 2.); key(o, f, sc=(k * .55 * u + 1e-5, k * u + 1e-5, k * 1.08 * u + 1e-5))
    for i in range(24):                                          # the heavy ones run down and leave a wet track
        y, z0 = DY + r.uniform(-.42, .42), -1.55 + r.uniform(-.25, .20); t0 = 40.45 + i * .165 + r.uniform(0, .1); k = r.uniform(.0065, .0105); o = obj("run", me); v = r.uniform(.20, .40); D = []; wx = lambda d: y + .010 * noise.noise(Vector((d * 7, i * 3.1, 0))) + .004 * noise.noise(Vector((d * 23, i, 4)))
        for f in range(f0, f1 + 1):
            u = f / FPS - t0; g = ease((u + 1.) / 1.); d = 0 if u < 0 else min(1.35, v * max(0, u - .10 * math.sin(u * 7 + i) + .10 * math.sin(i))); d = max(d, D[-1] if D else 0); D.append(d); key(o, f, loc=(WX + .002, wx(d), z0 - d), sc=(k * .7 * g + 1e-5, k * g + 1e-5, k * (1.25 if u > 0 else 1.05) * g + 1e-5))
        for q in range(int(D[-1] / .02)):
            a = q * .02; st = add(lambda b: tube(b, [(0, wx(a + e) - y, -a - e) for e in (-.0101, 0, .01, .02, .0301)], k * .42, n=10, caps=False), "streak", wet, 0, (WX - k * .30, y, z0)); f = f0 + next(n for n, d in enumerate(D) if d >= a + .02); key(st, F0[0], hide=True); key(st, f, hide=False)
    cuts([(39.0, [(39.0, (2.35, 6.80, -1.72), (3.6, 7.42, -1.93), 30), (41.4, (2.85, 7.08, -1.88), (3.6, 7.42, -2.0), 36), (45.26, (2.92, 7.18, -2.12), (3.6, 7.42, -2.22), 36)])], f0, f1); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_distance = .82; c.dof.aperture_fstop = 8.; linear()
PTS = dict(a=(0, 0, 0))
