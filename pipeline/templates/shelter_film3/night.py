# night.py: evening sky, flash, mushroom cloud, ash on everything
from shel import *
from yard import yard
def evening(k=1.):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; L = t.links.new; bg = t.nodes.get("Background") or t.nodes.new("ShaderNodeBackground"); g = N(t, "ShaderNodeTexCoord"); sx = N(t, "ShaderNodeSeparateXYZ"); L(g.outputs["Generated"], sx.inputs[0]); c = ramp(t, sx.outputs[2], [(0, (.30, .13, .055)), (.06, (.20, .115, .10)), (.22, (.060, .070, .125)), (.6, (.016, .024, .060))]); n = N(t, "ShaderNodeTexNoise", Scale=2.6, Detail=8.); mp = N(t, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 3.4); L(g.outputs["Generated"], mp.inputs[0]); L(mp.outputs[0], n.inputs[0]); c = mix(t, .55, c, ramp(t, n.outputs[0], [(.42, (.55, .55, .6)), (.62, (1.5, 1.35, 1.25))]), "MULTIPLY"); L(c, bg.inputs[0]); bg.inputs[1].default_value = k; L(bg.outputs[0], (t.nodes.get("World Output") or t.nodes.new("ShaderNodeOutputWorld")).inputs[0]); ml = bpy.data.lights.new("dusk", "SUN"); ml.energy = .55; ml.color = (.62, .72, 1.); ml.angle = .6; mo = link(bpy.data.objects.new("dusk", ml)); mo.rotation_euler = Vector((-.35, -.8, .62)).to_track_quat("Z", "Y").to_euler(); return bg.inputs[1]
def cloud(x, y, H, t0, rate=1., seed=4, hot=1.):
    """mushroom cloud out of rolling puffs, lit from inside. grows from t0"""
    m, t, s = nt("smoke"); L = t.links.new; g = N(t, "ShaderNodeTexCoord").outputs["Object"]; oi = N(t, "ShaderNodeObjectInfo"); n = N(t, "ShaderNodeTexNoise", Scale=2.6, Detail=9., Roughness=.68); ad = N(t, "ShaderNodeVectorMath", operation="ADD"); q = N(t, "ShaderNodeVectorMath", operation="SCALE", Scale=30.); L(oi.outputs["Random"], q.inputs[0]); L(g, ad.inputs[0]); L(q.outputs[0], ad.inputs[1]); L(ad.outputs[0], n.inputs["Vector"]); L(ramp(t, n.outputs[0], [(.3, (.10, .075, .062)), (.6, (.30, .225, .18)), (.8, (.48, .37, .29))]), s.inputs["Base Color"]); s.inputs["Roughness"].default_value = 1.
    ho = N(t, "ShaderNodeValue"); e = ramp(t, n.outputs[0], [(.34, (1., .34, .05)), (.45, (.42, .06, .008)), (.55, (0, 0, 0))]); L(e, s.inputs["Emission Color"]); L(ho.outputs[0], s.inputs["Emission Strength"]); bp = N(t, "ShaderNodeBump", Strength=.8, Distance=.25); L(n.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], s.inputs["Normal"])
    M_ = []
    for k in range(6):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
        for v in bm.verts: p = v.co * 1.4 + Vector((k * 7, 0, 0)); b = (1 - abs(noise.noise(p * 1.5))) * .30 + (1 - abs(noise.noise(p * 3.4))) * .15 + (1 - abs(noise.noise(p * 8))) * .06; v.co *= .56 + b
        me = bpy.data.meshes.new("puff"); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); M_.append(me)
    r = random.Random(seed); P = []
    for i in range(110): a = i / 110 * 6.283 * 5; P.append(("cap", a + r.uniform(-.2, .2), r.uniform(.0, 6.28), r.uniform(.055, .115)))
    for i in range(46): P.append(("top", r.uniform(0, 6.28), r.uniform(0, 1), r.uniform(.08, .14)))
    for i in range(60): P.append(("stem", r.uniform(0, 6.28), i / 60, r.uniform(.034, .058)))
    for i in range(50): P.append(("base", r.uniform(0, 6.28), r.uniform(0, 1), r.uniform(.03, .07)))
    O = [obj("puff", M_[i % 6]) for i in range(len(P))]
    for f in range(F0[0], F1[0] + 1, 3):
        T = max(0, (f / FPS - t0)) * rate; g_ = 1 - math.exp(-T / 2.2); rise = .16 + .60 * g_; ho.outputs[0].default_value = (20 * math.exp(-T / .6) + 2.6 * math.exp(-T / 5.)) * hot; ho.outputs[0].keyframe_insert("default_value", frame=f)
        for o, (k, a, b, rad) in zip(O, P):
            s_ = (.30 + .70 * g_)
            if k == "cap": ph = b + T * .55; R = (.09 + .20 * g_) + .085 * s_ * math.cos(ph); z = rise + .075 * s_ * math.sin(ph)
            elif k == "top": R = (.16 * math.sqrt(b)) * s_; z = rise + (.10 - .06 * b) * s_
            elif k == "stem": R = .035 * s_; z = rise * b
            else: R = (.06 + .24 * b) * g_ ** .7; z = .012 + .02 * (1 - b)
            rr = rad * (s_ if k != "base" else .5 + .5 * g_) * (.85 if k == "stem" else 1); key(o, f, loc=(x + H * R * math.cos(a), y + H * R * math.sin(a), H * z), rot=(T * .35 + a, b, a), sc=H * rr if T > 0 else .001)
    return ho
