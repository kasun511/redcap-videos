"""nat.py : real recorded sounds and a small band of real recorded instruments (all CC0). Nothing here is made by code.
   R("esc:4-125825-B", 2.2, 4.4, rate=.9)  -> a cut of a recording, levelled so its loudest 0.12 s is -20 dBFS
   sources: esc = ESC-50 field recordings (only the CC0 clips) | k = Kenney foley | rb = rubberduck foley packs | bb = Ben Burnes foley | og, fs = OpenGameArt and Freesound CC0 | mc = CC0 foley mix"""
import os, glob, subprocess, functools, json, numpy as np
from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
SR = 48000; Q = "/home/claude/snd_src/"; N2 = Q + "npm/x_nice2dev_assets-audio/package/files/"; GS = Q + "npm/xgame-sound-effects/package/public/sounds/"; USED = {}
def find(name):
    k, n = name.split(":", 1)
    P = dict(esc=[Q + f"esc/wav/{n}-*.wav"], k=[N2 + f"sfx/{n}.mp3"], og=[GS + f"opengameart/{n}.mp3"], fs=[GS + f"freesound/{n}.mp3"], mc=[Q + f"npm/xmedia-cut-workbench-sounds-sfx/package/audio/{n}*.wav"], rb=[Q + f"cc0/*/{n}.ogg", Q + f"cc0/*/bfh1_{n}.ogg", Q + f"cc0/*/sfx100v2_{n}.ogg"], bb=[Q + f"cc0/bb*/{n}.wav", Q + f"cc0/Micro*/{n}.wav"], x=[Q + f"extra/{n}.*"], i=[N2 + f"instruments/{n}.mp3"], d=[N2 + f"drums/{n}.mp3"])[k]
    for p in P:
        g = sorted(glob.glob(p))
        if g: return g[0]
    raise FileNotFoundError(name)
@functools.lru_cache(None)
def src(name):
    f = find(name); USED[name] = f; return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
def speed(x, r):  # play it slower or faster, like a tape: deeper or higher, still the same recording
    if abs(r - 1) < 1e-3: return x
    return resample_poly(np.pad(x, (0, 200)), 200, int(round(200 * r)))
def filt(x, hp=0, lp=0):
    if hp: x = sosfilt(butter(2, hp, "high", fs=SR, output="sos"), x)
    if lp: x = sosfilt(butter(2, lp, fs=SR, output="sos"), x)
    return x
def env120(x): n = int(.12 * SR); y = np.pad(x, (0, max(0, n - len(x)))); c = np.cumsum(np.r_[0, y ** 2]); return np.sqrt(np.maximum(1e-12, (c[n:] - c[:-n]) / n))
import pyloudnorm as _pl
_M = _pl.Meter(SR)
def kw(x):  # hear it like an ear does (the weighting of LUFS)
    for f in _M._filters.values(): x = f.apply_filter(x)
    return x
def R(name, a=0.0, b=None, rate=1.0, hp=0, lp=0, fi=.003, fo=.03, lev=-20.0, trim=True):
    x = src(name); x = x[int(a * SR):(int(b * SR) if b else None)].copy()
    if trim and a == 0 and len(x):  # start on the sound itself
        t = np.abs(x) > np.abs(x).max() * .03; i = max(0, int(np.argmax(t)) - int(.004 * SR)); x = x[i:]
    x = filt(speed(x, rate), hp, lp); n = min(len(x) // 2, int(fi * SR)); m = min(len(x) // 2, int(fo * SR))
    if n: x[:n] *= np.linspace(0, 1, n)
    if m: x[-m:] *= np.linspace(1, 0, m) ** 1.5
    return x * 10 ** (lev / 20) / env120(kw(x)).max()                                            # g = 1 is equally loud for every recording
def hit_at(x): n = int(.02 * SR); e = np.convolve(x ** 2, np.ones(n) / n, "same"); return max(0, int(np.argmax(e > e.max() * .5)) / SR - .004)      # where the bang inside a recording is
class Track:
    def __init__(s, dur): s.N = int(dur * SR); s.d = np.zeros((s.N + SR * 4, 2)); s.w = np.zeros((s.N + SR * 4, 2)); s.log = []
    def put(s, x, at, g=1.0, pan=0.0, room=0.0, hit=False):
        if hit: at -= hit_at(x)
        i = int(round(at * SR))
        if i < 0: x = x[-i:]; i = 0
        x = x[:len(s.d) - i]; l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414; y = np.stack([x * l, x * r], 1) * g; s.d[i:i + len(x)] += y
        if room: s.w[i:i + len(x)] += y * room
        s.log.append((round(at, 2), g))
    def out(s, size=.9):
        rng = np.random.default_rng(4); n = int(size * SR); ir = rng.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.2 / size)[:, None]; ir[:int(.012 * SR)] *= 0; ir = np.stack([filt(ir[:, c], 180, 5200) for c in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); w = np.stack([fftconvolve(s.w[:, c], ir[:, c])[:len(s.d)] for c in (0, 1)], 1); return (s.d + w)[:s.N]
# ------------------------------------------------------------------ the band
@functools.lru_cache(None)
def zones(inst): return sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(N2 + f"instruments/{inst}/*.mp3"))
@functools.lru_cache(4096)
def tone(inst, m):
    z = min(zones(inst), key=lambda q: abs(q - m)); x = src(f"i:{inst}/{z}"); return speed(x, 2 ** ((m - z) / 12)) * .5 / (env120(x[:SR]).max() + 1e-9) * .28
def note(inst, m, d, rel=.09):
    x = tone(inst, m); n = min(len(x), int((d + rel) * SR)); x = x[:n].copy(); r = min(n, int(rel * SR)); x[-r:] *= np.linspace(1, 0, r) ** 1.6; return x
