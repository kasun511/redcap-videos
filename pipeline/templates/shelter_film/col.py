# camera path test: does the camera cross or touch any surface?
import sys, importlib, bpy
m = importlib.import_module(sys.argv[1]); a, b = float(sys.argv[2]), float(sys.argv[3]); m.build(int(m.A * 60), int(m.B * 60)); s = bpy.context.scene; prev = None; bad = []
from mathutils import Vector
import itertools
D = [Vector(d).normalized() for d in itertools.product((-1, 0, 1), repeat=3) if any(d)]
for f in range(int(a * 60), int(b * 60), 2):
    s.frame_set(f); p = s.camera.matrix_world.translation.copy(); dg = bpy.context.evaluated_depsgraph_get()
    if prev is not None and (p - prev).length > 1e-5:
        h = s.ray_cast(dg, prev, (p - prev).normalized(), distance=(p - prev).length)
        if h[0]: bad.append((round(f / 60, 2), "CROSS", h[4].name, [round(v, 2) for v in p]))
    n = min(((h[1] - p).length, h[4].name) for h in (s.ray_cast(dg, p, d, distance=.12) for d in D) if h[0]) if any(s.ray_cast(dg, p, d, distance=.12)[0] for d in D) else None
    if n: bad.append((round(f / 60, 2), round(n[0], 3), n[1]))
    prev = p
print("BAD", len(bad)); [print(x) for x in bad]

import json; json.dump({f: [list(r) for r in (s.frame_set(f), s.camera.matrix_world)[1]] + [s.camera.data.lens] for f in range(int(m.A*60), int(m.B*60) + 1)}, open(sys.argv[1] + "_cam.json", "w"))
