# audio2.py : the tunnel film with real recorded sounds, a real recorded band and an untouched natural voice.   python3 audio2.py [out.wav]
import sys, json, re, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat
HERE = "/home/claude/kb/tbm/"; TL = json.load(open(HERE + "timeline.json")); WD = TL["words"]; DUR = TL["dur"]; nw = lambda s: "".join(c for c in s.lower() if c.isalnum())
def w(line, key, n=1):
    k = 0
    for d in WD:
        if d["line"] == line and nw(d["w"]).startswith(nw(key)):
            k += 1
            if k == n: return d["t"]
    raise KeyError((line, key, n))
SC = {}
for fn, nm in (("sc1", "SC0"), ("sc2", "SC2"), ("sc3", "SC3")): exec(re.search(r"^%s = .*$" % nm, open(HERE + "%s.py" % fn).read(), re.M).group(0)); SC.update(globals()[nm])
T = Track(DUR)
def P(name, at, g=1.0, a=0.0, b=None, rate=1.0, pan=0.0, room=0.0, hit=False, **k): T.put(R(name, a, b, rate, **k), at, g, pan, room, hit)
GOATS = [("x:goat_kinoton", 2.07, 2.92), ("x:goat_kinoton", .36, 1.13)]; GI = [0]                                              # one real goat, two bleats: "me-e-e-eh" and "maaah" (Freesound 581240, Kinoton, CC0)
def goat(at, g=1.0, rate=1.0, pan=0.0, k=None):
    n, p, q = GOATS[GI[0] % 2 if k is None else k]; P(n, at, g, a=p, b=q, rate=rate, pan=pan, fo=.05, room=.08); GI[0] += 1
