# b1: 6.35 to 12.6. the modern bunker, cut open. eight places where it goes wrong
from ms import *
A, B = 6.34, 12.62; EXP = .62
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); bounce(); R = modern(); yard(1.); evening(3.6); l = bpy.data.lights.new("sun2", "SUN"); l.energy = 1.6; l.color = (1, .62, .36); l.angle = .2; o = link(bpy.data.objects.new("s2", l)); o.rotation_euler = Vector((-.7, -.8, .5)).to_track_quat("Z", "Y").to_euler()
    [keyv(q, [(0, 7.)]) for q in R["wells"]]; spin(R["fan"], lambda t: 1.6); gw(lambda x, t: -4.35 + .02 * math.sin(x * 5 + t)); air = clear("airm", (.45, .80, 1.), .55, .5, 1.6); stream([(R["ax"] + .26, -.13, .30), (R["ax"] + .24, -.13, .62), (R["ax"] + .05, -.13, .68), (R["ax"], -.13, .4), (R["ax"], -.13, -1.4)], air, 16, 0, 20, 1.1, .13, .009, .02); [stream([(R["ax"] + .2, 1.0 + i * .6, Z_CEIL - .38), (R["ax"] - .1, .9 + i * .6, -2.0), (R["ax"] - .7, .8 + i * .5, -2.5)], air, 6, 0, 20, .7, .13, .007, .06, seed=i) for i in range(3)]
    cuts([(6.34, [(6.34, (.9, -2.9, 1.9), (.0, 1.4, .4), 24), (8.0, (.55, -3.6, .55), (0, .6, -1.0), 22), (9.6, (.0, -4.9, -1.15), (0, .6, -1.6), 21), (12.62, (-.05, -5.6, -1.45), (0, .6, -1.62), 21)])], f0, f1); linear()
PTS = dict(n1=(2.0, -.1, -4.75), n2=(1.86, 0, -2.4), n3=(-1.86, 0, -1.75), n4=(-.72, .28, 1.9), n5=(-.72, 0, -.95), n6=(-1.40, .1, -2.65), n7=(.1, 2.6, -2.35), n8=(.95, .05, -1.5))
