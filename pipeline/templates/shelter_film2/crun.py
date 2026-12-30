import sys, importlib, bpy
from rk import render_set
nm, t, n = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); m = importlib.import_module(nm); m.build(int(m.A * 60), int(m.B * 60)); s = render_set(1080, 1920, n); s.cycles.sample_clamp_indirect = 4.; s.cycles.max_bounces = 5; s.view_settings.exposure = m.EXP; s.frame_set(int(t * 60)); s.render.filepath = f"o/cov_{nm}.png"; bpy.ops.render.render(write_still=True); print("done", nm, flush=True)