S = SC
LN = lambda k: ([v for v in sorted(SC.values()) if v > SC[k] + 1e-6] or [DUR])[0] - SC[k]                                     # length of a scene
LN = lambda k: ([v for v in sorted(SC.values()) if v > SC[k] + 1e-6] or [DUR])[0] - SC[k]                                     # length of a scene
# every recording below was named by an independent listener (YAMNet, kb/ear) and is what the picture shows; (file, from, to)
Z = dict(bell=("esc:4-125825-B", 2.235, 4.45), truck=("esc:5-243783-A", .12, 2.4), bus=("esc:4-186940-A", 1.2, 3.2), pour=("esc:3-145719-A", 1.6, 3.6), boom=("esc:2-117616-A", .48, 1.9), crush=("rb:item_stone_01", 0, None), crush2=("rb:rock_falling_09", 0, None), crush3=("rb:stones_03", 0, None), rocks=("rb:rock_falling_03", 0, None), rubble=("rb:breaking_01", 0, None), rockpop=("rb:rock_breaking_01", 0, None),
    train=("esc:3-159445-B", 0, 1.0), metro=("esc:4-165845-A", .1, 2.6), station=("esc:3-159445-A", .6, 1.9), splash=("og:splash-3", 0, 1.3), gush=("og:ocean_wave-3", .8, 2.1), sea=("esc:2-133863-A", 1.6, 3.35), ratchet=("bb:Ratchet Muted 5", 0, .6), ratchet2=("bb:Pipe Wrench 6", 0, .7), snap=("rb:metal_slam_01", 0, None), clang=("rb:metal_05", 0, None), dig=("og:dig-1", 0, None), grit=("rb:stones_02", 0, None), thud=("rb:slam_04", 0, None), door=("rb:door_03", 0, None), slam=("rb:slam_03", 0, None),
    creak=("esc:2-91912-A", 3.36, 4.26), creak2=("esc:3-103401-A", 3.36, 4.16), squeak=("esc:1-51805-E", 1.56, 2.26), squeak2=("esc:1-51805-C", 3.24, 3.84), splat=("rb:mud_05", 0, None), mplop=("rb:mud_18", 0, None), squish=("rb:slime_01", 0, None), slosh=("rb:splash_14", 0, None), mstep=("rb:mud_03", 0, None), mpull=("rb:mud_19", 0, None), gargle=("rb:slime_16", 0, None), liquid=("rb:splash_12", 0, None), pop=("og:pop-2", 0, None), pop1=("og:pop-1", 0, None), bubble=("rb:bubble_02", 0, None), bubbles=("rb:loop_bubbles_1", .2, 1.5),
    gull=("og:seagull-2", .24, 1.14), rumble=("og:thunder-1", .3, 1.9), whistle=("bb:Quick High", 0, .62), boing=("bb:Bounce Up and Down", 2.52, 3.22), thunk=("k:impact/plate-heavy-5", 0, None), thunk2=("rb:wood_slam_04", 0, None), thunk3=("rb:door_close_03", 0, None), thump=("rb:bang_09", 0, None), drill=("og:drill-1", 0, .46), hiss=("rb:air_01", .12, .66), steps=("esc:1-155858-F", .24, 1.64), breath=("og:breath-1", 0, None), snore=("esc:1-20545-A", 0, .98), knock=("esc:1-103999-A", .36, 1.16), click=("k:doors/metal-click", 0, None), bike=("og:bicycle_bell-1", 0, .75), clap=("og:applause-1", 3.48, 4.38), rooster=("fs:rooster-1", 0, .62), cricket=("esc:1-59102-A", 2.16, 2.70), cricket2=("esc:3-162786-A", 1.44, 1.94), thrush=("esc:2-122616-A", 3.36, 3.81), fry=("fs:frying_sizzle-1", 6.12, 7.02), pan=("rb:dishes_01", 0, None), open=("rb:door_open_01", 0, None), gasp=("esc:1-30709-B", 3.36, 3.86), truckA=("esc:3-128160-A", .2, 2.3), fall=("rb:falling_04", 0, None), wetA=("rb:splash_12", 0, None), wetB=("rb:splash_11", 0, None), switch=("rb:switch_02", 0, None), gate=("rb:metal_12", 0, None), wcdoor=("rb:door_close_04", 0, None), flush=("og:toilet_flush-1", .1, 1.05), drip=("esc:3-142349-A", .84, 1.34), chain=("rb:chain_01", 0, None), lock=("og:unlock-3", 0, None), lock2=("rb:lock_02", 0, None), dishes=("og:dishes-1", .36, 1.06), rolling=("rb:rolling", 0, None), horn=("esc:4-175855-A", .03, .56), chewA=("og:eat-3", 0, None), chewB=("og:eat-4", 0, None), chewC=("og:eat-5", 0, None), wind=("bb:Classic Swish 2", 0, None))
SKIP = {q for q in os.environ.get('SKIP', '').split(',') if q}                                                       # for tests: SKIP=train@4.9 leaves one sound out
def X(k, at, g=1.0, rate=1.0, pan=0.0, room=0.0, hit=False, a=None, b=None, **q):
    n, p, r = Z[k]
    if any(e.split('@')[0] == k and abs(float(e.split('@')[1]) - at) < .15 for e in SKIP): return
    P(n, at, g, a=p if a is None else a, b=r if b is None else b, rate=rate, pan=pan, room=room, hit=hit, **q)
