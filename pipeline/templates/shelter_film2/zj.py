# zj: 40.9 to 49.45. the US Navy shelter: 7.6 x 14.6 m, 50 bunks, 99 caps, 34 turn red
from props import *
A, B = 40.90, 49.45; EXP = .6; BAD = 34
def build(f0, f1):
    begin(f0, f1, False); dark(.06); W, Ln, H = 3.81, 14.6, 3.66; zi = paint("zinc", (.34, .37, .36), .45, .7, .4); bm = bmesh.new(); n, k = 56, 180; V = []
    for j in range(k + 1):
        y = Ln * j / k; q = 1 + .008 * math.sin(j * 2 * math.pi / 6); V.append([bm.verts.new((-W * math.cos(a) * q, y, H * math.sin(a) * q)) for a in np.linspace(0, math.pi, n + 1)])
    [bm.faces.new((V[j][i], V[j][i + 1], V[j + 1][i + 1], V[j + 1][i])) for j in range(k) for i in range(n)]; fin(bm, "vault", zi, 0); boxes("fl", [(-W, W, 0, Ln, -.1, 0)], M.con, 0); boxes("end", [(-W, W, Ln, Ln + .1, 0, H)], M.con2, 0); boxes("dr", [(-.5, .5, Ln - .06, Ln, 0, 2.0)], M.door, .01); boxes("dr2", [(-W, W, -.1, 0, 0, H)], M.con2, 0)
    [lamp(0, y, H - .16, 60, .9) for y in (2.2, 5.6, 9.0, 12.4)]; capw = paint("capw", (.74, .74, .72), .7, 0, .06); capr = paint("capr", (.75, .035, .02), .6, 0, .1); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=14, radius=.112, matrix=Matrix.Translation((0, 0, .035)) @ Matrix.Diagonal((1, 1, .85, 1))); cyl(bm, (0, 0, .0), (0, 0, .062), .120, 36, r2=.132); me = bpy.data.meshes.new("capm"); bm.to_mesh(me); bm.free(); me.shade_smooth(); mr = me.copy(); me.materials.append(capw); mr.materials.append(capr); r = random.Random(12); C = []
    for s in (-1, 1):
        for j in range(5):
            y0 = 1.7 + j * 2.25; L = []
            for z in range(5): zz = .28 + z * .56; L.append((s * 1.75 - .36, s * 1.75 + .36, y0, y0 + 1.95, zz - .03, zz)); boxes("mt", [(s * 1.75 - .33, s * 1.75 + .33, y0 + .03, y0 + 1.92, zz, zz + .07)], M.mat, .02); boxes("bk", [(s * 1.75 - .335, s * 1.75 + .335, y0 + .6, y0 + 1.90, zz + .065, zz + .085)], M.blanket, .01); [C.append((s * 1.75 - s * .20, y0 + d, zz + .09)) for d in (.35, 1.25)]
            L += [(s * 1.75 + a, s * 1.75 + a + .04, y0 + b_, y0 + b_ + .04, 0, 2.75) for a in (-.37, .33) for b_ in (-.02, 1.93)]; boxes("bunk", L, M.dsteel, .003)
    C.pop(); assert len(C) == 99; order = list(range(99)); r.shuffle(order); bad = {}; 
    for i, c in enumerate(sorted(order[:BAD], key=lambda i: C[i][1])): bad[c] = 46.45 + 1.35 * i / BAD
    for i, c in enumerate(C):
        o = obj("cap", me, c, r.uniform(0, 6)); o.rotation_euler = (r.uniform(-.06, .06), r.uniform(-.06, .06), r.uniform(0, 6))
        if i in bad: q = obj("capr", mr, c); q.rotation_euler = o.rotation_euler; f = int(bad[i] * FPS); key(o, F0[0], hide=False); key(o, f, hide=True); key(q, F0[0], hide=True); key(q, f, hide=False); [key(q, g, sc=1 + .5 * math.exp(-(g - f) / 5)) for g in range(f, min(F1[0], f + 26))]
    cuts([(40.9, [(40.9, (.0, .55, 2.05), (0, 8, 1.35), 19), (43.4, (.05, 1.6, 1.75), (0, 9, 1.35), 19), (46.2, (.0, 2.9, 1.62), (.1, 9.5, 1.42), 19), (49.45, (0, .9, 1.72), (0, 8.5, 1.45), 19)])], f0, f1); linear()
PTS = dict(a=(0, 7, 2.6))
