import sys, time, importlib, bpy
from rk import render_set
m = importlib.import_module(sys.argv[1]); a, b = int(sys.argv[2]), int(sys.argv[3]); spp = int(sys.argv[4]); fr = [int(q) for q in sys.argv[5].split(",")] if len(sys.argv) > 5 and sys.argv[5] != "-" else range(a, b + 1)
m.build(a, b); s = render_set(spp=spp); s.frame_start, s.frame_end = a, b
if len(sys.argv) > 6: s.render.resolution_percentage = int(sys.argv[6])
import os
for f in fr:
    p = f"o/{sys.argv[1]}_{f:04d}.png"
    if os.path.exists(p) and fr.__class__ is range: continue
    s.frame_set(f); s.render.filepath = p; q = time.time(); bpy.ops.render.render(write_still=True); print("frame", f, round(time.time() - q, 1), "s", flush=True)
