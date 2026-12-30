# zs: 104.2 to the end. one table, two stools. who sits on the second one?
from props import *
A, B = 104.20, 109.10; EXP = .55
def build(f0, f1):
    begin(f0, f1); dark(.03); [exit_shaft()]; x, y = 2.05, DY; zt = Z_FL + .72; boxes("table", [(x - .42, x + .42, y - .42, y + .42, zt - .04, zt)] + [(x + a, x + a + .06, y + b, y + b + .06, Z_FL, zt - .04) for a in (-.38, .32) for b in (-.38, .32)], M.wood, .008); lb = bmesh.new(); cyl(lb, (0, 0, 0), (0, 0, .16), .02, 24, r2=.17); hd = [f for f in lb.faces if f.normal.z < -.9 or f.normal.z > .9]; bmesh.ops.delete(lb, geom=hd, context="FACES")
    for f in lb.faces: f.normal_flip()
    s = fin(lb, "shade", M.green, 0, (x, y, zt + .98)); s.rotation_euler = (math.pi, 0, 0); s.modifiers.new("s", "SOLIDIFY").thickness = .004; bm = bmesh.new(); cyl(bm, (x, y, zt + .97), (x, y, Z_CEIL), .004, 8); fin(bm, "wire", M.blk, 0); gb = glow("gb", (1., .72, .40), 18.); add(lambda b: bmesh.ops.create_uvsphere(b, u_segments=24, v_segments=16, radius=.032), "gb", gb, 0, (x, y, zt + .87)); e = gb.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    p = bpy.data.lights.new("p", "POINT"); p.color = (1, .74, .45); p.shadow_soft_size = .04; o = link(bpy.data.objects.new("p", p)); o.location = (x, y, zt + .80); K = [(f0 / FPS, 1), (108.35, 1), (108.40, .1), (108.47, .7), (108.55, 0), (f1 / FPS, 0)]; fade(p, [(t, 34 * k) for t, k in K]); a_ = area((.95, 6.4, -1.5), (2.2, 7.4, -2.8), 0, (.5, .65, 1.), .5); fade(a_, [(t, 2.2 * k + .25) for t, k in K])
    for t, k in K: e.default_value = 18 * k; e.keyframe_insert("default_value", frame=int(t * FPS))
    def stool(): return add(lambda b: [cyl(b, (0, 0, .42), (0, 0, .46), .17, 40)] + [cyl(b, (math.cos(k) * .08, math.sin(k) * .08, .42), (math.cos(k) * .17, math.sin(k) * .17, 0), .012, 12) for k in (.8, 2.37, 3.94, 5.5)], "stool", M.wood, .006)
    a = stool(); a.location = (x + .05, y + .68, Z_FL); b = stool(); d = Vector((x - .02, y - .68, Z_FL))
    for f in range(f0, f1 + 1): u = ease((f / FPS - 106.55) / .95); key(b, f, loc=d + Vector((-.95, -.35, 0)) * (1 - u), rot=(0, 0, .8 * (1 - u)))
    m1 = mug(0, 0); m1.location = (x + .02, y + .20, zt); m1.rotation_euler = (0, 0, .4); m2 = mug(0, 0); m2.location = (x - .06, y - .20, zt); m2.rotation_euler = (0, 0, -.3); m2["dest"] = list(m2.location); put(m2, 107.75, (0, 0, .45), .4); cm = plain("card", (.80, .79, .74), .4)
    for i in range(9): c = add(lambda b: box(b, -.0315, .0315, -.044, .044, 0, .0012), "crd", cm, 0, (x + .16 - .004 * i, y - .02 + .012 * i, zt + .0013 * i)); c.rotation_euler = (0, 0, .3 + .10 * i)
    cuts([(104.2, [(104.2, (1.15, 8.15, -2.05), (2.05, 7.45, -2.60), 25), (106.4, (.95, 7.55, -1.95), (2.05, 7.35, -2.68), 21), (107.8, (.86, 7.35, -1.90), (2.05, 7.32, -2.72), 20), (109.1, (.84, 7.33, -1.90), (2.05, 7.32, -2.72), 20)])], f0, f1); linear()
PTS = dict(a=(2.03, 6.72, Z_FL + .75))
