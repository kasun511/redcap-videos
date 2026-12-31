# p1: 121.5 to 127.3. no power, storm: everything wakes up one by one
from ms import *
A, B = 121.48, 127.32; EXP = .75
def rain(n, xr, yr, zr, v=9., seed=3):
    m = clear("rainm", (.70, .80, .95), .34, .2, .35); t = m.node_tree; g = N(t, "ShaderNodeNewGeometry").outputs["Position"]; sx = N(t, "ShaderNodeSeparateXYZ"); t.links.new(g, sx.inputs[0]); gt = N(t, "ShaderNodeMath", operation="GREATER_THAN"); gt.inputs[1].default_value = .0; t.links.new(sx.outputs[2], gt.inputs[0]); mu = N(t, "ShaderNodeMath", operation="MULTIPLY"); mu.inputs[1].default_value = .30; t.links.new(gt.outputs[0], mu.inputs[0]); t.links.new(mu.outputs[0], t.nodes["Principled BSDF"].inputs["Alpha"]); r = random.Random(seed); H = zr[1] - zr[0]
    for q in range(12):                                # twelve sheets of drops that fall in turn: cheap and even
        bm = bmesh.new()
        for i in range(n // 12): x, y, z = r.uniform(*xr), r.uniform(*yr), r.uniform(0, H); cyl(bm, (x, y, z), (x + .02, y, z + .26), .0022, 4)
        s = bpy.data.meshes.new("rs"); bm.to_mesh(s); bm.free(); s.materials.append(m)
        for h in (0, 1): o = obj("rs", s); vv = v * r.uniform(.9, 1.1); [key(o, f, loc=(0, 0, zr[0] + h * H - (vv * f / FPS + q * .37) % H)) for f in range(F0[0], F1[0] + 1)]
def build(f0, f1, end=False):
    reset(); F0[0], F1[0] = f0, f1; mats(); bounce(40); R = modern(); yard(1.); evening(.75)
    for m in bpy.data.materials:
        if m.name.endswith("_w"): em(m).default_value = 0
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.name.startswith("door"): o.data.energy = 0
        if o.type == "LIGHT" and o.name.startswith("dusk"): o.data.energy = .9
    rain(5200, (-3.6, 3.6), (.05, 7), (.02, 7.)); mo = area((1.6, -4.4, 1.2), (0, .5, -2.), 60, (.45, .6, 1.), 2.5)
    bt = [122.0 + .11 * i for i in range(5)]
    for q, t in zip(R["bat"], bt): keyv(q, [(121.4, 0), (t, 0), (t + .04, 9), (128, 9)])
    on = 122.62; fade(R["l1"], [(121.4, 0), (on, 0), (on + .05, 34), (on + .1, 8), (on + .2, 44), (128, 44)]); fade(R["l2"], [(121.4, 0), (on + .1, 0), (on + .2, 18), (128, 18)]); keyv(R["lm"], [(121.4, 0), (on, 0), (on + .05, 24), (on + .1, 5), (on + .2, 26), (128, 26)]); keyv(R["scr"], [(121.4, 0), (on + .15, 0), (on + .25, 2.2), (128, 2.2)]); keyv(R["ln"], [(121.4, 0), (on + .2, 0), (on + .3, 6), (128, 6)]); keyv(R["wf"], [(121.4, 0), (on + .3, 0), (on + .35, 8), (128, 8)])
    [keyv(q, [(121.4, 0), (t, 0), (t + .04, 9), (128, 9)]) for q, t in zip(R["wells"], (123.0, 123.2))]; spin(R["fan"], lambda t: 3.2 * ease((t - 123.95) / .8))
    dn = lambda t: ease((t - 123.2) / 2.6); em_ = gw(lambda x, t: -3.95 - .55 * dn(t) - .8 * dn(t) * math.exp(-min(abs(x - WX_), abs(x + WX_)) / .5) + .012 * math.sin(x * 6 + t * 2), .52)
    for x in (-WX_, WX_): s = 1 if x > 0 else -1; bl = clear("wst%d" % (s + 1), (.25, .60, .95), .85, .1, 1.6); stream([(x, -.16, -5.2), (x, -.16, .4), (x, -.16, .70), (x + s * .2, -.08, .74), (x + s * .5, -.02, .50)], bl, 26, 123.2, 128, 2.2, .16, .012, .012, seed=int(x * 9 + 40))
    ax = R["ax"]; air = clear("airm", (.45, .85, 1.), .75, .5, 3.); stream([(ax + .26, -.13, .30), (ax + .24, -.13, .62), (ax + .05, -.13, .68), (ax, -.13, .4), (ax, -.13, -1.4)], air, 18, 124.2, 128, 1.4, .14, .010, .02); [stream([(ax + .2, .8 + i * .6, Z_CEIL - .38), (ax - .15, .8 + i * .6, -2.0), (ax - .8, .7 + i * .5, -2.6), (ax - 1.5, .7 + i * .5, -2.9)], air, 8, 124.35 + .12 * i, 128, .95, .14, .008, .07, seed=i) for i in range(3)]
    fl = bpy.data.lights.new("li", "SUN"); fl.color = (.75, .85, 1.); fl.angle = .05; o = link(bpy.data.objects.new("li", fl)); o.rotation_euler = Vector((.5, -.6, .75)).to_track_quat("Z", "Y").to_euler(); fade(fl, [(121.4, 0)] + [(t + a, v) for t in (121.62, 124.6, 126.3) for a, v in ((0, 0), (.03, 5), (.08, .6), (.13, 3.6), (.34, 0))] + [(128, 0)])
    cuts([(121.48, [(121.48, (-.55, -3.7, -1.9), (-.75, .5, -2.3), 24), (122.7, (-.35, -4.4, -1.9), (-.35, .5, -2.25), 22), (124.0, (.05, -5.6, -1.75), (0, .4, -2.0), 21), (125.0, (.25, -4.9, -1.6), (.2, .5, -1.8), 22), (127.32, (.02, -3.2, -2.35), (0, 1.0, -2.75), 22)])], f0, f1); linear()
PTS = dict(b=(-1.40, .1, -1.72), w=(-2.0, -.1, -4.6), a=(.95, .05, -1.45), f=(0, .8, -3.2))
