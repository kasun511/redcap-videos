# audio.py : effects, music and the final mix for the engine film
import sys, json, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/ww3"); from snd import *; import snd
sys.path.insert(0, "/home/claude/kb/motor"); TL = json.load(open("/home/claude/kb/motor/timeline.json")); WD = TL["words"]; DUR = TL["dur"]; SR = 48000; rng = np.random.default_rng(3)
nw = lambda s: "".join(c for c in s.lower() if c.isalnum())
def w(line, key, n=1):
    k = 0
    for d in WD:
        if d["line"] == line and nw(d["w"]).startswith(key):
            k += 1
            if k == n: return d["t"]
    raise KeyError((line, key))
PI = np.pi
def clang(f=620, d=.55, br=1.0): t = T_(d); return norm(sum(np.sin(2 * PI * f * h * t + h) * np.exp(-t * (7 + 5 * h) / br) * a for h, a in ((1, 1), (1.51, .7), (2.27, .55), (2.93, .4), (4.1, .3), (5.43, .2))) + .5 * bp(NZ(d), 1500, 7000) * np.exp(-t * 70), .8)
def clunk(d=.4): t = T_(d); return norm(np.sin(2 * PI * (95 + 60 * np.exp(-t * 40)) * t) * np.exp(-t * 14) + .45 * np.sin(2 * PI * 410 * t) * np.exp(-t * 26) + .4 * bp(NZ(d), 700, 4500) * np.exp(-t * 55), .85)
def putt(d=.26, f=78): t = T_(d); return norm(np.sin(2 * PI * (f + 70 * np.exp(-t * 45)) * t) * np.exp(-t * 17) + .8 * lp(NZ(d), 900) * np.exp(-t * 26), .85)
def bangfx(d=1.5): t = T_(d); return norm(np.sin(2 * PI * (42 + 90 * np.exp(-t * 13)) * t) * np.exp(-t * 3.6) + .9 * lp(NZ(d), 1700) * np.exp(-t * 6.5) + .45 * bp(NZ(d), 900, 5200) * np.exp(-t * 19), .95)
def vroom(d=1.3, r0=26, r1=62, load=1.0):
    t = T_(d); u = t / d; f = r0 + (r1 - r0) * (1 - (1 - u) ** 2); ph = np.cumsum(f) / SR; x = sum(np.sin(2 * PI * ph * h + .7 * h * h) * a for h, a in ((1, 1), (2, .8), (3, .6), (4, .5), (6, .3), (8, .18))); x *= .75 + .25 * np.sin(2 * PI * ph * .5); return norm((np.tanh(1.6 * x) + .25 * lp(NZ(d), 1400) * (.5 + .5 * np.sin(2 * PI * ph))) * env(len(t), .05, .22), .7)
def goatfx(f0=455, d=.85): t = T_(d); f = f0 * (1 + .055 * np.sign(np.sin(2 * PI * 8.5 * t)) * np.clip(t * 6, 0, 1)) * (1 - .10 * t / d); ph = np.cumsum(f) / SR; x = 2 * (ph % 1) - 1; return norm((bp(x, 650, 1500) + .7 * bp(x, 2100, 3300)) * (.65 + .35 * np.sin(2 * PI * 8.5 * t)) * env(len(t), .04, .16), .6)
def ratchet(n=8, dt=.055, dt1=None, f=1500):
    dt1 = dt1 or dt; ts = np.cumsum(np.linspace(dt, dt1, n)); x = np.zeros(int((ts[-1] + .1) * SR)); t = T_(.05)
    for a in ts: s = (np.sin(2 * PI * f * t) * np.exp(-t * 150) + .6 * bp(NZ(.05), 1500, 8000) * np.exp(-t * 200)) * rng.uniform(.7, 1); i = int(a * SR); x[i:i + len(s)] += s
    return norm(x, .5)
