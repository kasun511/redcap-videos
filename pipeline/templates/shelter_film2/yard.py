# yard.py: the garden behind a family house. The shelter is in the lawn, the house stands at y = 17
from kit3 import *
def siding(name, c):
    m, t, s = nt(name); L = t.links.new; g = N(t, "ShaderNodeTexCoord").outputs["Object"]; sx = N(t, "ShaderNodeSeparateXYZ"); L(g, sx.inputs[0]); fr = N(t, "ShaderNodeMath", operation="FRACT"); mu = N(t, "ShaderNodeMath", operation="MULTIPLY"); mu.inputs[1].default_value = 1 / .17; L(sx.outputs[2], mu.inputs[0]); L(mu.outputs[0], fr.inputs[0]); n = N(t, "ShaderNodeTexNoise", Scale=1.7, Detail=8.); L(g, n.inputs[0]); a = ramp(t, n.outputs[0], [(.3, tuple(x * .78 for x in c)), (.6, c)]); L(mix(t, 1., a, ramp(t, fr.outputs[0], [(0, (.45, .45, .45)), (.09, (1, 1, 1))]), "MULTIPLY"), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .6; b = N(t, "ShaderNodeBump", Strength=.8, Distance=.03); L(fr.outputs[0], b.inputs["Height"]); b.invert = True; L(b.outputs[0], s.inputs["Normal"]); return m
def shingle(name="shingle", c=(.075, .07, .072)):
    m, t, s = nt(name); L = t.links.new; uv = N(t, "ShaderNodeUVMap"); br = N(t, "ShaderNodeTexBrick"); br.inputs["Scale"].default_value = 1.; br.inputs["Brick Width"].default_value = .34; br.inputs["Row Height"].default_value = .16; br.inputs["Mortar Size"].default_value = .008; br.inputs["Color1"].default_value = (*c, 1); br.inputs["Color2"].default_value = (*(x * 1.9 for x in c), 1); br.inputs["Mortar"].default_value = (.01, .01, .01, 1); L(uv.outputs[0], br.inputs[0]); L(br.outputs[0], s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .9; b = N(t, "ShaderNodeBump", Strength=.7, Distance=.02); L(br.outputs[1], b.inputs["Height"]); b.invert = True; L(b.outputs[0], s.inputs["Normal"]); return m
def house(x0, y0, w=13., d=8., h=5.5, wall=None, roof=None, lit=1., name="house", face=0., detail=True):
    e = bpy.data.objects.new(name, None); link(e); e.location = (x0, y0, 0); e.rotation_euler = (0, 0, face); K = []; q = lambda o: (K.append(o), setattr(o, "parent", e))
    trim = M.white; win = [];
    for z, zs in ((1.0, 1.25), (3.55, 1.2)):
        for i, x in enumerate((-4.6, -1.7, 1.4, 4.5)):
            if z < 2 and i == 1: continue
            win.append((x, z, .55, zs))
    # wall with real window openings: strips around the holes
    bm = bmesh.new(); box(bm, -w / 2, w / 2, .02, d, 0, h); g = bmesh.new(); 
    q(fin(bm, "wall", wall, 0)); fr = bmesh.new(); gl = bmesh.new(); gd = bmesh.new()
    r = random.Random(int(x0 * 7 + y0))
    for x, z, hw, zs in win:
        [box(fr, *b) for b in ((x - hw - .09, x - hw, -.06, .05, z - .09, z + zs + .09), (x + hw, x + hw + .09, -.06, .05, z - .09, z + zs + .09), (x - hw - .12, x + hw + .12, -.09, .05, z - .12, z - .02), (x - hw, x + hw, -.06, .05, z + zs, z + zs + .09), (x - .02, x + .02, -.035, .05, z, z + zs), (x - hw, x + hw, -.035, .05, z + zs * .5 - .02, z + zs * .5 + .02))]; box(gl if r.random() < .72 else gd, x - hw, x + hw, -.012, .015, z, z + zs)
    # glass door to the garden
    x = -1.7; [box(fr, *b) for b in ((x - 1.05, x - .95, -.06, .05, .1, 2.35), (x + .95, x + 1.05, -.06, .05, .1, 2.35), (x - .05, x + .05, -.06, .05, .1, 2.35), (x - 1.05, x + 1.05, -.06, .05, 2.25, 2.35))]; box(gl, x - .95, x + .95, -.012, .015, .12, 2.25); [box(fr, *b) for b in ((-w / 2 - .02, -w / 2 + .12, -.03, .05, 0, h), (w / 2 - .12, w / 2 + .02, -.03, .05, 0, h))]
    wl = glow(name + "_w", (1., .62, .28), 2.6 * lit); wl.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.02, .022, .028, 1); wl.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .08; q(fin(fr, "frames", trim, .008)); q(fin(gl, "glass", wl if lit else M.glass, 0)); len(gd.verts) and q(fin(gd, "glassd", M.glass, 0))
    # roof: two slopes with an overhang, ridge along x
    ov, rz = .55, 3.1; me = bpy.data.meshes.new("roof"); hw = w / 2 + ov; V = [(-hw, -ov, h - .25), (hw, -ov, h - .25), (hw, d / 2, h + rz), (-hw, d / 2, h + rz), (hw, d + ov, h - .25), (-hw, d + ov, h - .25)]; me.from_pydata(V, [], [(0, 1, 2, 3), (3, 2, 4, 5)]); uv = me.uv_layers.new(); L_ = math.hypot(d / 2 + ov, rz + .25)
    for p, c in zip(me.polygons, (((0, 0), (2 * hw, 0), (2 * hw, L_), (0, L_)), ((0, L_), (2 * hw, L_), (2 * hw, 0), (0, 0)))):
        for li, u in zip(p.loop_indices, c): uv.data[li].uv = u
    me.materials.append(roof); o = obj("roof", me); so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = .16; so.offset = 1; q(o)
    me = bpy.data.meshes.new("gable"); hh = w / 2 - .01; me.from_pydata([(-hh, .03, h), (-hh, d - .03, h), (-hh, d / 2, h + rz - .15), (hh, .03, h), (hh, d - .03, h), (hh, d / 2, h + rz - .15)], [], [(0, 1, 2), (3, 5, 4)]); me.materials.append(wall); q(obj("gable", me)); bm = bmesh.new(); cyl(bm, (-hw, -ov - .06, h - .22), (hw, -ov - .06, h - .22), .07, 14); cyl(bm, (w / 2 - .3, -.10, .1), (w / 2 - .3, -.10, h - .3), .04, 12); q(fin(bm, "gutter", trim, 0)); q(boxes("chimney", [(2.8, 3.6, d / 2 - 1.6, d / 2 - .9, h + 1., h + rz + .9)], paint(name + "br", (.24, .10, .07), .9, 0, .4, 20.), .02))
    if detail:
        q(boxes("deck", [(-4.2, 1.6, -2.6, 0, .0, .16)] + [(-4.2, 1.6, -2.6 + .145 * i, -2.6 + .145 * i + .135, .16, .19) for i in range(18)], M.wood, .006)); bm = bmesh.new(); cyl(bm, (-.2, -1.5, .92), (-.2, -1.5, .96), .55, 40); cyl(bm, (-.2, -1.5, .2), (-.2, -1.5, .92), .04); [box(bm, -.2 + dx - .22, -.2 + dx + .22, -1.5 + dy - .22, -1.5 + dy + .22, .62, .66) for dx, dy in ((-1.05, 0), (1.05, 0))]; [cyl(bm, (-.2 + dx + a, -1.5 + b, .2), (-.2 + dx + a, -1.5 + b, .64), .018, 8) for dx in (-1.05, 1.05) for a in (-.19, .19) for b in (-.19, .19)]; [box(bm, -.2 + s * 1.25 - .02, -.2 + s * 1.25 + .02, -1.72, -1.28, .66, 1.12) for s in (-1, 1)]; q(fin(bm, "table", M.white, .008))
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=.33, matrix=Matrix.Translation((-3.5, -1.9, 1.05))); [cyl(bm, (-3.5 + .1 * math.cos(a), -1.9 + .1 * math.sin(a), .85), (-3.5 + .34 * math.cos(a), -1.9 + .34 * math.sin(a), .19), .016, 8) for a in (.5, 2.6, 4.7)]; q(fin(bm, "bbq", M.red, 0))
        l = bpy.data.lights.new("door", "AREA"); l.energy = 90 * lit; l.color = (1., .62, .30); l.shape = "RECTANGLE"; l.size = 2.; l.size_y = 2.; o = link(bpy.data.objects.new("door", l)); o.location = (-1.7, -.1, 1.3); o.rotation_euler = (math.pi / 2, 0, 0); q(o)
    return e
