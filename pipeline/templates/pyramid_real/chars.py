# chars.py: Red Cap and the alien, made real. Clothes grow from the body surface, eyes are real spheres.
from man import *
def dominant(o, gi):
    inv = {v: k for k, v in gi.items()}; return [max(((g.weight, inv[g.group]) for g in v.groups if inv[g.group] in o["_b"]), default=(0, ""))[1] for v in o["_m"].vertices]
def base(**mac):
    from bl_ext.user_default.mpfb.services.humanservice import HumanService; from bl_ext.user_default.mpfb.services.targetservice import TargetService; from bl_ext.user_default.mpfb.entities.objectproperties import HumanObjectProperties as P
    o = HumanService.create_human()
    for k, v in mac.items(): P.set_value(k, v, entity_reference=o)
    TargetService.reapply_macro_details(o); rig = HumanService.add_builtin_rig(o, "game_engine"); bpy.context.view_layer.update()
    for m in [m for m in o.modifiers if m.type == "MASK"]: o.modifiers.remove(m)
    bpy.ops.object.select_all(action="DESELECT"); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.shape_key_remove(all=True, apply_mix=True)
    gi = {g.name: g.index for g in o.vertex_groups}; me = o.data; hz = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in rig.data.bones}
    inn = lambda n: {v.index for v in me.vertices if any(g.group == gi[n] for g in v.groups)}; bones = set(hz); inv = {v: k for k, v in gi.items()}
    dom = [max(((g.weight, inv[g.group]) for g in v.groups if inv[g.group] in bones), default=(0, ""))[1] for v in me.vertices]
    eyes = [[me.vertices[k].co.copy() for k in inn(f"helper-{s}-eye")] for s in "lr"]; ec = [(sum((v for v in e), Vector()) / len(e), max((v - sum((w for w in e), Vector()) / len(e)).length for v in e)) for e in eyes]
    return o, rig, hz, inn, dom, ec
def piece(o, keep, name, mat, sub=0):
    q = o.copy(); q.data = o.data.copy(); link(q); q.name = name; bm = bmesh.new(); bm.from_mesh(q.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.index not in keep], context="VERTS")
    for _ in range(sub): bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1, use_grid_fill=True, smooth=.6)
    return q, bm
def done(q, bm, mat): bm.normal_update(); bm.to_mesh(q.data); bm.free(); q.data.materials.clear(); q.data.materials.append(mat); q.data.shade_smooth(); return q
def soften(bm, n, f=.5):
    for _ in range(n): bmesh.ops.smooth_vert(bm, verts=[v for v in bm.verts if not v.is_boundary], factor=f, use_axis_x=True, use_axis_y=True, use_axis_z=True)
