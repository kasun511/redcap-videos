# audio.py : effects, music and the final mix for the tunnel film
import sys, json, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/ww3"); from snd import *; import snd
sys.path.insert(0, "/home/claude/kb/tbm"); TL = json.load(open("/home/claude/kb/tbm/timeline.json")); WD = TL["words"]; DUR = TL["dur"]; SR = 48000; rng = np.random.default_rng(3)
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
def shovel(): t = T_(.32); return norm(bp(NZ(.32), 900, 5200) * np.exp(-t * 15) + .8 * np.sin(2 * PI * (130 + 60 * np.exp(-t * 40)) * t) * np.exp(-t * 22), .7)
def stone(f=300): t = T_(.42); return norm(np.sin(2 * PI * (88 + 70 * np.exp(-t * 45)) * t) * np.exp(-t * 15) + .5 * np.sin(2 * PI * f * t) * np.exp(-t * 38) + .4 * np.sin(2 * PI * f * 2.63 * t) * np.exp(-t * 55) + .55 * bp(NZ(.42), 600, 5000) * np.exp(-t * 42), .85)
def plop(f=170): t = T_(.22); return norm(np.sin(2 * PI * (f + 240 * np.exp(-t * 34)) * t) * np.exp(-t * 20) + .45 * lp(NZ(.22), 1100) * np.exp(-t * 28), .6)
def trumpet(d=.85): t = T_(d); u = t / d; f = np.interp(u, [0, .12, .45, .75, 1], [300, 560, 700, 640, 420]) * (1 + .02 * np.sin(2 * PI * 23 * t)); ph = np.cumsum(f) / SR; x = 2 * (ph % 1) - 1; return norm((bp(x, 500, 1700) + .6 * bp(x, 1900, 4200) + .15 * bp(NZ(d), 900, 4000)) * env(len(t), .05, .2), .6)
def gloop(d=.9, r=9):
    x = np.zeros(int(d * SR) + 9000); at = np.arange(0, max(.1, d - .15), 1 / r); at = at + rng.uniform(0, .04, len(at))
    for a in at: p = plop(rng.uniform(110, 260)); i = int(a * SR); p = p[:len(x) - i]; x[i:i + len(p)] += p * rng.uniform(.4, 1)
    z = lp(rng.standard_normal(len(x)), 700); return norm(x + .22 * z * env(len(x), .05, .2), .6)