def tree_mesh(seed, H=6.5, leaves=9000, col=(.055, .115, .02)):
    r = random.Random(seed); bm = bmesh.new(); tips = []
    def grow(p, d, L, rad, lv):
        n = 4; q = p
        for i in range(n): d2 = (d + Vector((r.uniform(-.22, .22), r.uniform(-.22, .22), r.uniform(-.05, .12)))).normalized(); e = q + d2 * L / n; cyl(bm, q, e, rad * (1 - .35 * i / n), 9, r2=rad * (1 - .35 * (i + 1) / n)); q = e; d = d2; lv >= 2 and tips.append(q.copy())
        if lv < 3:
            for k in range(4 if lv else 5): a = r.uniform(0, 6.28); sp = r.uniform(.55, 1.0); nd = (d + Vector((math.cos(a) * sp, math.sin(a) * sp, r.uniform(-.1, .3)))).normalized(); grow(q if k else q, nd, L * r.uniform(.55, .75), rad * .52, lv + 1)
    grow(Vector((0, 0, -.1)), Vector((0, 0, 1)), H * .36, H * .028, 0); bark = bpy.data.materials.get("bark") or paint("bark", (.10, .065, .04), .95, 0, .5, 14.); me = bpy.data.meshes.new("trunk"); bm.to_mesh(me); bm.free(); me.materials.append(bark); me.shade_smooth()
    lm = bpy.data.materials.get("leaf")
    if not lm: lm, t, s = nt("leaf"); g = N(t, "ShaderNodeNewGeometry"); t.links.new(ramp(t, g.outputs["Random Per Island"], [(0, tuple(x * .5 for x in col)), (.6, col), (1, (col[0] * 2.4, col[1] * 1.7, col[2] * 1.6))]), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .55
    vs, fs = [], []
    for i in range(leaves):
        c = tips[r.randrange(len(tips))] + Vector((r.gauss(0, .30), r.gauss(0, .30), r.gauss(0, .24))) * H / 6.5; a = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, .6))).normalized(); b = a.orthogonal().normalized(); b = (b + a.cross(b) * r.uniform(-1, 1)).normalized(); s_ = r.uniform(.05, .10) * H / 6.5; k = len(vs); vs += [c - a * s_, c + b * s_ * .55, c + a * s_, c - b * s_ * .55]; fs.append((k, k + 1, k + 2, k + 3))
    lf = bpy.data.meshes.new("leaves"); lf.from_pydata(vs, [], fs); lf.materials.append(lm); return me, lf
