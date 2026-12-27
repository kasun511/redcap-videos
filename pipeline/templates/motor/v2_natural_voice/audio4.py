# audio4.py : the engine film with real recorded sounds, a real band and an untouched natural voice.   python3 audio4.py [out.wav]
import sys, json, re, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat
HERE = "/home/claude/kb/mot2/"; sys.path.insert(0, HERE); from warp import new, WDN as WD, DURN as DUR, DURO; WO = json.load(open(HERE + "timeline_old.json"))["words"]; nw = lambda s: "".join(c for c in s.lower() if c.isalnum()); PI = np.pi
def ww(W, line, key, n):
    k = 0
    for d in W:
        if d["line"] == line and nw(d["w"]).startswith(nw(key)):
            k += 1
            if k == n: return d["t"]
    raise KeyError((line, key, n))
w = lambda line, key, n=1: ww(WO, line, key, n)                                               # word times of the first film: the pictures hang on them
v = lambda line, key, n=1: ww(WD, line, key, n)                                               # word times of the new voice
SCO = {}
for fn, nm in (("sc1", "SC0"), ("sc2", "SC2")): exec(re.search(r"^%s = .*$" % nm, open(HERE + "%s.py" % fn).read(), re.M).group(0)); SCO.update(globals()[nm])
S = SCO; SC = {k: new(t) for k, t in S.items()}; T = Track(DUR)
def P(name, at, g=1.0, a=0.0, b=None, rate=1.0, pan=0.0, room=0.0, hit=False, **k): T.put(R(name, a, b, rate, **k), at, g, pan, room, hit)

