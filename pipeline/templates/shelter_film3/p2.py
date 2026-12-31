# p2: 127.3 to the end. the whole bunker, eight numbers. then the light goes out again
from ms import *
A, B = 127.30, 131.20; EXP = .62
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); bounce(); R = modern(); yard(1.); sk = evening(3.6); l = bpy.data.lights.new("sun2", "SUN"); l.energy = 1.6; l.color = (1, .62, .36); l.angle = .2; o = link(bpy.data.objects.new("s2", l)); o.rotation_euler = Vector((-.7, -.8, .5)).to_track_quat("Z", "Y").to_euler()
    [keyv(q, [(0, 7.)]) for q in R["wells"]]; spin(R["fan"], lambda t: 1.6); gw(lambda x, t: -4.45 - .6 * math.exp(-min(abs(x - WX_), abs(x + WX_)) / .5) + .01 * math.sin(x * 5 + t)); air = clear("airm", (.45, .80, 1.), .55, .5, 1.6); stream([(R["ax"] + .26, -.13, .30), (R["ax"] + .24, -.13, .62), (R["ax"] + .05, -.13, .68), (R["ax"], -.13, .4), (R["ax"], -.13, -1.4)], air, 16, 0, 140, 1.1, .13, .009, .02)
    cuts([(127.3, [(127.3, (.0, -5.0, -1.55), (0, .5, -1.75), 22), (128.8, (-.03, -5.6, -1.45), (0, .6, -1.62), 21), (131.2, (-.05, -5.75, -1.40), (0, .6, -1.58), 21)])], f0, f1)
    K = [(127.3, 1), (130.42, 1), (130.46, .12), (130.53, .8), (130.60, 0), (131.3, 0)]
    for m in bpy.data.materials:
        if m.name.endswith("_w"): e0 = em(m).default_value; keyv(em(m), [(t, e0 * k) for t, k in K])
    for q in [R["scr"], R["ln"], R["wf"], R["lm"]] + R["bat"] + R["wells"]: e0 = q.default_value; keyv(q, [(t, e0 * k) for t, k in K])
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.name.split(".")[0] not in ("dusk",): e0 = o.data.energy; fade(o.data, [(t, e0 * (k if o.name != "s2" else .05 + .95 * k)) for t, k in K])
    keyv(sk, [(t, 3.6 * (.12 + .88 * k)) for t, k in K]); linear()
PTS = dict(n1=(2.0, -.1, -4.75), n2=(1.86, 0, -2.4), n3=(-1.86, 0, -1.75), n4=(-.72, .28, 1.9), n5=(-.72, 0, -.95), n6=(-1.40, .1, -2.65), n7=(.1, 2.6, -2.35), n8=(.95, .05, -1.5))
