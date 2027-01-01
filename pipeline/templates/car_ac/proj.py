# proj.py: where every labelled part is on the picture. writes lab_<scene>.json
import sys, json, importlib, bpy
from labels import L; from tl import S, K, E_; from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wc
for nm in (sys.argv[1:] or sorted(K)):
    P = [(i, l) for i, l in enumerate(L) if l[0] == nm]; m = importlib.import_module(nm); a, b = int(m.A * 60), int(m.B * 60); m.build(a, b); s = bpy.context.scene; c = s.camera
    for o in list(bpy.data.objects):
        if o != c: bpy.data.objects.remove(o)
    c.data.dof.use_dof = False; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1080, 1920, 100; r = {i: {} for i, _ in P}
    for f in range(a, b + 1):
        s.frame_set(f)
        for i, l in P: v = wc(s, c, Vector(l[2])); r[i][f] = (round(v.x * 1080, 1), round((1 - v.y) * 1920, 1))
    json.dump(r, open(f"lab_{nm}.json", "w")); print(nm, len(P))
