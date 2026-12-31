# c1: 12.6 to 20.65. the hole, cut open. two wells go down beside it and the ground water sinks
from ms import *
A, B = 12.60, 20.66; EXP = .5
def prof(x, y=0): x = abs(x) + .10 * noise.noise(Vector((x * 1.3, y * 1.1, 2))); return -3.81 * ease((1.98 - x) / .42) if x > 1.56 else -3.81
def pit(y1=5.2):
    def d(x, y): return prof(x, y) * ease((y1 + .5 - y) / .5) + (.05 * noise.noise(Vector((x * 2.2, y * 2.2, 5))) if abs(x) < 1.9 and y < y1 else 0)
    r = random.Random(2); nx, nz = 420, 420; X = np.linspace(-5, 5, nx); vs, fs = [], []
    for x in X:
        top = prof(x)
        for j in range(nz): u = j / (nz - 1); z = -9. + (top + 9.) * u; q = Vector((x, 0, z)); vs.append((x, .05 + noise.noise(q * 2.1) * .07 + noise.noise(q * 7) * .035 + noise.noise(q * 23) * .012, z))
    fs = [(i * nz + j, (i + 1) * nz + j, (i + 1) * nz + j + 1, i * nz + j + 1) for i in range(nx - 1) for j in range(nz - 1)]; me = bpy.data.meshes.new("face"); me.from_pydata(vs, [], fs); me.materials.append(M.soil); me.shade_smooth(); obj("face", me)
    gx = np.concatenate([[-900, -80, -20, -8, -4], np.linspace(-2.6, 2.6, 160), [4, 8, 20, 80, 900]]); gy = np.concatenate([np.linspace(.06, 6.2, 150), [8, 14, 30, 100, 3000]]); ny = len(gy); me = bpy.data.meshes.new("top"); me.from_pydata([(x, y, d(x, y) if abs(x) < 2.7 and y < 6.1 else 0) for x in gx for y in gy], [], [(i * ny + j, (i + 1) * ny + j, (i + 1) * ny + j + 1, i * ny + j + 1) for i in range(len(gx) - 1) for j in range(ny - 1)]); me.materials.append(ground_m()); me.shade_smooth(); obj("top", me)
    dk = soil("darktop", .5); [boxes("humus", [(a, b, .035, .4, -.10, -.004)], dk, 0) for a, b in ((-5, -2.12), (2.12, 5))]; S = [rock(f"r{i}", 1, .9, .7, i, M.grav, cuts=5, amp=.10, chip=.2, bev=.16) for i in range(5)]
    for i in range(1000):
        z = -r.random() ** .8 * 6; x = r.uniform(-3.2, 3.2)
        if z > prof(x) - .08: continue
        k = r.uniform(.006, .03) * (1 + 2.2 * (r.random() < .10)); o = obj("st", S[i % 5], (x, .04, z)); o.scale = (k,) * 3; o.rotation_euler = (r.uniform(0, 6), r.uniform(0, 6), r.uniform(0, 6))
    meadow((-3.6, 3.6), (.03, 9), skip=lambda x, y: abs(x) < 2.35 and y < 6.0, h=.11, n=850); meadow((-13, 11), (6, 17), skip=lambda x, y: abs(x) < 3 and y < 9 or (y > 14.3 and -5.1 < x < .9) or (8.4 < x < 12 and y < 8), h=.10, n=260); meadow((-13, -3.6), (.03, 6), h=.10, n=300); meadow((3.6, 11), (.03, 6), h=.10, n=300)
