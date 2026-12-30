# pf.py: 34.95 to 38.35 s. what happens without a drain: the ground fills with water and the empty box floats
from shel import *
from yard import yard
import pb
A, B = 34.93, 38.37; EXP = .42
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); ter, ks = terrain([pb.pitd], col=ground_m()); ks[0].value = 1.
    G = structure(); e = bpy.data.objects.new("hull", None); link(e); X = XW + .25
    for o in list(bpy.data.objects):
        if o.name.split(".")[0] in ("floor", "wall", "back", "front", "part", "cross", "roof", "stairs", "swall"): o.parent = e; o.location -= Vector((.5, 3.6, Z_FB))
    w, t, s = nt("water"); L = t.links.new; s.inputs["Base Color"].default_value = (.055, .050, .032, 1); s.inputs["Roughness"].default_value = .06; s.inputs["Coat Weight"].default_value = .3; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; n = N(t, "ShaderNodeTexNoise", Scale=1.5, Detail=5.); n.noise_dimensions = "4D"; L(g, n.inputs["Vector"]); b = N(t, "ShaderNodeBump", Strength=.45, Distance=.12); L(n.outputs[0], b.inputs["Height"]); L(b.outputs[0], s.inputs["Normal"])
    for f, v in ((f0, 0), (f1, 2.6)): n.inputs["W"].default_value = v; n.inputs["W"].keyframe_insert("default_value", frame=f)
    me = bpy.data.meshes.new("wat"); me.from_pydata([(-8, -6, 0), (9, -6, 0), (9, 13, 0), (-8, 13, 0)], [], [(0, 1, 2, 3)]); me.materials.append(w); wa = obj("wat", me)
    for f in frames(A, B):
        t_ = f / FPS; u = ease((t_ - 35.0) / 1.5); z = -3.75 + 2.95 * u; key(wa, f, loc=(0, 0, z)); fl = max(0, z + 2.75); k = ease(fl / .6); key(e, f, loc=(.5, 3.6, Z_FB + fl * 1.0 + .05 * k * math.sin(t_ * 3.4)), rot=(k * (.050 + .035 * math.sin(t_ * 2.6)), k * (-.035 + .040 * math.sin(t_ * 2.1 + 1)), 0))
    ins = lambda x, y: pb.pitd(x, y) > 0; meadow((-15.6, 12.6), (-17.4, 17), skip=lambda x, y: ins(x, y) or (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8), h=.10, n=260); sky(42, -58, 4.4, .19); yard(.10)
    cuts([(34.93, [(34.93, (7.4, -8.6, 5.2), (.2, 3.0, -2.0), 24), (38.37, (5.0, -9.8, 5.0), (.2, 3.0, -1.2), 24)])], f0, f1); linear()
PTS = dict(a=(0, 0, 0))
