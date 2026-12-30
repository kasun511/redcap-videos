# pd.py: 4.4 to 10.1 s. straight down through lawn, soil and concrete into the warm room
from sect import *
A, B = 4.40, 10.12; EXP = .55
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); section(); yard(0.); sk = evening(3.0); cloud(-140, 1300, 1150, 1.42, .9); l = bpy.data.lights.new("fire", "SUN"); l.energy = 2.0; l.color = (1, .55, .28); l.angle = .3; o = link(bpy.data.objects.new("fire", l)); o.rotation_euler = Vector((-.7, -.5, .55)).to_track_quat("Z", "Y").to_euler()
    cuts([(4.4, [(4.4, (.15, -1.25, .62), (-.35, 6, 1.5), 22), (4.95, (.12, -1.25, .42), (-.3, 5, .75), 23), (5.75, (.03, -1.40, -.32), (0, .6, -.45), 24), (6.5, (0, -1.78, -1.30), (0, .6, -1.55), 23), (7.3, (0, -1.6, -2.1), (.03, 1.6, -2.28), 21), (8.6, (0, -.35, -2.2), (.08, 2.6, -2.4), 20), (10.12, (.0, .45, -2.2), (.14, 2.8, -2.42), 20)])], f0, f1); linear()
PTS = dict(s0=(.34, -.03, 0), s1=(.34, -.03, Z_ROOF), c0=(.34, -.03, Z_ROOF), c1=(.34, -.03, Z_CEIL))
