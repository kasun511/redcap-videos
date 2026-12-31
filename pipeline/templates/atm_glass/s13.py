# the bank says yes, then the steel safe turns to glass
from fx import *
import s2
A, B = 32.34, 37.02; EXP = .15; PTS = dict(c=(0, 0, 0)); CUT = 33.92; YES = 33.15; O = 1000.
def build(a, b):
    reset(); mt(); T.note = billm(); F0[0], F1[0] = a, b; world((.010, .008, .008)); g0 = T.xw
    # 1. the bank computers
    am = lit("wait", (1., .42, .08), 2.); gr = lit("yes", (.08, 1., .30), 0.); keyv(E_(am), [(A, 2.), (YES - .02, 2.), (YES + .03, 0), (B, 0)]); keyv(E_(gr), [(A, 0), (YES - .01, 0), (YES + .05, 7.), (YES + .4, 2.6), (B, 2.6)]); R = random.Random(4)
    for s in (-1, 1):
        for i in range(6):
            y = i * 13; x0 = O + s * 13; bx("rack", (min(x0, x0 + s * 16), max(x0, x0 + s * 16), y, y + 12, -26, 26), T.dark, .3)
            for k in range(22): z = -24 + 2.2 * k; bx("un", (x0 - .3, x0 + .3, y + .6, y + 11.4, z, z + 1.7), T.black, .08); [bx("ld", (x0 - s * .3 - .12, x0 - s * .3 + .12, y + q - .28, y + q + .28, z + .6, z + 1.0), am if R.random() < .5 else gr, .02) for q in R.sample([1.4, 2.4, 3.4, 4.4, 9, 10], 3)]
    bx("fl", (O - 14, O + 14, -40, 100, -26.4, -26), metal("fl", (.05, .05, .05), .16, 0, .05), 0); wire("cable", [(O, -34, -25.2), (O, -10, -25.2), (O, 8, -25), (O, 14, -20), (O, 16, -9)], .5, T.or_)
    pb = lit("pulse", (1., .6, .2), 9.); pp = Path_([(-34, -25.2), (-10, -25.2), (8, -25), (14, -20), (16, -9)]); pu = [bx("pu", (O - .75, O + .75, -1.6, 1.6, -.75, .75), pb, .3) for _ in range(3)]
    for i, o in enumerate(pu):
        for f in frames(A, B): t = f / FPS; u = (t - 32.40 - .10 * i) / .62; q = pp.p(pp.L * u); d = pp.p(pp.L * u + .2) - q; key(o, f, loc=(0, q[0], q[1]), rot=(math.atan2(d[1], d[0]), 0, 0), hide=not 0 < u < 1)
    for o in pu: o.data.transform(Matrix.Translation((0, 0, 0)))
    tl = empty("tile"); tl.location = (O, 16, 1); tl.rotation_euler = (math.pi / 2, 0, 0); sheet("tg", [rr(17, 17, 3)], 1.2, T.x, .2, (0, 0, 0), tl); sheet("tb", [rr(16.4, 16.4, 2.8)], .2, T.black, .02, (0, 0, -.7), tl); sheet("te", [rr(17.4, 17.4, 3.1), rr(16.7, 16.7, 2.9)], .5, gr, .06, (0, 0, .4), tl); wire("chk", [(-4.6, .2, .8), (-1.4, -3.4, .8), (5.2, 4.4, .8)], .95, gr, tl, False, False)
    [rod("st", (O + x, 16.6, -26), (O + x, 16.6, -7), .5, T.steel) for x in (-5, 5)]
    l1 = [alight((O, -30, 24), (O, 14, 0), 20, 5., (1., .7, .45)), alight((O, 60, 20), (O, 14, 0), 20, 9., (.4, .75, .9)), alight((O, 4, 14), (O, 30, -26), 12, 3., (.5, 1., .6))]
    # 2. the machine. the steel of the safe turns to glass
    m = bpy.data.materials.new("melt"); m.use_nodes = True; t = m.node_tree; out = [n for n in t.nodes if n.type == "OUTPUT_MATERIAL"][0]; st = [n for n in t.nodes if n.type == "BSDF_PRINCIPLED"][0]; st.inputs["Base Color"].default_value = (.42, .40, .38, 1); st.inputs["Metallic"].default_value = 1.; st.inputs["Roughness"].default_value = .32
    tr = N(t, "ShaderNodeBsdfTransparent"); ed = N(t, "ShaderNodeEmission", Strength=.9); ed.inputs[0].default_value = (1., .62, .30, 1); lw = N(t, "ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = .22; pw = N(t, "ShaderNodeMath"); pw.operation = "MULTIPLY"; pw.inputs[1].default_value = .42; t.links.new(lw.outputs["Facing"], pw.inputs[0]); gl = N(t, "ShaderNodeMixShader"); t.links.new(pw.outputs[0], gl.inputs[0]); t.links.new(tr.outputs[0], gl.inputs[1]); t.links.new(ed.outputs[0], gl.inputs[2]); mx = N(t, "ShaderNodeMixShader"); t.links.new(st.outputs[0], mx.inputs[1]); t.links.new(gl.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], out.inputs[0]); keyv(mx.inputs[0], [(A, 0), (34.85, 0), (35.40, 1), (B, 1)])
    T.xw = m; s2.machine(); T.xw = g0
    bx("floor", (-400, 400, -300, 500, -2, 0), metal("floor", (.05, .045, .04), .22, 0, .05), 0); bokeh(0, 260, 60, 150, 90, 34, (3, 9), 5, 3.)
    alight((-90, -80, 150), (0, 20, 40), 50, 6., (1., .72, .42), 90); alight((110, 40, 90), (0, 30, 40), 40, 7., (1., .44, .15), 110); alight((0, -40, 40), (0, 24, 38), 34, 3.2, (1., .72, .45)); alight((-60, 130, 120), (0, 40, 60), 60, 4.5, (.40, .72, .85)); alight((0, 6, 70), (0, 30, 30), 16, 2.6, (1., .7, .4))
    cuts([(A, [(32.34, (O + 2, -46, -14), (O, 0, -20), 34), (33.0, (O + 1, -40, -4), (O, 12, -4), 34), (33.92, (O - 1, -30, 1), (O, 16, 1), 36)]), (CUT, [(33.93, (-66, -128, 92), (0, 20, 62), 40), (34.8, (-52, -104, 62), (0, 22, 42), 42), (35.6, (-34, -74, 50), (0, 24, 40), 42), (37.02, (-15, -34, 47), (0, 25, 42), 42)])], a, b); focus([(A, (O, 0, -20)), (33.0, (O, 15, 0)), (CUT - .02, (O, 15, 0)), (CUT, (0, 8, 45)), (36.0, (0, 20, 40)), (B, (0, 24, 42))], 2.); linear()
