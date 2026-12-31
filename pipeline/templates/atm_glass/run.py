import sys, importlib, bpy, time, os
from rk import render_set
nm = sys.argv[1]; m = importlib.import_module(nm); a, b = int(m.A * 60), int(m.B * 60); fr = [int(float(q) * 60) for q in sys.argv[2].split(",") if q]
t = time.time(); m.build(a, b); print("built", round(time.time() - t, 1), len(bpy.data.objects), flush=True); s = render_set(540, 960, int(sys.argv[3])); s.cycles.sample_clamp_indirect = 4.; s.frame_start, s.frame_end = a, b; s.render.fps = 60; s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 3; s.cycles.glossy_bounces = 3; s.cycles.transparent_max_bounces = 40; s.view_settings.exposure = getattr(m, "EXP", .3)
if len(sys.argv) > 4 and sys.argv[4] == "save":
    from kit3 import tracks; tracks(m.PTS, a, b, nm + "_trk.json"); s.render.resolution_x, s.render.resolution_y = 1080, 1920; s.frame_set(a); bpy.ops.wm.save_as_mainfile(filepath=f"/mnt/user-data/outputs/{nm}.blend", compress=True); print("saved")
for f in fr: s.frame_set(f); s.render.filepath = f"o/{nm}_{f:05d}.png"; q = time.time(); bpy.ops.render.render(write_still=True); print("frame", f, round(time.time() - q, 1), flush=True)