def eyeball(c, r, rig, bone, iris, black=False):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=1); me = bpy.data.meshes.new("eye"); bm.to_mesh(me); bm.free(); me.shade_smooth(); m, t, s = nt("eye_" + ("b" if black else "h")); L = t.links.new
    if black: s.inputs["Base Color"].default_value = (.004, .003, .008, 1); s.inputs["Roughness"].default_value = .04; s.inputs["Coat Weight"].default_value = 1.
    else:
        tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; sx = N(t, "ShaderNodeSeparateXYZ"); L(tc, sx.inputs[0]); a = N(t, "ShaderNodeMath", operation="MULTIPLY"); a.inputs[1].default_value = -1; L(sx.outputs[1], a.inputs[0]); ac = N(t, "ShaderNodeMath", operation="ARCCOSINE"); L(a.outputs[0], ac.inputs[0]); L(ramp(t, ac.outputs[0], [(.0, (.004, .003, .003)), (.17, (.004, .003, .003)), (.19, iris), (.42, tuple(x * .5 for x in iris)), (.46, (.03, .02, .015)), (.50, (.80, .75, .70)), (1, (.78, .62, .55))]), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .06; s.inputs["Coat Weight"].default_value = 1.
    me.materials.append(m); o = link(bpy.data.objects.new("eye", me)); o.location = c; o.scale = (r,) * 3 if not isinstance(r, tuple) else r; return o
def attach(o, rig, bone):                          # keep an object made in armature space on one bone
    o.vertex_groups.clear(); mw = o.matrix_basis.copy(); 
    if o.type == "MESH": o.data.transform(mw) if o.data.users == 1 else None
    if o.data.users == 1: o.matrix_basis.identity()
    g = o.vertex_groups.new(name=bone); g.add(range(len(o.data.vertices)), 1., "REPLACE"); m = o.modifiers.new("Armature", "ARMATURE"); m.object = rig; return o
def eyes_into(objs): return objs
def puffer(col):
    m, t, s = nt("puffer"); L = t.links.new; g = N(t, "ShaderNodeTexCoord").outputs["Object"]; n = N(t, "ShaderNodeTexNoise", Scale=22., Detail=6.); w = N(t, "ShaderNodeTexNoise", Scale=600., Detail=1.); L(g, n.inputs[0]); L(g, w.inputs[0]); L(ramp(t, n.outputs[0], [(.3, tuple(x * .72 for x in col)), (.7, col)]), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .62; s.inputs["Sheen Weight"].default_value = .25; b = N(t, "ShaderNodeBump", Strength=.55, Distance=.02); L(n.outputs[0], b.inputs["Height"]); b2 = N(t, "ShaderNodeBump", Strength=.12, Distance=.001); L(w.outputs[0], b2.inputs["Height"]); L(b.outputs[0], b2.inputs["Normal"]); L(b2.outputs[0], s.inputs["Normal"]); return m
def fabric(name, col, sc=500, r=.9):
    m, t, s = nt(name); L = t.links.new; g = N(t, "ShaderNodeTexCoord").outputs["Object"]; n = N(t, "ShaderNodeTexNoise", Scale=11., Detail=7.); w = N(t, "ShaderNodeTexNoise", Scale=float(sc), Detail=2.); L(g, n.inputs[0]); L(g, w.inputs[0]); L(ramp(t, n.outputs[0], [(.3, tuple(x * .6 for x in col)), (.7, col)]), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = r; b = N(t, "ShaderNodeBump", Strength=.5, Distance=.018); L(n.outputs[0], b.inputs["Height"]); b2 = N(t, "ShaderNodeBump", Strength=.5, Distance=.0015); L(w.outputs[0], b2.inputs["Height"]); L(b.outputs[0], b2.inputs["Normal"]); L(b2.outputs[0], s.inputs["Normal"]); return m
def paint_face(sk, ec, hz, beard=0., lips=(.30, .10, .08), hairline=True):
    ca = sk.color_attributes.new("hair", "FLOAT_COLOR", "POINT"); ez = (ec[0][0].z + ec[1][0].z) / 2; ex = abs(ec[0][0].x); fy = min(v.co.y for v in sk.vertices if abs(v.co.z - ez) < .02); hy = hz["head"][0].y
    for v in sk.vertices:
        x, y, z = v.co; ax = abs(x); d = (ax - ex) / .024; arch = ez + .0245 - .004 * d * d; br = max(0, 1 - abs(z - arch) / .0052) * (abs(d) < 1.05) * (y < fy + .045); br *= .75 + .5 * noise.noise(v.co * 420); sc = 0
        if hairline: sc = max(0, min(1, (z - (ez + (.056 if y < hy + .01 else -.05)) + noise.noise(v.co * 60) * .008) / .012)) * (z > ez - .07) * (ax < .082)
        bd = beard * max(0, min(1, (ez - .058 - z) / .02)) * (z > hz["neck_01"][1].z - .03) * (y < hy - .03); ca.data[v.index].color = (min(1, max(br * 1.5, sc * .97, bd, 0)),) * 3 + (1,)
def shoe(pts, bone_side, rig, mat, up=.014, sole=None, name="shoe", nb="foot", smooth=6):
    """a closed shoe around the foot: hull of the foot points, rounded, flat sole"""
    bm = bmesh.new(); [bm.verts.new(p) for p in pts]; h = bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=list({e for e in h["geom_interior"] + h["geom_unused"] if isinstance(e, bmesh.types.BMVert)}), context="VERTS"); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me))
    m = o.modifiers.new("r", "REMESH"); m.mode = "VOXEL"; m.voxel_size = .006; q = o.modifiers.new("sm", "SMOOTH"); q.factor = .6; q.iterations = smooth; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = m2; m2.materials.clear(); m2.materials.append(mat); bm = bmesh.new(); bm.from_mesh(m2); bm.normal_update()
    for v in bm.verts: v.co += v.normal * up; v.co.z = max(v.co.z, .0)
    bm.to_mesh(m2); bm.free(); m2.shade_smooth(); out = [attach(o, rig, f"{nb}_{bone_side}")]
    if sole:
        lo = [v.co.copy() for v in m2.vertices if v.co.z < .035]; bm = bmesh.new(); [bm.verts.new((p.x, p.y, z)) for p in lo for z in (0, .022)]; h = bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=list({e for e in h["geom_interior"] + h["geom_unused"] if isinstance(e, bmesh.types.BMVert)}), context="VERTS"); cx = sum((v.co for v in bm.verts), Vector()) / len(bm.verts)
        for v in bm.verts: v.co.x += (v.co.x - cx.x) * .07; v.co.y += (v.co.y - cx.y) * .035
        me = bpy.data.meshes.new("sole"); bm.to_mesh(me); bm.free(); me.materials.append(sole); out.append(attach(link(bpy.data.objects.new("sole", me)), rig, f"{nb}_{bone_side}"))
    return out
