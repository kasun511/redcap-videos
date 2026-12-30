# ps.py: 0 to 4.4 s and 10.1 to 18.3 s. an evening in the garden, the flash, the cloud, the fallout
from night import *
A, B = 0, 4.42; EXP = .75; TF = 1.42
def build(f0, f1, part=1):
    reset(); F0[0], F1[0] = f0, f1; mats(); gm = ground_m(); me = bpy.data.meshes.new("lawn"); n = 60; g = np.linspace(-1, 1, n); g = np.sign(g) * (np.abs(g) * 30 + np.abs(g) ** 4 * 3500); me.from_pydata([(x, y, 0) for x in g for y in g], [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); me.materials.append(gm); obj("lawn", me)
    meadow((-15.6, 12.6), (-12, 17), skip=lambda x, y: (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8), h=.10, n=300); yard(.55); sk = evening(3.4)
    lit = [m for m in bpy.data.materials if m.name.split(".")[0].endswith("_w")]; dl = bpy.data.lights["door"]
    if part == 1:
        cloud(-140, 1300, 1150, TF, 1.); flash(TF)
        for f in range(f0, f1 + 1): T = f / FPS - TF; sk.default_value = 3.4 + (0 if T < 0 else 42 * min(1, T / .04) * math.exp(-max(0, T - .04) / .30) + 2.2 * math.exp(-T / 2.5)); sk.keyframe_insert("default_value", frame=f)
        cs = bpy.data.lights.new("cs", "SUN"); cs.energy = 2.2; cs.color = (1, .60, .32); cs.angle = .3; co_ = link(bpy.data.objects.new("cs", cs)); co_.rotation_euler = Vector((-.8, .25, .35)).to_track_quat("Z", "Y").to_euler()
        for m in lit:                               # the power goes out
            i = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; v = i.default_value
            for f, k in ((f0, 1), (int(2.94 * FPS), 1), (int(2.96 * FPS), .15), (int(3.03 * FPS), .8), (int(3.07 * FPS), 0), (f1, 0)): i.default_value = v * k; i.keyframe_insert("default_value", frame=f)
        for f, k in ((f0, 90), (int(2.94 * FPS), 90), (int(3.07 * FPS), 0), (f1, 0)): dl.energy = k; dl.keyframe_insert("energy", frame=f)
        cuts([(0, [(0, (2.6, -5.6, 1.25), (-1.0, 17, 4.4), 23), (1.4, (2.2, -4.6, 1.35), (-1.4, 17, 4.9), 23), (4.42, (1.3, -2.6, 1.7), (-2.6, 17, 6.6), 22)])], f0, f1); c = bpy.context.scene.camera; r = random.Random(1)
        for f in frames(TF + .9, 4.42): T = f / FPS - TF - .9; k = .05 * math.exp(-T / .7); c.location += Vector((r.uniform(-k, k), 0, r.uniform(-k, k))); c.keyframe_insert("location", frame=f)
    else:
        for m in lit: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0
        dl.energy = 0; cloud(-140, 1300, 1150, 2.6, .8, hot=.8); l = bpy.data.lights.new("fire", "SUN"); l.energy = 2.4; l.color = (1, .50, .22); l.angle = .5; o = link(bpy.data.objects.new("fire", l)); o.rotation_euler = Vector((-.75, .35, .40)).to_track_quat("Z", "Y").to_euler(); sk.default_value = 4.4
        ash_all(lambda t: .10 + .85 * ease((t - 13.6) / 4.6)); ashfall((-13.8, -8.8), (6.6, 13.5), (.0, 3.2), 5200, 12.6, sz=(.006, .018)); seats = [o for o in bpy.data.objects if o.name.startswith("seats")][0]; z = Vector((-10.6, 11, 2.2)); seats.data.transform(Matrix.Translation((0, 0, -2.2))); seats.location = z
        [key(seats, f, rot=(.16 * math.sin(f / FPS * 2.2), 0, .5)) for f in frames(f0 / FPS, f1 / FPS)]
        cuts([(10.08, [(10.08, (4.5, -9.5, 7.5), (-22, 200, 74), 21), (12.72, (3.2, -6.5, 9.0), (-26, 200, 92), 24)]), (12.72, [(12.72, (-13.4, 7.2, 1.35), (-10.4, 11.2, 1.35), 24), (15.6, (-13.6, 7.4, 1.0), (-10.5, 11.2, 1.0), 25), (18.32, (-13.3, 7.9, .60), (-10.5, 11.2, .75), 27)])], f0, f1)
    linear()
PTS = dict(a=(0, 0, 0))
