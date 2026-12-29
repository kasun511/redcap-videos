import sys, importlib, bpy
from rk import render_set
m = importlib.import_module(sys.argv[1]); a, b = int(sys.argv[2]), int(sys.argv[3]); m.build(a, b); s = render_set(1080, 1920, 64); s.frame_start, s.frame_end = a, b; s.cycles.adaptive_threshold = .03
for me in list(bpy.data.actions): pass
bpy.ops.outliner.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[4], compress=True)