def tree(T, x, y, rot, s): 
    for me in T: o = obj("tree", me, (x, y, 0), rot); o.scale = (s,) * 3
def fence(p, q, gap=None):
    """wooden boards between two points"""
    p, q = Vector((*p, 0)), Vector((*q, 0)); d = q - p; L = d.length; u = d / L; a = math.atan2(d.y, d.x); r = random.Random(int(L * 9)); fm = bpy.data.materials.get("fencew") or wood_f(); B = [boxes(f"brd{i}", [(-.068, .068, -.011, .011, .03, 1.78 + .012 * i)], fm, .004).data for i in range(3)]; [bpy.data.objects.remove(o) for o in [o for o in bpy.data.objects if o.name.startswith("brd")]]; n = int(L / .15)
    for i in range(n):
        s = (i + .5) * L / n
        if gap and gap[0] < s < gap[1]: continue
        c = p + u * s; o = obj("board", B[i % 3], (c.x, c.y, .0), a + r.uniform(-.02, .02)); o.rotation_euler = (r.uniform(-.012, .012), r.uniform(-.008, .008), a + r.uniform(-.02, .02))
    for s0, s1 in ([(0, L)] if not gap else [(0, gap[0]), (gap[1], L)]):
        if s1 - s0 < .3: continue
        c = p + u * (s0 + s1) / 2; nrm = Vector((-u.y, u.x, 0)) * .04; bm = bmesh.new(); [box(bm, -(s1 - s0) / 2, (s1 - s0) / 2, .02, .06, z, z + .09) for z in (.42, 1.38)]; [box(bm, -(s1 - s0) / 2 + k * 2.4 - .05, -(s1 - s0) / 2 + k * 2.4 + .05, .02, .12, 0, 1.85) for k in range(int((s1 - s0) / 2.4) + 1)]; o = fin(bm, "rail", fm, .004, c); o.rotation_euler = (0, 0, a)
