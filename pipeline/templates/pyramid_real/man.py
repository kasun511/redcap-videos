# man.py: workers that walk, pull and push. Every pose is computed (two-bone IK), feet stay planted on the ground.
from rk import *
from mathutils import Quaternion
FING = ("index", "middle", "ring", "pinky")
class Man:
    lib = {}
    @classmethod
    def load(c, skins):
        mk = [dict(gender=1., age=.52, muscle=.8, weight=.45, african=.45, caucasian=.35, asian=.2, height=.45), dict(gender=1., age=.6, muscle=.68, weight=.34, african=.6, caucasian=.3, asian=.1, height=.55), dict(gender=1., age=.72, muscle=.72, weight=.56, african=.3, caucasian=.5, asian=.2, height=.38)]
        lin, ey = cloth(), eye_mat()
        for i, (m, tn) in enumerate(zip(mk, skins)):
            o, r, hz = body(i, tn, **m); o["skin"].data.materials.append(skin(i, tn)); o["kilt"].data.materials.append(lin); o["cap"].data.materials.append(lin); c.lib[i] = (o, r, hz)
            for q in list(o.values()) + [r]: q.hide_render = q.hide_viewport = True
    def __init__(s, i, cap=True):
        o, r, hz = s.lib[i]; s.rig = r.copy(); s.rig.data = r.data; link(s.rig); s.rig.hide_render = s.rig.hide_viewport = False; s.hz = hz; s.parts = []
        for n, q in o.items():
            if n == "cap" and not cap: continue
            p = q.copy(); link(p); p.hide_render = p.hide_viewport = False; p.parent = s.rig; p.matrix_parent_inverse.identity(); p.matrix_basis.identity(); s.parts.append(p)
            for m in p.modifiers:
                if m.type == "ARMATURE": m.object = s.rig
        if EC.get(i):
            import chars
            for c, r_ in EC[i]: e = chars.eyeball(c, r_ * .985, s.rig, "head", (.045, .02, .01)); chars.eye_attach(e, s.rig)
        s.rest = {b.name: b.matrix_local.copy() for b in r.data.bones}; s.par = {b.name: b.parent.name if b.parent else None for b in r.data.bones}; s.order = [b.name for b in r.data.bones]; s.leg = (hz["calf_l"][0] - hz["thigh_l"][0]).length, (hz["foot_l"][0] - hz["calf_l"][0]).length; s.arm = (hz["lowerarm_l"][0] - hz["upperarm_l"][0]).length, (hz["hand_l"][0] - hz["lowerarm_l"][0]).length; s.ank = hz["foot_l"][0].z
    def pose(s, fr, base, yaw, pel, lean, feet, hands, head=0., twist=0., curl=.9, bend=.0, palm=None, grip=None):
        """base: ground point (world); yaw: walking direction. pel: pelvis offset (forward, side, height). feet/hands: world points of ankle / wrist, foot pitch"""
        W = Matrix.Translation(base) @ Matrix.Rotation(yaw + math.pi / 2, 4, "Z"); I = W.inverted(); s.rig.matrix_world = W
        s.rig.keyframe_insert("location", frame=fr); s.rig.keyframe_insert("rotation_euler", frame=fr)
        P = {}; R = s.rest; hz = s.hz
        def turn(n, q, head_=None):               # rotate bone n (armature space) by q around its own head, keep it on its parent
            p = s.par[n]; h = (P[p] @ R[p].inverted() @ hz[n][0]) if p else hz[n][0]; h = head_ if head_ is not None else h; P[n] = Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-hz[n][0]) @ R[n]; return h
        def follow(n): p = s.par[n]; P[n] = P[p] @ R[p].inverted() @ R[n]
        def X(a): return Quaternion((1, 0, 0), a)
        P["Root"] = R["Root"]; ph = Vector((pel[1], -pel[0], pel[2])); turn("pelvis", Quaternion((0, 0, 1), twist) @ X(lean * .45), ph)
        turn("spine_01", Quaternion((0, 0, 1), twist * .5) @ X(lean * .7 + bend * .3)); turn("spine_02", X(lean * .88 + bend * .6)); turn("spine_03", Quaternion((0, 0, 1), -twist * .5) @ X(lean + bend))
        def limb(a, b, c, tgt, l1, l2, hint):
            h = P[s.par[a]] @ R[s.par[a]].inverted() @ hz[a][0]; d = tgt - h; L = min(d.length, (l1 + l2) * .998); u = d.normalized(); tgt = h + u * L; x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); y = math.sqrt(max(0, l1 * l1 - x * x)); k = hint - u * hint.dot(u); k.normalize(); j = h + u * x + k * y
            for n, p0, p1 in ((a, h, j), (b, j, tgt)):
                rd = (hz[c if n == b else b][0] - hz[n][0]).normalized(); nd = (p1 - p0).normalized(); par = P[s.par[n]] @ R[s.par[n]].inverted(); q0 = par.to_quaternion() if n == a else (P[a] @ R[a].inverted()).to_quaternion(); q = (q0 @ rd).rotation_difference(nd) @ q0; turn(n, q, p0)
            return tgt, (d.length - L)
        s.miss = 0
        for i, sd in enumerate("lr"):
            t, pit = feet[i]; t = I @ Vector(t); e, mm = limb(f"thigh_{sd}", f"calf_{sd}", f"foot_{sd}", t, *s.leg, Vector((.08 if sd == "l" else -.08, -1, .1))); s.miss = max(s.miss, mm); turn(f"foot_{sd}", X(pit), e); turn(f"ball_{sd}", X(min(0, pit) * .0 if pit <= 0 else pit * .25))
        for i, sd in enumerate("lr"):
            follow(f"clavicle_{sd}"); t = I @ Vector(hands[i]); m = 1 if sd == "l" else -1; e, mm = limb(f"upperarm_{sd}", f"lowerarm_{sd}", f"hand_{sd}", t, *s.arm, Vector((.5 * m, .35, -.8))); s.hmiss = mm
            q0 = (P[f"lowerarm_{sd}"] @ R[f"lowerarm_{sd}"].inverted()).to_quaternion()
            if palm is not None:                    # flat hand: fingers point up and outwards along the pushed face
                rd = (hz[f"middle_01_{sd}"][0] - hz[f"hand_{sd}"][0]).normalized(); up = Vector((.25 * m, -.18, 1)).normalized(); q0 = (q0 @ rd).rotation_difference(up) @ q0
            if grip is not None:                    # closed hand around a rope that runs along the walking direction; palm down, fingers towards the rope side
                rd = (hz[f"middle_01_{sd}"][0] - hz[f"hand_{sd}"][0]).normalized(); ar = hz[f"pinky_01_{sd}"][0] - hz[f"index_01_{sd}"][0]; ar = (ar - rd * ar.dot(rd)).normalized(); d2 = Vector((grip, -.12, -.62)).normalized(); pn = Vector((0, 0, -1)); pn = (pn - d2 * pn.dot(d2)).normalized(); a2 = d2.cross(pn * -m)
                A = Matrix((rd, ar, rd.cross(ar))).transposed(); B_ = Matrix((d2, a2, d2.cross(a2))).transposed(); q0 = (B_ @ A.transposed()).to_quaternion()
            turn(f"hand_{sd}", q0, e)
        turn("neck_01", X(lean * .55 + bend * .5 + head * .5)); turn("head", Quaternion((0, 0, 1), twist * .3) @ X(lean * .25 + head))
        for n in s.order:
            if n in P: continue
            if any(n.startswith(f) for f in FING): sd = 1 if n.endswith("_l") else -1; p = s.par[n]; ax = (hz[f"pinky_01_{n[-1]}"][0] - hz[f"index_01_{n[-1]}"][0]).normalized(); q = (P[p] @ R[p].inverted()).to_quaternion() @ Quaternion(ax, -curl * sd * (.7 if "_01" in n else 1.)); turn(n, q)
            elif n.startswith("thumb") and curl > .8:
                sf = n[-1]; m = 1 if sf == "l" else -1; rd = (hz[f"middle_01_{sf}"][0] - hz[f"hand_{sf}"][0]).normalized(); ax = (hz[f"pinky_01_{sf}"][0] - hz[f"index_01_{sf}"][0]).normalized(); pr = (ax.cross(rd) * -m).normalized(); p = s.par[n]
                q0 = (P[p] @ R[p].inverted()).to_quaternion(); turn(n, q0 @ (Quaternion((-ax).cross(pr), 1.05) if "_01" in n else Quaternion(rd.cross(pr), .55)))
            else: follow(n)
        for n in s.order:
            b = s.rig.pose.bones[n]; p = s.par[n]; loc = (R[n].inverted() @ P[n]) if not p else ((R[p].inverted() @ R[n]).inverted() @ P[p].inverted() @ P[n]); l, q, _ = loc.decompose(); b.rotation_mode = "QUATERNION"
            if hasattr(s, "lq") and n in s.lq and s.lq[n].dot(q) < 0: q.negate()
            s.__dict__.setdefault("lq", {})[n] = q.copy(); b.rotation_quaternion = q; b.keyframe_insert("rotation_quaternion", frame=fr)
            if n == "pelvis" or not p: b.location = l; b.keyframe_insert("location", frame=fr)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
class Gait:
    """feet for a man whose body point is x(t) along a line: each foot is planted, then swings to its next print."""
    def __init__(s, xs, step=.36, ph=0., width=.11, back=.0):
        s.step = step; s.ph = ph; s.w = width; s.back = back
    def feet(s, x, lift=.09):
        out = []
        for i in (0, 1):
            u = x / (2 * s.step) + s.ph + .5 * i; k = math.floor(u); f = u - k; sw = .42; a = (k - s.ph - .5 * i) * 2 * s.step + s.step * .29
            p = 0 if f < 1 - sw else ease((f - (1 - sw)) / sw); up = math.sin(math.pi * p) if 0 < p < 1 else 0; heel = 0
            q = (f - (1 - sw)) / sw if f > 1 - sw else -1
            if q >= 0: heel = .55 * math.sin(math.pi * min(1, q * 1.6)) if q < .625 else -.2 * math.sin(math.pi * (q - .625) / .375)
            elif f > .3: heel = .28 * ease((f - .3) / (.7 - sw + .0))
            out.append((a + p * 2 * s.step + s.back, up * lift + max(0, heel) * .10, heel))
        return out
