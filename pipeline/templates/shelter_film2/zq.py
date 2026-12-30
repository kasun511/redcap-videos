# zq: 92.0 to 97.35. the hatch opens on a grey garden. then the vegetables nobody may eat
from props import *
from night import *
from yard import yard
A, B = 92.00, 97.35; EXP = .55
def lawn():
    gm = ground_m(); me = bpy.data.meshes.new("lawn"); n = 60; g = np.linspace(-1, 1, n); g = np.sign(g) * (np.abs(g) * 30 + np.abs(g) ** 4 * 3500); me.from_pydata([(x, y, -.004) for x in g for y in g], [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); me.materials.append(gm); return obj("lawn", me)
def bed():
    """a vegetable bed with tomatoes, pumpkins and lettuce"""
    x0, x1, y0, y1 = 4.2, 7.2, 9.2, 10.9; boxes("plank", [(x0, x1, y0, y0 + .05, 0, .26), (x0, x1, y1 - .05, y1, 0, .26), (x0, x0 + .05, y0, y1, 0, .26), (x1 - .05, x1, y0, y1, 0, .26)], M.wood, .008); so = soil("bedsoil", .8); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=90, y_segments=50, size=1.)
    for v in bm.verts: v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0 - .1) / 2, (y0 + y1) / 2 + v.co.y * (y1 - y0 - .1) / 2, .20 + .035 * noise.noise(v.co * 14) + .015 * noise.noise(v.co * 40)))
    fin(bm, "bedso", so, 0); r = random.Random(5); leaf = paint("leafv", (.07, .17, .03), .55, 0, .35, 12.); tom = paint("tom", (.62, .035, .015), .22, 0, .12); stk = paint("stick", (.32, .22, .12), .8, 0, .3); pum = paint("pump", (.70, .24, .02), .4, 0, .2, 6.); stem = paint("stemv", (.12, .20, .04), .7, 0, .3)
    def lf(b, c, d, s):
        d = Vector(d).normalized(); u = d.cross(Vector((0, 0, 1))).normalized(); up = u.cross(d); P = []; q = [(0, 0), (.25, .26), (.55, .32), (.85, .17), (1.1, 0)]
        A = [b.verts.new(Vector(c) + (d * a + up * (.12 * math.sin(a * 2.6)) + u * w) * s) for a, w in q]; Bv = [b.verts.new(Vector(c) + (d * a + up * (.12 * math.sin(a * 2.6)) - u * w) * s) for a, w in q[1:-1]]; M_ = [A[0]] + [b.verts.new(Vector(c) + (d * a + up * (.12 * math.sin(a * 2.6) - .05)) * s) for a, w in q[1:-1]] + [A[-1]]
        for i in range(4):
            for S in ([A[0]] + A[1:4] + [A[4]], [A[0]] + Bv + [A[4]]):
                f = [M_[i], M_[i + 1], S[i + 1], S[i]]; f = list(dict.fromkeys(f)); len(f) > 2 and b.faces.new(f)
    for k in range(4):
        x, y = x0 + .45 + k * .70, y1 - .42; bm = bmesh.new(); cyl(bm, (x, y, .15), (x, y, 1.25), .011, 10); fin(bm, "stick", stk, 0); bm = bmesh.new()
        for i in range(60): z = .32 + .85 * r.random(); a = r.uniform(0, 6.28); lf(bm, (x + .03 * math.cos(a), y + .03 * math.sin(a), z), (math.cos(a), math.sin(a), r.uniform(-.5, .3)), r.uniform(.12, .24))
        fin(bm, "tleaf", leaf, 0); tube_ = bmesh.new(); tube(tube_, [(x + .02 * math.sin(i), y + .02 * math.cos(i * 1.3), .18 + i * .1) for i in range(10)], .008); fin(tube_, "vine", stem, 0)
        for i in range(7): a = r.uniform(3.3, 6.1); z = .42 + .10 * i; R = r.uniform(.034, .050); c = Vector((x + .13 * math.cos(a), y + .13 * math.sin(a), z)); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=R, matrix=Matrix.Translation(c) @ Matrix.Diagonal((1, 1, .86, 1))); fin(bm, "tomato", tom, 0); bm = bmesh.new(); [lf(bm, c + Vector((0, 0, R * .82)), (math.cos(q), math.sin(q), .1), .032) for q in np.arange(0, 6.2, 1.256)]; fin(bm, "calyx", stem, 0)
    for x, y, R in ((x0 + .55, y0 + .45, .20), (x0 + 1.35, y0 + .40, .25), (x0 + 2.25, y0 + .46, .18)):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=40, radius=1.)
        for v in bm.verts: a = math.atan2(v.co.y, v.co.x); k = 1 - .10 * abs(math.sin(a * 5)) ** .7 * (1 - v.co.z ** 2) - .0; v.co = Vector((v.co.x * R * k, v.co.y * R * k, v.co.z * R * .72 * (1 - .18 * (1 - min(1, math.hypot(v.co.x, v.co.y) * 2.5)))))
        fin(bm, "pumpkin", pum, 0, (x, y, .20 + R * .68)); bm = bmesh.new(); tube(bm, [(x, y, .20 + R * 1.20), (x + .01, y, .20 + R * 1.40), (x + .04, y - .02, .20 + R * 1.52)], .018); fin(bm, "pst", stem, 0)
def build(f0, f1):
    begin(f0, f1, False); lawn(); exit_shaft(None, 92.55); q = 8.38; meadow((-15.6, 12.6), (-4, 17), skip=lambda x, y: (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and 5 < y < 8) or (abs(x) < .9 and abs(y - q) < .9) or (4.1 < x < 7.3 and 9.1 < y < 11), h=.10, n=300); meadow((-.9, .9), (q - .9, q + .9), s=.2, skip=lambda x, y: abs(x) < .42 and abs(y - q) < .46, h=.09, n=75); yard(0.); bed()
    sky(24, -50, 2.6, .15); ash_all(lambda t: .95); ashfall((-3.5, 8.), (4.5, 12.), (0., 3.), 900, 80., sz=(.003, .008), v=(.22, .40))
    cuts([(92., [(92., (.95, 6.35, .62), (-.02, 8.4, .16), 25), (93.4, (.75, 6.25, .78), (-.05, 8.6, .42), 24), (94.72, (.30, 5.95, 1.05), (-.4, 11., .75), 22)]), (94.72, [(94.72, (4.6, 7.35, .95), (5.75, 10.0, .52), 26), (97.35, (5.25, 7.75, .80), (5.80, 10.1, .52), 28)])], f0, f1); linear()
PTS = dict(a=(5.6, 9.7, .9))