# 0 the funeral: an English church bell, the mixer truck, thick concrete, a bus
X("bell", 0, .92, fo=.7, room=.15); X("pour", .10, .15, .62, -.2, fi=.15, fo=.4, lp=4200); X("mplop", .62, .26, .9, -.2); X("bus", .7, .20, pan=.5, fi=.5, fo=.5, b=2.8)
X("bell", S["0b"] + .06, 1.05, .97, fo=.45, b=2.235 + (S["1a"] - S["0b"] + .02) * .97); P("k:foley/handle-small-leather", S["0b"] + .36, .22)
# 1 through the wall, a train, water, one way only, the shovel
a = S["1a"]; b = a + .20; X("crush", a - .04, .50, 1.1, b=.3); X("fall", b, 1.15, .75, room=.2); X("crush", b, .95, .70); X("thump", b, .32, .60, hit=True); X("rubble", b + .03, .70, .85); X("rocks", b + .36, .52, .9, .3, b=.5); X("truckA", b + .10, .22, .8, fi=.1, fo=.5, lp=1900, b=1.5)
a = S["1b"]; X("train", a - .05, .66, fi=.05, fo=.28, b=.42); b = w(1, "water") - .10; X("splash", b + .13, .95, hit=True, a=.47); X("gush", b + .02, .55, fi=.05, fo=.5)
a = w(1, "only") + .02; X("ratchet", S["1c"] + .08, .34); X("snap", a, .92, hit=True); X("thunk2", a, .50, hit=True); X("squeak2", a + .34, .24, 1.1)
k = w(1, "dig", 2) + .10
for q in (0, .62): X("dig", k + q, .72, 1 - .06 * (q > 0)); X("grit", k + q + .02, .62, .95 + .1 * (q > 0)); X("rocks", k + q + .30, .22, 1.2, .3)
# 2 easy, until the roof
for n in range(4):
    z = S["2a"] + .60 * n
    if z + .42 < S["2b"]: X("dig", z + .06, .62, (.94, 1.0, .90, .97)[n]); X("grit", z + .08, .56, (1.0, .92, 1.08, .96)[n]); P("rb:rock_falling_0%d" % (4, 6, 4, 6)[n], z + .72, .22, pan=-.5)
c = w(2, "falls") - .06; a = S["2b"]; X("creak", a + .04, .44, .95, fi=.02, fo=.1, b=3.96); X("crush3", a + .30, .26, 1.15, b=.3); X("rubble", c, 1.0, .72); X("crush", c, .80, .75); X("boom", c - .02, .62, .8); X("crush2", c + .26, .52, .9); goat(c + .58, 1.10, k=0)
# 3 the steel tube, the shipworm, the ship
k = w(3, "steel") + .02; P("rb:metal_sheet_03", k - .36, .42, rate=.8, pan=-.4); X("clang", k, .60, .75, hit=True, room=.2); X("gate", k, .70, .75, hit=True, room=.2); X("thud", k, .60, .7, hit=True)
for i in range(3): X("clang", k + .34 + .165 * i, .30, 1.25 + .05 * i, .25, .25, hit=True, b=.22)
a = S["3b"]
for i, n in enumerate(("chewA", "chewB", "chewC", "chewB")):
    if a + .04 + .36 * i < S["3c"] - .2: X(n, a + .04 + .36 * i, (.78, .72, .22, .26)[i], (.9, .94, .88, .85)[i], .2)