def servo(d=.32, a=210, b=330): t = T_(d); f = a + (b - a) * np.sin(PI * t / d); ph = np.cumsum(f) / SR; return norm(bp(np.sign(np.sin(2 * PI * ph)) + .5 * np.sin(4 * PI * ph), 200, 2600) * env(len(t), .03, .08), .4)
def clack(): x = np.zeros(int(.34 * SR)); s = stone(520)[:int(.12 * SR)] * np.linspace(1, 0, int(.12 * SR)); x[:len(s)] += s; k = int(.13 * SR); x[k:k + len(s)] += .8 * s; return norm(x, .5)
Q = []; put = lambda x, at, g=1.0: Q.append((max(0, at), x, g)); import re
SC = {}
for fn, nm in (("sc1", "SC0"), ("sc2", "SC2"), ("sc3", "SC3")): exec(re.search(r"^%s = .*$" % nm, open("/home/claude/kb/tbm/%s.py" % fn).read(), re.M).group(0)); SC.update(globals()[nm])
S_ = lambda f, d: f(d) if f.__code__.co_argcount else f()
# 0 the funeral of a giant
put(hit(.9), .0, .85); put(gloop(1.5, 8), .02, .42); put(water_rush(1.2), .05, .16); put(vroom(1.2, 24, 34), .62, .20); put(creak(.7), .30, .14); put(tolling(294, 1.6), SC["0b"] + .06, .42); put(squelch(), SC["0b"] + .42, .20)
# 1 through the wall, trains, water, one way only
put(crackle(.24), SC["1a"], .50); b = SC["1a"] + .20; put(bangfx(1.2), b, .95); put(crashw(1.0), b + .04, .60); put(whir(.55, 80, 120), b + .22, .16)
a = SC["1b"]; put(whoosh(.4), a - .06, .30); put(clack(), a + .16, .30); put(horn(.4, 233), a + .22, .16); b = w(1, "water") - .10; put(water_rush(.75), b, .42); put(plop(120), b + .04, .45); put(gloop(.5, 9), b + .2, .20)
a = w(1, "only") + .02; put(S_(creak, .4), SC["1c"] + .05, .20); put(clunk(.4), a, .80); put(clang(880, .35), a + .02, .24); put(buzz_no(), a + .14, .22); put(ding(988), w(1, "forward") + .02, .26)
for q in (0, .62): put(shovel(), w(1, "dig", 2) + .10 + q, .55); put(gravel(), w(1, "dig", 2) + .32 + q, .22)
# 2
for n in range(3): z = SC["2a"] + .60 * n; put(shovel(), z + .06, .46); put(gravel(), z + .42, .24)
c = w(2, "falls") - .06; put(crackle(.5), SC["2b"] + .10, .34); put(S_(creak, .5), SC["2b"] + .15, .24); put(bangfx(1.1), c, .85); put(crashw(1.0), c + .05, .55); put(gravel(), c + .45, .22); put(goatfx(455, .75), c + .66, .40)
# 3
k = w(3, "steel") + .02; put(whoosh(.38), k - .36, .30); put(clang(290, .9, 1.7), k, .55); put(clunk(.4), k, .55); [put(clang(610, .22), k + .34 + .165 * i, .26) for i in range(3)]
a = SC["3b"]; [put(crunch(.20), a + .08 + .23 * i, .34) for i in range(6)]; put(bubbles_fx(.9), a + .3, .20)
a = SC["3c"]; [put(pop_(), a + .10 + .075 * i, .30) for i in range(4)]; put(water_rush(.9), a + .36, .34); put(S_(creak, .8), a + .5, .26); put(gloop(.7, 8), a + 1.02, .26); put(boing(), w(3, "eats") + .08, .20)
# 4
a = SC["4a"]; put(plop(150), a + .08, .34); put(plop(120), a + .34, .36); k = w(4, "comes"); put(S_(suck, .35), k - .16, .22); put(squelch(), k, .40); put(gloop(1.1, 8), k + .05, .42); put(slide(.7), k + .1, .12)
k = w(4, "close") + .06; put(whoosh(.42), k - .40, .34); put(clang(235, 1.2, 2.1), k, .75); put(bangfx(.8), k, .60); put(goatfx(520, .5), k + .22, .26); put(gravel(), k + .1, .22)
a = SC["4c"]; put(whir(1.2, 64, 96), a + .06, .16); [put(clank(), a + .22 + .36 * i, .16) for i in range(4)]; put(ting(1319, .9), w(4, "big") + .02, .34)
# 5
a = SC["5a"]; put(scrape(.8), a + .05, .30); put(gloop(.7, 7), a + .12, .22)
a = SC["5b"]; put(clang(400, .6), a + .22, .44); put(crunch(1.2), a + .26, .34); [put(crackle(.35), a + .4 + .42 * i, .30) for i in range(3)]
k = w(5, "cut") - .02; put(whir(.45, 300, 380), SC["5c"] + .05, .14); put(clang(1050, .5), k, .52); put(boing(), k + .04, .26); [put(clang(1500 - 90 * i, .10), k + .16 + .13 * i, .12) for i in range(3)]
T4 = [w(5, "presses") - .10, w(5, "weight") - .02, w(5, "four") - .06, w(5, "elephants") + .04]
for i, q in enumerate(T4): put(bangfx(.55), q, .52); put(S_(squeak, .2), q + .06, .12)
put(trumpet(.85), T4[3] + .18, .46)
p = w(5, "pops") + .12; put(crackle(.7), SC["5e"] + .05, .44); put(S_(creak, .5), SC["5e"] + .2, .22); put(pop_(), p, .55); put(bangfx(.8), p, .62); put(crashw(.8), p + .05, .42); [put(stone(700 + 90 * i)[:9000], p + .35 + .14 * i, .16) for i in range(4)]
# 6
k = w(6, "pushes"); put(rumble(.8), SC["6a"] + .12, .30); put(hit(.7), k, .55); put(spray_fx(.7), k + .12, .30); put(squelch(), k + .14, .34); put(gloop(.6, 9), k + .3, .26)
k = w(6, "giant"); put(whoosh(.32), k - .30, .28); put(clunk(.5), k, .85); put(clang(200, .9, 1.9), k, .46); put(gloop(1.0, 8), w(6, "keeps") + .02, .46); put(S_(suck, .3), w(6, "mouth"), .18)
a = SC["6c"]; put(whoosh(.3), a + .06, .28); put(S_(creak, .8), a + .35, .28); k = w(6, "just"); put(S_(creak, .5), k + .2, .20); put(ting(1319, .8), w(6, "hard") + .04, .28)
# 7
a = SC["7a"]; put(whir(1.3, 84, 92), a + .08, .16); [put(S_(squeak, .2), a + .20 + .37 * i, .13) for i in range(4)]; [put(plop(130 + 25 * (i % 3)), a + 1.16 + .16 * i, .34) for i in range(5)]
k = w(7, "fast"); put(rumble(1.1), k + .10, .46); put(S_(creak, .8), k + .28, .30); put(horn(.55, 208), k + .72, .20); put(goatfx(470, .7), w(7, "sinks") + .02, .34); put(gravel(), k + .2, .20)
k = w(7, "slow"); put(riser(170, 420, .8), k + .10, .24); put(S_(creak, .8), k + .2, .30); put(crackle(.6), k + .25, .24); put(boing(), w(7, "goes") + .10, .30); put(goatfx(560, .6), w(7, "up") - .06, .30)
# 8
a = SC["8a"]; [put(S_(squeak, .2), a + .12 + .37 * i, .22) for i in range(4)]; put(S_(creak, .8), a + .9, .20); put(snore(.6), a + .30, .14)
k = w(8, "hold"); [put(plop(200), SC["8b"] + .15 + .27 * i, .14) for i in range(2)]; put(squelch(), k, .48); put(gloop(.45, 10), k + .10, .30); put(thud(), k + .46, .34)
a = SC["8c"]; T0 = [.36 + .30 * i for i in range(5)]; [(put(whoosh(.2), a + q - .15, .14), put(stone(280 + 26 * i), a + q, .60)) for i, q in enumerate(T0)]
a = SC["8d"]
for n in range(3): z = a + .53 * n; put(servo(.30, 190 + 20 * n, 300 + 30 * n), z + .01, .20); put(hiss(.12), z + .30, .12); put(stone(300 + 30 * n), z + .435, .54)
k = w(8, "ring") + .05; put(servo(.28, 240, 420), k - .32, .20); put(stone(420), k, .80); put(clunk(.45), k, .60); put(ding(1568), k + .03, .34)
# 9
a = SC["9a"]; put(hiss(.6), a + .10, .30); [put(clang(520 + 22 * i, .10), a + .12 + .075 * i + .22, .15) for i in range(14)]; k = w(9, "push"); put(rumble(.9), k, .40); put(S_(creak, .9), k + .05, .30)
k, k1 = w(9, "takes") - .10, w(9, "step") + .10; put(rumble(.8), k, .55); put(crunch(.7), k + .05, .30); put(whir(.7, 70, 110), k, .20); put(stampfx(), k1, .50); put(clunk(.4), k1, .50)
for n in (1, 2): b_ = w(9, "build", n); [put(stone(300 + 30 * i)[:9600], b_ + .15 + .07 * i, .28) for i in range(5)]; p_ = w(9, "push", n + 1); put(hiss(.4), p_ - .04, .26); put(rumble(.5), p_, .46); put(stampfx(), p_ + .40, .36)
# 10
a = SC["10a"]; put(whoosh(.5), a + .12, .20); put(chirp(), a + .72, .24); put(ting(1568, .8), w(10, "bigger") + .02, .26)
k = w(10, "cement") - .12; put(squelch(), k, .40); put(gloop(1.3, 9), k + .02, .46); put(S_(squeak, .2), k + .12, .22); [put(plop(420), k + .22 + .105 * i, .13) for i in range(12)]
# 11
a = SC["11a"]; put(whine(), a + .02, .10) if not whine.__code__.co_argcount else None; put(pop_(), a + .54, .42); put(S_(squeak, .2), a + .80, .20); put(S_(squeak, .2), a + 1.05, .16)
k = w(11, "laser"); put(zap(), k - .10, .36); put(ding(1760), k + .11, .36)
# 12
a = SC["12a"]; [put(squelch(), a + .12 + .34 * i, .15) for i in range(3)]; fin = a + 1.143; put(bike_bell(), fin, .30); put(party(), fin + .10, .24); put(crowd(.55), fin + .02, .18)
a = SC["12b"]; put(chirp(), a + .06, .26); put(cricket(.3), a + .30, .30); put(chirp(), a + .74, .26); put(cricket(.3), a + 1.08, .30); [put(clock_t(), a + .05 + .125 * i, .16) for i in range(12)]
a = SC["12c"]; put(fizz(.6), a, .28); put(whoosh(.2), a + .08, .16); put(fizz(.25), a + .47, .30); a = SC["12d"]; put(S_(creak, .25), a + .12, .26); put(pop_(), a + .36, .26); k = w(12, "board") - .06 + .14; put(clunk(.45), k, .80); put(flushfx(.75), k + .10, .40)
# 13
a = SC["13a"]; put(rev_whoosh(.5), a + .02, .34); put(drip(700), a + .70, .24); put(drip(620), a + .92, .18)
k = w(13, "seven") - .05; put(whoosh(.35), k - .34, .24); put(clunk(.4), k, .62); put(ting(1568, .9), k + .05, .34)
k = w(13, "six") - .12; [put(thud(), SC["13c"] + .10 + .24 * i, .18) for i in range(4)]; put(clang(250, .8, 1.5), k, .62); put(clunk(.4), k, .60); put(buzz_no(), k + .28, .26)
k = w(13, "locked") + .02; put(thud(), SC["13d"] + .16, .44); put(fall_whistle(.28), k - .30, .18); put(clang(330, .9, 1.4), k, .50); put(click(), k + .22, 1.0); put(clunk(.4), k + .23, .75); [put(clang(1200 + 100 * i, .1), k + .36 + .07 * i, .12) for i in range(4)]
# 14
a = SC["14a"]; [put(S_(squeak, .2), a + .14 + .33 * i, .17) for i in range(5)]; put(rumble(1.2), a + .1, .16); put(goatfx(440, .6), a + .30, .30); put(clang(700, .15), a + .85, .14)
a = SC["14b"]; put(gloop(1.3, 8), a + .02, .48); put(water_rush(1.0), a + .05, .16); put(pop_(), a + 1.10, .20); put(pop_(), a + 1.24, .20); k = w(14, "left") + .42; put(click(), k, 1.0); put(clunk(.25), k, .34); put(powerdown(.6), k + .02, .30)
# 15
a = SC["15a"]; put(ding(1319), a + .02, .26); put(ding(1047), a + .26, .22); [put(clack(), a + .42 + .62 * i, .24) for i in range(4)]; put(whir(1.5, 150, 165), a + .1, .08)
a = SC["15c"]; put(whoosh(.45), a - .02, .22); k = w(15, "right") - .10; put(pop_(), k + .02, .55); put(pop_(), k + .10, .50); put(click(), k + .56, .40); put(click(), k + .68, .34); put(heartb(), k + .95, .40)
z = DUR - 1.02; put(S_(squeak, .2), z - .06, .20); put(whir(.6, 140, 420), z, .26); put(whoosh(.45), z + .06, .26); put(ting(2093, .75), DUR - .64, .62); put(click(), DUR - .66, .40)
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
    A1 = ["Am", "E", "Am", "G"]; B1 = ["C", "G", "Am", "E"]; band(0, SC["1a"] - .1, 112, ["Am", "Am"], lead=False, gn=.9); band(SC["1a"] + .28, SC["2b"] - .05, 120, ["C", "G", "C", "G", "Am", "G"]); band(SC["3a"], SC["4a"] - .05, 120, B1); band(SC["4a"], w(4, "close") - .05, 132, ["Am", "E"], gn=.9); band(w(4, "close") + .12, w(5, "cut") - .05, 120, B1); band(SC["5d"], w(5, "pops") - .05, 104, ["Am", "E", "Am", "E"], gn=.95); band(SC["6a"], w(6, "giant") - .05, 104, ["Am", "Dm"], lead=False); band(w(6, "giant") + .1, SC["8a"] - .05, 120, ["C", "G", "Am", "E", "Am", "G"]); band(SC["8a"], w(8, "hold") - .05, 96, ["Am", "E"], old=True); band(SC["8c"], SC["9a"] - .1, 126, ["C", "G", "C", "G"], gn=1.05); band(SC["9a"], SC["10a"] - .1, 126, ["Am", "F", "C", "G"], gn=1.05); band(SC["10a"], SC["11a"] - .05, 112, ["F", "C", "G"]); band(SC["11b"], SC["12a"] - .05, 120, ["Am", "E"], lead=False); band(SC["12a"], SC["12b"] - .05, 84, ["C", "G"], old=True); band(SC["12b"], SC["13a"] - .3, 126, ["C", "F", "G"]); band(SC["13b"], w(13, "six") - .15, 120, ["C", "G"]); band(SC["14a"], SC["14c"] - .05, 100, ["Am", "Dm", "E"], gn=.95); band(SC["15a"], SC["15c"] - .05, 126, ["C", "G", "Am"]); band(SC["15c"] + .1, DUR, 112, ["Am", "E", "Am"], lead=False, gn=1.0)
    n = int(1.1 * SR); ir = np.random.default_rng(2).standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6)[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); wet = np.stack([fftconvolve(Wt[:, c] + .2 * D[:, c], ir[:, c])[:N] for c in (0, 1)], 1); M = D + Wt + wet * .30; M = sosfilt(butter(2, 7000, fs=SR, output="sos"), sosfilt(butter(2, 45, "high", fs=SR, output="sos"), M, axis=0), axis=0); return M
