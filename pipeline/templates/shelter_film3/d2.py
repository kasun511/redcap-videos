# d2: 32.6 to 39.05. a jet of water cuts out the bad part. the steel stays. then it is filled again
from d1 import *
A, B = 32.60, 39.06; EXP = .55
HY, HZ, WY, WZ = 7.42, -2.30, .52, .36            # middle and half size of the bad place
ROWS = 4; T0, T1 = 33.55, 35.85
def nozzle(t):
    u = max(0, min(1, (t - T0) / (T1 - T0))); q = u * ROWS; i = min(ROWS - 1, int(q)); k = q - i; s = 1 if i % 2 == 0 else -1; return HY + s * WY * (.86 - 1.72 * k), HZ + WZ * (.78 - 1.56 * (i + k * .35) / (ROWS - 1 + .35))
def build(f0, f1):
    begin(f0, f1); bounce(); light(); flat([(XF, XW, 6.0, HY - WY - .12, Z_FL, Z_CEIL), (XF, XW, HY + WY + .12, 8.8, Z_FL, Z_CEIL), (XF, XW, HY - WY - .12, HY + WY + .12, Z_FL, HZ - WZ - .12), (XF, XW, HY - WY - .12, HY + WY + .12, HZ + WZ + .12, Z_CEIL)])
    # the bad place as a surface that gets eaten away where the jet has been
    ny, nz = 150, 112; Ys = np.linspace(HY - WY - .121, HY + WY + .121, ny); Zs = np.linspace(HZ - WZ - .121, HZ + WZ + .121, nz); KK = 26; P = [nozzle(t) for t in np.linspace(T0, T1, 700)]; PT = np.linspace(T0, T1, 700); PA = np.array(P); when = np.zeros((ny, nz)); dep = np.zeros((ny, nz))
    for i, y in enumerate(Ys):
        for j, z in enumerate(Zs):
            q = Vector((y * 3.2, z * 3.2, 1)); e = max(abs(y - HY) / WY, abs(z - HZ) / WZ) + .20 * noise.noise(q) + .10 * noise.noise(q * 3.1); d = np.hypot(PA[:, 0] - y, PA[:, 1] - z); h = np.nonzero(d < .13 + .03 * noise.noise(q * 4))[0]; when[i, j] = PT[h[0]] if len(h) else PT[int(np.argmin(d))]; dep[i, j] = .128 * ease((1.06 - e) / .16) * (1 + .22 * noise.noise(q * 2.5) + .20 * noise.noise(q * 7) + .14 * noise.noise(q * 16))
    def co(t): c = np.zeros((ny * nz, 3), "f4"); g = np.clip((t - when) / .10, 0, 1); c[:, 0] = (XF + dep * g).ravel(); c[:, 1] = np.repeat(Ys, nz); c[:, 2] = np.tile(Zs, ny); return c
    raw = concrete("raw", (.40, .37, .33), 1.6); me = bpy.data.meshes.new("eat"); me.from_pydata(co(0).tolist(), [], [(i * nz + j, i * nz + j + 1, (i + 1) * nz + j + 1, (i + 1) * nz + j) for i in range(ny - 1) for j in range(nz - 1)]); me.materials.append(M.con2); me.materials.append(raw); me.shade_smooth(); o = obj("eat", me); o.shape_key_add(name="b"); T = np.linspace(T0, T1 + .12, KK)
    for p in me.polygons: i, j = divmod(p.vertices[0], nz); p.material_index = 0
    # colour: raw stone colour only where it is deep
    t_ = M.con2.copy(); t_.name = "eatm"; me.materials[0] = t_; nt_ = t_.node_tree; s = nt_.nodes["Principled BSDF"]; src = s.inputs["Base Color"].links[0].from_socket; g = N(nt_, "ShaderNodeNewGeometry").outputs["Position"]; sx = N(nt_, "ShaderNodeSeparateXYZ"); nt_.links.new(g, sx.inputs[0]); mr = N(nt_, "ShaderNodeMapRange"); mr.inputs["From Min"].default_value = XF + .004; mr.inputs["From Max"].default_value = XF + .03; nt_.links.new(sx.outputs[0], mr.inputs[0]); vo = N(nt_, "ShaderNodeTexVoronoi", Scale=26.); nt_.links.new(g, vo.inputs["Vector"]); sc = N(nt_, "ShaderNodeSeparateColor"); nt_.links.new(vo.outputs["Color"], sc.inputs[0]); c2 = ramp(nt_, sc.outputs[0], [(0, (.13, .12, .11)), (.5, (.26, .23, .20)), (1, (.42, .38, .33))]); nt_.links.new(mix(nt_, mr.outputs[0], src, c2), s.inputs["Base Color"])
    for q in range(1, KK):
        k = o.shape_key_add(name=f"k{q}"); k.data.foreach_set("co", co(T[q]).ravel())
        for f, v in ((f0, 0.), (T[q - 1] * FPS, 0.), (T[q] * FPS, 1.)) + (((T[q + 1] * FPS, 0.),) if q < KK - 1 else ()): k.value = v; k.keyframe_insert("value", frame=f)
    rust = paint("rust", (.30, .14, .07), .45, .8, .45, 30.); add(lambda b: [cyl(b, (XF + .055, HY - .70 + .20 * i, HZ - .62), (XF + .055, HY - .70 + .20 * i, HZ + .62), .011, 16) for i in range(8)] + [cyl(b, (XF + .078, HY - .74, HZ - .50 + .20 * i), (XF + .078, HY + .74, HZ - .50 + .20 * i), .011, 16) for i in range(6)], "steel", rust, 0)
    # stones that break out, spray and the jet
    r = random.Random(7); S = [rock(f"c{i}", 1, .8, .7, i, M.con2, cuts=2, amp=.14, chip=.3, bev=.12) for i in range(6)]
    for i in range(260):
        t = T0 + (T1 - T0) * i / 260; y, z = nozzle(t); k = r.uniform(.008, .034) * (1 if r.random() < .8 else 1.6); vx, vy, vz = -r.uniform(.4, 1.8), r.uniform(-.8, .8), r.uniform(-.2, 1.0); c = obj("chp", S[i % 6]); c.scale = (k,) * 3; f_ = int(t * FPS); key(c, f0, hide=True); key(c, f_, hide=False); zf = Z_FL + k * .1; land = None
        for f in range(f_, min(f1, f_ + 70) + 1, 2):
            u = f / FPS - t; pz = z + vz * u - 4.9 * u * u
            if pz < zf: 
                if land is None: land = u
                pz = zf; u = land
            key(c, f, loc=(XF - .01 + vx * u, y + vy * u, pz), rot=(u * 9 + i, u * 7, u * 5))
    sp = puffm("spray", (.80, .88, .95), .34, .12); pathp = lambda y_, z_: (lambda u, a, q: (XF - .02 - .55 * a * (1 + .4 * q[0]), y_ + .35 * a * q[1], z_ + .25 * a * q[2] - .25 * a * a))
    for i in range(34): t = T0 + (T1 - T0) * i / 34; y, z = nozzle(t); puffs(sp, 3, t, t + .06, .75, pathp(y, z), .03, .20, seed=i, step=3, fin_=.3)
    jm = glow("jet", (.70, .90, 1.), 2.6); jet = add(lambda b: cyl(b, (0, 0, 0), (1, 0, 0), .007, 12, r2=.013), "jet", jm, 0); key(jet, f0, hide=True); key(jet, int((T0 - .05) * FPS), hide=False); key(jet, int(T1 * FPS), hide=True); R = Robot(2.10, 7.42, "jet")
    for f in range(f0, f1 + 1):
        t = f / FPS; y, z = nozzle(t); e = ease((t - 32.75) / .75); b_ = ease((t - 35.95) / .8); X = XF - .20 - .35 * (1 - e) - .55 * b_; w = .006 * math.sin(f * 2.3) * (T0 < t < T1); R.go(f, (X, y + .20 * (1 - e), z + .05 * (1 - e) + w), (2.06 - .75 * ease((t - 35.95) / .9), 7.42 + .15 * math.sin((t - T0) * 2.0) * (T0 < t < T1), Z_FL)); key(jet, f, loc=(X, y, z + w), sc=(.24, 1, 1))
    # new concrete rises in the hole and ends flush with the wall
    wet = concrete("wetcon", (.30, .29, .27)); wet.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .30; H = 2 * WZ + .22; fl = add(lambda b: box(b, 0, .19, -WY - .115, WY + .115, 0, 1), "fill", wet, 0, (XF + .0012, HY, HZ - H / 2)); key(fl, f0, hide=True); key(fl, int(36.95 * FPS), hide=False)
    for f in frames(36.9, 38.5): key(fl, f, sc=(1, 1, max(.002, H * ease((f / FPS - 36.95) / 1.15) * 1.0)))
    tw = emp("trowel", (XF - .012, HY, HZ - H / 2)); add(lambda b: [box(b, -.004, .002, -.36, .36, -.045, .045)], "tb", M.steel, .003, par=tw); add(lambda b: [cyl(b, (-.03, -.12, 0), (-.03, .12, 0), .016, 20), box(b, -.03, 0, -.01, .01, -.01, .01)], "th", M.red, .003, par=tw); key(tw, f0, hide=True)
    for c in tw.children: key(c, f0, hide=True); key(c, int(37.45 * FPS), hide=False)
    for f in frames(37.4, 39.1): t = f / FPS; u = ease((t - 37.75) / 1.0); a = ease((t - 37.45) / .3); key(tw, f, loc=(XF - .006 - .25 * (1 - a) - .20 * ease((t - 38.72) / .3), HY + .16 * math.sin((t - 37.75) * 7.5) * (0 < u < 1), HZ - H / 2 + .05 + (H - .10) * u), rot=(0, .10, 0))
    cuts([(32.6, [(32.6, (1.30, 6.50, -1.85), (3.35, 7.42, -2.30), 23), (34.2, (1.95, 6.62, -1.98), (3.4, 7.40, -2.32), 25), (35.9, (2.15, 6.72, -2.05), (3.4, 7.42, -2.30), 26), (37.0, (2.05, 7.10, -2.10), (3.4, 7.43, -2.30), 26), (39.06, (1.95, 7.18, -2.12), (3.4, 7.43, -2.30), 26)])], f0, f1); linear()
PTS = dict(s=(XF, HY, HZ + .44), a=(XF, HY, HZ))