P("rb:wood_cracking_03", a + .30, .22); X("bubbles", a + .1, .16, fo=.3)
a = S["3c"]; X("gush", a, .80, .95, fi=.12, fo=.5); X("sea", a + .6, .30, fi=.3, fo=.5); X("creak", a, .34, .9, fo=.15); X("pop", a + .10, .24, .9); X("pop1", a + .22, .22); X("gull", a + .10, .30, pan=.5, fo=.2); X("creak2", a + .95, .20, fo=.15); X("bubble", w(3, "eats") + .08, .52, .8); X("slosh", w(3, "eats") + .12, .34)
# 4 mud, and the wheel
a = S["4a"]; X("splat", a + .12, .36, .95); k = w(4, "comes"); X("wetA", k - .05, .92, .60); X("slosh", k + .02, .70, .65); X("wetB", k + .36, .80, .60); X("mplop", k + .60, .50, .85); X("slosh", k + .92, .60, .62)
k = w(4, "close") + .06; X("wind", k - .34, .34); X("door", k, 1.05, .62, hit=True, room=.2); X("thump", k, .80, .8, hit=True); X("gate", k, .60, .70, hit=True); X("clang", k, .20, .7, hit=True); X("crush2", k + .12, .34, pan=.3)
a = S["4c"]; X("truckA", a + .05, .36, .76, fi=.2, fo=.6, lp=2300)
# 5 teeth, discs, the pizza cutter, elephants, the rock
a = S["5a"]; X("mpull", a + .04, .56, .8); X("slosh", a + .20, .50, .7); X("wetA", a + .52, .46, .65)
a = S["5b"]; X("crush", a + .20, .70, .85); X("crush2", a + .62, .62, .9); X("crush3", a + 1.02, .54, 1.0, fo=.2); X("rocks", a + 1.40, .40, .95)
k = w(5, "cut") - .02; P("rb:stones_04", S["5c"] + .10, .40, rate=.8); P("rb:stones_04", S["5c"] + .52, .40, rate=.9); P("rb:metal_falling_04", k, .82, hit=True); X("whistle", k + .06, .30, 1.0, -.2, fo=.2); P("rb:metal_falling_05", k + .30, .22, pan=-.4)
T4 = [w(5, "presses") - .10, w(5, "weight") - .02, w(5, "four") - .06, w(5, "elephants") + .04]
for i, q in enumerate(T4): X("thump", q, .82, .80 + .05 * i, hit=True); X("thunk2", q, .52, .70 + .05 * i, hit=True)
X("creak", T4[3] + .18, .36, .8, fo=.15, b=4.0)
p = w(5, "pops") + .12; a = S["5e"]; X("crush3", a + .10, .40, .9, fo=.15); X("rockpop", p, 1.05, hit=True); X("pop", p, .60, .7); X("boom", p, .34, 1.1, b=1.1); X("rocks", p + .20, .50, pan=-.3); X("bubble", p + .66, .55, .9); P("rb:rock_falling_06", p + .74, .24)
# 6 the mud pushes back
k = w(6, "pushes"); X("rumble", S["6a"] + .05, .24, .8, fi=.2, fo=.4, lp=500); X("wetB", k - .02, .95, .62); X("slosh", k + .10, .80, .68); X("wetA", k + .50, .66, .66); X("mplop", k + .90, .40, .85); X("slosh", k + 1.0, .40, .62)
k = w(6, "giant"); X("gate", k - .02, .95, .66, hit=True, room=.2); X("door", k, .80, .62, hit=True, room=.2); X("gargle", w(6, "keeps") + .06, .54, .8, .2); X("squish", w(6, "keeps") + .42, .50, .8, .2); X("slosh", w(6, "keeps") + .84, .42, .8, .2)
a = S["6c"]; X("wind", a + .02, .24, .9); X("creak2", a + .24, .40, .8, fo=.15); X("creak", w(6, "just") + .10, .40, .7, fo=.15)
# 7 the screw, the street goes down, the street comes up
a = S["7a"]; X("truckA", a + .05, .32, .9, fi=.15, fo=.3, lp=2600, b=1.9); X("creak2", a + .45, .20, .8, fo=.15); X("splat", a + 1.16, .76, pan=-.3); X("mplop", a + 1.40, .40, pan=-.3)
k = w(7, "fast"); X("rumble", k + .05, .50, .8, fi=.1, fo=.5, lp=700); X("fall", k + .20, .60, .8); X("creak", k + .15, .26, .9, fo=.15); X("crush2", k + .50, .44, .85, .3); P("rb:glass_falling_04", k + .66, .22, pan=.4); X("horn", k + .74, .48, pan=-.4)
k = w(7, "slow"); X("creak2", k - .26, .36, .75, fo=.2, b=3.88); X("crush3", k + 1.0, .30, .8); goat(w(7, "up") + .16, .85, 1.07, k=0)
# 8 nobody can push that; the ring
a = S["8a"]; X("steps", a + .04, .30, 1.1, -.2, fo=.2); X("breath", a + .24, .24); X("steps", a + 1.30, .20, 1.15, -.2, fo=.3); X("creak", w(8, "thousand") + .1, .30, .7, fo=.15)
k = w(8, "hold"); X("splat", k, .82, .9); X("squish", k + .06, .48); X("thunk2", k + .46, .40, .8, hit=True); X("mplop", k + .48, .44)
a = S["8c"]
for i in range(5): X(("thunk2", "thud", "door", "thunk2", "thud")[i], a + .36 + .30 * i, .92, (.62, .60, .60, .58, .62)[i], -.2, .2, hit=True); X("crush", a + .28 + .30 * i, .26, (1.0, .9, 1.1, .95, 1.0)[i], -.2, b=.16)
a = S["8d"]
for n in range(3): z = a + .53 * n; X("drill", z, .30, .9, fo=.10); X(("thud", "thunk2", "door")[n], z + .435, .86, (.62, .60, .60)[n], room=.35, hit=True); X("crush", z + .36, .22, .95, b=.14)
k = w(8, "ring") + .05; X("door", k, 1.0, .58, room=.35, hit=True); X("thump", k, .60, .8, hit=True); X("clap", k + .24, .26, fi=.05, fo=.25, b=4.1)
# 9 steel legs: build, push
a = S["9a"]; X("hiss", a + .04, .30, fo=.2); [X(("thunk3", "thud")[i], a + (.40, .92)[i], .30, (.85, .8)[i], (-.3, .3)[i], hit=True, b=.3) for i in range(2)]; k = w(9, "push"); X("truckA", k, .30, .85, fi=.1, fo=.3, lp=1800, b=1.6); X("creak", k + .10, .30, .95, fo=.15); X("hiss", k + .1, .24, .8, fo=.2)
k, k1 = w(9, "takes") - .10, w(9, "step") + .10; X("crush3", k, .56, .75, fo=.2); X("truckA", k, .28, .9, fi=.1, fo=.2, lp=1800, b=1.2); X("thud", k1, .84, .72, hit=True); X("thunk2", k1, .50, .7, hit=True)
for n in (1, 2):
    b_ = w(9, "build", n); [X(("thunk2", "thud", "thunk2")[i], b_ + .12 + .13 * i, .54, (.72, .66, .68)[i], -.3, hit=True, b=.3) for i in range(3)]; p_ = w(9, "push", n + 1); X("hiss", p_ - .02, .30, fo=.2, b=.5); X("crush3", p_ + .02, .44, .85, fo=.15, b=.5); X("thud", p_ + .40, .74, .76, hit=True); X("thunk2", p_ + .40, .40, .72, hit=True)
