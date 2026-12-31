# mod.py: helpers for the modern bunker film: water, gas, air streams, scan pictures, robot, status lights
from props import *
from sect import section
from night import evening, flash
from yard import yard
def bounce(n=28): bpy.context.scene.cycles.transparent_max_bounces = n
def keyv(sock, P):
    for t, v in P: sock.default_value = v; sock.keyframe_insert("default_value", frame=int(round(t * FPS)))
def em(m): return m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
def lawn(hole=None):
    gm = ground_m(); me = bpy.data.meshes.new("lawn"); n = 60; g = np.linspace(-1, 1, n); g = np.sign(g) * (np.abs(g) * 30 + np.abs(g) ** 4 * 3500); me.from_pydata([(x, y, -.004) for x in g for y in g], [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); me.materials.append(gm); return obj("lawn", me)
def waterm(name="water", c=(.010, .030, .034), sc=2.2, sp=.5, st=.35):
    """open water: dark, shiny, with small moving waves"""
    m, t, s = nt(name); L = t.links.new; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; n = N(t, "ShaderNodeTexNoise", Scale=sc, Detail=4.); n.noise_dimensions = "4D"; L(g, n.inputs["Vector"]); keyv(n.inputs["W"], [(F0[0] / FPS, F0[0] / FPS * sp), (F1[0] / FPS, F1[0] / FPS * sp)]); s.inputs["Base Color"].default_value = (*c, 1); s.inputs["Roughness"].default_value = .04; s.inputs["Specular IOR Level"].default_value = .9; b = N(t, "ShaderNodeBump", Strength=st, Distance=.06); L(n.outputs[0], b.inputs["Height"]); L(b.outputs[0], s.inputs["Normal"]); return m
def clear(name, c, a, r=.08, e=0.):
    m, t, s = nt(name); s.inputs["Base Color"].default_value = (*c, 1); s.inputs["Alpha"].default_value = a; s.inputs["Roughness"].default_value = r; s.inputs["Emission Color"].default_value = (*c, 1); s.inputs["Emission Strength"].default_value = e; return m
def puffm(name, c, dens=.5, e=0., pw=2.2):
    """soft smoke ball: thick in the middle, gone at the edge. the object colour's alpha fades it"""
    m, t, s = nt(name); L = t.links.new; lw = N(t, "ShaderNodeLayerWeight", Blend=.5); inv = N(t, "ShaderNodeMath", operation="SUBTRACT"); inv.inputs[0].default_value = 1.; L(lw.outputs["Facing"], inv.inputs[1]); p = N(t, "ShaderNodeMath", operation="POWER"); p.inputs[1].default_value = pw; L(inv.outputs[0], p.inputs[0]); oi = N(t, "ShaderNodeObjectInfo"); g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; n = N(t, "ShaderNodeTexNoise", Scale=5., Detail=5.); L(g, n.inputs["Vector"]); nr = N(t, "ShaderNodeMapRange"); nr.inputs["From Min"].default_value = .32; nr.inputs["From Max"].default_value = .68; L(n.outputs[0], nr.inputs[0]); a = None
    for q in (nr.outputs[0], oi.outputs["Alpha"]): k = N(t, "ShaderNodeMath", operation="MULTIPLY"); L(a or p.outputs[0], k.inputs[0]); L(q, k.inputs[1]); a = k.outputs[0]
    k = N(t, "ShaderNodeMath", operation="MULTIPLY"); k.inputs[1].default_value = dens; L(a, k.inputs[0]); L(k.outputs[0], s.inputs["Alpha"]); s.inputs["Base Color"].default_value = (*c, 1); s.inputs["Roughness"].default_value = 1.; s.inputs["Emission Color"].default_value = (*c, 1); s.inputs["Emission Strength"].default_value = e; return m
_ball = {}
def ball(m, seg=20):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2 + 2, radius=1.); me = bpy.data.meshes.new("ball"); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); return me
def puffs(m, n, t0, t1, life, path, s0, s1, seed=1, step=3, fin_=.6):
    """n smoke balls start between t0 and t1; path(u 0..1, age s, r list) -> place"""
    r = random.Random(seed); me = ball(m); 
    for i in range(n):
        t = t0 + (t1 - t0) * (i + r.random() * .8) / n; q = [r.uniform(-1, 1) for _ in range(6)]; lf = life * r.uniform(.8, 1.2); a, b = int(t * FPS), int((t + lf) * FPS)
        if b < F0[0] or a > F1[0]: continue
        o = obj("puff", me); o.visible_shadow = False; o.visible_diffuse = False; o.color = (1, 1, 1, 0); key(o, F0[0], hide=a > F0[0]); a > F0[0] and key(o, a, hide=False); key(o, b, hide=True); k = r.uniform(.8, 1.25)
        for f in list(range(max(a, F0[0] - 3), min(b, F1[0] + 3) + 1, step)):
            u = (f - a) / (b - a); key(o, f, loc=path(u, (f - a) / FPS, q), sc=(s0 + (s1 - s0) * u ** .6) * k); o.color = (1, 1, 1, min(1, u / .12) * (1 - ease((u - fin_) / (1 - fin_)))); o.keyframe_insert("color", frame=f)