def wood_f():
    m, t, s = nt("fencew"); L = t.links.new; tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; oi = N(t, "ShaderNodeObjectInfo"); mp = N(t, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (10, 10, .8); L(tc, mp.inputs[0]); ad = N(t, "ShaderNodeVectorMath", operation="ADD"); L(mp.outputs[0], ad.inputs[0]); q = N(t, "ShaderNodeVectorMath", operation="SCALE", Scale=40.); L(oi.outputs["Random"], q.inputs[0]); L(q.outputs[0], ad.inputs[1]); n = N(t, "ShaderNodeTexNoise", Scale=2.2, Detail=9.); L(ad.outputs[0], n.inputs["Vector"]); c = ramp(t, n.outputs[0], [(.3, (.12, .075, .04)), (.55, (.25, .165, .095)), (.75, (.35, .25, .16))]); L(mix(t, .6, c, ramp(t, oi.outputs["Random"], [(0, (.6, .58, .56)), (1, (1, 1, 1))]), "MULTIPLY"), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .85; return m
def swing(x, y, rot=0.):
    bm = bmesh.new(); [cyl(bm, (sx * 1.6, sy * .9, 0), (sx * 1.45, 0, 2.2), .04, 12) for sx in (-1, 1) for sy in (-1, 1)]; cyl(bm, (-1.6, 0, 2.2), (1.6, 0, 2.2), .045, 14); o = fin(bm, "swing", M.red, 0, (x, y, 0)); o.rotation_euler = (0, 0, rot); bm = bmesh.new(); [cyl(bm, (k + s * .2, 0, .5), (k + s * .2, 0, 2.2), .008, 6) for k in (-.65, .65) for s in (-1, 1)]; [box(bm, k - .23, k + .23, -.09, .09, .48, .51) for k in (-.65, .65)]; b = fin(bm, "seats", M.blk, 0, (x, y, 0)); b.rotation_euler = (0, 0, rot); return b
def yard(lit=1., near=True):
    """everything around the lawn"""
    cream = siding("cream", (.62, .57, .46)); blue = siding("bluew", (.20, .27, .33)); grey = siding("greyw", (.42, .42, .40)); sh = shingle(); sh2 = shingle("shr", (.14, .06, .045)); house(-.8, 17., wall=cream, roof=sh, lit=lit, name="home"); house(-19.5, 19.5, w=11., wall=blue, roof=sh2, lit=lit * .8, name="n1", face=.05, detail=False); house(18.5, 18.5, w=12., wall=grey, roof=sh, lit=lit * .8, name="n2", face=-.06, detail=False); house(-4., 46, w=12., wall=grey, roof=sh2, lit=lit * .5, name="n3", face=.04, detail=False); house(22., 48, w=12., wall=cream, roof=sh, lit=lit * .5, name="n4", detail=False); house(-30., 47, w=12., wall=cream, roof=sh, lit=0, name="n5", detail=False)
    fence((-15.5, -17.5), (-15.5, 16.5), gap=(18.6, 23.6)); fence((12.5, 16.5), (12.5, -17.5)); fence((12.5, -17.5), (-15.5, -17.5)); fence((-15.5, 16.5), (-8.2, 16.9)); fence((6.9, 16.9), (12.5, 16.5)); T = [tree_mesh(k) for k in (3, 8)]
    for i, (x, y, r_, s) in enumerate(((9.6, 13.6, .3, 1.05), (-12.6, 12.6, 2., 1.2), (-21., 6., 4., 1.3), (17.5, 5., 1., 1.35), (18., -7., 3., 1.1), (-20.5, -8., 5., 1.15), (12., 33., .4, 1.7), (-14., 34., 2.2, 1.8), (-36, 30, 1., 1.6), (38, 30, 2, 1.7), (-24, 60, .5, 2.), (8, 64, 3, 2.), (34, 62, 1.2, 2.1), (-48, 52, 2.7, 2.))): tree(T[i % 2], x, y, r_, s)
    b = boxes("shed", [(8.6, 11.8, 5.2, 7.8, 0, 2.1)], siding("shedw", (.30, .10, .07)), .01); boxes("shedr", [(8.4, 12.0, 5.0, 8.0, 2.1, 2.2)], M.dsteel, .01); boxes("shedd", [(8.55, 8.6, 5.9, 7.0, .05, 1.9)], M.white, .01); swing(-10.6, 11.0, .5)
    for i in range(16):                             # bushes along the fence
        r = random.Random(i); x, y = [(12.0, -15 + i * 1.7), (-15.0, -15.5 + i * 1.1)][i % 2]
        if y > 4.6 and i % 2 == 0 or (i % 2 and -.5 < y < 7.5): continue
        o = obj("bush", T[i % 2][1], (x, y, -.62), r.uniform(0, 6)); o.scale = (.26, .26, .24)
