# f1: 55.1 to 60.75. the signal dies in the soil. the antenna goes up, one cable goes down
from ms import *
A, B = 55.08, 60.76; EXP = .62
def arc(name, m, R0=.34, n=30, wd=.95):
    return add(lambda b: tube(b, [(R0 * math.sin(a), 0, -R0 * math.cos(a)) for a in np.linspace(-wd, wd, n)], .016, n=10), name, m, 0)
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); bounce(); R = modern(); yard(1.); evening(3.6); l = bpy.data.lights.new("sun2", "SUN"); l.energy = 1.6; l.color = (1, .62, .36); l.angle = .2; o = link(bpy.data.objects.new("s2", l)); o.rotation_euler = Vector((-.7, -.8, .5)).to_track_quat("Z", "Y").to_euler(); [keyv(q, [(0, 7.)]) for q in R["wells"]]; spin(R["fan"], lambda t: 1.6); gw(lambda x, t: -4.35 + .02 * math.sin(x * 5 + t)); cx = R["cx"]
    # rings from the sky: strong in the air, gone after half a metre of soil
    for i in range(16):
        m = clear("wv%d" % i, (.25, .85, 1.), 1., .5, 5.); al = m.node_tree.nodes["Principled BSDF"].inputs["Alpha"]; o = arc("wv", m); t0 = 53.7 + .33 * i; ok = t0 < 57.4; key(o, f0, hide=True)
        if not ok: continue
        for f in range(max(f0, int(t0 * FPS)), min(f1, int((t0 + 2.6) * FPS)) + 1, 2):
            u = f / FPS - t0; z = 3.4 - 1.95 * u; zb = z - .34 * (1.2 + .55 * u); k = 1. if zb > 0 else max(0, 1 + zb / .62) ** 1.2; key(o, f, loc=(.25, -.20, z), sc=1.2 + .55 * u, hide=k <= .01); al.default_value = .95 * k * min(1, u / .3); al.keyframe_insert("default_value", frame=f)
    # the mast comes from above and stands at 57.75, the cable pipe follows into the ground
    p = R["mast"]; p["dest"] = list(p.location); p["top"] = 3.; p["sx"] = p["sy"] = .3; put(p, 57.95, (0, 0, 3.6), .85); cp = R["pipe"]; key(cp, f0, hide=True); key(cp, int(58.02 * FPS), hide=False); [key(cp, f, loc=(0, 0, 1.75 * (1 - ease((f / FPS - 58.02) / .45)))) for f in frames(58.0, 58.55)]
    cm = glow("cab", (1., .42, .04), 2.2); at, L = along([(cx + .03, .24, 1.25), (cx + .05, .10, .6), (cx + .02, -.02, .30), (cx, -.085, .12), (cx, -.085, -.5), (cx, -.085, Z_CEIL + .05), (cx, -.03, Z_CEIL - .035)]); N_ = 44; S = [add(lambda b: tube(b, [at(L * (i + e) / N_) for e in (-.05, .33, .66, 1.05)], .013, n=12), "cb", cm, 0) for i in range(N_)]
    for i, o in enumerate(S): key(o, f0, hide=True); key(o, int((58.6 + 1.3 * i / N_) * FPS), hide=False)
    keyv(R["wf"], [(55, 0), (59.98, 0), (60.02, 12), (61, 12)]); keyv(R["scr"], [(55, .25), (60.05, .25), (60.15, 2.2), (61, 2.2)]); keyv(R["ln"], [(55, 0), (60.1, 0), (60.2, 6), (61, 6)])
    for i in range(6):                                  # the signal is alive inside
        m = clear("wi%d" % i, (.25, 1., .45), 1., .5, 5.); al = m.node_tree.nodes["Principled BSDF"].inputs["Alpha"]; o = arc("wi", m, .15); t0 = 60.0 + .17 * i; key(o, f0, hide=True); key(o, int(t0 * FPS), hide=False)
        for f in range(int(t0 * FPS), f1 + 1): u = f / FPS - t0; key(o, f, loc=(cx, .04, Z_CEIL - .22 - .75 * u), sc=1 + 1.7 * u); al.default_value = max(0, .9 - u * .9); al.keyframe_insert("default_value", frame=f)
    cuts([(55.08, [(55.08, (.35, -4.9, .65), (.2, .6, .45), 22), (57.0, (.2, -5.2, .35), (.05, .6, .10), 21), (58.4, (-.15, -4.8, .25), (-.3, .6, -.05), 22), (60.0, (-.30, -4.0, -1.0), (-.35, .8, -1.25), 23), (60.76, (-.28, -3.9, -1.3), (-.30, .9, -1.6), 23)])], f0, f1); linear()
PTS = dict(so=(.25, -.1, -.35), an=(-.72, .28, 2.2), wf=(-.72, .1, -1.4))
