import sys; sys.path.insert(0, "/home/claude/kb/snd2"); sys.path.insert(0, "/home/claude/kb/ear"); from nat import src, SR, R; from ear import *
def best(name, cls, dur, rate=1.0, step=.12, n=2):
    """the window of a long recording that sounds most like the wanted thing"""
    x = src(name); D = len(x) / SR; C = [NM.index(c) for c in ([cls] if isinstance(cls, str) else cls)]; r = []; a = 0.0
    while a + dur <= D + 1e-6:
        y = R(name, a + 1e-4, a + dur, rate); s = scores(y).max(0); r.append((float(sum(s[i] for i in C)), round(a, 2), [(NM[i], round(float(s[i]), 2)) for i in np.argsort(-s)[:3]])); a += step
    r.sort(reverse=True); return r[:n]