class Actor(Man):
    """a finished character: same posing as the workers"""
    def __init__(s, rig, hz, parts):
        s.rig = rig; s.hz = hz; s.parts = parts; s.rest = {b.name: b.matrix_local.copy() for b in rig.data.bones}; s.par = {b.name: b.parent.name if b.parent else None for b in rig.data.bones}; s.order = [b.name for b in rig.data.bones]; s.leg = (hz["calf_l"][0] - hz["thigh_l"][0]).length, (hz["foot_l"][0] - hz["calf_l"][0]).length; s.arm = (hz["lowerarm_l"][0] - hz["upperarm_l"][0]).length, (hz["hand_l"][0] - hz["lowerarm_l"][0]).length; s.ank = hz["foot_l"][0].z
        for p in parts: p.parent = rig; p.matrix_parent_inverse.identity()
def redcap():
    o, rig, hz, inn, dom, ec = base(gender=1., age=.36, muscle=.5, weight=.44, african=0.1, caucasian=.65, asian=.25, height=.5); B = inn("body"); P = []; tone = (.50, .215, .115); has = lambda *k: {i for i in B if dom[i].startswith(k)}
    q, bm = piece(o, {i for i in B if o.data.vertices[i].co.z > hz["spine_03"][0].z + .1 and dom[i].startswith(("head", "neck", "spine_03", "clav"))}, "rc_head", None); q = done(q, bm, skin("rc", tone)); paint_face(q.data, ec, hz); P.append(q)
    neckz = hz["neck_01"][0].z + .035; wz = hz["pelvis"][0].z - .035
    J = {i for i in B if (dom[i].startswith(("spine", "clav", "upperarm", "pelvis", "neck")) or dom[i].startswith("lowerarm")) and o.data.vertices[i].co.z < neckz and o.data.vertices[i].co.z > (wz - .10 if not dom[i].startswith(("lowerarm", "upperarm")) else 0)} | {i for i in B if dom[i].startswith("thigh") and o.data.vertices[i].co.z > wz - .10}
    q, bm = piece(o, J, "rc_jacket", None, 2); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, wz - .01), plane_no=(0, 0, 1), clear_inner=True); soften(bm, 22); bm.normal_update(); el = [hz[f"lowerarm_{x}"][0] for x in "lr"]; sh = [hz[f"upperarm_{x}"][0] for x in "lr"]; hd = [hz[f"hand_{x}"][0] for x in "lr"]
    for v in bm.verts:
        i = 0 if v.co.x > 0 else 1; arm = abs(v.co.x) > abs(sh[i].x) + .015
        if arm: u1 = (el[i] - sh[i]); u2 = (hd[i] - el[i]); a = max(0, min(1, (v.co - sh[i]).dot(u1) / u1.length_squared)); b = max(0, min(1, (v.co - el[i]).dot(u2) / u2.length_squared)); s_ = a * u1.length + b * u2.length + .02
        else: s_ = v.co.z - .9
        v["_"] if False else None; w = abs(math.sin(math.pi * s_ / .078)) ** .6; v.co += v.normal * (.013 + .015 * w + .004 * noise.noise(v.co * 25)) * (.75 if arm else 1.05)
    q = done(q, bm, puffer((.018, .085, .15))); sm = q.modifiers.new("s", "SOLIDIFY"); sm.thickness = .012; P.append(q)
    T = {i for i in B if dom[i].startswith(("pelvis", "thigh", "calf")) and o.data.vertices[i].co.z < wz + .09 and o.data.vertices[i].co.z > hz["foot_l"][0].z + .03}
    q, bm = piece(o, T, "rc_trousers", None, 1); soften(bm, 8); bm.normal_update()
    for v in bm.verts: lo = max(0, 1 - (v.co.z - .1) / .35); v.co += v.normal * (.014 + .014 * lo + .008 * noise.noise(Vector((v.co.x * 9, v.co.y * 9, v.co.z * 26))))
    P.append(done(q, bm, fabric("trousers", (.052, .055, .068))))
    lea = fabric("leather", (.10, .05, .026), 220, .5); V = o.data.vertices
    for sd in "lr":
        sg = 1 if sd == "l" else -1; pts = [V[i].co for i in B if V[i].co.x * sg > 0 and dom[i].startswith(("foot", "ball"))]; P += shoe(pts, sd, rig, lea, .013, plain("sole", (.03, .028, .026), .8), "boot"); sh_ = [V[i].co for i in B if V[i].co.x * sg > 0 and dom[i].startswith(("calf", "foot")) and hz["foot_l"][0].z - .02 < V[i].co.z < hz["foot_l"][0].z + .13]; P += shoe(sh_, sd, rig, lea, .016, None, "shaft", "calf", 3)
    G = {i for i in B if dom[i].startswith(("hand", "thumb") + FING) or (dom[i].startswith("lowerarm") and (o.data.vertices[i].co - hd[0 if o.data.vertices[i].co.x > 0 else 1]).length < .06)}
    q, bm = piece(o, G, "rc_gloves", None, 1); soften(bm, 2); bm.normal_update()
    for v in bm.verts: v.co += v.normal * .0035
    P.append(done(q, bm, fabric("glove", (.42, .22, .07), 260, .7)))
    # scarf: two thick wraps and a hanging end
    nk = hz["neck_01"][0]; red = fabric("wool", (.50, .02, .02), 160, .95); bm = bmesh.new()
    for k, (z, r_, tk) in enumerate(((.006, .094, .031), (.040, .084, .027))):
        ring = []
        for a in range(64):
            th = a / 64 * 2 * math.pi; c_ = Vector((math.sin(th) * r_ * 1.02, nk.y - .012 - math.cos(th) * r_ * .98, nk.z + z + .012 * math.sin(th * 2 + k) - .02 * math.cos(th)))
            rr = Vector((math.sin(th), -math.cos(th), 0)); ring.append([bm.verts.new(c_ + (rr * math.cos(f) * .75 + Vector((0, 0, 1)) * math.sin(f)) * tk * (1 + .16 * noise.noise(Vector((math.sin(th) * 6, math.cos(th) * 6, f * 2 + k * 9))))) for f in [j / 14 * 2 * math.pi for j in range(14)]])
        for a in range(64):
            for j in range(14): bm.faces.new((ring[a][j], ring[a][(j + 1) % 14], ring[(a + 1) % 64][(j + 1) % 14], ring[(a + 1) % 64][j]))
    me = bpy.data.meshes.new("scarf"); bm.to_mesh(me); bm.free(); me.materials.append(red); me.shade_smooth(); P.append(attach(link(bpy.data.objects.new("rc_scarf", me)), rig, "spine_03"))
    # climbing helmet with vents, rim, and goggles on it
    top_ = max(o.data.vertices[i].co.z for i in B); ez = ec[0][0].z; hy = [o.data.vertices[i].co.y for i in B if o.data.vertices[i].co.z > ez + .05]; cy = (min(hy) + max(hy)) / 2; hw = max(abs(o.data.vertices[i].co.x) for i in B if o.data.vertices[i].co.z > ez + .05); hl = (max(hy) - min(hy)) / 2; z0 = ez + .036; hh = top_ - z0
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.02], context="VERTS")
    for v in bm.verts:
        th = math.atan2(v.co.x, -v.co.y); r_ = 1 + .035 * max(0, math.cos(th * 1)) ** 2 * (1 - v.co.z); rib = .03 * max(0, 1 - abs(abs(v.co.x) - .33) / .1) * (v.co.z > .15); v.co = Vector((v.co.x * (hw + .022) * (1 + rib), cy + v.co.y * (hl + .026) * r_ * (1 + rib), z0 + (max(0, v.co.z) ** .92) * (hh + .034) * (1 + rib) - .018 * max(0, -math.cos(th)) * (1 - v.co.z) ** 2))
    me = bpy.data.meshes.new("helmet"); bm.to_mesh(me); bm.free(); hm, t, s = nt("helmet"); s.inputs["Base Color"].default_value = (.52, .012, .012, 1); s.inputs["Roughness"].default_value = .3; s.inputs["Coat Weight"].default_value = .6; ng = N(t, "ShaderNodeTexNoise", Scale=40., Detail=8.); t.links.new(N(t, "ShaderNodeTexCoord").outputs["Object"], ng.inputs[0]); t.links.new(ramp(t, ng.outputs[0], [(.3, (.2, .2, .2)), (.7, (.5, .5, .5))]), s.inputs["Roughness"]); me.materials.append(hm); me.shade_smooth(); h = link(bpy.data.objects.new("rc_helmet", me)); sm = h.modifiers.new("s", "SOLIDIFY"); sm.thickness = .008; sm.offset = 1; P.append(attach(h, rig, "head"))
    blk = plain("rubber", (.012, .012, .014), .55); gl, t, s = nt("lens"); s.inputs["Base Color"].default_value = (.10, .22, .26, 1); s.inputs["Metallic"].default_value = .85; s.inputs["Roughness"].default_value = .07
    for sg in (-1, 1):
        d = Vector((sg * .031, cy - (hl + .026), z0 + .062)); nrm = Vector((sg * .28, -1, .42)).normalized(); R_ = nrm.to_track_quat("Z", "Y").to_matrix().to_4x4()
        for nm, rad, dep, mt in (("cup", .029, .026, blk), ("lens", .0235, .029, gl)):
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=rad * 1.05, radius2=rad * .95, depth=dep, matrix=Matrix.Translation(d) @ R_); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle() > 1], offset=.0025, segments=2, affect="EDGES"); me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free(); me.materials.append(mt); me.shade_auto_smooth() if hasattr(me, "shade_auto_smooth") else me.shade_smooth(); P.append(attach(link(bpy.data.objects.new(nm, me)), rig, "head"))
    bm = bmesh.new(); n_ = 72                      # strap
    vs = [[bm.verts.new((math.sin(a) * (hw + .032) * 1.03, cy - math.cos(a) * (hl + .034) * 1.03, z0 + .046 + dz + .012 * math.cos(a))) for dz in (0, .024)] for a in [k / n_ * 2 * math.pi for k in range(n_)]]
    for k in range(n_): bm.faces.new((vs[k][0], vs[(k + 1) % n_][0], vs[(k + 1) % n_][1], vs[k][1]))
    me = bpy.data.meshes.new("strap"); bm.to_mesh(me); bm.free(); me.materials.append(blk); st = link(bpy.data.objects.new("strap", me)); sm = st.modifiers.new("s", "SOLIDIFY"); sm.thickness = .004; P.append(attach(st, rig, "head"))
    for c, r_ in ec: e = eyeball(c, r_ * .985, rig, "head", (.09, .045, .02)); P.append(eye_attach(e, rig))
    bpy.data.objects.remove(o); return Actor(rig, hz, P)
