import sys; sys.path.insert(0, "/home/claude/kb/ear"); sys.path.insert(0, "/home/claude/kb/snd2"); sys.path.insert(0, "/home/claude/kb/tbm"); import nat, numpy as np
LOG = []; put0 = nat.Track.put; R0 = nat.R; last = [None]
def R(name, a=0.0, b=None, rate=1.0, **k): last[0] = f"{name}@{a:.2f} x{rate:.2f}"; return R0(name, a, b, rate, **k)
def put(s, x, at, g=1.0, pan=0.0, room=0.0, hit=False):
    if last[0]: LOG.append((last[0], x, at, g, pan, room, hit)); last[0] = None
    return put0(s, x, at, g, pan, room, hit)
nat.R = R; nat.Track.put = put; import audio3; from ear import *; from audio3 import SC, DUR; K = sorted(SC, key=lambda k: SC[k])
def ren(ev, a, b):
    t = nat.Track(b - a + 3)
    for n, x, at, g, pan, room, hit in ev: put0(t, x, at - a + 2, g, pan, room, hit)
    return t.out(.9).mean(1)[int(2 * 48000):int((2 + b - a) * 48000)]
for k in sys.argv[1].split(","):
    i = K.index(k); a = SC[k]; b = SC[K[i + 1]] if i + 1 < len(K) else DUR; ev = [e for e in LOG if e[2] < b and e[2] + len(e[1]) / 48000 > a - .05 and e[2] > a - 2]
    print("==", k, "all:", tags(ren(ev, a, b), 48000, 5))
    for j, e in enumerate(ev): print(f"   {e[0]:34s} at {e[2] - a:5.2f} g {e[3]:.2f} alone:", ", ".join(f"{n} {v}" for n, v in tags(ren([e], a, b), 48000, 3)), " | without:", ", ".join(f"{n} {v}" for n, v in tags(ren(ev[:j] + ev[j + 1:], a, b), 48000, 3)))
