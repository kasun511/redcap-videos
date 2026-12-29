# rk.py: realistic kit. materials, stone blocks, sky, workers (MPFB bodies, CC0), IK posing
import bpy, bmesh, math, random, numpy as np, os, sys
from mathutils import Vector, noise, Matrix
import hum
C, H = 1.3, .83                      # a normal core block: 1.3 x 1.3 x 0.83 m
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); hum.boot()
def link(o, col=None): (col or bpy.context.scene.collection).objects.link(o); return o
def nt(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes.get("Principled BSDF") or t.nodes.new("ShaderNodeBsdfPrincipled"); return m, t, b
def N(t, k, **a):
    n = t.nodes.new(k)
    for q, v in a.items():
        if q in n.inputs.keys(): n.inputs[q].default_value = v
        else: setattr(n, q, v)
    return n
def ramp(t, fac, stops):
    r = N(t, "ShaderNodeValToRGB"); e = r.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for x, (p, c) in zip(e, stops): x.position = p; x.color = (*c, 1)
    t.links.new(fac, r.inputs[0]); return r.outputs[0]
def mix(t, f, a, b, mode="MIX"):
    m = N(t, "ShaderNodeMix", data_type="RGBA", blend_type=mode); I = [i for i in m.inputs if i.type == "RGBA"]
    if hasattr(f, "is_output"): t.links.new(f, m.inputs[0])
    else: m.inputs[0].default_value = f
    for s, v in zip(I, (a, b)):
        if hasattr(v, "is_output"): t.links.new(v, s)
        else: s.default_value = (*v, 1)
    return [o for o in m.outputs if o.type == "RGBA"][0]
def stone(name="stone", a=(.37, .235, .115), b=(.60, .43, .235), c=(.76, .60, .38), rough=.93, bump=.5, wet=None):
    m, t, s = nt(name); L = t.links.new; tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; oi = N(t, "ShaderNodeObjectInfo")
    off = N(t, "ShaderNodeVectorMath", operation="ADD"); sc = N(t, "ShaderNodeVectorMath", operation="SCALE", Scale=37.); L(oi.outputs["Random"], sc.inputs[0]); L(tc, off.inputs[0]); L(sc.outputs[0], off.inputs[1]); v = off.outputs[0]
    n1 = N(t, "ShaderNodeTexNoise", Scale=1.6, Detail=8., Roughness=.62); n2 = N(t, "ShaderNodeTexNoise", Scale=17., Detail=6., Roughness=.7); vo = N(t, "ShaderNodeTexVoronoi", Scale=26.); n4 = N(t, "ShaderNodeTexNoise", Scale=95., Detail=3.)
    st = N(t, "ShaderNodeMapping"); st.inputs["Scale"].default_value = (.5, .5, 7); L(v, st.inputs[0]); n3 = N(t, "ShaderNodeTexNoise", Scale=1.3, Detail=5.); L(st.outputs[0], n3.inputs[0])
    for n in (n1, n2, vo, n4): L(v, n.inputs["Vector"])
    base = ramp(t, n1.outputs[0], [(.3, a), (.5, b), (.72, c)]); lay = ramp(t, n3.outputs[0], [(.35, (.72, .68, .62)), (.6, (1, 1, 1))]); col = mix(t, .55, base, lay, "MULTIPLY")
    spk = ramp(t, n2.outputs[0], [(.36, (.55, .5, .45)), (.5, (1, 1, 1))]); col = mix(t, .6, col, spk, "MULTIPLY")
    tone = ramp(t, oi.outputs["Random"], [(0, (.74, .70, .66)), (.5, (1, .97, .93)), (1, (1.0, 1.0, 1.0))]); col = mix(t, .9, col, tone, "MULTIPLY"); L(col, s.inputs["Base Color"]); s.inputs["Roughness"].default_value = rough
    ad = N(t, "ShaderNodeMath", operation="ADD"); L(n2.outputs[0], ad.inputs[0]); mu = N(t, "ShaderNodeMath", operation="MULTIPLY"); mu.inputs[1].default_value = .35; L(n4.outputs[0], mu.inputs[0]); L(mu.outputs[0], ad.inputs[1])
    a2 = N(t, "ShaderNodeMath", operation="ADD"); L(ad.outputs[0], a2.inputs[0]); pit = N(t, "ShaderNodeMath", operation="MULTIPLY"); pit.inputs[1].default_value = .5; L(vo.outputs[0], pit.inputs[0]); L(pit.outputs[0], a2.inputs[1])
    bp = N(t, "ShaderNodeBump", Strength=bump, Distance=.035); L(a2.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"]); return m
def sand(name="sand", track=None):
    m, t, s = nt(name); L = t.links.new; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]
    n1 = N(t, "ShaderNodeTexNoise", Scale=.35, Detail=7.); n2 = N(t, "ShaderNodeTexNoise", Scale=9., Detail=9., Roughness=.72); n3 = N(t, "ShaderNodeTexNoise", Scale=140., Detail=2.); n5 = N(t, "ShaderNodeTexVoronoi", Scale=3.1)
    for n in (n1, n2, n3, n5): L(g, n.inputs["Vector"])
    col = ramp(t, n1.outputs[0], [(.3, (.45, .275, .135)), (.55, (.62, .41, .215)), (.75, (.72, .51, .29))]); col = mix(t, .5, col, ramp(t, n2.outputs[0], [(.35, (.62, .58, .54)), (.6, (1, 1, 1))]), "MULTIPLY")
    if track:                                   # wet track: |y| < w
        sx = N(t, "ShaderNodeSeparateXYZ"); L(g, sx.inputs[0]); ab = N(t, "ShaderNodeMath", operation="ABSOLUTE"); L(sx.outputs[1], ab.inputs[0]); wn = N(t, "ShaderNodeMath", operation="MULTIPLY_ADD"); wn.inputs[1].default_value = .55; L(n2.outputs[0], wn.inputs[0]); L(ab.outputs[0], wn.inputs[2]); dv = N(t, "ShaderNodeMath", operation="DIVIDE"); dv.inputs[1].default_value = 4.; L(wn.outputs[0], dv.inputs[0])
        k = ramp(t, dv.outputs[0], [(track / 4, (1, 1, 1)), ((track + .16) / 4, (0, 0, 0))]); col = mix(t, k, col, mix(t, 1., col, (.42, .37, .33), "MULTIPLY")); rr = N(t, "ShaderNodeMapRange"); rr.inputs["To Min"].default_value = .95; rr.inputs["To Max"].default_value = .42; L(k, rr.inputs[0]); L(rr.outputs[0], s.inputs["Roughness"])
    else: s.inputs["Roughness"].default_value = .95
    L(col, s.inputs["Base Color"]); b1 = N(t, "ShaderNodeBump", Strength=.55, Distance=.09); L(n2.outputs[0], b1.inputs["Height"]); b2 = N(t, "ShaderNodeBump", Strength=.35, Distance=.006); L(n3.outputs[0], b2.inputs["Height"]); L(b1.outputs[0], b2.inputs["Normal"]); L(b2.outputs[0], s.inputs["Normal"]); return m
def haze(m, near=60., far=2600., col=(.66, .70, .74), mx=.8):
    t = m.node_tree; L = t.links.new; o = next(n for n in t.nodes if n.type == "OUTPUT_MATERIAL"); src = o.inputs[0].links[0].from_socket; cd = N(t, "ShaderNodeCameraData"); mr = N(t, "ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHERSTEP"; mr.inputs["From Min"].default_value = near; mr.inputs["From Max"].default_value = far; mr.inputs["To Max"].default_value = mx; L(cd.outputs["View Distance"], mr.inputs[0]); pw = N(t, "ShaderNodeMath", operation="POWER"); pw.inputs[1].default_value = .6; L(mr.outputs[0], pw.inputs[0]); e = N(t, "ShaderNodeEmission", Strength=.62); e.inputs[0].default_value = (*col, 1); ms = N(t, "ShaderNodeMixShader"); L(pw.outputs[0], ms.inputs[0]); L(src, ms.inputs[1]); L(e.outputs[0], ms.inputs[2]); L(ms.outputs[0], o.inputs[0]); return m
def chips(n, xr, yr, z, seed=1, sz=(.02, .07), mat=None):
    r_ = random.Random(seed); ms = []
    for i in range(6):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
        for v in bm.verts: v.co *= .75 + .55 * noise.noise(v.co * 1.4 + Vector((i * 9, 0, 0))); v.co.z *= .6
        me = bpy.data.meshes.new("chip"); bm.to_mesh(me); bm.free(); me.materials.append(mat); ms.append(me)
    for i in range(n): k = r_.uniform(0, 1) ** 3; q = sz[0] + (sz[1] - sz[0]) * k; o = obj("chip", ms[i % 6], (r_.uniform(*xr), r_.uniform(*yr), z + q * .25), r_.uniform(0, 6)); o.scale = (q, q * r_.uniform(.6, 1), q)
def desert(z=-26, name="desert"):
    n = 220; g = np.linspace(-1, 1, n); g = np.sign(g) * (np.abs(g) * 60 + np.abs(g) ** 4 * 5200); vs = []; me = bpy.data.meshes.new(name)
    for x in g:
        for y in g: dd = math.hypot(x, y); q = Vector((x, y, 0)); vs.append((x, y, z + (noise.noise(q / 60) * 3 + noise.noise(q / 190) * 13 + noise.noise(q / 24) * .8) * min(1, max(0, (dd - 70) / 260))))
    me.from_pydata(vs, [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); me.materials.append(haze(sand("sand_far"))); me.shade_smooth(); return obj(name, me)
def far_pyramid(x, y, z, base, hh, ang=0):
    """a finished pyramid far away: thin courses, so the edge is not a clean toy triangle"""
    bm = bmesh.new(); k = 90
    for i in range(k): w = base * (1 - i / k); m_ = Matrix.Translation((0, 0, hh * (i + .5) / k)) @ Matrix.Diagonal((w, w, hh / k, 1)); bmesh.ops.create_cube(bm, size=1, matrix=m_)
    me = bpy.data.meshes.new("fp"); bm.to_mesh(me); bm.free(); me.materials.append(haze(stone("farstone", bump=0), near=60)); return obj("farpyr", me, (x, y, z), ang)
def wood():
    m, t, s = nt("wood"); L = t.links.new; tc = N(t, "ShaderNodeTexCoord").outputs["Object"]; mp = N(t, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.7, 9, 9); L(tc, mp.inputs[0]); n = N(t, "ShaderNodeTexNoise", Scale=2.4, Detail=9., Roughness=.65); L(mp.outputs[0], n.inputs[0]); L(ramp(t, n.outputs[0], [(.3, (.075, .04, .02)), (.55, (.21, .12, .06)), (.75, (.33, .21, .115))]), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .75; b = N(t, "ShaderNodeBump", Strength=.6, Distance=.012); L(n.outputs[0], b.inputs["Height"]); L(b.outputs[0], s.inputs["Normal"]); return m
def rope_m():
    m, t, s = nt("rope"); L = t.links.new; uv = N(t, "ShaderNodeUVMap"); w = N(t, "ShaderNodeTexWave", Scale=60.); w.bands_direction = "DIAGONAL"; g = N(t, "ShaderNodeTexCoord").outputs["Object"]; L(g, w.inputs[0]); L(ramp(t, w.outputs[0], [(.1, (.19, .125, .06)), (.8, (.47, .35, .2))]), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .9; b = N(t, "ShaderNodeBump", Strength=.8, Distance=.008); L(w.outputs[0], b.inputs["Height"]); L(b.outputs[0], s.inputs["Normal"]); return m
def cloth():
    m, t, s = nt("linen"); L = t.links.new; g = N(t, "ShaderNodeTexCoord").outputs["Object"]; n = N(t, "ShaderNodeTexNoise", Scale=7., Detail=7.); L(g, n.inputs[0]); oi = N(t, "ShaderNodeObjectInfo"); c = ramp(t, n.outputs[0], [(.3, (.42, .33, .22)), (.55, (.66, .58, .45)), (.75, (.76, .70, .58))]); L(mix(t, .6, c, ramp(t, oi.outputs["Random"], [(0, (.72, .62, .5)), (1, (1, 1, 1))]), "MULTIPLY"), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .95
    mp = N(t, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (26, 26, 1.2); L(g, mp.inputs[0]); f = N(t, "ShaderNodeTexNoise", Scale=1., Detail=4.); L(mp.outputs[0], f.inputs[0]); b = N(t, "ShaderNodeBump", Strength=.9, Distance=.03); L(f.outputs[0], b.inputs["Height"]); L(b.outputs[0], s.inputs["Normal"]); return m
def skin(i, tone):
    m, t, s = nt(f"skin{i}"); L = t.links.new; g = N(t, "ShaderNodeTexCoord").outputs["Object"]; n = N(t, "ShaderNodeTexNoise", Scale=9., Detail=6.); p = N(t, "ShaderNodeTexNoise", Scale=330., Detail=2.); L(g, n.inputs[0]); L(g, p.inputs[0])
    d = tuple(x * .62 for x in tone); c = ramp(t, n.outputs[0], [(.3, d), (.6, tone), (.8, tuple(min(1, x * 1.18) for x in tone))]); vc = N(t, "ShaderNodeVertexColor", layer_name="hair"); c = mix(t, vc.outputs[0], c, (.016, .011, .008)); L(c, s.inputs["Base Color"]); s.inputs["Roughness"].default_value = .46; s.inputs["Subsurface Weight"].default_value = .12; s.inputs["Subsurface Radius"].default_value = (.012, .005, .003); s.inputs["Subsurface Scale"].default_value = 1.
    b = N(t, "ShaderNodeBump", Strength=.25, Distance=.002); L(p.outputs[0], b.inputs["Height"]); L(b.outputs[0], s.inputs["Normal"]); return m
def plain(name, c, r=.5):
    m, t, s = nt(name); s.inputs["Base Color"].default_value = (*c, 1); s.inputs["Roughness"].default_value = r; return m
def rock(name, sx, sy, sz, seed, mat, cuts=9, amp=.022, chip=.05, bev=.03):
    """A cut stone: flat faces, worn edges, chips. Its box stays inside sx x sy x sz so neighbours never touch wrongly. Origin: bottom centre."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=2, affect="EDGES"); bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .3 * min(sx, sy, sz)], cuts=cuts, use_grid_fill=True)
    r = random.Random(seed); o = Vector((r.uniform(0, 99), r.uniform(0, 99), r.uniform(0, 99)))
    for v in bm.verts:
        p = v.co.copy(); u = Vector((abs(p.x) / sx * 2, abs(p.y) / sy * 2, abs(p.z) / sz * 2)); ed = sorted(u)[1]; k = max(0, (ed - .8) / .2); n1 = noise.noise(p * 2.3 + o) * .5 + .5; n2 = noise.noise(p * 7 + o) * .5 + .5; ch = max(0, noise.noise(p * 3.1 + o * 2) - .12); dd = amp * (n1 * .8 + n2 * .5) + k * (chip * ch * 3 + .012 * n2)
        v.co -= Vector([(1 if q > 0 else -1) * dd * (a > .82) for q, a in zip(p, u)])
        if p.z < -sz * .49: v.co.z = -sz / 2
    for v in bm.verts: v.co.z += sz / 2
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat); me.shade_smooth(); return me
def obj(name, me, loc=(0, 0, 0), rot=0, col=None):
    o = bpy.data.objects.new(name, me); o.location = loc; o.rotation_euler = (0, 0, rot); return link(o, col)
def sun_sky(el=34, az=-55, energy=5.2, sky=.12, haze=1.6):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes.get("Background") or t.nodes.new("ShaderNodeBackground"); s = t.nodes.new("ShaderNodeTexSky")
    s.sky_type = "MULTIPLE_SCATTERING" if "MULTIPLE_SCATTERING" in s.bl_rna.properties["sky_type"].enum_items.keys() else "NISHITA"
    s.sun_disc = False; s.sun_elevation = math.radians(el); s.sun_rotation = math.radians(90 - az)
    for q, v in (("air_density", 1.), ("aerosol_density", haze), ("dust_density", haze), ("ozone_density", 1.2)):
        if hasattr(s, q): setattr(s, q, v)
    t.links.new(s.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = sky; o = t.nodes.get("World Output"); t.links.new(bg.outputs[0], o.inputs[0])
    l = bpy.data.lights.new("sun", "SUN"); l.energy = energy; l.angle = math.radians(.8); l.color = (1, .85, .64); q = link(bpy.data.objects.new("sun", l)); d = Vector((math.cos(math.radians(el)) * math.cos(math.radians(az)), math.cos(math.radians(el)) * math.sin(math.radians(az)), math.sin(math.radians(el)))); q.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return s
def cam(lens=35, dof=None, f=5.6):
    c = bpy.data.cameras.new("cam"); c.lens = lens; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.clip_end = 4000; o = link(bpy.data.objects.new("cam", c)); bpy.context.scene.camera = o; return o
def look(o, p, q, fr=None, roll=0):
    o.location = p; o.rotation_euler = (Vector(q) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    if fr is not None: o.keyframe_insert("location", frame=fr); o.keyframe_insert("rotation_euler", frame=fr)
def render_set(w=540, h=960, spp=20, fps=30):
    s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = spp; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .06; s.cycles.use_denoising = True; s.cycles.denoiser = "OPENIMAGEDENOISE"; s.cycles.max_bounces = 4; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 1; s.cycles.transmission_bounces = 0; s.cycles.volume_bounces = 0; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.fps = fps; s.render.use_persistent_data = True; s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Punchy"; s.view_settings.exposure = .55; s.render.image_settings.file_format = "PNG"; return s
# ---------- workers
BODY = {}; EC = {}
def body(i, tone, **mac):
    """one body shape: skin, kilt and head cloth as three meshes that share a rig (Unreal-style bones)"""
    from bl_ext.user_default.mpfb.services.humanservice import HumanService; from bl_ext.user_default.mpfb.services.targetservice import TargetService; from bl_ext.user_default.mpfb.entities.objectproperties import HumanObjectProperties as P
    o = HumanService.create_human()
    for k, v in mac.items(): P.set_value(k, v, entity_reference=o)
    TargetService.reapply_macro_details(o); rig = HumanService.add_builtin_rig(o, "game_engine"); bpy.context.view_layer.update()
    for m in [m for m in o.modifiers if m.type == "MASK"]: o.modifiers.remove(m)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.shape_key_remove(all=True, apply_mix=True)
    gi = {g.name: g.index for g in o.vertex_groups}; me = o.data; inn = lambda n: {v.index for v in me.vertices if any(g.group == gi[n] for g in v.groups)}
    parts = dict(skin=inn("body"), kilt=inn("helper-skirt"), cap=inn("body"), eyes=inn("helper-l-eye") | inn("helper-r-eye")); hz = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in rig.data.bones}; out = {}; EL = [me.vertices[k].co for k in parts['eyes']]; EZ = sum(v.z for v in EL) / len(EL); EY = min(v.y for v in EL)
    for n, keep in parts.items():
        q = o.copy(); q.data = o.data.copy(); link(q); bm = bmesh.new(); bm.from_mesh(q.data); bm.verts.ensure_lookup_table(); drop = [v for v in bm.verts if v.index not in keep]
        if n == "kilt": top = max(bm.verts[k].co.z for k in keep); lo = min(bm.verts[k].co.z for k in keep); cut = hz["calf_l"][0].z + .02; drop += [bm.verts[k] for k in keep if bm.verts[k].co.z < cut]
        if n == "cap": drop += [bm.verts[k] for k in keep if bm.verts[k].co.z < EZ + .015 + (bm.verts[k].co.y - EY) * -.10]
        bmesh.ops.delete(bm, geom=list(set(drop)), context="VERTS")
        if n == "cap":
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, EY, EZ + .043), plane_no=Vector((0, .10, 1)).normalized(), clear_inner=True)
            for v in bm.verts: v.co += Vector((v.co.x, v.co.y - EY - .09, 0)).normalized() * .004
        bm.to_mesh(q.data); bm.free(); q.data.materials.clear(); q.data.shade_smooth(); q.name = f"b{i}_{n}"; out[n] = q
        if n in ("kilt", "cap"): sm = q.modifiers.new("sol", "SOLIDIFY"); sm.thickness = .016 if n == "cap" else .012; sm.offset = 1
    sk = out["skin"].data; ca = sk.color_attributes.new("hair", "FLOAT_COLOR", "POINT"); eye = [v.co.copy() for v in out["eyes"].data.vertices]; ez = sum(v.z for v in eye) / len(eye); ey = min(v.y for v in eye)
    for v in sk.vertices:                      # eyebrows and short beard, painted
        ax = abs(v.co.x); br = max(0, 1 - abs(v.co.z - (ez + .021 - max(0, ax - .035) * .25)) / .0065) * (.012 < ax < .052) * (v.co.y < ey + .02); hy = hz["head"][0].y; sc = max(0, min(1, (v.co.z - (ez + (.052 if v.co.y < hy + .02 else -.045)) + noise.noise(v.co * 60) * .008) / .012)) * (v.co.z > ez - .06) * (ax < .082); bd = max(0, min(1, (ez - .062 - v.co.z) / .02)) * (v.co.z > hz["neck_01"][1].z - .02) * (v.co.y < hy - .035) * .35; ca.data[v.index].color = (min(1, max(br * 1.6, sc * .96, bd)),) * 3 + (1,)
    out["eyes"].hide_render = out["eyes"].hide_viewport = True; ecs = []
    for sd in "lr": e = [me.vertices[k].co.copy() for k in inn(f"helper-{sd}-eye")]; c = sum(e, Vector()) / len(e); ecs.append((c, max((v - c).length for v in e)))
    out.pop("eyes"); EC[i] = ecs; bpy.data.objects.remove(o); return out, rig, hz
def eye_mat():
    m, t, s = nt("eye"); L = t.links.new; g = N(t, "ShaderNodeNewGeometry"); s.inputs["Base Color"].default_value = (.05, .03, .02, 1); s.inputs["Roughness"].default_value = .12; return m
