# cover A: the garden and the cloud above, the lit shelter below, in one picture
from sect import *
from yard import swing
A, B = 0, .1; EXP = .62
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); section(); yard(1.); evening(3.4); cloud(-60, 900, 900, -2.2, .9); l = bpy.data.lights.new("fire", "SUN"); l.energy = 2.4; l.color = (1, .55, .28); l.angle = .3; o = link(bpy.data.objects.new("fire", l)); o.rotation_euler = Vector((-.7, -.5, .55)).to_track_quat("Z", "Y").to_euler()
    cuts([(0, [(0, (.0, -5.2, -.35), (0, 3, -.10), 21), (.1, (0, -5.2, -.35), (0, 3, -.10), 21)])], f0, f1); linear()
PTS = dict(a=(0, 0, 0))
