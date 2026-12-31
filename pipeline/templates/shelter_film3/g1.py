# g1: 60.7 to 66.15. a hollow drill comes through the wall three times. cables follow, and air leaks around them
from mod import *
A, B = 60.70, 66.16; EXP = .52
H = [(7.62, -2.10, 62.62, (.70, .06, .02)), (7.40, -2.24, 62.98, (.03, .12, .42)), (7.18, -2.08, 63.34, (.62, .42, .02))]
def build(f0, f1):
    begin(f0, f1); bounce(40); dark(.05); lamp(2.1, DY, Z_CEIL - .05, 22); area((1.9, 6.4, -1.5), (3.5, 7.4, -2.3), 13); r = random.Random(4); ch = [rock(f"c{i}", 1, .8, .7, i, M.con2, cuts=2, amp=.14, chip=.3, bev=.12) for i in range(5)]; du = puffm("dust", (.46, .42, .36), .42); dia = paint("dia", (.55, .36, .08), .35, .9, .3)
    for y, z, t, c in H:
        R = .050; e = emp("bit", (0, 0, 0)); add(lambda b: tube_wall(b, R, .041, -.40, 0), "crown", M.steel, 0, par=e); add(lambda b: [box(b, -.028, .004, math.cos(a) * R - .006, math.cos(a) * R + .002, -.009, .009) if False else bmesh.ops.create_cube(b, size=1, matrix=Matrix.Rotation(a, 4, "X") @ Matrix.Translation((-.010, 0, .0465)) @ Matrix.Diagonal((.028, .022, .013, 1))) for a in np.arange(0, 6.28, .5236)], "teeth", dia, .001, par=e)
        core = add(lambda b: cyl(b, (-.20, 0, 0), (0, 0, 0), .040, 40), "core", M.con2, .002); hole = add(lambda b: cyl(b, (WX - .0012, y, z), (WX + .002, y, z), R + .001, 48), "hole", plain("hol", (.004, .004, .004), .9), 0); key(hole, f0, hide=True); key(hole, int((t - .02) * FPS), hide=False)
        for f in range(f0, f1 + 1):
            q = f / FPS - t; p = -.03 + (.03 + .14) * ease((q + .02) / .30) - .30 * ease((q - .42) / .3); key(e, f, loc=(WX - p, y, z), rot=(q * 26, 0, 0), hide=False)
            # the round piece of concrete slides out with the drill, then falls
            if q < .45: cp = (WX - p + .20 - .012, y, z); cr = (0, 0, 0)
            else: u = q - .45; zz = z - 4.9 * u * u; fl = Z_FL + .042; hit = math.sqrt(max(.01, (z - fl) / 4.9)); w_ = min(u, hit); cp = (WX - .14 - .35 * w_ - .12 * max(0, min(.8, u - hit)), y, max(fl, zz)); cr = (0, 1.1 * w_ if u < hit else 0, 0)
            key(core, f, loc=cp, rot=cr); key(core, f, hide=q < -.02)
        for c_ in e.children: key(c_, f0, hide=True); key(c_, int((t - .03) * FPS), hide=False); key(c_, int((t + .72) * FPS), hide=True)
        for i in range(26): k = r.uniform(.003, .012); o = obj("ch", ch[i % 5]); o.scale = (k,) * 3; f_ = int((t + r.uniform(0, .2)) * FPS); v = (-r.uniform(.2, 1.1), r.uniform(-.5, .5), r.uniform(-.1, .8)); key(o, f0, hide=True); key(o, f_, hide=False); [key(o, f, loc=(WX - .01 + v[0] * u, y + v[1] * u, max(Z_FL + .003, z + v[2] * u - 4.9 * u * u))) for f in range(f_, min(f1, f_ + 60), 2) for u in [(f - f_) / FPS]]
        puffs(du, 9, t, t + .25, .9, lambda u, a, q, y=y, z=z: (WX - .03 - .35 * a, y + .16 * a * q[1], z + .10 * a * q[2] - .10 * a * a), .02, .13, seed=int(y * 100), step=3)
        cm = paint("cab%d" % int(y * 100), c, .42, 0, .1); at, L = along([(WX + .25, y, z), (WX, y, z), (WX - .10, y, z - .012), (WX - .19, y - .01, z - .12), (WX - .21, y - .02, z - .45), (WX - .20, y - .02, Z_FL + .10), (WX - .30, y - .05, Z_FL + .022), (WX - .8, y - .2, Z_FL + .022), (WX - 1.6, y + .1, Z_FL + .022)]); n = 40; tc = t + .75
        for i in range(n): o = add(lambda b: tube(b, [at(L * (i + g) / n) for g in (-.04, .25, .5, .75, 1.04)], .021, n=18, caps=False), "cbl", cm, 0); key(o, f0, hide=True); key(o, int((tc + .75 * i / n) * FPS), hide=False)
        sm = puffm("leak%d" % int(y * 100), (.62, .56, .48), .30); puffs(sm, 34, t + 1.5, 66.4, 1.1, lambda u, a, q, y=y, z=z: (WX - .02 - .30 * a - .05 * abs(q[0]), y + (.034 + .10 * a) * math.sin(q[1] * 3.14), z + (.034 + .10 * a) * math.cos(q[1] * 3.14) + .05 * a), .012, .085, seed=int(y * 100) + 1, step=3)
        av = clear("lk%d" % int(y * 100), (1., .55, .25), .8, .5, 1.6)
        for k in range(7): a = k * .898; stream([(WX, y + .036 * math.cos(a), z + .036 * math.sin(a)), (WX - .12, y + .052 * math.cos(a), z + .052 * math.sin(a)), (WX - .42, y + .13 * math.cos(a), z + .13 * math.sin(a) + .03)], av, 2, t + 1.5, 67, .75, .06, .0032, .004, seed=k)
    cuts([(60.7, [(60.7, (2.05, 6.90, -1.95), (3.6, 7.42, -2.14), 26), (62.5, (2.30, 6.98, -2.00), (3.6, 7.42, -2.16), 27), (64.2, (2.20, 7.02, -2.05), (3.6, 7.40, -2.20), 25), (66.16, (2.52, 7.08, -2.04), (3.6, 7.40, -2.15), 27)])], f0, f1); linear()
def tube_wall(b, R, r_, x0, x1, n=48):
    V = [[b.verts.new((x, q * math.cos(a), q * math.sin(a))) for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]] for x, q in ((x0, R), (x1, R), (x1, r_), (x0, r_))]; [b.faces.new((V[i][k], V[i][(k + 1) % n], V[(i + 1) % 4][(k + 1) % n], V[(i + 1) % 4][k])) for i in range(4) for k in range(n)]
PTS = dict(a=(3.5, 7.4, -1.9))