# 10 the mole sleeps in the gap
X("snore", S["10a"] + .02, .62, fo=.2, lp=5200)
k = w(10, "cement") - .12; X("squish", k, .62, .75, .4); X("slosh", k + .34, .46, .8, .2); X("squish", k + .74, .46, .85, 0); X("gargle", k + 1.12, .40, .85, -.2); X("steps", k + .20, .20, 1.5, -.1, fo=.2)
# 11 a knock on the window, the laser
a = S["11a"]; X("pop1", a + .54, .34); X("knock", a + .74, .48, 1.12, fo=.1)
k = w(11, "laser"); X("switch", k - .12, .70, hit=True)
# 12 the snail, day and night, kitchen, toilet
a = S["12a"]; X("mplop", a + 1.02, .14, 1.1); fin = a + .62 * LN("12a"); X("bike", fin, .52, fo=.2); X("clap", fin + .04, .40, fi=.05, fo=.35)
a = S["12b"]; L_ = LN("12b"); X("rooster", a - .02, .48, fo=.2); X("cricket", a + .20 * L_, .44, fo=.1); X("thrush", a + .53 * L_, .34, fo=.1); X("cricket2", a + .85 * L_, .30, fo=.12)
a = S["12c"]; L_ = LN("12c"); X("fry", a - .03, .44, fi=.02, fo=.15); X("pan", a + L_ - .14, .30, hit=True); a = S["12d"]; X("open", a + .08, .50, .9); X("pop1", a + .30, .20, 1.2); k = w(12, "board") - .06 + .14; X("wcdoor", k, .92, .92, hit=True); X("flush", k + .08, .46, fo=.4)
# 13 look back, the stick, the lock
a = S["13a"]; X("wind", a + .06, .28, .7); X("steps", a + .30, .22, 1.0, room=.8, fo=.2, b=1.0); X("drip", a + .84, .24, room=.8, fo=.1)
k = w(13, "seven") - .05; X("thunk2", k, .92, .85, room=.15, hit=True); P("rb:hit_03", k, .50, rate=.9, hit=True)
k = w(13, "six") - .12; X("steps", S["13c"] + .06, .28, 1.0, fo=.15, b=.24 + min(1.35, max(.4, k - S["13c"] - .1))); X("wcdoor", k, .92, 1.05, room=.15, hit=True); X("thunk2", k, .60, 1.1, hit=True); X("boing", k + .06, .30, fo=.2)
k = w(13, "locked") + .02; X("thud", S["13d"] + .16, .50, .8, hit=True); X("chain", k - .28, .46); X("thunk3", k, .70, .7, hit=True); X("lock2", k + .22, .80, hit=True); X("lock", k + .20, .60, .9); X("door", k + .22, .60, .9, hit=True)
# 14 everything that fits goes out, concrete goes in, light off
a = S["14a"]; [X("squeak", a + .08 + .52 * i, .20, 1.25, fo=.15, b=1.9) for i in range(2)]; X("rolling", a + .05, .24, fi=.1, fo=.2); X("dishes", a + .30, .22, fo=.2); X("steps", a + .02, .20, fo=.2, b=1.3); goat(a + .30, .55, .97, -.4, k=0)
a = S["14b"]; X("pour", a, .30, .60, fi=.05, fo=.25, lp=5200, b=1.6 + .6 * (LN("14b") - .06)); X("mplop", a + .02, .30, .85); X("squish", a + .74, .40, .75); X("slosh", a + 1.0, .32, .8, fo=.15); k = w(14, "left") + .42; X("switch", k, .80, .9, hit=True); P("rb:switch_01", k, .50, hit=True)
# 15 the metro, and the giant
a, b = S["15a"], S["15c"]; X("metro", a - .02, .50, fi=.08, fo=.15, b=.1 + (b - a) + .05)
a = S["15c"]; X("station", a - .02, .34, fi=.05, fo=.7, pan=-.3); k = w(15, "right") - .10; X("pop", k + .02, .62, .9, -.1); X("pop1", k + .11, .62, .9, .1); X("bubble", k + .56, .34, 1.1)
z = DUR - 1.02; X("train", z - .05, .56, 1.12, -.3, fi=.05, fo=.4); X("pop1", DUR - .66, .36, 1.1, .1)
# ------------------------------------------------------------------ music: a small real band, quiet
def score():
    B = Band(DUR); n = B.n; f0, f1 = w(2, "falls") - .1, w(5, "cut") - .05
    B.seq("cello", .02, [(0, .55, 45), (.62, .42, 45), (1.08, .18, 45), (1.30, .60, 45), (1.95, .42, 48), (2.40, .18, 47), (2.62, .30, 47), (2.95, .40, 45)], .75, -.1)                       # a small funeral march
    B.play(S["1a"] + .22, f0, 116, ["C", "G", "C", "Am", "G"]); B.play(S["3a"], S["4a"] - .05, 116, ["Am", "E", "Am"], lead=("pizzicato-strings", "clarinet")); B.play(S["4a"], w(4, "close") - .06, 126, ["Dm", "E"], lead=None, half=True)
    B.play(w(4, "close") + .14, f1, 116, ["C", "G", "Am", "E"]); B.play(S["5d"], w(5, "pops") - .02, 104, ["Am", "E"], lead=("marimba",), perc=False); B.play(S["6a"], w(6, "giant") - .06, 100, ["Am", "Dm"], lead=None, half=True)
    B.play(w(6, "giant") + .16, S["8a"] - .06, 116, ["C", "G", "Am", "E", "F", "G"], lead=("clarinet", "marimba")); B.play(S["8a"], w(8, "hold") - .05, 92, ["Am", "E"], lead=("clarinet",), half=True, perc=False); B.play(S["8c"], S["10a"] - .08, 122, ["C", "G", "Am", "F", "C", "G"], gn=1.05)
    B.play(S["10a"], S["11a"] - .06, 108, ["F", "C"], lead=("clarinet",), half=True); B.play(S["11b"], S["12a"] - .05, 116, ["Am", "E"], lead=("marimba",)); B.play(S["12a"], S["12b"] - .05, 88, ["C", "G"], lead=("clarinet",), half=True, perc=False); B.play(S["12b"], S["13a"] - .25, 122, ["C", "F", "G"])
    B.play(S["13b"], w(13, "six") - .14, 112, ["C", "G", "Am"], lead=("pizzicato-strings",)); k = w(13, "locked") + .42; B.seq("trombone", k, [(0, .20, 58), (.24, .20, 57), (.48, .20, 56), (.72, .62, 55)], .62, .2, rel=.2)      # wah, wah, wah, waah
    B.play(S["14a"], S["14c"] - .05, 96, ["Am", "Dm", "E"], lead=("clarinet",), half=True); B.play(S["15a"], S["15c"] - .05, 116, ["C", "G", "Am"]); a = S["15c"]
    [n("pizzicato-strings", m, a + .12 + .24 * i, .16, .55, .15, .3) for i, m in enumerate((57, 60, 59, 57, 56, 57, 59, 56)) if a + .12 + .24 * i < DUR - .9]; [n("glockenspiel", m, DUR - .64 + .05 * i, .6, .40, .2, .4, .2) for i, m in enumerate((84, 91))]; [n("nylon-guitar", m, DUR - .30, .26, .5, 0, .2) for m in (48, 55, 60, 64)]; n("upright-bass", 36, DUR - .30, .28, .8, 0, .1)
    [n("glockenspiel", 88, w(1, "forward") + .02, .5, .35, .2, .4, .2), n("glockenspiel", 91, w(4, "big") + .02, .5, .35, .2, .4, .2), n("vibraphone", 79, w(11, "laser") + .11, .6, .5, .1, .4, .2), n("xylophone", 84, w(13, "seven"), .3, .4, .1, .3)]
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
        ts = [d["t"] for d in WD if d["line"] == i]; a = int(max(0, ts[0] - .1) * SR); b = int(min(DUR, (min([d["t"] for d in WD if d["line"] == i + 1] or [DUR - 1.2]) - .05)) * SR); gap = db(vk[a:b]) - db(xk[a:b]); lo = 9.0 if i == 0 else 12.5; k = 10 ** (max(-5.0, min(0.0, gap - lo)) / 20); G[a:b] = k; rep.append((i, float(round(gap, 1)), float(round(gap - 20 * np.log10(k), 1))))
    ea = np.sqrt(np.convolve(vo ** 2, np.ones(4800) / 4800, "same")); act = np.convolve(np.clip(ea / .02, 0, 1), np.ones(4800) / 4800, "same"); G = G * act + np.minimum(1.12, G * 1.35) * (1 - act); G[int((DUR - 1.15) * SR):] = .72; n = int(.10 * SR); x = x * np.convolve(G, np.ones(n) / n, "same")[:, None]
    e = np.convolve(ea, np.ones(9600) / 9600, "same"); mu = score(); mu *= 10 ** ((-29.6 - m.integrated_loudness(mu)) / 20); mu = mu * (1 - .42 * np.clip(e / .05, 0, 1))[:, None]; y = np.stack([vo, vo], 1) + x + mu; f = int(.004 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; f = int(.02 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]
    y *= 10 ** ((-13.6 - m.integrated_loudness(y)) / 20); sf.write("/tmp/m2.wav", y, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m2.wav", "-af", "aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=disabled,aresample=48000", "-ar", "48000", "-c:a", "pcm_s16le", out], check=True); z = sf.read(out)[0]
    print("loudness", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "| voice", round(m.integrated_loudness(vo), 1), "effects", round(m.integrated_loudness(x), 1), "music", round(m.integrated_loudness(mu), 1)); print(rep); json.dump({k: v.replace(Q, "") for k, v in nat.USED.items()}, open(HERE + "sounds_used.json", "w"), indent=1); print(len(nat.USED), "recordings used; goats:", GOATS); sf.write("/tmp/m2_fx.wav", x, SR); sf.write("/tmp/m2_mu.wav", mu, SR)
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else HERE + "mix2.wav")
