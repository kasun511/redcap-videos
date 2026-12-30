# pe.py: 134.6 to the end. out of the radio room, along the corridor, and the lights go off one by one
from shel import *
A, B = 134.60, 139.85; EXP = .5
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); structure(); wash(); water(); food(); crank(.35); beds(); radio(); exit_shaft(); door(100.)
    def lm(x, y, w, sx, toff):
        base = M.lamp; M.lamp = glow("lampx", (1., .80, .55), 26.); l = lamp(x, y, Z_CEIL - .05, w, sx); e = M.lamp.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; M.lamp = base; f = int(toff * FPS)
        for q, k in ((f0, 1), (f - 1, 1), (f, .1), (f + 4, .7), (f + 7, 0), (max(f1, f + 8), 0)): e.default_value = 26 * k; e.keyframe_insert("default_value", frame=q); l.energy = w * k; l.keyframe_insert("energy", frame=q)
    for s in (-1, 1):
        for (a, b), t in zip(ROW, (139.0, 138.5, 138.0)): lm(s * 2.1, (a + b) / 2, 26., .5, t + .06 * (s > 0))
    for y, t in ((7.2, 138.12), (4.4, 138.62), (1.4, 139.12)): lm(0, y, 14., .3, t)
    l = bpy.data.lights.new("led", "POINT"); l.energy = 2.2; l.color = (1, .45, .10); l.shadow_soft_size = .1; o = link(bpy.data.objects.new("led", l)); o.location = (XW - .62, 7.28, Z_FL + 1.02); w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get("Background"); bg.inputs[0].default_value = (.02, .03, .05, 1); bg.inputs[1].default_value = .05
    cuts([(134.6, [(134.6, (2.15, 7.2, -2.18), (3.42, 7.3, -2.36), 25), (136.0, (.75, 7.4, -2.05), (3.4, 7.38, -2.35), 21), (137.0, (-.05, 6.6, -2.0), (1.6, 8.2, -2.3), 19), (138.2, (0, 4.2, -2.0), (.12, 8.6, -2.25), 19), (139.85, (0, 1.2, -1.95), (.0, 8.6, -2.25), 19)])], f0, f1); linear()
PTS = dict(a=(0, 0, 0))