def main(out):
    import pyloudnorm as pl; m = pl.Meter(SR); vo = sf.read("/home/claude/kb/tbm/vo.wav")[0]; vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo *= 10 ** ((-16 - m.integrated_loudness(vo)) / 20); x = fxtrack(); db = lambda q: 20 * np.log10(np.sqrt(np.mean(q ** 2)) + 1e-9)
    # line by line 13 to 17 dB under the voice, the bangs may come closer
    L = sorted({d["line"] for d in WD}); G = np.ones(N); rep = []; soft = {0: 13.0, 2: 12.5, 5: 12.5, 14: 15.5}
    for i in L:
        ts = [d["t"] for d in WD if d["line"] == i]; a = int(max(0, ts[0] - .1) * SR); b = int(min(DUR, (min([d["t"] for d in WD if d["line"] == i + 1] or [DUR - 1.2]) - .05)) * SR); f = db(x[a:b]); gap = db(vo[a:b]) - f; lo = soft.get(i, 13.0); k = 10 ** ((gap - lo) / 20) if gap < lo else min(2.0, 10 ** ((gap - 16.5) / 20)) if gap > 16.5 else 1.0; G[a:b] = k; rep.append((i, round(gap, 1), round(gap - 20 * np.log10(k), 1)))
    G[int((DUR - 1.2) * SR):] = .40; ea = np.sqrt(np.convolve(vo ** 2, np.ones(4800) / 4800, "same")); act = np.clip(ea / .02, 0, 1); act = np.convolve(act, np.ones(3600) / 3600, "same"); G = G * act + np.minimum(1.0, G * 1.9) * (1 - act); G[int((DUR - 1.2) * SR):] = .40   # in the pauses a bang may be a bang
    n = int(.08 * SR); x = x * np.convolve(G, np.ones(n) / n, "same"); e = np.sqrt(np.convolve(vo ** 2, np.ones(2400) / 2400, "same")); x *= 1 - .35 * np.clip(e / .08, 0, 1); x = np.tanh(x / .75) * .75
    mu = score(); mu *= 10 ** ((-32.5 - m.integrated_loudness(mu)) / 20); d = 1 - .45 * np.clip(np.convolve(e, np.ones(9600) / 9600, "same") / .05, 0, 1); mu = mu * d[:, None]; y = np.stack([vo + x, vo + x], 1) + mu; f = int(.01 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]; sf.write("/tmp/mmix.wav", y, SR); sf.write("/tmp/mfx.wav", x, SR); sf.write("/tmp/mvo.wav", vo, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/mmix.wav", "-af", "alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.82:level=disabled", "-ar", "48000", out], check=True); z = sf.read(out)[0]; print("loudness", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "fx", round(m.integrated_loudness(x), 1), "voice", round(m.integrated_loudness(vo), 1), "music", round(m.integrated_loudness(mu), 1)); print(rep)
if __name__ == "__main__": main("/home/claude/kb/tbm/mix.wav")
