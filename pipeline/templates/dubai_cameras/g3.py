# g3.py : models, materials and drawing calls for toon.c
import ctypes, numpy as np, math, os
from scipy.spatial import ConvexHull
HERE = os.path.dirname(os.path.abspath(__file__)); L_ = ctypes.CDLL(HERE + "/toon.so")
TAU = 2 * math.pi
INST = np.dtype([("mesh", "i4"), ("obj", "i4"), ("flags", "i4"), ("mat", "i4"), ("M", "f4", 12), ("tint", "f4", 4), ("bias", "f4"), ("pad", "i4", 3)])
PAR = np.dtype([("R", "f4", 3), ("U", "f4", 3), ("F", "f4", 3), ("E", "f4", 3), ("foc", "f4"), ("cx", "f4"), ("cy", "f4"), ("near", "f4"), ("L", "f4", 3), ("Lc", "f4", 3), ("sky", "f4", 3), ("gnd", "f4", 3), ("sc", "f4", 3), ("sh", "f4"),
    ("fogc", "f4", 3), ("fog0", "f4"), ("fog1", "f4"), ("p1", "f4", 3), ("p1c", "f4", 3), ("p1r", "f4"), ("p2", "f4", 3), ("p2c", "f4", 3), ("p2r", "f4"), ("aor", "f4"), ("aos", "f4"), ("s0", "f4", 3), ("s1", "f4", 3), ("lwo", "f4"), ("lwi", "f4"), ("gap", "f4"), ("bright", "f4"), ("spare", "f4", 8)])
fp = lambda a: a.ctypes.data_as(ctypes.c_void_p)
# ------------------------------------------------------------------ matrices
def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = (x, y, z); return m
def S(x, y=None, z=None): y = x if y is None else y; z = x if z is None else z; return np.diag([x, y, z, 1.0])
def RX(a): c, s = math.cos(a), math.sin(a); m = np.eye(4); m[1, 1] = c; m[1, 2] = -s; m[2, 1] = s; m[2, 2] = c; return m
def RY(a): c, s = math.cos(a), math.sin(a); m = np.eye(4); m[0, 0] = c; m[0, 2] = s; m[2, 0] = -s; m[2, 2] = c; return m
def RZ(a): c, s = math.cos(a), math.sin(a); m = np.eye(4); m[0, 0] = c; m[0, 1] = -s; m[1, 0] = s; m[1, 1] = c; return m
def unit(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)
def frame_to(a, b, up=(0, 0, 1)):  # matrix that puts +Y along a->b, origin at a
    a = np.asarray(a, float); b = np.asarray(b, float); y = unit(b - a); u = np.asarray(up, float); x = np.cross(y, u)
    if np.linalg.norm(x) < 1e-4: x = np.cross(y, (1, 0, 0.01))
    x = unit(x); z = np.cross(x, y); m = np.eye(4); m[:3, 0] = x; m[:3, 1] = y; m[:3, 2] = z; m[:3, 3] = a; return m
def pt(M, p): return (M @ np.array([p[0], p[1], p[2], 1.0]))[:3]
# ------------------------------------------------------------------ materials
MATS = []; MI = {}
INK = (0.10, 0.075, 0.11)
def mat(name, col, kind=0, tex=-1, tscale=1.0, tstr=1.0, spec=0.0, gloss=0.6, rim=0.0, line=2, lcol=INK, alpha=1.0, shade=1.0, recv=1, cast=1, glow=0.0, wob=0.0):
    MI[name] = len(MATS); MATS.append([*col, kind, tex, tscale, tstr, spec, gloss, rim, line, *lcol, alpha, shade, recv, cast, glow, wob, 0, 0, 0, 0]); return MI[name]
