# za: 0 to 2.98. a steel hatch slams on the lawn, then straight down through the ground into the room
from sect import *
A, B = 0., 2.98; EXP = .62
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); section(); yard(1.); evening(3.6); l = bpy.data.lights.new("sun2", "SUN"); l.energy = 1.6; l.color = (1, .62, .36); l.angle = .2; o = link(bpy.data.objects.new("s2", l)); o.rotation_euler = Vector((-.7, -.8, .5)).to_track_quat("Z", "Y").to_euler()
    y = .62; boxes("frame", [(-.40, .40, y - .40, y - .33, -.05, .13), (-.40, .40, y + .33, y + .40, -.05, .13), (-.40, -.33, y - .33, y + .33, -.05, .13), (.33, .40, y - .33, y + .33, -.05, .13)], M.dsteel, .006); boxes("hole", [(-.33, .33, y - .33, y + .33, -.04, .105)], M.blk, 0)
    bm = bmesh.new(); box(bm, -.38, .38, -.76, 0, 0, .035); [box(bm, -.36, .36, a, a + .05, .035, .05) for a in (-.70, -.40, -.11)]; cyl(bm, (0, -.38, .035), (0, -.38, .10), .025); R = .15
    for i in range(24): p, q = i / 24 * 6.2832, (i + 1) / 24 * 6.2832; cyl(bm, (R * math.cos(p), -.38 + R * math.sin(p), .10), (R * math.cos(q), -.38 + R * math.sin(q), .10), .013, 10)
    [cyl(bm, (0, -.38, .10), (R * math.cos(p), -.38 + R * math.sin(p), .10), .010, 10) for p in (.4, 2.5, 4.6)]; lid = fin(bm, "lid", M.door, .004, (0, y + .38, .135))
    for f in frames(0, 3): t = f / FPS; u = min(1, t / .34); a = -78 * (1 - u ** 2.2) - (2.4 * abs(math.sin((t - .34) * 26)) * math.exp(-(t - .34) * 12) if t > .34 else 0); key(lid, f, rot=(math.radians(a), 0, 0))
    cuts([(0, [(0, (.42, -2.15, .92), (-.04, 1.2, .32), 27), (.75, (.34, -2.05, .72), (-.04, 1.2, .22), 27), (1.35, (.10, -2.0, -.35), (0, .6, -.6), 24), (1.85, (0, -2.1, -1.5), (0, .6, -1.75), 22), (2.98, (0, -1.15, -2.2), (0, 2.6, -2.35), 20)])], f0, f1); linear()
PTS = dict(a=(0, 0, 0))