def crashw(d=1.2):
    x = lp(NZ(d), 1500) * np.exp(-T_(d) * 6) * .9 + np.sin(2 * PI * (60 + 60 * np.exp(-T_(d) * 20)) * T_(d)) * np.exp(-T_(d) * 6)
    for a in np.sort(rng.uniform(0, .55, 16)): i = int(a * SR); q = rng.uniform(.05, .14); t = T_(q); s = (np.sin(2 * PI * rng.uniform(240, 900) * t) * np.exp(-t * 45) + bp(NZ(q), 700, 5000) * np.exp(-t * 60)) * rng.uniform(.3, .8); x[i:i + len(s)] += s[:len(x) - i]
    return norm(x, .9)
def riser(f0, f1, d): t = T_(d); f = np.geomspace(f0, f1, len(t)); return norm(np.sin(2 * PI * np.cumsum(f * (1 + .02 * np.sin(2 * PI * 9 * t))) / SR) * env(len(t), .03, .08), .35)
def starter(d=.9): t = T_(d); f = 210 + 60 * np.sin(2 * PI * 5.5 * t); ph = np.cumsum(f) / SR; return norm(bp(np.sign(np.sin(2 * PI * ph)) + .5 * np.sin(4 * PI * ph), 180, 2400) * (.6 + .4 * np.sin(2 * PI * 5.5 * t)) * env(len(t), .02, .1), .45)
def grind(d=.45): t = T_(d); return norm(bp(NZ(d), 1800, 5200) * (.5 + .5 * np.sin(2 * PI * 37 * t)) * env(len(t), .05, .15) + .3 * np.sin(2 * PI * 2350 * t) * env(len(t), .08, .2), .4)
def drip(f=900): t = T_(.12); return norm(np.sin(2 * PI * (f + 900 * t / .12) * t) * np.exp(-t * 32), .4)
def ting(f=1568, d=.9): t = T_(d); return norm(np.sin(2 * PI * f * t) * np.exp(-t * 5) + .4 * np.sin(2 * PI * f * 2.01 * t) * np.exp(-t * 9), .4)
Q = []; put = lambda x, at, g=1.0: Q.append((max(0, at), x, g)); import re
SC = {}; exec(re.search(r"^SC0 = .*$", open("/home/claude/kb/motor/sc1.py").read(), re.M).group(0).replace("w(2, \"bang\")", "w(2, 'bang')")); SC.update(SC0); exec(re.search(r"^SC2 = .*$", open("/home/claude/kb/motor/sc2.py").read(), re.M).group(0)); SC.update(SC2)
# --- hook: every half turn one bang
def bangs(th, a, b):  # times when th(t) passes a multiple of pi
    t = np.arange(a, b, 1 / 600); x = np.array([th(q) for q in t]) / PI; k = np.floor(x); return t[1:][k[1:] > k[:-1]]