def upload_mats(): a = np.array(MATS, "f4"); L_.tn_mats(len(MATS), fp(a))
_tx = {}
def tex(name, img):
    i = len(_tx); _tx[name] = i; a = np.ascontiguousarray(img[:, :, :3].astype("u1")); assert a.shape[0] == a.shape[1] and (a.shape[0] & (a.shape[0] - 1)) == 0; L_.tn_tex(i, a.shape[0], fp(a)); return i
# ------------------------------------------------------------------ mesh class
class G:
    def __init__(s, v, f, m=0): s.v = np.asarray(v, float).reshape(-1, 3); s.f = np.asarray(f, int).reshape(-1, 3); s.m = np.full(len(s.f), m, "u1") if np.isscalar(m) else np.asarray(m, "u1")
    def x(s, M): return G((np.c_[s.v, np.ones(len(s.v))] @ M.T)[:, :3], s.f if np.linalg.det(M[:3, :3]) > 0 else s.f[:, ::-1], s.m)
    def t(s, x=0, y=0, z=0): return G(s.v + (x, y, z), s.f, s.m)
    def rx(s, a): return s.x(RX(a))
    def ry(s, a): return s.x(RY(a))
    def rz(s, a): return s.x(RZ(a))
    def sc(s, *a): return s.x(S(*a))
    def mt(s, m): return G(s.v, s.f, MI[m] if isinstance(m, str) else m)
    def __add__(s, o): return s if (o is None or isinstance(o, int)) else G(np.r_[s.v, o.v], np.r_[s.f, o.f + len(s.v)], np.r_[s.m, o.m])
    def __radd__(s, o): return s if (o == 0 or o is None) else o + s
def fixw(g):  # outward winding
    a, b, c = (g.v[g.f[:, i]] for i in range(3)); vol = np.einsum("ij,ij->i", a, np.cross(b, c)).sum(); return g if vol >= 0 else G(g.v, g.f[:, ::-1], g.m)
def weld(g, eps=1e-5):
    k = np.round(g.v / eps).astype("i8"); _, i, inv = np.unique(k, axis=0, return_index=True, return_inverse=True); f = inv.reshape(-1)[g.f]; ok = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2]); return G(g.v[i], f[ok], g.m[ok])
def hull(p):
    p = np.asarray(p, float); h = ConvexHull(p); f = h.simplices.copy(); c = p.mean(0)
    for i, s in enumerate(f):
        n = np.cross(p[s[1]] - p[s[0]], p[s[2]] - p[s[0]])
        if np.dot(n, h.equations[i, :3]) < 0: f[i] = s[::-1]
    u, inv = np.unique(f, return_inverse=True); return G(p[u], inv.reshape(-1, 3))
def box(w, h, d, b=0.0, n=2):
    w, h, d = w / 2, h / 2, d / 2
    if b <= 0: return hull([(x * w, y * h, z * d) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)])
    b = min(b, w * .98, h * .98, d * .98); P = []
    if n <= 1:
        for x in (-1, 1):
            for y in (-1, 1):
                for z in (-1, 1): P += [(x * w, y * (h - b), z * (d - b)), (x * (w - b), y * h, z * (d - b)), (x * (w - b), y * (h - b), z * d)]
    else:
        A = np.linspace(0, math.pi / 2, n + 1); q = [(math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e)) for e in A for a in A]
        for x in (-1, 1):
            for y in (-1, 1):
                for z in (-1, 1): P += [(x * (w - b + b * i), y * (h - b + b * j), z * (d - b + b * k)) for i, j, k in q]
    P = np.unique(np.round(P, 6), axis=0); return hull(P)
