# sC.py: the pyramid grows. Every stone comes up the ramp, crosses the open course and stops in its own slot.
from man import *
FPS = 30; N0 = 30; SL = .25; V = 26.; LAY = [5, 4]; LN = 1.02; SPC = 3.25 * C; GAP = SPC / V      # stones keep two lengths apart on the way
def top(n): return (N0 - n) * H                 # height of the ground under a course with n x n stones
def edge(n): return n * C / 2
def slots(n): return [((i - (n - 1) / 2) * C, (j - (n - 1) / 2) * C) for i in range(n) for j in range(n)]
BR = .2
def plan():
    """list of (layer n, slot, lane, time of arrival)"""
    out = []; t = .15; info = []
    for n in LAY:
        L = {1: [], -1: []}
        for x, y in slots(n): L[1 if y > .01 or (abs(y) <= .01) else -1].append((x, y))
        m = 0; t0 = t
        for ln, q in L.items():
            nx = edge(n) - C / 2; q.sort(key=lambda p: (p[0] > nx - .01, p[0] if p[0] < nx - .01 else 0, -abs(p[1])))
            for k, p in enumerate(q):               # stone k passes the ramp top at a fixed rhythm; the rest is its own way to the slot
                P = route(n, p, ln)[1:]; way = sum((b - a).length for a, b in zip(P, P[1:])); ta = t0 + .35 + (k + (.5 if ln < 0 else 0)) * GAP + way / V + BR / 2; out.append((n, p, ln, ta)); m = max(m, ta)
        info.append((n, t0, m)); t = m + .16
    return out, info
def route(n, p, ln):
    """polyline: ramp foot -> ramp top -> along the near edge -> inwards to the slot"""
    e = edge(n); y0 = ln * min(LN * C, abs(p[1])); nx = e - C / 2; P = [Vector((e + 40, y0, 0)), Vector((nx + 0, y0, 0))]
    if abs(p[1] - y0) > .02: P.append(Vector((nx, p[1], 0)))
    if abs(p[0] - nx) > .02: P.append(Vector((p[0], p[1], 0)))
    return P
def at(P, back):                                # point at distance `back` before the end
    for a, b in zip(P[-2::-1], P[:0:-1]):
        l = (b - a).length
        if back <= l: return b + (a - b) * (back / l)
        back -= l
    return P[0] + (P[0] - P[1]).normalized() * back
def dist(tl):                                   # distance left when tl seconds remain: constant speed, soft stop
    v = V; b = BR
    return 0 if tl <= 0 else v * tl * tl / (2 * b) if tl < b else v * b / 2 + v * (tl - b)
def level(t, info):                             # which course is open (smooth change while the ramp is raised)
    k = 0.
    for i, (n, a, m) in enumerate(info[1:]): k += ease((t - info[i][2] - .02) / .3)
    return k
def state(t, pl, info):
    r = []; kk = level(t, info)
    for i, (n, p, ln, ta) in enumerate(pl):
        d = dist(ta - t); P = route(n, p, ln); q = at(P, d); e = edge(n); z = top(n); past = q.x - (e - C / 2); tilt = 0
        if past > C / 2: tilt = math.atan(SL) * ease((past - C / 2) / C); z = top(n) - max(0, past - C) * SL     # flat over the step of the course below, then down the ramp
        w = max(0, LAY.index(n) - kk) * (past > 0); q.x += w * C / 2; z -= w * H          # a stone on the ramp rides up with it while the ramp is raised
        r.append((q.x, q.y, z, tilt, d))
    return r
def build(f0, f1):
    reset(); st = stone(); S = [rock(f"b{i}", C - .012, C - .012, H - .006, i, st, cuts=5) for i in range(7)]; r = random.Random(2); pl, info = plan(); print("end", info[-1])
    for n in range(N0, LAY[0], -1):
        for x, y in slots(n):
            if max(abs(x), abs(y)) > edge(n) - 1.6 * C or n == LAY[0] + 1: obj("s", S[r.randrange(7)], (x, y, top(n)), r.choice([0, math.pi / 2, math.pi]))
    mv = [obj("m", S[r.randrange(7)], rot=0) for _ in pl]; me = bpy.data.meshes.new("ramp"); nx, ny = 260, 34; vs = []   # ramp: long earth bank that is raised course by course
    for i in range(nx):
        d = i * .5
        for j in range(ny):
            y = (j / (ny - 1) - .5) * 60; a = abs(y); w = 2.5; zz = -max(0, a - w) * 1.25; k = min(1, max(0, (a - w) / 1.5)); vs.append((d, y + 0, -d * SL + zz + noise.noise(Vector((d * .5, y * .6, 0))) * (.03 + .55 * k) + noise.noise(Vector((d * 2, y * 2, 3))) * .12 * k - .02))
    me.from_pydata(vs, [], [(i * ny + j, i * ny + j + ny, i * ny + j + ny + 1, i * ny + j + 1) for i in range(nx - 1) for j in range(ny - 1)]); me.materials.append(sand("bank")); me.shade_smooth(); rp = obj("ramp", me)
    c = cam(36)
    for f in range(f0, f1 + 1):
        t = f / FPS; k = level(t, info); rp.location = (edge(LAY[0]) - k * C / 2 + C / 2, 0, top(LAY[0]) + k * H); rp.keyframe_insert("location", frame=f)
        for o, (x, y, z, tl, d) in zip(mv, state(t, pl, info)): o.location = (x, y, z) if d < 60 else (x, y, -50); o.rotation_euler = (0, tl, 0); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
        a = math.radians(-58 + 5.5 * t); R = 17.5; look(c, (R * math.cos(a), R * math.sin(a), top(LAY[0]) + 7.2 + .15 * t), (1.6, 0, top(LAY[0]) - 1.1 + .25 * t), f)
    desert(0); far_pyramid(-460, 760, -2, 230, 146, .3); far_pyramid(-150, 900, -2, 215, 136, .3); sun_sky(33, -20)
def check():
    pl, info = plan(); bad = 0; import itertools
    for f in range(0, int((info[-1][2] + .3) * 60)):
        s = [q for q in state(f / 60, pl, info)]; act = [(i, q) for i, q in enumerate(s) if q[4] < 25]; mov = [a for a in act if a[1][4] > 0]
        for i, q in mov:
            for j, w in act:
                if i != j and abs(q[0] - w[0]) < C - .03 and abs(q[1] - w[1]) < C - .03 and abs(q[2] + math.tan(q[3]) * C / 2 - w[2] - math.tan(w[3]) * C / 2) < H - .04: bad += 1; bad < 6 and print("touch", round(f / 60, 2), [round(v, 2) for v in q], [round(v, 2) for v in w])
    e = state(99, pl, info); print("stones", len(pl), "overlaps while moving", bad, "| worst distance from slot (m):", max(max(abs(q[0] - p[1][0]), abs(q[1] - p[1][1]), abs(q[2] - top(p[0]))) for q, p in zip(e, pl)), "ends", info[-1][2])
if __name__ == "__main__": check()