def build(f0, f1):
    reset(); F0[0], F1[0] = f0, f1; mats(); bounce(); pit(); yard(0.); sky(38, -62, 4.4, .19)
    down = lambda t: ease((t - 17.75) / 2.5); lv = lambda x, t: -2.15 - 2.0 * down(t) - 1.0 * down(t) * math.exp(-min(abs(x - WX_), abs(x + WX_)) / .55) + .015 * math.sin(x * 6 + t * 2) * (1 - down(t)); gw(lv, .52); em(bpy.data.materials["gw"]).default_value = .12
    me = bpy.data.meshes.new("w"); me.from_pydata([(-2.6, .10, 0), (2.6, .10, 0), (2.6, 6.3, 0), (-2.6, 6.3, 0)], [], [(0, 1, 2, 3)]); me.materials.append(waterm(sc=2.4, st=.25)); w = obj("wat", me); [key(w, f, loc=(0, 0, lv(0, f / FPS) - .01), hide=lv(0, f / FPS) < -3.85) for f in range(f0, f1 + 1)]
    P = emp("pump", (.35, 1.0, -3.80)); add(lambda b: [cyl(b, (0, 0, .10), (0, 0, .95), .24, 40), cyl(b, (0, 0, .95), (0, 0, 1.03), .20, 40), cyl(b, (0, 0, 0), (0, 0, .10), .30, 40)], "pb", M.yel, .012, par=P); add(lambda b: [box(b, -.255, .255, -.012, .012, .3 + .1 * i, .33 + .1 * i) for i in range(5)], "pg", M.dsteel, 0, par=P); add(lambda b: tube(b, [(-.12, 0, 1.03), (-.10, 0, 1.17), (.10, 0, 1.17), (.12, 0, 1.03)], .018), "ph", M.steel, 0, par=P); rl = glow("prun", (1., .05, .02), 14.); [keyv(em(rl), [(t, 14 if k % 2 else 1.5) for k, t in enumerate(np.arange(12.6, 20.8, .4))])]; add(lambda b: bmesh.ops.create_uvsphere(b, u_segments=16, v_segments=10, radius=.05, matrix=Matrix.Translation((.0, -.20, 1.05))), "pl", rl, 0, par=P)
    ht = emp("hat", (-.6, .7, 0)); hy = paint("haty", (.75, .30, .01), .28, 0, .06); add(lambda b: [bmesh.ops.create_uvsphere(b, u_segments=40, v_segments=20, radius=.135, matrix=Matrix.Diagonal((1.12, .92, .95, 1))), cyl(b, (0, 0, -.012), (0, 0, .0), .150, 40), box(b, .10, .205, -.075, .075, -.012, .0), box(b, -.13, .13, -.012, .012, .10, .136)], "hh", hy, .003, par=ht); [key(ht, f, loc=(-.6 - .03 * (f / FPS - 13), .7, max(-3.78, lv(0, f / FPS) + .015 * math.sin(f / 30))), rot=(.08 * math.sin(f / 34), .06, -.6 + f / 900)) for f in range(f0, f1 + 1, 2)]
    # wells: turn and sink into the ground, one after the other
    for x, t1 in ((-WX_, 17.0), (WX_, 17.45)):
        e = emp("we", (0, 0, 0)); g = well(x, par=e); keyv(g.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], [(12.6, 0), (t1 + .25, 0), (t1 + .3, 9), (21, 9)]); t0 = t1 - .95; key(e, f0, hide=True)
        for c in e.children: key(c, f0, hide=True); key(c, int(t0 * FPS), hide=False)
        [key(e, f, loc=(.006 * math.sin(f * 1.9) * (f / FPS < t1), 0, 6.2 * (1 - ease((f / FPS - t0) / .95)))) for f in frames(t0, t1 + .1)]
        s = 1 if x > 0 else -1; bl = clear("wst%d" % (s + 1), (.25, .60, .95), .8, .1, .8); stream([(x + s * .5, -.02, .50), (x + s * .2, -.08, .74), (x, -.16, .70), (x, -.16, .4), (x, -.16, -5.2)][::-1], bl, 26, t1 + .3, 21, 2.2, .16, .012, .012, seed=int(x * 9 + 40)); stream([(x - s * 1.3, -.13, -4.6), (x - s * .6, -.13, -4.9), (x - s * .10, -.13, -5.2)], bl, 8, t1 + .3, 21, .9, .12, .010, .10, seed=3); stream([(x + s * 1.1, -.13, -4.7), (x + s * .5, -.13, -4.95), (x + s * .10, -.13, -5.2)], bl, 8, t1 + .3, 21, .9, .12, .010, .10, seed=4)
    cuts([(12.6, [(12.6, (.35, -3.0, -1.2), (.2, .8, -2.7), 23), (14.6, (.2, -3.5, -1.5), (.1, .8, -2.5), 22), (16.2, (0, -5.7, -1.35), (0, .4, -1.75), 21), (20.66, (0, -5.95, -1.55), (0, .4, -1.95), 21)])], f0, f1); linear()
PTS = dict(p=(.35, .8, -2.6), wl=(0, -.1, -2.15), w1=(-2.34, -.1, .5), lo=(0, -.1, -4.15), hi=(0, -.1, -3.81), a=(-1.2, -.1, -4.3))