def tri2(p):  # ear clipping, returns index triples (ccw)
    p = [tuple(q) for q in p]; n = len(p); idx = list(range(n)); ar = sum(p[i][0] * p[(i + 1) % n][1] - p[(i + 1) % n][0] * p[i][1] for i in range(n))
    if ar < 0: idx.reverse()
    out = []; g = 0
    cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(idx) > 3 and g < 5000:
        g += 1; m = len(idx); done = False; best = None
        for i in range(m):
            a, b, c = idx[i - 1], idx[i], idx[(i + 1) % m]; k = cr(p[a], p[b], p[c])
            if k <= 1e-12:
                if abs(k) <= 1e-12: best = i if best is None else best
                continue
            if any(cr(p[a], p[b], p[j]) >= -1e-12 and cr(p[b], p[c], p[j]) >= -1e-12 and cr(p[c], p[a], p[j]) >= -1e-12 for j in idx if j not in (a, b, c) and p[j] not in (p[a], p[b], p[c])): continue
            out.append((a, b, c)); idx.pop(i); done = True; break
        if not done:
            if best is None: best = 0
            idx.pop(best)
    if len(idx) == 3: out.append(tuple(idx))
    return out
def extrude(p, d, b=0.0):  # polygon in x,y ; z from -d/2 to d/2, chamfer b
    p = np.asarray(p, float); n = len(p); ar = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
    if ar < 0: p = p[::-1]
    def inset(q, e):
        a = q - np.roll(q, 1, 0); c = np.roll(q, -1, 0) - q; a /= np.linalg.norm(a, axis=1)[:, None] + 1e-12; c /= np.linalg.norm(c, axis=1)[:, None] + 1e-12; na = np.c_[-a[:, 1], a[:, 0]]; nc = np.c_[-c[:, 1], c[:, 0]]; m = na + nc; m /= (np.sum(m * na, 1)[:, None] + 1e-6); return q + m * e
    R = [(p, -d / 2), (p, d / 2)] if b <= 0 else [(inset(p, b), -d / 2), (p, -d / 2 + b), (p, d / 2 - b), (inset(p, b), d / 2)]
    V = np.concatenate([np.c_[q, np.full(n, z)] for q, z in R]); F = []
    for k in range(len(R) - 1):
        for i in range(n): j = (i + 1) % n; a, b_, c, d_ = k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i; F += [(a, b_, c), (a, c, d_)]
    t = tri2(R[0][0]); o = (len(R) - 1) * n; F += [(a, c, b_) for a, b_, c in t]; t = tri2(R[-1][0]); F += [(o + a, o + b_, o + c) for a, b_, c in t]; return fixw(G(V, F))
def lathe(prof, n=48, a0=0.0, a1=TAU, loop=False, cap=None):  # profile (r,y); around y. cap = material of the cut faces
    P = np.asarray(prof, float); full = abs(a1 - a0 - TAU) < 1e-6; k = len(P); A = np.linspace(a0, a1, n + 1); V = np.concatenate([np.c_[P[:, 0] * math.sin(a), P[:, 1], P[:, 0] * math.cos(a)] for a in A]); F = []
    m = k if loop else k - 1
    for i in range(n):
        for j in range(m): q = (j + 1) % k; a, b, c, d = i * k + j, (i + 1) * k + j, (i + 1) * k + q, i * k + q; F += [(a, b, c), (a, c, d)]
    g = G(V, F); nf = len(F)
    if not full:
        t = tri2(P); o = n * k; pr = np.asarray(t)
        ar = sum(P[i][0] * P[(i + 1) % k][1] - P[(i + 1) % k][0] * P[i][1] for i in range(k)); C1 = [(a, b, c) for a, b, c in t]; C2 = [(o + a, o + c, o + b) for a, b, c in t]
        if ar > 0: C1 = [(a, c, b) for a, b, c in C1]; C2 = [(a, c, b) for a, b, c in C2]
        # side faces are oriented by the profile direction, so caps follow it
        C1, C2 = [(a, c, b) for a, b, c in C1], [(a, c, b) for a, b, c in C2]
        g = G(V, np.r_[np.asarray(F), np.asarray(C1), np.asarray(C2)], np.r_[np.zeros(nf, "u1"), np.full(len(C1) + len(C2), 1, "u1")])
    g = weld(g); w = _consistent(g); w = fixw(w); w.capmask = None; return w