def along(P):
    """smooth path through points: returns place(u), length"""
    P = [Vector(p) for p in P]; Q = []; m = len(P)
    for i in range(m - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(m - 1, i + 2)]
        for k in range(24): u = k / 24; Q.append(.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    Q.append(P[-1]); S = [0]; [S.append(S[-1] + (q - p).length) for p, q in zip(Q, Q[1:])]; L = S[-1]
    def at(s): s = max(0, min(L, s)); i = int(np.searchsorted(S, s)); i = max(1, min(len(Q) - 1, i)); u = (s - S[i - 1]) / max(1e-6, S[i] - S[i - 1]); return Q[i - 1].lerp(Q[i], u)
    return at, L
def stream(P, m, n, t0, t1, v=1.2, ln=.12, r=.006, jit=.05, seed=2, step=2):
    """short light dashes that run along a path: moving air or water"""
    at, L = along(P); R = random.Random(seed); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=8, radius=1., matrix=Matrix.Diagonal((ln / 2, r, r, 1))); me = bpy.data.meshes.new("dash"); bm.to_mesh(me); bm.free(); me.materials.append(m); T = L / v
    for i in range(n):
        o = obj("dash", me); ph = i / n * T + R.uniform(0, T / n); j = Vector([R.uniform(-jit, jit) for _ in range(3)]); a, b = int(t0 * FPS), int(t1 * FPS); key(o, F0[0], hide=a > F0[0]); a > F0[0] and key(o, a, hide=False); key(o, b, hide=True); last = None
        for f in range(max(a, F0[0] - 2), min(b, F1[0] + 2) + 1, step):
            s = ((f / FPS - t0 + ph) % T) * v
            if last is not None and s < last: key(o, f - 1, hide=True); key(o, f, hide=False)
            last = s; p = at(s); d = (at(s + .02) - at(s - .02)); k = min(1, s / .15, (L - s) / .15); o.rotation_mode = "QUATERNION"; o.location = p + j; o.keyframe_insert("location", frame=f); o.rotation_quaternion = d.to_track_quat("X", "Z"); o.keyframe_insert("rotation_quaternion", frame=f); o.scale = (max(.01, k),) * 3; o.keyframe_insert("scale", frame=f)