def flash(t0, az=78, el=17):
    """light of the explosion: comes from behind the house"""
    l = bpy.data.lights.new("flash", "SUN"); l.angle = math.radians(2.); l.color = (1, .72, .45); o = link(bpy.data.objects.new("flash", l)); d = Vector((math.cos(math.radians(el)) * math.cos(math.radians(az)), math.cos(math.radians(el)) * math.sin(math.radians(az)), math.sin(math.radians(el)))); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    for f in range(F0[0], F1[0] + 1): T = f / FPS - t0; l.energy = 0 if T < 0 else (60 * min(1, T / .05) * math.exp(-max(0, T - .05) / .42) + 1.6 * math.exp(-T / 5.)); l.keyframe_insert("energy", frame=f)
    return o
def ash_all(val, names=None):
    """a grey layer that grows on everything that looks up. val(t) 0..1"""
    for m in list(bpy.data.materials):
        if not m.use_nodes or m.name.split(".")[0] in ("smoke", "ashf", "lamp", "led", "led2", "glass", "ray") or "_w" in m.name: continue
        t = m.node_tree; s = t.nodes.get("Principled BSDF")
        if not s: continue
        b = s.inputs["Base Color"]; src = b.links[0].from_socket if b.links else tuple(b.default_value)[:3]; g = N(t, "ShaderNodeNewGeometry"); sx = N(t, "ShaderNodeSeparateXYZ"); t.links.new(g.outputs["Normal"], sx.inputs[0]); a = N(t, "ShaderNodeMath", operation="ABSOLUTE"); t.links.new(sx.outputs[2], a.inputs[0]); up = N(t, "ShaderNodeMapRange"); up.inputs["From Min"].default_value = .1; up.inputs["From Max"].default_value = .75; t.links.new(a.outputs[0], up.inputs[0]); n = N(t, "ShaderNodeTexNoise", Scale=3., Detail=7.); t.links.new(g.outputs["Position"], n.inputs["Vector"]); nr = N(t, "ShaderNodeMapRange"); nr.inputs["From Min"].default_value = .3; nr.inputs["From Max"].default_value = .7; nr.inputs["To Min"].default_value = .55; t.links.new(n.outputs[0], nr.inputs[0]); mu = N(t, "ShaderNodeMath", operation="MULTIPLY"); t.links.new(up.outputs[0], mu.inputs[0]); t.links.new(nr.outputs[0], mu.inputs[1]); v = N(t, "ShaderNodeMath", operation="MULTIPLY"); t.links.new(mu.outputs[0], v.inputs[0]); t.links.new(mix(t, v.outputs[0], src, (.30, .285, .27)), b)
        for f in range(F0[0], F1[0] + 1, 6): v.inputs[1].default_value = val(f / FPS); v.inputs[1].keyframe_insert("default_value", frame=f)
def ashfall(xr, yr, zr, n, t0, sz=(.004, .012), v=(.5, .9), seed=2, wind=.12):
    r = random.Random(seed); m = paint("ashf", (.42, .40, .38), .95, 0, .3); fl = [rock(f"fl{i}", 1, .8, .22, i, m, cuts=2, amp=.12, chip=.2, bev=.1) for i in range(3)]; H = zr[1] - zr[0]
    for i in range(n):
        o = obj("ash", fl[i % 3]); k = r.uniform(*sz); o.scale = (k,) * 3; x, y = r.uniform(*xr), r.uniform(*yr); z = r.uniform(0, H); vv = r.uniform(*v); p = r.random() * 6.3; st = 6; last = None
        for f in range(F0[0], F1[0] + st, st):
            t = f / FPS; h = (z - vv * t) % H; hid = t < t0 + h * 0 or (t < t0 + (H - h) / vv * .0); zz = zr[0] + h; w = last is not None and h > last; last = h
            if w: key(o, f - 1, hide=True)
            if t < t0: key(o, f, hide=True); continue
            key(o, f, loc=(x + .10 * math.sin(p + t * 1.6) + wind * h * -.5, y + .08 * math.cos(p * 2 + t * 1.3), zz), rot=(t * 2 + p, p + t, 0)); key(o, f + (1 if w else 0), hide=False)