def _consistent(g):  # make the winding of neighbours agree (flood fill)
    f = g.f.copy(); E = {}
    for i, t in enumerate(f):
        for k in range(3): E.setdefault((min(t[k], t[(k + 1) % 3]), max(t[k], t[(k + 1) % 3])), []).append(i)
    seen = np.zeros(len(f), bool)
    for s in range(len(f)):
        if seen[s]: continue
        seen[s] = True; st = [s]
        while st:
            i = st.pop(); t = f[i]
            for k in range(3):
                a, b = t[k], t[(k + 1) % 3]
                for j in E[(min(a, b), max(a, b))]:
                    if seen[j]: continue
                    u = f[j]; same = any(u[q] == a and u[(q + 1) % 3] == b for q in range(3))
                    if same: f[j] = u[::-1]
                    seen[j] = True; st.append(j)
    return G(g.v, f, g.m)
def cut(g, side, face):  # after a partial lathe: material names for the skin and for the cut faces
    return G(g.v, g.f, np.where(g.m == 1, MI[face], MI[side]))
def cyl(r, h, b=0.0, n=40, r2=None):  # y from 0 to h
    r2 = r if r2 is None else r2; p = [(0, 0), (r, 0), (r2, h), (0, h)] if b <= 0 else [(0, 0), (r - b, 0), (r, b), (r2, h - b), (r2 - b, h), (0, h)]; return lathe(p, n)
def tube(r0, r1, h, n=48, a0=0.0, a1=TAU, b=0.0):
    p = [(r0, 0), (r1, 0), (r1, h), (r0, h)] if b <= 0 else [(r0, 0), (r1 - b, 0), (r1, b), (r1, h - b), (r1 - b, h), (r0, h)]; return lathe(p, n, a0, a1, loop=True)