Z = dict(boom=("esc:2-117616-A", .48, 1.9), fw=("rb:fw_05", 0, None), fw3=("rb:fw_03", 0, None), cannon=("rb:cannon_02", 0, None), bang=("rb:bang_01", 0, None), bang4=("rb:bang_04", 0, None), bang6=("rb:bang_06", 0, None), thump=("rb:bang_09", 0, None),
    idle=("esc:5-243783-A", .12, 4.9), idle2=("esc:5-243773-A", .1, 4.9), knock=("esc:3-154758-A", .1, 4.9), rat3=("bb:Ratchet Muted 3", 0, .7), rat2=("bb:Ratchet Muted 2", 0, None), knob=("rb:metal_07", 0, None), knob2=("rb:metal_06", 0, None), brush=("bb:Big Metal Brush 3", 0, .9), one=("esc:1-32373-B", .1, 4.9), rev=("esc:3-141240-A", 3.55, 5.0), carstart=("og:car_start-1", 0, 2.6), moto=("esc:3-119455-A", .2, 4.8), skid=("fs:tire_skid-4", 2.1, 4.6), road=("esc:1-116765-A", .6, 3.4), driller=("og:drill-1", 0, .7), machine=("rb:machine_05", 0, None),
    clang=("rb:metal_05", 0, None), gate=("rb:metal_12", 0, None), slamm=("rb:metal_slam_01", 0, None), sheet=("rb:metal_sheet_03", 0, None), sheet2=("rb:metal_sheet_02", 0, None), pan=("rb:dishes_01", 0, None), pan4=("rb:dishes_04", 0, None), tool=("rb:tools_05", 0, None), tool2=("rb:tools_02", 0, None), tool9=("rb:tools_09", 0, None), falls=("rb:metal_falling_04", 0, None), falls3=("rb:metal_falling_03", 0, None), falls5=("rb:metal_falling_05", 0, None),
    thud=("rb:slam_04", 0, None), slam=("rb:slam_03", 0, None), door=("rb:door_03", 0, None), thunk2=("rb:wood_slam_04", 0, None), thunk3=("rb:door_close_03", 0, None), plate=("k:impact/plate-heavy-5", 0, None), wood=("rb:wood_breaking_01", 0, None), smash=("rb:door_close_02", 0, None), glass=("rb:glass_falling_04", 0, None), crack=("rb:wood_cracking_03", 0, None),
    ratchet=("bb:Ratchet Muted 5", 0, .6), ratchet2=("bb:Pipe Wrench 6", 0, .7), ratchet4=("bb:Ratchet Muted 4", 0, 1.3), gears=("esc:3-103401-C", .3, 1.8), chain=("rb:chain_01", 0, None), bike=("og:bicycle_bell-1", 0, .75), click=("k:doors/metal-click", 0, None), lock=("og:unlock-3", 0, None), lighter=("fs:lighter-3", 0, None), saw=("rb:saw", 0, 1.0), file_=("og:sawing-1", 0, 1.0),
    pour=("esc:3-145719-A", 1.6, 3.6), pour2=("og:pour-1", 0, None), gush=("og:ocean_wave-3", .8, 2.1), splash=("og:splash-3", 0, 1.3), drip=("esc:3-142349-A", .84, 1.34), bubble=("rb:bubble_02", 0, None), bubbles=("rb:loop_bubbles_1", .2, 1.9), fry=("fs:frying_sizzle-1", 6.12, 7.6), squish=("rb:slime_01", 0, None), air=("rb:air_01", .12, .9), puff=("rb:air_01", .12, .5), fire=("esc:1-17808-A", .4, 2.6),
    wind=("bb:Classic Swish 2", 0, None), whistle=("bb:Quick High", 0, .62), boing=("bb:Bounce Up and Down", 2.52, 3.22), pop=("og:pop-2", 0, None), pop1=("og:pop-1", 0, None), creak=("esc:2-91912-A", 3.36, 4.26), creak2=("esc:3-103401-A", 3.36, 4.16), squeak=("esc:1-51805-E", 1.56, 2.26), rolling=("rb:rolling", 0, None), roll2=("bb:Chair Roll 2", .4, 2.2), starter=("rb:machine_05", 0, None), cricket=("esc:1-59102-A", 2.16, 2.70), cricket2=("esc:3-162786-A", 1.44, 1.94), thrush=("esc:2-122616-A", 3.36, 3.81), breath=("og:breath-1", 0, None), gasp=("esc:1-30709-B", 3.36, 3.86), steps=("esc:1-155858-F", .24, 1.64), step=("k:footsteps/boots-4", 0, None), clock=("esc:1-48413-A", .2, 1.6), clap=("og:applause-1", 3.48, 4.38), goat=("x:goat_kinoton", 2.07, 2.92), breakr=("rb:breaking_01", 0, None))
SKIP = {q for q in os.environ.get('SKIP', '').split(',') if q}
def X(k, to, g=1.0, rate=1.0, pan=0.0, room=0.0, hit=False, a=None, b=None, abs_=False, **q):    # to = time in the first film, because the pictures live there
    at = to if abs_ else new(to); n, p, r = Z[k]
    if any(e.split('@')[0] == k and abs(float(e.split('@')[1]) - at) < .15 for e in SKIP): return
    P(n, at, g, a=p if a is None else a, b=r if b is None else b, rate=rate, pan=pan, room=room, hit=hit, **q)
def run(k, a, b, g, rate=1.0, fi=.05, fo=.12, **q): L = new(b) - new(a); p = Z[k][1]; X(k, a, g, rate, b=min(Z[k][2] or 9, p + L * rate), fi=fi, fo=fo, **q)    # a running engine from a to b
def BANG(to, g=1.0, r=1.0): X("fw", to, .95 * g, .8 * r, hit=True, room=.12); X("boom", to - .01, .80 * g, .8 * r, fo=.5); X("bang", to, .40 * g, .8 * r, hit=True)
def bangs(th, a, b): t = np.arange(a, b, 1 / 600); x = np.array([th(q) for q in t]) / PI; k = np.floor(x); return t[1:][k[1:] > k[:-1]]
# 0 the hook: a car that drives on explosions
hk = lambda t: 11.5 * t + 9 * max(0, t - 2.6) ** 1.6 + .55; BN = ("bang4", "thump", "bang6", "thump")
X("fw", .04, .75, .75, hit=True); X("boom", .02, .5, .9, fo=.5)
for i, a in enumerate(bangs(hk, 0, S["1"] - .1)):
    if a < 2.6 or i % 2 == 0: X(BN[i % 4], a, .46 if a < 2.6 else .26, (.62, .70, .66, .74)[i % 4], (-.2, .2)[i % 2], hit=True, b=.32, fo=.12)