hk = lambda t: 11.5 * t + 9 * max(0, t - 2.6) ** 1.6 + .55
for i, a in enumerate(bangs(hk, 0, SC["1"])): put(putt(.24, 70 + 8 * (i % 3)), a, .55 if a < 2.6 else .42)
put(vroom(1.5, 30, 38), 0, .30); put(vroom(1.75, 40, 95), 2.6, .34)
# 1
a = w(1, "engine") - .02; put(clang(430, .7, 1.4), a, .60); put(clang(470, .4), a + .17, .26); put(clang(500, .3), a + .28, .13); put(ding(), w(1, "one") - .05, .30)
# 2
put(water_rush(.62), SC["2a"] + .05, .34); put(whoosh(.5), w(2, "air") - .18, .30); put(clang(520, .5, 1.2), w(2, "a", 2) + .05, .42); put(crackle(.75), w(2, "spark"), .55); b = w(2, "bang"); put(bangfx(1.7), b + .02, 1.25); put(riser(320, 1900, .7), b + .30, .22); put(crashw(.7), b + .30, .30)
put(chirp(), SC["2c"] + .45, .30); put(ting(1976, .8), SC["2c"] + 1.14, .40); [put(clink(), SC["2d"] + q, .20) for q in (.25, .62)]; put(pop_(), w(2, "back") + .02, .45); put(boing(), w(2, "back") + .05, .22)
# 3
put(whoosh(.45), w(3, "lid") - .36, .30); put(clang(430, .6, 1.3), w(3, "lid") + .05, .50); put(tear(.3), w(3, "lid") + .16, .28); put(scrape(.3) if snd.scrape.__code__.co_argcount else scrape(), w(3, "inside") - .08, .30); put(squeak(), w(3, "slide") - .02, .22); k = w(3, "piston"); put(pop_(), k - .05, .40); put(ting(1319, .9), k, .34)
b = w(3, "bang") + .10; put(bangfx(1.1), b, .80); put(clunk(), b + .30, .85); put(clang(300, .6), b + .31, .40); [put(clang(700, .22), w(3, "stays") + .175 + .349 * i, .28) for i in range(3)]
# 4
put(clunk(.5), SC["4a"] + .42, .75); put(thud(), SC["4a"] + .60, .35); put(rumble(.8) if snd.rumble.__code__.co_argcount else rumble(), w(4, "they") + .1, .22); k = w(4, "bent"); put(whoosh(.45), k - .42, .28); put(clang(380, .6), k, .50); put(clang(560, .4), k + .29, .34)
put(bike_bell(), SC["4c"] + .06, .34); [put(ratchet(5, .06), SC["4c"] + q, .22) for q in (.35, .85)]; put(ting(1319, .9), w(4, "crankshaft") + .02, .34); put(whir(.8, 120, 170), SC["4d"], .12)
# 5
b = w(5, "bang"); put(bangfx(1.3), b + .02, 1.0); put(ratchet(11, .05, .17, 900), b + .22, .30); put(creak(.5) if snd.creak.__code__.co_argcount else creak(), w(5, "again") - .05, .26); [put(squeak(), SC["5b"] + q, .24) for q in (.25, .85)]
# 6
put(rumble(1.3) if snd.rumble.__code__.co_argcount else rumble(), SC["6a"] + .05, .34); [put(thud(), SC["6a"] + .15 + .36 * i, .24) for i in range(4)]; put(creak(.7) if snd.creak.__code__.co_argcount else creak(), SC["6b"] + .15, .34); h = w(6, "harder") - .06; put(whir(.6, 160, 520), h + .02, .24); put(riser(500, 1500, .42), h + .30, .20); put(crunch(.7), h + .98, .30); put(clang(350, .5), h + 1.0, .28)
put(bangfx(.9), SC["6c"] + .10, .50); put(whir(.9, 200, 320), SC["6c"] + .3, .14); put(ting(1319, .9), w(6, "flywheel") + .02, .34); p = w(6, "forget") + .17; put(pop_(), p, .45); put(clang(240, .7), p + .42, .22); b = w(6, "bang"); put(bangfx(1.0), b + .02, .85); s = w(6, "silence"); put(cricket(.5), s + .42, .34); put(cricket(.5), s + .92, .30); put(rustle_(.7) if snd.rustle_.__code__.co_argcount else rustle_(), s + .55, .16)
# 7
put(hiss(.8), w(7, "full") - .05, .24); [put(whoosh(.22), SC["7a"] + .55 + .37 * i, .12) for i in range(3)]; [(put(tear(.18), w(7, k) - .12, .34), put(clang(620 + 90 * i, .3), w(7, k) + .30, .20)) for i, k in enumerate(("two", "doors"))]; put(clunk(), w(7, "roof") + .01, .75); put(clang(310, .6), w(7, "roof") + .02, .40)
put(suck(.8) if snd.suck.__code__.co_argcount else suck(), SC["7c"] + .12, .40); [put(drip(800 + 120 * i), w(7, "petrol") + .02 + .12 * i, .30) for i in range(4)]; put(gust(.9) if snd.gust.__code__.co_argcount else gust(), SC["7d"] + .05, .36); [put(clang(880 if i % 2 else 760, .12), SC["7e"] + .175 + .349 * i, .20) for i in range(3)]; put(ting(1319, .9), w(7, "valves") + .02, .34)
# 8, 9
[put(squeak(), SC["8a"] + .1 + .28 * i, .20) for i in range(3)]; put(clunk(), SC["8b"] + .18, .55); put(ratchet(16, .045), SC["8b"] + .3, .26); [put(clang(700 if i % 2 else 820, .12), w(8, "bar") + .15 + .30 * i, .18) for i in range(5)]
t9 = lambda t: (13 * (t - SC["9a"]) + .2) / 4; [put(putt(.34, 62), a, .70) for a in bangs(t9, SC["9a"], SC["9b"])]; put(putt(.3, 62), SC["9a"] + .03, .5)
put(suck(.5) if snd.suck.__code__.co_argcount else suck(), w(9, "in") - .02, .46); put(riser(240, 620, .55), w(9, "squeeze") + .02, .22); put(bangfx(.8), w(9, "bang"), 1.0); put(gust(.55) if snd.gust.__code__.co_argcount else hiss(.5), w(9, "out") - .02, .42)
t9c = lambda t: (13 * (t - SC["9c"]) + .2) / 4; [put(putt(.36, 60), a, .62) for a in bangs(t9c, SC["9c"], SC["10a"])]; ju = w(9, "jumps") - .34; [(put(clunk(.45), ju + .62 * i, .50), put(boing(), ju + .62 * i + .04, .12)) for i in range(1, 4)]; put(goatfx(450, .8), ju + .42, .46); put(goatfx(520, .95), w(9, "goat") + .30, .62)
# 10
f = w(10, "build"); [(put(clang(420 + 60 * i, .5, 1.2), f + .02 + .20 * i, .46), put(clunk(.3), f + .02 + .20 * i, .36)) for i in range(4)]; put(clang(760, .5), f + .95, .34); run = w(10, "turns") - .35; r4 = lambda t: 9.5 * max(0, t - run) ** 1.15; [put(putt(.2, 84 + 6 * (i % 4)), a, .36) for i, a in enumerate(bangs(r4, run, SC["10b"]))]; r5 = lambda t: 9.5 * (t - SC["10b"]) + 11; [put(putt(.2, 84 + 6 * (i % 4)), a, .30) for i, a in enumerate(bangs(r5, SC["10b"], SC["11a"]))]; put(vroom(1.6, 30, 32), SC["10b"], .16)
# 11
put(roar(1.4), SC["11a"] + .5, .24) if snd.roar.__code__.co_argcount else None; put(crackle(1.8), w(11, "two") - .2, .55); [put(drip(520 + 60 * (i % 3)), w(11, "melts") + .1 + .23 * i, .26) for i in range(6)]; put(water_rush(1.2), w(11, "water") - .28, .42); put(hiss(1.3), w(11, "water") + .10, .36); a = w(11, "around"); put(clunk(), a + .0, .50); put(clang(330, .5), a + .01, .26); put(whir(.7, 180, 260), a + .15, .14)
# 12
st = w(12, "weld") + .55; [put(grind(.42), SC["12a"] + .1 + .52 * i, .30 + .04 * i) for i in range(4)]; put(clunk(), st, .75); put(powerdown(.9), st + .02, .30); put(water_rush(.9), SC["12b"] + .05, .22); put(squelch(), w(12, "oil") - .02, .26); put(whir(.8, 150, 220), w(12, "oil") + .1, .14)
# 13
[put(stampfx(), SC["13a"] + .175 + .349 * i, .34) for i in range(2)]; put(cricket(.5), SC["13a"] + 1.0, .26); [put(ratchet(6, .075, None, 700), SC["13b"] + .1 + .58 * i, .30) for i in range(3)]; [put(creak(.3) if snd.creak.__code__.co_argcount else creak(), SC["13b"] + .3 + .9 * i, .14) for i in range(2)]; ki = w(13, "engine") - .10; put(bangfx(1.0), ki, .75); [put(whoosh(.3), ki + .15 + .405 * i, .30) for i in range(4)]; put(boing(), ki + .1, .30); put(boing(), w(13, "you", 2) + .3, .30)
# 14
put(whoosh(.5), SC["14a"] + .25, .28); put(clunk(), SC["14a"] + .81, .55); put(clang(520, .4), SC["14a"] + .82, .28); put(starter(.8), SC["14a"] + .95, .40); k = w(14, "key"); put(click(), k - .05, .9); put(clang(1500, .12), k - .03, .26); put(starter(.45), k + .08, .40); [put(clang(380 + 42 * i, .32), SC["14c"] + .33 + .062 * i, .24) for i in range(9)]; put(clunk(.5), SC["14c"] + .93, .75); put(ting(1568, 1.2), SC["14c"] + .97, .36); put(vroom(1.0, 32, 58), SC["14c"] + .95, .34)
# 15
z = SC["15a"]; put(vroom(1.25, 48, 105), z - .02, .42); put(crashw(1.3), z + .26, .95); put(bangfx(.8), z + .27, .45); put(screech(.7) if snd.screech.__code__.co_argcount else screech(), SC["15b"] - .02, .26); put(vroom(1.7, 95, 60), SC["15b"], .36); put(bangfx(.9), SC["15b"] + .82, .80); [put(clang(300 + 70 * i, .4), SC["15b"] + .90 + .11 * i, .26) for i in range(5)]; e_ = lambda t: .55 + 11.5 * (t - DUR); [put(putt(.24, 74), a, .55) for a in bangs(e_, SC["15b"] + .85, DUR)]
N = int(DUR * SR)
def fxtrack():
    x = np.zeros(N + SR * 4)
    for at, s, gn in Q:
        i = int(at * SR); s = np.asarray(s, float)[:len(x) - i]; n = min(240, len(s)); s = s.copy(); s[-n:] *= np.linspace(1, 0, n); x[i:i + len(s)] += s * gn
    return x[:N]