def torus(R, r, n=48, m=14, a0=0.0, a1=TAU): return lathe([(R + r * math.cos(q), r * math.sin(q)) for q in np.linspace(0, TAU, m, endpoint=False)], n, a0, a1, loop=True)
def ball(r, n=28, m=16, sy=1.0): return lathe([(r * math.sin(q), -r * sy * math.cos(q)) for q in np.linspace(0, math.pi, m)], n)
def dome(r, n=32, m=9, sy=1.0): return lathe([(0, 0)] + [(r * math.cos(q), r * sy * math.sin(q)) for q in np.linspace(0, math.pi / 2, m)], n)
def ico(sub=2):
    p = (1 + 5 ** .5) / 2; v = [(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p), (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    v = [unit(q) for q in v]
    for _ in range(sub):
        c = {}; nf = []
        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in c: v.append(unit(v[a] + v[b])); c[k] = len(v) - 1
            return c[k]
        for a, b, d in f: x, y, z = mid(a, b), mid(b, d), mid(d, a); nf += [(a, x, z), (b, y, x), (d, z, y), (x, y, z)]
        f = nf
    return G(np.array(v), f)
def sweep(P, r, n=14, closed=False, capr=True, ends=2):  # tube along points; r number or list; round ends
    P = np.asarray(P, float); k = len(P); r = np.full(k, r, float) if np.isscalar(r) else np.asarray(r, float)
    if closed: Tn = np.roll(P, -1, 0) - np.roll(P, 1, 0)
    else: Tn = np.gradient(P, axis=0)
    Tn /= np.linalg.norm(Tn, axis=1)[:, None] + 1e-12; u = np.cross(Tn[0], (0.13, 1, 0.07)); u = unit(u if np.linalg.norm(u) > 1e-3 else np.cross(Tn[0], (1, 0, 0))); U = [u]
    for i in range(1, k): w = U[-1] - Tn[i] * np.dot(U[-1], Tn[i]); U.append(unit(w))
    U = np.array(U)
    if closed:  # remove the twist at the seam
        w = U[-1] - Tn[0] * np.dot(U[-1], Tn[0]); w = unit(w); a = math.atan2(np.dot(np.cross(w, U[0]), Tn[0]), np.dot(w, U[0])); W = np.cross(Tn, U); th = np.linspace(0, a, k); U = U * np.cos(th)[:, None] + W * np.sin(th)[:, None]
    W = np.cross(Tn, U); A = np.linspace(0, TAU, n, endpoint=False); C, Sn = np.cos(A), np.sin(A); rings = [(P[i], U[i], W[i], r[i]) for i in range(k)]
    if not closed and capr:
        pre = [(P[0] - Tn[0] * r[0] * math.sin(q), U[0], W[0], r[0] * math.cos(q)) for q in (1.15, 0.6)]; post = [(P[-1] + Tn[-1] * r[-1] * math.sin(q), U[-1], W[-1], r[-1] * math.cos(q)) for q in (0.6, 1.15)]; rings = pre + rings + post
    V = np.concatenate([p + rr * (C[:, None] * u + Sn[:, None] * w) for p, u, w, rr in rings]); q = len(rings); F = []; I = np.arange(n); J = (I + 1) % n
    for i in range(q if closed else q - 1): a, b = i * n, ((i + 1) % q) * n; F.append(np.c_[a + I, a + J, b + J]); F.append(np.c_[a + I, b + J, b + I])
    if not closed:
        c0, c1 = len(V), len(V) + 1; e0 = rings[0][0] - (Tn[0] * r[0] * .08 if capr else 0); e1 = rings[-1][0] + (Tn[-1] * r[-1] * .08 if capr else 0); V = np.r_[V, [e0, e1]]; F.append(np.c_[np.full(n, c0), J, I]); o = (q - 1) * n; F.append(np.c_[np.full(n, c1), o + I, o + J])
    return G(V, np.concatenate(F))
def round_path(P, rad, k=6):  # polyline with rounded corners
    P = [np.asarray(p, float) for p in P]; out = [P[0]]
    for i in range(1, len(P) - 1):
        a, b, c = P[i - 1], P[i], P[i + 1]; u, w = unit(a - b), unit(c - b); d = min(rad, np.linalg.norm(a - b) * .49, np.linalg.norm(c - b) * .49); s, e = b + u * d, b + w * d
        for q in np.linspace(0, 1, k): out.append((1 - q) ** 2 * s + 2 * q * (1 - q) * b + q * q * e)
    return np.array(out + [P[-1]])
def spring(R, r, turns, h, n=9, k=16):
    t = np.linspace(0, 1, int(turns * k) + 1); a = t * turns * TAU; e = np.clip(np.minimum(t, 1 - t) * turns, 0, 1); y = np.interp(t, [0, 1 / turns, 1 - 1 / turns, 1], [r, r + .35 * h / turns, h - r - .35 * h / turns, h - r]); return sweep(np.c_[R * np.cos(a), y, R * np.sin(a)], r, n)
def gearpoly(nt, r, dep, duty=.5):
    p = []
    for i in range(nt):
        a = TAU * i / nt; w = TAU / nt; p += [(a - w * .28, r - dep), (a - w * .16, r), (a + w * .16, r), (a + w * .28, r - dep)]
    return [(q * math.cos(a), q * math.sin(a)) for a, q in p]
def ring_poly(outer, r, d, b=0.0):  # extruded shape (centre hole looks dark): simple disc on top is added by caller
    return extrude(outer, d, b)
# ------------------------------------------------------------------ upload and draw
CL = math.cos(math.radians(32)); nid = lambda: None
def up(g, crease=32, closed=True, slot=-1):
    v = np.ascontiguousarray(g.v, "f4"); f = np.ascontiguousarray(g.f, "i4"); m = np.ascontiguousarray(g.m, "u1"); return L_.tn_mesh(slot, len(v), fp(v), len(f), fp(f), fp(m), ctypes.c_float(math.cos(math.radians(crease))), 1 if closed else 0)
class Dyn:  # a mesh that changes every frame, keeps its slot
    def __init__(s, crease=40, closed=True): s.id = -1; s.c = crease; s.cl = closed
    def set(s, g): s.id = up(g, s.c, s.cl, s.id); return s.id
class Scene:
    def __init__(s): s.I = []; s.on = 100000
    def add(s, mesh, M=None, obj=None, mat=-1, tint=(1, 1, 1), heat=0.0, flags=0, bias=0.0):
        if obj is None: s.on += 1; obj = s.on
        s.I.append((mesh, obj, flags, MI[mat] if isinstance(mat, str) else mat, (np.eye(4) if M is None else M)[:3].reshape(-1), (*tint, heat), bias)); return obj
    def arr(s):
        a = np.zeros(len(s.I), INST)
        for i, (me, o, fl, ma, M, t, b) in enumerate(s.I): a[i]["mesh"] = me; a[i]["obj"] = o; a[i]["flags"] = fl; a[i]["mat"] = ma; a[i]["M"] = M; a[i]["tint"] = t; a[i]["bias"] = b
        return a
W, H, SS = 0, 0, 2
def init(w=1080, h=1920, ss=2, sm=2048): global W, H, SS; W, H, SS = w, h, ss; L_.tn_init(w, h, ss, sm)
DEF = dict(L=(-.45, .80, .55), Lc=(1.06, 1.02, .93), sky=(.60, .66, .80), gnd=(.52, .44, .42), fogc=(.80, .90, .97), fog=(0, 0), ao=(.55, 1.0), s0=(.30, .62, .90), s1=(.80, .93, .98), lw=(3, 1), gap=.035, bright=1.0, sc=(0, 2.5, 0), sh=7.5, p1=None, p2=None, near=.15)
def draw(scn, eye, at, fov=34, roll=0.0, shift=(0, 0), depth=False, **kw):
    q = {**DEF, **kw}; p = np.zeros(1, PAR)[0]; eye = np.asarray(eye, float); F = unit(np.asarray(at, float) - eye); R = unit(np.cross(F, (0, 1, 0))); U = np.cross(R, F)
    if roll: c, s = math.cos(roll), math.sin(roll); R, U = R * c + U * s, U * c - R * s
    p["R"], p["U"], p["F"], p["E"] = R, U, F, eye; p["foc"] = H * SS / 2 / math.tan(math.radians(fov) / 2) ; p["cx"] = W * SS / 2 + shift[0] * SS; p["cy"] = H * SS / 2 + shift[1] * SS; p["near"] = q["near"]
    p["L"] = unit(q["L"]); p["Lc"], p["sky"], p["gnd"] = q["Lc"], q["sky"], q["gnd"]; p["sc"] = q["sc"]; p["sh"] = q["sh"]; p["fogc"] = q["fogc"]; p["fog0"], p["fog1"] = q["fog"]
    for n in ("p1", "p2"):
        if q[n]: p[n] = q[n][0]; p[n + "c"] = q[n][1]; p[n + "r"] = q[n][2]
    p["aor"], p["aos"] = q["ao"]; p["s0"], p["s1"] = q["s0"], q["s1"]; k = SS * W / 2160; p["lwo"], p["lwi"] = max(1, round(q["lw"][0] * k)), max(1, round(q["lw"][1] * k)); p["gap"] = q["gap"]; p["bright"] = q["bright"]
    a = scn.arr(); out = np.empty((H, W, 3), "u1"); P1 = np.array([p], PAR); n = L_.tn_frame(fp(P1), len(a), fp(a), fp(out)); draw.tris = n; draw.par = p
    return out
def project(p):  # world point -> pixel x,y,depth of the last picture
    q = draw.par; d = np.asarray(p, float) - q["E"]; z = float(np.dot(q["F"], d)); return (float(q["cx"] + q["foc"] * np.dot(q["R"], d) / z) / SS, float(q["cy"] - q["foc"] * np.dot(q["U"], d) / z) / SS, z)
