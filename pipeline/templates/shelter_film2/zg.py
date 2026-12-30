# zg: 28.7 to 32.75. five beds, five old light bulbs
from props import *
A, B = 28.70, 32.75; EXP = .5
def build(f0, f1):
    begin(f0, f1); beds(); dark(.05); l = lamp(-2.1, DY, Z_CEIL - .05, 12); a, b = ROW[2]; brass = paint("brass", (.62, .42, .16), .3, 1., .25)
    Q = [(-XW + .40, 7.1, z) for z in (.38, .98, 1.58)] + [(-1.55, b - .40, z) for z in (.62, 1.32)]; T = [29.0, 29.45, 29.9, 30.35, 30.8]
    for i, ((x, y, z), t) in enumerate(zip(Q, T)):
        m = glow("bulb%d" % i, (1., .62, .26), .0); e = m.node_tree.nodes["Principled BSDF"]; e.inputs["Base Color"].default_value = (.72, .68, .60, 1); e.inputs["Roughness"].default_value = .12; e = e.inputs["Emission Strength"]; p = link(bpy.data.objects.new("bu", None)); p.location = (x, y, Z_FL + z + .19); p.rotation_euler = (math.radians(78), 0, .35 if i < 3 else 1.2)
        def shape(b_):
            pr = [(.0, .0), (.028, .0), (.030, .05), (.045, .085), (.075, .13), (.082, .165), (.074, .205), (.050, .235), (.02, .248), (0, .25)]; n = 40; V = [[b_.verts.new((r_ * math.cos(k / n * 6.28319), r_ * math.sin(k / n * 6.28319), z_)) for k in range(n)] for r_, z_ in pr[1:-1]]; [b_.faces.new((P_[k], P_[(k + 1) % n], R_[(k + 1) % n], R_[k])) for P_, R_ in zip(V, V[1:]) for k in range(n)]; b_.faces.new(V[-1]); b_.faces.new(V[0][::-1])
        o = add(shape, "glassb", m, 0, par=p); o.modifiers.new("ss", "SUBSURF").render_levels = 1; add(lambda b_: [cyl(b_, (0, 0, -.055 + .011 * k), (0, 0, -.046 + .011 * k), .030, 28) for k in range(5)] + [cyl(b_, (0, 0, -.055), (0, 0, .004), .027, 28), cyl(b_, (0, 0, -.070), (0, 0, -.055), .012, 18, r2=.022)], "sock", brass, .001, par=p)
        q = bpy.data.lights.new("bl", "POINT"); q.color = (1, .62, .28); q.shadow_soft_size = .08; lo = link(bpy.data.objects.new("bl", q)); lo.location = (x + (.10 if i < 3 else -.05), y - .24, Z_FL + z + .30)
        for tt, k in ((f0 / FPS, 0), (t, 0), (t + .05, .7), (t + .09, .35), (t + .22, 1), (f1 / FPS, 1)): e.default_value = .02 + 3.2 * k; e.keyframe_insert("default_value", frame=int(tt * FPS)); q.energy = 5.5 * k; q.keyframe_insert("energy", frame=int(tt * FPS))
    cuts([(28.7, [(28.7, (-.95, 6.45, -1.70), (-3.0, 7.5, -2.45), 20), (30.4, (-1.15, 6.50, -1.82), (-2.95, 7.55, -2.42), 20), (32.75, (-1.0, 6.42, -1.95), (-2.9, 7.6, -2.38), 20)])], f0, f1); linear()
PTS = dict(a=(-XW + .4, 7.1, Z_FL + 1.7))