# ------------------------------------------------------------------ music: small funny band, very quiet
src = open("/home/claude/kb/ww3/music.py").read(); a, b_ = src.index("NOTE = "), src.index("A = lambda c:"); from scipy.signal import fftconvolve, butter, sosfilt
def score():
    g = dict(np=np, SR=SR, N=N, D=np.zeros((N, 2), np.float32), Wt=np.zeros((N, 2), np.float32), rng=np.random.default_rng(5)); exec(src[a:b_], g); add, pluck, bass, keys, shak, tones, D, Wt, tom, hz = (g[k] for k in ("add", "pluck", "bass", "keys", "shak", "tones", "D", "Wt", "tom", "hz"))
    def band(t0, t1, bpm, prog, lead=True, gn=1.0, old=False):
        b = 60 / bpm; t = t0; k = 0; mel = [0, 2, 1, 2, 0, 1, 2, 1]
        while t < t1 - b * .5:
            T = tones(prog[(k // 4) % len(prog)], 3); q = k % 4
            if q % 2 == 0: add(D, bass(T[0] / 2 if q == 0 else T[2] / 4, .4), t, .55 * gn)
            else: [add(D, pluck(f * 2, .22), t, .17 * gn, p) for f, p in zip(T, (-.4, 0, .4))]
            add(D, shak(), t + b * .5, .5 * gn, .3)
            if lead and (k % 16) < 12:
                f = T[mel[k % 8]] * 4; add(Wt, (keys(f, .9) if not old else keys(f * 1.004, .7) + .8 * keys(f * .996, .7)), t + (0 if k % 3 else b * .5), .15 * gn, .25 * (-1) ** k)
                if old: add(Wt, keys(T[mel[(k + 3) % 8]] * 4, .5), t + b * .5, .11 * gn, -.2)
            t += b; k += 1
    P1 = ["C", "Am", "F", "G"]; band(.0, w(2, "bang") - .15, 126, P1); band(SC["3a"], w(6, "bang") - .05, 126, ["C", "F", "C", "G", "Am", "F", "G", "G"]); band(SC["7a"] + .1, SC["9c"] - .1, 126, ["Am", "F", "C", "G"]); band(SC["9c"], SC["10a"], 152, ["Am", "E", "Am", "E"], gn=1.05); band(SC["10a"] + .1, SC["11b"], 126, ["C", "F", "G", "C"]); band(SC["11b"], SC["11c"], 104, ["Am", "E"], gn=.8); band(SC["11c"], st - .1, 126, ["F", "G", "C", "C"]); band(SC["12b"], SC["13a"], 126, ["F", "G"]); band(SC["13b"], ki - .05, 138, ["C", "G"], old=True, gn=1.0); band(SC["14a"], SC["15a"], 126, ["F", "F", "G", "G", "C", "C"], gn=1.1); band(SC["15a"] + .5, DUR, 152, ["C", "G", "C"], gn=1.1)
    n = int(1.1 * SR); ir = np.random.default_rng(2).standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6)[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); wet = np.stack([fftconvolve(Wt[:, c] + .2 * D[:, c], ir[:, c])[:N] for c in (0, 1)], 1); M = D + Wt + wet * .30; M = sosfilt(butter(2, 7000, fs=SR, output="sos"), sosfilt(butter(2, 45, "high", fs=SR, output="sos"), M, axis=0), axis=0); return M
def main(out):
    import pyloudnorm as pl; m = pl.Meter(SR); vo = sf.read("/home/claude/kb/motor/vo.wav")[0]; vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo *= 10 ** ((-16 - m.integrated_loudness(vo)) / 20); x = fxtrack(); db = lambda q: 20 * np.log10(np.sqrt(np.mean(q ** 2)) + 1e-9)
    # line by line 13 to 17 dB under the voice, the bangs may come closer
    L = sorted({d["line"] for d in WD}); G = np.ones(N); rep = []; soft = {2: 10.5, 5: 11.0, 15: 11.0, 9: 11.5, 0: 13.5}
    for i in L:
        ts = [d["t"] for d in WD if d["line"] == i]; a = int(max(0, ts[0] - .1) * SR); b = int(min(DUR, (min([d["t"] for d in WD if d["line"] == i + 1] or [DUR - 1.2]) - .05)) * SR); f = db(x[a:b]); gap = db(vo[a:b]) - f; lo = soft.get(i, 13.0); k = 10 ** ((gap - lo) / 20) if gap < lo else min(2.0, 10 ** ((gap - 16.5) / 20)) if gap > 16.5 else 1.0; G[a:b] = k; rep.append((i, round(gap, 1), round(gap - 20 * np.log10(k), 1)))
    G[int((DUR - 1.2) * SR):] = .40; ea = np.sqrt(np.convolve(vo ** 2, np.ones(4800) / 4800, "same")); act = np.clip(ea / .02, 0, 1); act = np.convolve(act, np.ones(3600) / 3600, "same"); G = G * act + np.minimum(1.0, G * 1.9) * (1 - act); G[int((DUR - 1.2) * SR):] = .40   # in the pauses a bang may be a bang
    n = int(.08 * SR); x = x * np.convolve(G, np.ones(n) / n, "same"); e = np.sqrt(np.convolve(vo ** 2, np.ones(2400) / 2400, "same")); x *= 1 - .35 * np.clip(e / .08, 0, 1); x = np.tanh(x / .75) * .75
    mu = score(); mu *= 10 ** ((-32.5 - m.integrated_loudness(mu)) / 20); d = 1 - .45 * np.clip(np.convolve(e, np.ones(9600) / 9600, "same") / .05, 0, 1); mu = mu * d[:, None]; y = np.stack([vo + x, vo + x], 1) + mu; f = int(.01 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]; sf.write("/tmp/mmix.wav", y, SR); sf.write("/tmp/mfx.wav", x, SR); sf.write("/tmp/mvo.wav", vo, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/mmix.wav", "-af", "alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.82:level=disabled", "-ar", "48000", out], check=True); z = sf.read(out)[0]; print("loudness", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "fx", round(m.integrated_loudness(x), 1), "voice", round(m.integrated_loudness(vo), 1), "music", round(m.integrated_loudness(mu), 1)); print(rep)
if __name__ == "__main__": main("/home/claude/kb/motor/mix.wav")