@functools.lru_cache(None)
def drum(k): x = src("d:" + k); return x * .28 / (env120(x).max() + 1e-9)
CH = {"Am": (57, 60, 64), "E": (56, 59, 64), "G": (55, 59, 62), "C": (55, 60, 64), "F": (57, 60, 65), "Dm": (57, 62, 65), "D": (57, 62, 66), "Em": (55, 59, 64), "A": (57, 61, 64), "Bb": (58, 62, 65), "Gm": (55, 58, 62)}
RT = {"Am": 33, "E": 28, "G": 31, "C": 36, "F": 29, "Dm": 38, "D": 38, "Em": 28, "A": 33, "Bb": 34, "Gm": 31}
MEL = {  # own little tune: (beat, length, note) per bar, by chord
 "Am": [[(0, .5, 69), (.5, .5, 72), (1, .5, 76), (1.5, .5, 74), (2, .8, 76), (3, .5, 72)], [(0, .5, 72), (.5, .5, 76), (1, .8, 81), (2, .5, 76), (2.5, .5, 74), (3, .5, 72)], [(.5, .5, 76), (1, .5, 77), (1.5, .5, 76), (2, .5, 72), (3, .8, 69)]],
 "E": [[(0, .5, 71), (.5, .5, 74), (1, .5, 76), (2, .5, 71), (2.5, .5, 68), (3, .8, 71)], [(0, .8, 68), (1, .5, 71), (1.5, .5, 72), (2, .5, 74), (3, .5, 76)]],
 "C": [[(0, .5, 72), (.5, .5, 76), (1, .8, 79), (2, .5, 76), (2.5, .5, 79), (3, .5, 76)], [(0, .5, 79), (1, .5, 76), (1.5, .5, 74), (2, .8, 72), (3, .5, 76)]],
 "G": [[(0, .5, 74), (.5, .5, 71), (1, .8, 74), (2, .5, 79), (2.5, .5, 77), (3, .5, 74)], [(0, .5, 71), (1, .5, 74), (1.5, .5, 76), (2, .5, 74), (3, .5, 67)]],
 "F": [[(0, .5, 72), (.5, .5, 77), (1, .8, 81), (2, .5, 77), (3, .5, 72)], [(0, .8, 69), (1, .5, 72), (2, .5, 77), (2.5, .5, 76), (3, .5, 74)]],
 "Dm": [[(0, .5, 74), (.5, .5, 77), (1, .5, 81), (2, .8, 77), (3, .5, 74)], [(0, .8, 69), (1, .5, 74), (2, .5, 77), (3, .5, 76)]]}
class Band:
    def __init__(s, dur, seed=7): s.t = Track(dur); s.r = np.random.default_rng(seed)
    def n(s, inst, m, at, d, v=1.0, pan=0.0, room=.18, rel=.09): s.t.put(note(inst, m, d, rel), max(0, at + s.r.normal(0, .006)), v * s.r.uniform(.86, 1.1), pan, room)
    def dr(s, k, at, v=1.0, pan=0.0, room=.12): s.t.put(drum(k), max(0, at + s.r.normal(0, .005)), v * s.r.uniform(.82, 1.12), pan, room)
    def play(s, t0, t1, bpm, prog, lead=("clarinet", "pizzicato-strings"), gn=1.0, perc=True, swing=.10, half=False):
        """bass on 1 and 3, guitar on 2 and 4, shaker and wood, a tune that changes hands every two bars"""
        b = 60 / bpm; bar = 0; t = t0; use = {}
        while t < t1 - b * .6:
            c = prog[bar % len(prog)]; ok = lambda q: t + q * b < t1 - .04; sw = lambda q: q + (swing if (q * 2) % 2 == 1 else 0); rt = RT[c]
            for q, m, v in ((0, rt, .95), (2, rt + (7 if rt < 34 else -5), .80)) + (((3.5, rt + 12 if rt < 32 else rt + 2, .45),) if bar % 2 else ()):
                if ok(q): s.n("upright-bass", m, t + sw(q) * b, .62 * b, v * gn, -.08, .10)
            for q in (1, 3):
                if ok(q) and not half:
                    for i, m in enumerate(CH[c]): s.n("nylon-guitar", m, t + q * b + i * .011, .26 * b, (.40 if q == 1 else .46) * gn, .22, .14, .07)
            if perc:
                for q in np.arange(0, 4, .5):
                    if ok(q): s.dr("percussion/82", t + sw(q) * b, (.13 if q % 1 else .20) * gn, .35)
                for q, k, v in ((0, "percussion/35", .42), (2, "percussion/35", .30), (1, "percussion/38", .16), (3, "percussion/38", .20), (3.5, "percussion/76", .16)):
                    if ok(q) and (k != "percussion/76" or bar % 2): s.dr(k, t + sw(q) * b, v * gn, -.2 if "76" in k else 0)
            if lead:
                inst = lead[(bar // 2) % len(lead)]; L = MEL[c]; use[c] = use.get(c, -1) + 1
                for q, d, m in L[use[c] % len(L)]:
                    if ok(q): s.n(inst, m - (12 if inst in ("tenor-sax", "cello", "trombone") else 0), t + sw(q) * b, d * b * .8, (.40 if inst == "clarinet" else .52) * gn, -.25 if inst == "clarinet" else .28, .30)
            t += 4 * b; bar += 1
    def seq(s, inst, t0, L, v=1.0, pan=0.0, room=.3, rel=.12): [s.n(inst, m, t0 + a, d, v * (g[0] if g else 1), pan, room, rel) for a, d, m, *g in L]
