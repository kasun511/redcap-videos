# d1: 25.0 to 32.65. the wall looks perfect. the robot looks inside it with ultrasound
from mod import *
A, B = 25.00, 32.66; EXP = .5
Y0, Y1, Z0, Z1 = 6.35, 8.45, -2.98, -1.62; XF = XW - .20              # the new wall stands 20 cm in front of the old one
def newwall(): return flat([(XF, XW, 6.0, 8.8, Z_FL, Z_CEIL)])
def flat(L): return add(lambda b: [box(b, *q) for q in L], "nw", M.con2, 0, smooth=False)
VOID = [(7.86, -2.05, .15, .10), (7.60, -2.42, .20, .13), (7.10, -2.20, .10, .08), (7.24, -2.62, .13, .09), (6.78, -2.02, .07, .06)]
def light(k=1.): dark(.05); lamp(2.1, DY, Z_CEIL - .05, 26 * k); area((1.6, 6.4, -1.5), (3.4, 7.4, -2.3), 14 * k)
def build(f0, f1):
    begin(f0, f1); bounce(); light(); newwall(); fr = lambda t: Y1 + .10 - (Y1 - Y0 + .06) * ease((t - 28.25) / 2.9); K = [(t, fr(t)) for t in np.linspace(25, 32.7, 160)]
    bl = scanm("sb", (.015, .11, .26), 1.0, K, .93); cy = scanm("sc", (.05, .62, 1.), 1.0, K); rd = scanm("sr", (1., .03, .01), 1.7, K); wt = scanm("sg", (.04, .25, .5), .8, K)
    add(lambda b: box(b, XF - .004, XF - .003, Y0, Y1, Z0, Z1), "win", bl, 0); add(lambda b: [cyl(b, (XF - .007, Y0 + .15 + .20 * i, Z0), (XF - .007, Y0 + .15 + .20 * i, Z1), .0085, 10) for i in range(10)] + [cyl(b, (XF - .007, Y0, Z0 + .13 + .20 * i), (XF - .007, Y1, Z0 + .13 + .20 * i), .0085, 10) for i in range(7)], "rbx", cy, 0); add(lambda b: [box(b, XF - .006, XF - .0045, Y0 + .02 + .1 * i, Y0 + .022 + .1 * i, Z0, Z1) for i in range(21)] + [box(b, XF - .006, XF - .0045, Y0, Y1, Z0 + .03 + .1 * i, Z0 + .032 + .1 * i) for i in range(14)], "grd", wt, 0)
    r = random.Random(4)
    for k, (y, z, ry, rz) in enumerate(VOID):                 # holes: ragged red shapes
        def blob(b, q=1., d=0.): V = [b.verts.new((XF - .011 - d, y + q * ry * (1 + .32 * noise.noise(Vector((math.cos(a) * 2, math.sin(a) * 2, k * 5)))) * math.cos(a), z + q * rz * (1 + .32 * noise.noise(Vector((math.cos(a) * 2, math.sin(a) * 2, k * 5)))) * math.sin(a))) for a in np.linspace(0, 6.2832, 41)[:-1]]; b.faces.new(V)
        add(blob, "vo", rd, 0); dk = scanm(f"sd{k}", (.35, .01, .01), .8, K); add(lambda b: blob(b, .62, .002), "vo2", dk, 0); [add(lambda b: bmesh.ops.create_uvsphere(b, u_segments=12, v_segments=8, radius=r.uniform(.008, .022), matrix=Matrix.Translation((XF - .010, y + r.gauss(0, ry), z + r.gauss(0, rz)))), "vd", rd, 0) for _ in range(9)]
    R = Robot(2.16, 8.35, "scan"); hz = lambda t: -2.30 + .0 * t
    for f in range(f0, f1 + 1):
        t = f / FPS; y = fr(t) - .0; e = ease((t - 27.35) / .75); o = ease((t - 31.35) / .7); x = XF - .012 - .55 * (1 - e) - .30 * o; by = 8.35 - 1.75 * ease((t - 28.25) / 2.9); R.go(f, (x, max(6.42, min(8.42, y - .05)), -2.30 + .12 * (1 - e)), (2.16 - .55 * (1 - ease((t - 26.2) / 1.2)), by, Z_FL))
    cuts([(25., [(25., (.95, 6.55, -1.75), (3.4, 7.5, -2.25), 21), (27.6, (1.05, 6.75, -1.80), (3.4, 7.55, -2.32), 21), (29.6, (.98, 7.00, -1.90), (3.4, 7.42, -2.34), 22), (32.66, (1.10, 6.98, -2.0), (3.4, 7.42, -2.32), 23)])], f0, f1); linear()
PTS = dict(v=(XF, 7.60, -2.42), v2=(XF, 7.86, -1.95), a=(XF, 7.4, -1.60))