X("carstart", 0, .34, 1.0, fi=.01, fo=.3, b=1.5); run("idle", .9, 2.75, .34, 1.0, fi=.4, fo=.2); X("rev", 2.65, .60, 1.0, fi=.12, fo=.25)
# 1 a pot on the table
a = w(1, "engine") - .02; X("gate", a + .10, .50, .9, hit=True); X("thunk2", a + .10, .40, .8, hit=True); X("pan", a + .27, .30); X("knob2", w(1, "one") + .30, .22)
# 2 petrol, air, a spark
X("pour", S["2a"] + .05, .46, 1.1, fi=.08, fo=.15, b=2.3); X("wind", w(2, "air") - .18, .42); X("pan4", w(2, "a", 2) + .05, .55, .8); X("lighter", w(2, "spark") + .02, .62); X("lighter", w(2, "spark") + .34, .5, 1.05); b = w(2, "bang"); BANG(b + .02, 1.35); X("smash", b + .10, .55, .8); X("whistle", b + .42, .26, .9, .2, fo=.2); X("glass", b + .45, .28, .9)
X("thrush", S["2c"] + .42, .30, pan=.4); X("falls5", S["2c"] + 1.10, .24, 1.0, .4); X("falls", S["2d"] + .20, .20); X("falls5", S["2d"] + .55, .16); X("pop1", w(2, "back") + .04, .34); X("puff", w(2, "back") + .30, .22, .8, fo=.2)
# 3 the lid goes inside: a piston
k = w(3, "lid"); X("wind", k - .36, .30); X("gate", k + .05, .62, .85, hit=True); X("saw", k + .20, .26, 1.1, b=.4, fo=.1); X("file_", w(3, "inside") - .08, .22, b=.35, fo=.1); X("creak2", w(3, "slide") - .02, .24, 1.1, fo=.15); X("plate", w(3, "piston") - .02, .30, 1.0, hit=True)
b = w(3, "bang") + .10; BANG(b, .85); X("thud", b + .31, .95, .7, hit=True); X("clang", b + .31, .42, .7, hit=True); [X("knob2", w(3, "stays") + .175 + .349 * i, .28, .9 + .06 * i, hit=True) for i in range(3)]
# 4 the wheel, the bent bar, the pedal
X("thunk3", S["4a"] + .42, .80, .62, hit=True); X("thump", S["4a"] + .42, .30, .7, hit=True); X("rolling", w(4, "they") + .1, .42, .9, fo=.2); k = w(4, "bent"); X("wind", k - .42, .28); X("slamm", k, .60, .9, hit=True); X("clang", k + .29, .32, 1.15, hit=True)
X("bike", S["4c"] + .06, .34); [X("ratchet", S["4c"] + q, .26, 1.05, b=.4, fo=.1) for q in (.35, .85)]; X("rat3", S["4d"] + .1, .20)
# 5 half a turn and it stops
b = w(5, "bang"); BANG(b + .02, .95); X("ratchet4", b + .24, .34, .85, fo=.15, b=.9); X("creak", w(5, "again") - .05, .28, .9, fo=.15, b=3.9); X("rat2", S["5b"] + .25, .26); X("rat2", S["5b"] + .85, .24, .95)
# 6 the heavy wheel
X("roll2", S["6a"] + .05, .50, .9, fi=.05, fo=.2); [X("thunk2", S["6a"] + .15 + .36 * i, .22, .75, hit=True) for i in range(4)]; X("breath", S["6a"] + .9, .20); X("creak", S["6b"] + .15, .34, .8, fo=.15); h = w(6, "harder") - .06; X("gears", h, .24, 1.2, fi=.1, fo=.15, b=1.2); X("wind", h + .30, .34, .9); X("wood", h + .98, .42, .8, hit=True); X("pan", h + 1.0, .28)
BANG(S["6c"] + .10, .50); run("one", S["6c"] + .3, S["6d"] + .1, .24, .8, fi=.15, fo=.25); p = w(6, "forget") + .17; X("knob", p, .36, .9); X("clang", p + .42, .20, .6, hit=True); b = w(6, "bang"); BANG(b + .02, .75); s = w(6, "silence"); X("cricket", s + .50, .42, fo=.05); X("cricket", s + 1.00, .38, fo=.05)
# 7 smoke, two doors in the roof
X("puff", w(7, "full") - .05, .24, .8, fo=.2); X("gasp", S["7a"] + 1.35, .16, fo=.1); [X("saw", w(7, q) - .12, .30, 1.15 + .1 * i, b=.42, fo=.08) for i, q in enumerate(("two", "doors"))]; k = w(7, "roof"); X("door", k + .01, .80, .75, hit=True); X("gate", k + .02, .50, .8, hit=True); X("air", k + .15, .40, .9, fo=.3)
X("air", S["7c"] + .12, .26, 1.1, fi=.1, fo=.2); [X("bubble", w(7, "petrol") + .02 + .14 * i, .24, .95 + .1 * i) for i in range(3)]; X("air", S["7d"] + .05, .36, .75, fi=.05, fo=.3); [X("lock", S["7e"] + .175 + .349 * i, .26, (.95, 1.1)[i % 2], hit=True, b=.3) for i in range(3)]
# 8 the bar full of bumps
[X("knob2", S["8a"] + .10 + .28 * i, .22, (1, 1.1, .95)[i], hit=True) for i in range(3)]; X("gate", S["8b"] + .18, .38, .85, hit=True); X("rat3", S["8b"] + .30, .32); [X("knob", w(8, "bar") + .15 + .30 * i, .20, (.9, 1.05)[i % 2], hit=True) for i in range(5)]
# 9 now it runs; in, squeeze, bang, out; the goat
t9 = lambda t: (13 * (t - S["9a"]) + .2) / 4; X("bang", S["9a"] + .03, .42, .8, hit=True, b=.4, fo=.15); [X("bang", a, .42, .8, hit=True, b=.4, fo=.15) for a in bangs(t9, S["9a"], S["9b"])]; run("knock", S["9a"], S["9b"], .34, .85, fi=.03, fo=.1)
X("air", w(9, "in") - .02, .52, 1.2, fi=.06, fo=.1, b=.62); X("creak", w(9, "squeeze") + .02, .44, 1.0, fo=.1, b=3.9); BANG(w(9, "bang"), .80); X("air", w(9, "out") - .02, .62, .8, fi=.02, fo=.25)
t9c = lambda t: (13 * (t - S["9c"]) + .2) / 4; [X("bang", a, .32, .8, hit=True, b=.4, fo=.15) for a in bangs(t9c, S["9c"], S["10a"] - .1)]; run("knock", S["9c"], S["10a"] - .05, .32, .85, fi=.03, fo=.1); ju = w(9, "jumps") - .34; [(X("thunk2", ju + .62 * i, .44, .7, hit=True), X("thunk3", ju + .62 * i + .05, .30, .85, hit=True)) for i in range(1, 4)]
X("goat", v(9, "goat") + .33, 1.15, 1.06, -.3, .08, abs_=True, fo=.05)
# 10 four of them
f = w(10, "build"); [(X("gate", f + .02 + .20 * i, .46, .8 + .07 * i, hit=True), X("thunk3", f + .02 + .20 * i, .36, .7 + .05 * i, hit=True)) for i in range(4)]; X("clang", f + .95, .30, 1.1, hit=True)
rn = w(10, "turns") - .35; run("knock", rn, S["11a"] + .1, .50, 1.0, fi=.15, fo=.3); r5 = lambda t: 9.5 * (t - S["10b"]) + 11; [X("thump", a, .15, .85 + .05 * (i % 4), hit=True, b=.2, fo=.08) for i, a in enumerate(bangs(r5, S["10b"], S["11a"]))]
# 11 fire, melting, water
X("fire", S["11a"] + .5, .60, .9, fi=.2, fo=.4); X("boom", w(11, "two") - .02, .30, .7, fi=.05, fo=.6); [X("drip", w(11, "melts") + .1 + .46 * i, .26, .85) for i in range(3)]; k = w(11, "water"); X("gush", k - .28, .50, fi=.08, fo=.3); X("splash", k, .40, hit=True); X("fry", k + .10, .50, 1.0, fo=.5); X("gate", w(11, "around") + .30, .30, .9, hit=True); X("bubbles", w(11, "around") + .15, .40, fo=.3, b=1.2)
# 12 dry metal, stuck; oil
st = w(12, "weld") + .55; [X("brush" if i % 2 else "file_", S["12a"] + .1 + .52 * i, .34 + .05 * i, .9, b=.46, fo=.08) for i in range(4)]; X("slamm", st, .85, .7, hit=True); X("thud", st, .60, .7, hit=True); X("creak", st + .14, .34, .7, fo=.25)
X("pour2", S["12b"] - .02, .24, .85, fi=.05, fo=.2); X("squish", w(12, "oil") + .42, .30, .9); run("knock", w(12, "oil") + .12, S["13a"] - .02, .32, 1.0, fi=.1, fo=.1)
# 13 cannot start itself; long ago, by hand
[X("step", S["13a"] + .175 + .349 * i, .42, .9, hit=True) for i in range(2)]; X("cricket", S["13a"] + 1.0, .28, fo=.05); [X("ratchet2", S["13b"] + .1 + .58 * i, .44, .95, b=.62, fo=.1) for i in range(3)]; [X("creak2", S["13b"] + .3 + .9 * i, .16, .9, fo=.12, b=3.8) for i in range(2)]
ki = w(13, "engine") - .10; BANG(ki, .60); [X("wind", ki + .15 + .405 * i, .30, 1.0 + .06 * i) for i in range(3)]; X("smash", new_o := w(13, "you", 2) + .34, .55, .8, hit=True); X("pan", new_o + .05, .32)
# 14 the electric motor, the key, a car engine
X("wind", S["14a"] + .25, .28); X("gate", S["14a"] + .81, .60, .9, hit=True); X("starter", S["14a"] + .95, .40, .9, fo=.15, b=.7); k = w(14, "key"); X("lock", k - .05, .60, hit=True); X("click", k - .02, .45); X("starter", k + .10, .42, .85, fo=.12, b=.42); X("rat3", S["14c"] + .30, .34); X("gate", S["14c"] + .93, .72, .75, hit=True); X("carstart", S["14c"] + .62, 1.05, 1.0, fi=.03, fo=.5, b=2.0); X("clap", S["14c"] + .98, .20, fi=.05, fo=.25)
# 15 no brakes: through the garage door, and round again
z = S["15a"]; X("rev", z - .10, .74, 1.05, fi=.05, fo=.25); X("wood", z + .26, 1.05, .75, hit=True, room=.15); X("smash", z + .26, .90, .8, hit=True); X("breakr", z + .30, .60, .85); X("fw3", z + .27, .40, .7, hit=True, b=.7, fo=.3); X("glass", z + .50, .34)
X("skid", S["15b"] - .02, .80, 1.0, fi=.03, fo=.4, b=3.3); run("idle", S["15b"] + .1, DURO, .30, 1.0, fi=.2, fo=.01); X("fw", S["15b"] + .82, .75, .8, hit=True); [X("knob", S["15b"] + .95 + .13 * i, .18, .8 + .08 * i, hit=True) for i in range(3)]
e_ = lambda t: .55 + 11.5 * (t - DURO); [X(BN[i % 4], a, .30, (.62, .70, .66, .74)[i % 4], hit=True, b=.32, fo=.1) for i, a in enumerate(bangs(e_, S["15b"] + .85, DURO - .08))]
# ------------------------------------------------------------------ music: the same small real band as in the tunnel film, quiet
def score():
    B = Band(DUR); n = B.n; s = SC; pz = ("clarinet", "pizzicato-strings")
    B.play(0, s["1"] - .04, 124, ["C", "G"], lead=("pizzicato-strings",), gn=1.05); B.play(s["1"] + .05, v(2, "bang") - .15, 116, ["Am", "F"], lead=("clarinet",), half=True)
    B.play(s["2c"] + .05, s["2d"] + .8, 100, ["C"], lead=None, half=True, perc=False); B.play(s["3a"], v(5, "bang") - .06, 116, ["C", "G", "Am", "F", "C", "G"], lead=pz); B.play(s["6a"], v(6, "bang") - .08, 112, ["Am", "E", "F", "G"], lead=("clarinet", "marimba"))
    B.seq("trombone", new(S["5b"] + .1), [(0, .20, 58), (.24, .20, 57), (.48, .20, 56), (.72, .50, 55)], .42, .2, rel=.2)                      # it stopped: wah, wah, wah, waah
    B.play(s["7a"] + .1, s["9a"] - .05, 116, ["Am", "F", "C", "G"], lead=("marimba", "clarinet")); B.play(s["9a"], s["9b"] - .05, 116, ["C"], lead=None); B.play(s["9c"], s["10a"] - .06, 144, ["Am", "E"], lead=("clarinet",), gn=1.05)
    B.play(s["10a"] + .1, s["11a"] + .4, 120, ["C", "F", "G"], lead=pz, gn=1.05); B.play(s["11a"] + .6, s["11c"] - .1, 100, ["Am", "E"], lead=("marimba",), half=True); B.play(s["11c"], new(st) - .1, 116, ["F", "C"], lead=("clarinet",)); B.play(s["12b"], s["13a"] - .05, 116, ["F", "G"], lead=("pizzicato-strings",))
    B.play(s["13b"], new(ki) - .06, 132, ["C", "G"], lead=("clarinet",), swing=.16); B.play(s["14a"], s["14c"] - .05, 118, ["F", "G"], lead=("pizzicato-strings",)); B.play(s["14c"] + .4, s["15a"] - .05, 124, ["C"], lead=None); B.play(new(S["15a"] + .6), DUR - .02, 144, ["C", "G"], lead=("clarinet",), gn=1.05)
    for ln, k, m in ((3, "piston", 79), (4, "crankshaft", 81), (6, "flywheel", 83), (7, "valves", 84), (12, "oil", 86), (14, "engine", 88)): n("glockenspiel", m, v(ln, k) + .04, .5, .34, .2, .4, .2)
    return B.t.out(.7)