def scanm(name, c, e, front, a=1.):
    """visible only where the scanner has been: world y < front(t)"""
    m, t, s = nt(name); L = t.links.new; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; sx = N(t, "ShaderNodeSeparateXYZ"); L(g, sx.inputs[0]); v = N(t, "ShaderNodeValue"); keyv(v.outputs[0], front); lt = N(t, "ShaderNodeMath", operation="GREATER_THAN"); L(sx.outputs[1], lt.inputs[0]); L(v.outputs[0], lt.inputs[1]); mu = N(t, "ShaderNodeMath", operation="MULTIPLY"); mu.inputs[1].default_value = a; L(lt.outputs[0], mu.inputs[0]); L(mu.outputs[0], s.inputs["Alpha"]); s.inputs["Base Color"].default_value = (*(x * .3 for x in c), 1); s.inputs["Emission Color"].default_value = (*c, 1); s.inputs["Emission Strength"].default_value = e; s.inputs["Roughness"].default_value = .5; return m
def emp(name, loc=(0, 0, 0), par=None):
    e = link(bpy.data.objects.new(name, None)); e.location = loc
    if par: e.parent = par
    return e
class Robot:
    """small tracked robot with a two-part arm. base at (x, y, floor); head goes exactly to a point and looks to +x"""
    def __init__(s, x, y, head="jet", z=Z_FL):
        s.b = Vector((x, y, z)); B = emp("rb", s.b); s.B = B; s.rub = M.blk
        add(lambda b: [box(b, -.42, .42, k * .30 - .085, k * .30 + .085, .02, .24) for k in (-1, 1)], "trk", M.blk, .07, par=B); add(lambda b: [box(b, -.42 + i * .06, -.40 + i * .06, k * .30 - .092, k * .30 + .092, h, h + .02) for k in (-1, 1) for i in range(14) for h in (.012, .228)], "cleat", M.dsteel, .003, par=B); add(lambda b: [cyl(b, (i, k * .39, .13), (i, k * .40, .13), .075, 24) for k in (-1, 1) for i in (-.3, -.1, .1, .3)], "whl", M.dsteel, .002, par=B)
        add(lambda b: [box(b, -.40, .30, -.21, .21, .14, .46), box(b, -.40, -.10, -.21, .21, .46, .60)], "body", M.yel, .03, par=B); add(lambda b: [box(b, -.405, -.398, -.15, .15, .24 + .035 * i, .255 + .035 * i) for i in range(6)], "grille", M.blk, 0, par=B)
        s.up = emp("up", (.10, 0, .46), B); add(lambda b: [cyl(b, (0, 0, 0), (0, 0, .07), .13, 32), box(b, -.07, .07, -.075, .075, .07, .22)], "tur", M.dsteel, .008, par=s.up); s.P = Vector((0, 0, .16)); s.L1, s.L2 = .92, .80
        s.a1 = add(lambda b: [box(b, 0, s.L1, -.05, .05, -.055, .055), cyl(b, (0, -.07, 0), (0, .07, 0), .07, 24), cyl(b, (s.L1, -.065, 0), (s.L1, .065, 0), .062, 24)], "arm1", M.yel, .008, tuple(s.P), par=s.up); s.a2 = add(lambda b: [box(b, 0, s.L2, -.04, .04, -.042, .042), cyl(b, (s.L2, -.055, 0), (s.L2, .055, 0), .050, 24)], "arm2", M.yel, .008, (s.L1, 0, 0), par=s.a1); s.h = emp("hd", (s.L2, 0, 0), s.a2)
        add(lambda b: [cyl(b, (.10, -.075, .0), (.62, -.075, .0), .022, 14)], "ram", M.steel, 0, par=s.a1)
        if head == "jet": s.off = .30; add(lambda b: [box(b, -.05, .10, -.055, .055, -.055, .055), cyl(b, (.10, 0, 0), (.24, 0, 0), .028, 24), cyl(b, (.24, 0, 0), (.30, 0, 0), .024, 24, r2=.010)], "noz", M.steel, .004, par=s.h)
        else: s.off = .20; add(lambda b: [box(b, -.04, .06, -.05, .05, -.05, .05), box(b, .06, .17, -.075, .075, -.15, .15)], "scn", M.dsteel, .012, par=s.h); add(lambda b: [cyl(b, (.17, i * .036, k * .034), (.20, i * .036, k * .034), .010, 14) for i in (-1.5, -.5, .5, 1.5) for k in range(-4, 5)], "pins", M.steel, .001, par=s.h); lg = glow("scl", (.10, .75, 1.), 9.); add(lambda b: [box(b, .062, .165, -.0765, -.0745, -.12, .12), box(b, .055, .0585, -.055, .055, -.10, .10)], "sl", lg, 0, par=s.h)
        add(lambda b: tube(b, [(-.30, .10, .60), (-.34, .14, .80), (-.16, .16, .98), (.0, .12, .80), (.02, .08, .60)], .018), "hose", M.blk, 0, par=B); s.led = glow("rled", (.15, 1., .30), 7.); add(lambda b: cyl(b, (-.30, -.12, .60), (-.30, -.12, .64), .02, 20), "rl", s.led, .002, par=B)
    def go(s, f, p, bx=None):
        """head point p (world) at frame f. bx: base place"""
        if bx is not None: s.b = Vector(bx); key(s.B, f, loc=s.b)
        o = s.b + Vector((.10, 0, .46)); d = Vector(p) - Vector((s.off, 0, 0)) - o; yaw = math.atan2(d.y, d.x); key(s.up, f, rot=(0, 0, yaw)); h = math.hypot(d.x, d.y); v = d.z - s.P.z; D = min(math.hypot(h, v), s.L1 + s.L2 - .01); b0 = math.atan2(v, h); q = math.acos(max(-1, min(1, (s.L1 ** 2 + D * D - s.L2 ** 2) / (2 * s.L1 * D)))); b1 = b0 + q; e = (math.cos(b1) * s.L1, math.sin(b1) * s.L1); b2 = math.atan2(v - e[1], h - e[0]); key(s.a1, f, rot=(0, -b1, 0)); key(s.a2, f, rot=(0, b1 - b2, 0)); s.h.rotation_mode = "XYZ"; R = (Matrix.Rotation(b2, 3, "Y") @ Matrix.Rotation(-yaw, 3, "Z")); key(s.h, f, rot=R.to_euler("XYZ"))