def eye_attach(e, rig):                            # the eye keeps its own object space for the iris: bone parenting through a constraint
    b = rig.data.bones["head"]; c = e.constraints.new("CHILD_OF"); c.target = rig; c.subtarget = "head"; c.inverse_matrix = b.matrix_local.inverted(); return NoPar(e)
class NoPar:
    def __init__(s, e): s.e = e
    def __setattr__(s, k, v):
        if k == "e": object.__setattr__(s, k, v)
    @property
    def matrix_parent_inverse(s): return Matrix()
def alien():
    o, rig, hz, inn, dom, ec = base(gender=.75, age=.45, muscle=.2, weight=.2, african=.2, caucasian=.4, asian=.4, height=.42); B = inn("body"); P = []; H0 = hz["neck_01"][1]; ez = ec[0][0].z; top_ = max(o.data.vertices[i].co.z for i in B); V = o.data.vertices
    def warp(p):                                   # a big smooth skull, a small chin, no ears
        k = ease((p.z - H0.z + .01) / .06)
        if k <= 0: return p.copy()
        q = p - H0; up = ease((p.z - (ez - .05)) / .12); s_ = 1 + .10 * k + .86 * up; bz = 1 + .55 * up; q2 = Vector((q.x * s_ * (1 - .12 * (1 - up) * k), (q.y + .012) * (1 + .58 * up) - .012, q.z * bz)); return p.lerp(H0 + q2, k)
    # flatten ears and nose first
    HW = .072
    for v in V:
        if v.index in B and v.co.z > H0.z:
            if abs(v.co.x) > HW and ez - .09 < v.co.z < ez + .05: v.co.x = math.copysign(HW + (abs(v.co.x) - HW) * .10, v.co.x)
            fr = -(.0) ; d = math.hypot(v.co.x / .022, (v.co.z - (ez - .035)) / .032)
            if v.co.y < ec[0][0].y and d < 1.4: v.co.y += .017 * (1 - ease(d / 1.4))
    for v in V: v.co = warp(v.co)
    q, bm = piece(o, {i for i in B}, "al_body", None, 1); soften(bm, 3, .4)
    ey = [Vector((sg * .062, 0, ez + .040)) for sg in (1, -1)]
    q = done(q, bm, None) if False else q; bm.normal_update(); bm.to_mesh(q.data); bm.free(); m, t, s = nt("alien_skin"); L = t.links.new; g = N(t, "ShaderNodeTexCoord").outputs["Object"]; n = N(t, "ShaderNodeTexNoise", Scale=5., Detail=8.); v2 = N(t, "ShaderNodeTexVoronoi", Scale=95.); n3 = N(t, "ShaderNodeTexNoise", Scale=28., Detail=6.)
    for z in (n, v2, n3): L(g, z.inputs["Vector"])
    c = ramp(t, n.outputs[0], [(.32, (.10, .045, .19)), (.52, (.24, .12, .38)), (.72, (.36, .22, .47))]); c = mix(t, .5, c, ramp(t, n3.outputs[0], [(.38, (.45, .4, .6)), (.6, (1, 1, 1))]), "MULTIPLY"); L(c, s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .34; s.inputs["Subsurface Weight"].default_value = .22; s.inputs["Subsurface Radius"].default_value = (.012, .005, .012); s.inputs["Subsurface Scale"].default_value = 1.; b = N(t, "ShaderNodeBump", Strength=.35, Distance=.0025); L(v2.outputs[0], b.inputs["Height"]); L(b.outputs[0], s.inputs["Normal"]); q.data.materials.clear(); q.data.materials.append(m); q.data.shade_smooth(); P.append(q)
    fy = lambda e: min(v.co.y for v in q.data.vertices if (v.co.x - e.x) ** 2 + (v.co.z - e.z) ** 2 < .03 ** 2 and v.co.z > H0.z)
    for sg, e in zip((1, -1), ey):
        w = eyeball(Vector((e.x, fy(e) + .024, e.z)), (.040, .030, .058), rig, "head", None, True); w.rotation_euler = (.10, sg * .55, sg * .42); P.append(eye_attach(w, rig))
    # suit: thin silver-grey fabric up to the neck
    wr = {i for i in B if dom[i].startswith(("spine", "clav", "upperarm", "pelvis", "thigh", "calf", "lowerarm")) and V[i].co.z < hz["neck_01"][0].z + .02 and not (dom[i].startswith("lowerarm") and (V[i].co - hz["hand_l" if V[i].co.x > 0 else "hand_r"][0]).length < .05)} | {i for i in B if dom[i].startswith("foot")}
    q, bm = piece(o, wr | {i for i in B if dom[i].startswith(("neck", "head")) and V[i].co.z < hz["neck_01"][0].z + .06}, "al_suit", None, 1); nz = hz["neck_01"][0]; bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, nz.y, nz.z + .012), plane_no=Vector((0, .35, 1)).normalized(), clear_outer=True); soften(bm, 26); bm.normal_update()
    for v in bm.verts: cr = max(0, 1 - abs((v.co - Vector((0, nz.y, nz.z + .012))).dot(Vector((0, .35, 1)).normalized())) / .022); v.co += v.normal * (.011 + .010 * min(1, cr * 1.8) * (abs(v.co.x) < .12) + .005 * noise.noise(Vector((v.co.x * 14, v.co.y * 14, v.co.z * 30)))); v.co.z = max(0, v.co.z)
    sm_ = fabric("suit", (.16, .17, .19), 420, .55); sm_.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = .25; q = done(q, bm, sm_); m2 = q.modifiers.new("s", "SOLIDIFY"); m2.thickness = .005; m2.offset = 1; P.append(q)
    for sd in "lr": sg = 1 if sd == "l" else -1; P += shoe([V[i].co for i in B if V[i].co.x * sg > 0 and dom[i].startswith(("foot", "ball"))], sd, rig, plain("al_boot", (.03, .03, .036), .35), .012, plain("sole", (.02, .02, .022), .8), "alboot")
    bpy.data.objects.remove(o); return Actor(rig, hz, P)
