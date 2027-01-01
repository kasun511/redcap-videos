# the pressure sensor: a thin metal skin bends, and a signal goes to the computer
from ac import *
from tl import S, E_
A, B = E_("b9"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    p = [(-40, 0, 0), (-10, 0, 0), (10, 0, 0), (40, 0, 0)]; tube(p, 2.2, T.x, False); flow(p, 110, T.liq, 2.0, .42, 1.6, 3); rod("neck", (0, 0, 2.), (0, 0, 5.), 1.5, T.x, None, 48, .1); ring(.9, 2.6, .9, T.brass, None, (0, 0, 5.2), 6); body = rod("bd", (0, 0, 5.6), (0, 0, 12), 2.7, T.x, None, 64, .4); rod("top", (0, 0, 12), (0, 0, 14.4), 2.2, T.black, None, 48, .3); R = random.Random(1)
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, cap_tris=True, segments=48, radius=2.3); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=5, use_grid_fill=True); me = bpy.data.meshes.new("skin"); bm.to_mesh(me); bm.free(); me.materials.append(T.sil2); me.shade_smooth(); sk = obj("skin", me, (0, 0, 6.6)); so = sk.modifiers.new("s", "SOLIDIFY"); so.thickness = .07; sk.shape_key_add(name="b"); kb = sk.shape_key_add(name="up")
    for v, q in zip(me.vertices, kb.data): r = min(1, v.co.xy.length / 2.3); q.co = (v.co.x, v.co.y, 1.25 * (1 - r * r) ** 2)
    for f in frames(A, B): kb.value = .5 + .38 * math.sin((f / FPS - S(71)) * math.pi / BT); kb.keyframe_insert("value", frame=f)
    flow([(0, 0, 1), (0, 0, 3), (0, 0, 6)], 22, T.liq, 1.6, .26, .8, 7); bx("chip", (-1.1, 1.1, -.8, .8, 9.4, 9.8), T.black, .06); bx("pcb", (-1.9, 1.9, -1.5, 1.5, 9.1, 9.4), T.pcb, .05); [wire("l", [(x, 0, 7.7), (x * 1.2, 0, 8.6), (x, 0, 9.2)], .07, T.gold) for x in (-.7, .7)]; [wire("w", [(x, 0, 14.2), (x * 1.3, 0, 17), (x * 3 + 3, 3, 21), (x * 4 + 12, 8, 24)], .42, m) for x, m in ((-.9, T.or_), (0, T.black), (.9, T.copper))]; pb = lit("pb", (1., .6, .2), 12.); flow([(0, -.5, 9.8), (0, -.5, 14.2), (0, -.5, 17), (3, 2.5, 21), (12, 7.5, 24)], 5, pb, S(4), .34, .05, 2)
    key3((0, 0, 5), 34, 1.1); bokeh(0, 60, 6, 34, 40, 46, (.8, 2.6), 17, 2.5); cuts([(A, [(A, (-15, -24, 9), (0, 0, 5.5), 42), (B, (-5, -22, 13), (0, 0, 7.6), 46)])], a, b); focus([(A, (0, -1.5, 5)), (B, (0, -1.5, 7.5))], 2.4); linear()