def bars(par, x, y, z, n, m, w=.05, h=.012, gap=.02, name="bars"): return [add(lambda b: box(b, -.003, 0, -w / 2, w / 2, 0, h), name, m, .001, (x, y, z + i * gap), par=par) for i in range(n)]
def cabinet(loc, face=0, n=5, lit=(.10, 1., .30), name="cab", w=.56, h=1.45, d=.42):
    """battery cabinet: n drawers, each with a green light bar. front looks to -y (face 0)"""
    e = emp(name, loc); e.rotation_euler = (0, 0, face); wh = bpy.data.materials.get("cabw") or paint("cabw", (.60, .61, .62), .35, .1, .08); add(lambda b: [box(b, -w / 2, w / 2, 0, d, 0, h)], "cb", wh, .015, par=e); dh = (h - .10) / n; ms = []
    for i in range(n):
        z = .05 + i * dh; add(lambda b: [box(b, -w / 2 + .03, w / 2 - .03, -.022, .0, z + .012, z + dh - .012)], "dr", M.dsteel, .006, par=e); add(lambda b: [tube(b, [(-.09, -.02, z + dh * .32), (-.09, -.045, z + dh * .32), (.09, -.045, z + dh * .32), (.09, -.02, z + dh * .32)], .007)], "hn", M.steel, 0, par=e); m = glow(f"{name}l{i}", lit, 6.); add(lambda b: [box(b, -w / 2 + .06 + k * .045, -w / 2 + .095 + k * .045, -.026, -.021, z + dh * .66, z + dh * .74) for k in range(8)], "ld", m, 0, par=e); ms.append(m)
    e["dh"] = dh; return e, ms