def ride(v, m):
    """one hand on the fader: whole phrases go up or down a little (never more than 2 dB), nothing inside a phrase changes"""
    n = int(.01 * SR); e = np.sqrt(np.convolve(v ** 2, np.ones(n) / n, "same"))[::n]; d = 20 * np.log10(e + 1e-7); on = d > np.percentile(d, 95) - 26; seg = []; i = 0
    while i < len(on):
        if on[i]:
            j = i; last = i
            while j < len(on) and j - last < 28: last = j if on[j] else last; j += 1
            seg.append((i, last + 1)); i = j
        else: i += 1
    k = v.copy()
    for fl in m._filters.values(): k = fl.apply_filter(k)
    L = np.array([10 * np.log10(np.mean(k[a * n:b * n] ** 2) + 1e-12) for a, b in seg]); md = np.median(L); g = np.clip(-.55 * (L - md), -2.2, 1.6); t = []; y = []
    for (a, b), q in zip(seg, g): t += [a * n - 600, b * n + 600]; y += [q, q]
    print("phrases", len(seg), "spread before", round(float(L.std()), 1), "after", round(float((L + g).std()), 1)); return v * 10 ** (np.interp(np.arange(len(v)), t, y) / 20)
def main(out, vof=HERE + "vo.wav"):
    import pyloudnorm as pl; m = pl.Meter(SR); N = int(DUR * SR); vo = sf.read(vof)[0]; vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo = ride(filt(vo, 65), m); vo *= 10 ** ((-16.5 - m.integrated_loudness(vo)) / 20); x = T.out(1.0) * 10 ** (-1.0 / 20); xm = x.mean(1); db = lambda q: 20 * np.log10(np.sqrt(np.mean(q ** 2)) + 1e-9)
    def kw(q):  # hear it like an ear does (the weighting of LUFS)
        for _, fl in m._filters.items(): q = fl.apply_filter(q)
        return q
    vk, xk = kw(vo), kw(xm)
    # line by line: 13 to 17 dB under the voice, a bang may be a bang in the pauses
    L = sorted({d["line"] for d in WD}); G = np.ones(N); rep = []
    for i in L:
        ts = [d["t"] for d in WD if d["line"] == i]; a = int(max(0, ts[0] - .1) * SR); b = int(min(DUR, (min([d["t"] for d in WD if d["line"] == i + 1] or [DUR - 1.2]) - .05)) * SR); gap = db(vk[a:b]) - db(xk[a:b]); lo = {0: 10.0, 2: 10.5, 5: 11.0, 9: 11.5, 15: 10.0}.get(i, 12.5); k = 10 ** (max(-5.0, min(0.0, gap - lo)) / 20); G[a:b] = k; rep.append((i, float(round(gap, 1)), float(round(gap - 20 * np.log10(k), 1))))
    ea = np.sqrt(np.convolve(vo ** 2, np.ones(4800) / 4800, "same")); act = np.convolve(np.clip(ea / .02, 0, 1), np.ones(4800) / 4800, "same"); G = G * act + np.minimum(1.12, G * 1.35) * (1 - act); G[int((DUR - 1.0) * SR):] = .62; n = int(.10 * SR); x = x * np.convolve(G, np.ones(n) / n, "same")[:, None]
    e = np.convolve(ea, np.ones(9600) / 9600, "same"); mu = score(); mu *= 10 ** ((-29.6 - m.integrated_loudness(mu)) / 20); mu = mu * (1 - .42 * np.clip(e / .05, 0, 1))[:, None]; y = np.stack([vo, vo], 1) + x + mu; f = int(.004 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; f = int(.02 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]
    y *= 10 ** ((-13.6 - m.integrated_loudness(y)) / 20); sf.write("/tmp/m2.wav", y, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m2.wav", "-af", "aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=disabled,aresample=48000", "-ar", "48000", "-c:a", "pcm_s16le", out], check=True); z = sf.read(out)[0]
    print("loudness", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "| voice", round(m.integrated_loudness(vo), 1), "effects", round(m.integrated_loudness(x), 1), "music", round(m.integrated_loudness(mu), 1)); print(rep); json.dump({k: v.replace(Q, "") for k, v in nat.USED.items()}, open(HERE + "sounds_used.json", "w"), indent=1); print(len(nat.USED), "recordings used; done"); sf.write("/tmp/m2_fx.wav", x, SR); sf.write("/tmp/m2_mu.wav", mu, SR)
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else HERE + "mix4.wav")
