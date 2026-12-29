# audio.py : the pyramid film: real recorded sounds, a small real band, natural voice.   python3 audio.py [out.wav]
import sys, json, re, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat
HERE = "/home/claude/kb/pyr/"; TL = json.load(open(HERE + "timeline.json")); WD = TL["words"]; DUR = TL["dur"]; nw = lambda s: "".join(c for c in s.lower() if c.isalnum()); PI = np.pi
def w(line, key, n=1):
    k = 0
    for d in WD:
        if d["line"] == line and nw(d["w"]).startswith(nw(key)):
            k += 1
            if k == n: return d["t"]
    raise KeyError((line, key, n))
SC = {}
for fn, nm in (("sc1", "SC0"), ("sc2", "SC2")): exec(re.search(r"^%s = \{.*?^\s.*?\}$|^%s = \{.*?\}$" % (nm, nm), open(HERE + "%s.py" % fn).read(), re.M | re.S).group(0)); SC.update(globals()[nm])
S = SC; T = Track(DUR)
def P(name, at, g=1.0, a=0.0, b=None, rate=1.0, pan=0.0, room=0.0, hit=False, **k): T.put(R(name, a, b, rate, **k), at, g, pan, room, hit)
Z = dict(boom=("esc:2-117616-A", .48, 1.9), fw=("rb:fw_05", 0, None), fw3=("rb:fw_03", 0, None), cannon=("rb:cannon_02", 0, None), bang=("rb:bang_01", 0, None), bang4=("rb:bang_04", 0, None), bang6=("rb:bang_06", 0, None), thump=("rb:bang_09", 0, None),
    idle=("esc:5-243783-A", .12, 4.9), idle2=("esc:5-243773-A", .1, 4.9), knock=("esc:3-154758-A", .1, 4.9), rat3=("bb:Ratchet Muted 3", 0, .7), rat2=("bb:Ratchet Muted 2", 0, None), knob=("rb:metal_07", 0, None), knob2=("rb:metal_06", 0, None), brush=("bb:Big Metal Brush 3", 0, .9), one=("esc:1-32373-B", .1, 4.9), rev=("esc:3-141240-A", 3.55, 5.0), carstart=("og:car_start-1", 0, 2.6), moto=("esc:3-119455-A", .2, 4.8), skid=("fs:tire_skid-4", 2.1, 4.6), road=("esc:1-116765-A", .6, 3.4), driller=("og:drill-1", 0, .7), machine=("rb:machine_05", 0, None),
    clang=("rb:metal_05", 0, None), gate=("rb:metal_12", 0, None), slamm=("rb:metal_slam_01", 0, None), sheet=("rb:metal_sheet_03", 0, None), sheet2=("rb:metal_sheet_02", 0, None), pan=("rb:dishes_01", 0, None), pan4=("rb:dishes_04", 0, None), tool=("rb:tools_05", 0, None), tool2=("rb:tools_02", 0, None), tool9=("rb:tools_09", 0, None), falls=("rb:metal_falling_04", 0, None), falls3=("rb:metal_falling_03", 0, None), falls5=("rb:metal_falling_05", 0, None),
    thud=("rb:slam_04", 0, None), slam=("rb:slam_03", 0, None), door=("rb:door_03", 0, None), thunk2=("rb:wood_slam_04", 0, None), thunk3=("rb:door_close_03", 0, None), plate=("k:impact/plate-heavy-5", 0, None), wood=("rb:wood_breaking_01", 0, None), smash=("rb:door_close_02", 0, None), glass=("rb:glass_falling_04", 0, None), crack=("rb:wood_cracking_03", 0, None),
    ratchet=("bb:Ratchet Muted 5", 0, .6), ratchet2=("bb:Pipe Wrench 6", 0, .7), ratchet4=("bb:Ratchet Muted 4", 0, 1.3), gears=("esc:3-103401-C", .3, 1.8), chain=("rb:chain_01", 0, None), bike=("og:bicycle_bell-1", 0, .75), click=("k:doors/metal-click", 0, None), lock=("og:unlock-3", 0, None), lighter=("fs:lighter-3", 0, None), saw=("rb:saw", 0, 1.0), file_=("og:sawing-1", 0, 1.0),
    pour=("esc:3-145719-A", 1.6, 3.6), pour2=("og:pour-1", 0, None), gush=("og:ocean_wave-3", .8, 2.1), splash=("og:splash-3", 0, 1.3), drip=("esc:3-142349-A", .84, 1.34), bubble=("rb:bubble_02", 0, None), bubbles=("rb:loop_bubbles_1", .2, 1.9), fry=("fs:frying_sizzle-1", 6.12, 7.6), squish=("rb:slime_01", 0, None), air=("rb:air_01", .12, .9), puff=("rb:air_01", .12, .5), fire=("esc:1-17808-A", .4, 2.6),
    wind=("bb:Classic Swish 2", 0, None), whistle=("bb:Quick High", 0, .62), boing=("bb:Bounce Up and Down", 2.52, 3.22), pop=("og:pop-2", 0, None), pop1=("og:pop-1", 0, None), creak=("esc:2-91912-A", 3.36, 4.26), creak2=("esc:3-103401-A", 3.36, 4.16), squeak=("esc:1-51805-E", 1.56, 2.26), rolling=("rb:rolling", 0, None), roll2=("bb:Chair Roll 2", .4, 2.2), starter=("rb:machine_05", 0, None), cricket=("esc:1-59102-A", 2.16, 2.70), cricket2=("esc:3-162786-A", 1.44, 1.94), thrush=("esc:2-122616-A", 3.36, 3.81), breath=("og:breath-1", 0, None), gasp=("esc:1-30709-B", 3.36, 3.86), steps=("esc:1-155858-F", .24, 1.64), step=("k:footsteps/boots-4", 0, None), clock=("esc:1-48413-A", .2, 1.6), clap=("og:applause-1", 3.48, 4.38), goat=("x:goat_kinoton", 2.07, 2.92), breakr=("rb:breaking_01", 0, None),
    shut=("k:doors/metal-click", 0, None), shut2=("og:typewriter-3", 0, None), typ=("og:typing-1", .1, 1.5), horn=("og:car_horn-1", 0, None), traffic=("fs:traffic-1", 1.0, 3.6), highway=("rb:loop_highway", .5, 3.0), paper=("rb:paper_04", 0, None), paper3=("rb:paper_03", 0, None), belt_=("og:zipper-1", .3, .75), buckle=("k:foley/sword-slide-2", 0, None), mine=("k:impact/mining-3", 0, None), steamr=("rb:air_01", .12, .6),
    drag=("k:foley/stone-drag-hit-1", 0, None), drag1=("k:foley/stone-drag-1", 0, None), drag3=("k:foley/stone-drag-3", 0, None), rock3=("rb:rock_falling_03", 0, None), rock5=("rb:rock_falling_05", 0, None), rock9=("rb:rock_falling_09", 0, None), rbreak=("rb:rock_breaking_01", 0, None), st1=("rb:item_stone_01", 0, None), st2=("rb:stones_02", 0, None), st3=("rb:stones_03", 0, None), st4=("rb:stones_04", 0, None), gslam=("og:ground_slam-1", 0, None), hsaw=("esc:2-184077-A", .3, 4.8), saw2=("og:sawing-2", .2, 4.8), pencil=("mc:166-pencil-write", .5, 7.5), page=("og:page_turn-1", 0, None), leaves=("og:leaves-1", 0, None), sprk=("og:sprinkle-1", .1, 2.9), row=("esc:2-125966-A", .2, 4.8), stream=("og:water_flow-2", .5, 8.0), water1=("rb:loop_water_01", 0, None), swim=("og:swim-1", 0, None), eat=("og:eat-3", 0, None), sip=("fs:burp-1", 0, None), clink=("mc:170-cup-clink", 0, .8), appl=("og:applause-1", .4, 14.0), crow=("og:crow-1", 0, None), zom=("og:zombie-1", 0, None), zom3=("og:zombie-3", 0, None), match=("fs:matchstick-1", 0, .7), camp=("og:campfire-1", .5, 14.0), fan=("bb:Bathroom Fan", 2.0, 12.0), whup=("bb:Quick Rise", 0, None), whdn=("bb:Fast Drop", 0, None), whw=("bb:Wobble Drop", 0, None), bookd=("k:foley/book-place-3", 0, None), sheep=("og:sheep-1", 0, None), bird=("og:bird-5", 0, None), gasp1=("fs:gasp-1", 0, None), lfan=("bb:Large Fan", 30.0, 40.0), cork=("og:pop-1", 0, None), breath3=("esc:1-18631-A", .2, 3.0))
SKIP = {q for q in os.environ.get('SKIP', '').split(',') if q}
def X(k, at, g=1.0, rate=1.0, pan=0.0, room=0.0, hit=False, a=None, b=None, **q):
    n, p, r = Z[k]
    if at > DUR - .05 or any(e.split('@')[0] == k and abs(float(e.split('@')[1]) - at) < .15 for e in SKIP): return
    P(n, max(0, at), g, a=p if a is None else a, b=r if b is None else b, rate=rate, pan=pan, room=room, hit=hit, **q)
def run(k, a, b, g, rate=1.0, fi=.05, fo=.12, **q): p = Z[k][1]; X(k, a, g, rate, b=min(Z[k][2] or 9, p + (b - a) * rate), fi=fi, fo=fo, **q)
def CLICK(at, g=1.0, r=1.0): X("shut", at, .75 * g, r, hit=True); X("shut2", at + .05, .45 * g, 1.1 * r, hit=True)      # a camera shutter
def TICK(at, g=.2, r=1.0): X("click", at, g, r, hit=True)
v = w
hum = lambda a, b, g=.2, r=1.0: run("fan", a, b, g, r, fi=.12, fo=.25)
# 0 to 3 the hook
run("lfan", 0, S["3a"], .16, 1.0, fi=.05, fo=.4); hum(0, S["0b"] + .2, .16, 1.5); k = w(1, "me"); X("whup", k - .10, .20, 1.15); X("thud", k + .40, .30, 1.2, hit=True); k = w(2, "us"); X("thud", k + .40, .50, .95, hit=True); X("steps", k + .44, .22, 1.0, b=.7)
X("st2", S["3a"] + .02, .42); X("sprk", S["3a"] + .1, .20, 1.1, b=.8, fo=.3); X("pop", w(3, "lying") - .1, .26); X("squeak", w(3, "check") + .35, .14, b=2.0)
# 4 the book, the giant, the stones, the clock
k = S["4a"] + .28; X("whdn", S["4a"] - .06, .14); X("thunk2", k, .75, .8, hit=True, room=.1); X("bookd", k, .5, .8, hit=True); X("page", k + .32, .34); hum(S["4a"] + .72, S["4b"], .26, 1.4); X("whup", S["4a"] + .70, .18, 1.2); run("lfan", S["4b"], S["4c"], .30, .9, fi=.1, fo=.2)
[X(("thud", "slam", "gslam", "st3", "rock5")[i % 5], S["4c"] + .12 + .16 * i, .50 - .015 * i, .8 + .05 * (i % 4), (-.4, .3, 0, .4, -.2)[i % 5], .1, hit=True) for i in range(13)]; X("drag", S["4c"] + 2.0, .4, .8)
for i in range(11): X("thud" if i % 2 else "slam", S["4d"] + .40 * (i + 1), .40, .85 + .04 * (i % 3), (-.3, -.1, .1, .3)[i % 4], hit=True); X("st4", S["4d"] + .40 * (i + 1) + .02, .22, .9)
run("clock", S["4d"], S["4d"] + 1.35, .30, 1.0, fi=.02, fo=.05); run("clock", S["4d"] + 1.4, S["4d"] + 2.75, .30, 1.1, fi=.02, fo=.05); run("cricket", w(4, "night") - .1, w(4, "night") + .4, .20)
# 5 mistakes
X("steps", S["5a"] + .05, .24, b=1.0); k = w(5, "mistakes") + .1; X("glass", k - .02, .20, .9); X("tool", k, .30, 1.1, hit=True); X("pan", k + .55, .34, 1.1, hit=True)
k = w(5, "lost") - .05; X("crack", k - .35, .35, .8); X("rbreak", k, .70, .7, room=.1); [X(("rock3", "rock9", "rock5", "st3", "slam")[i % 5], k + .18 + .17 * i, .62 - .05 * i, .62 + .04 * (i % 3), (-.4, .4, 0)[i % 3], .15) for i in range(10)]; X("boom", k + .30, .42, .8, fo=.6, b=1.7); X("goat", k + .85, .75, 1.08, -.3, .08, fo=.05); X("steps", k + .5, .28, 1.25, b=1.5)
k = w(5, "changed") - .05; X("creak", S["5c"] + .5, .28, .7); X("wind", k - .05, .24, .8); X("slam", k + .60, .75, .7, hit=True, room=.12); X("gslam", k + .60, .55, .7, hit=True); X("st3", k + .72, .34, .8)
k = w(5, "one", 4); run("appl", k - .25, S["6a"] + .1, .34, 1.0, fi=.25, fo=.2); [X("thud", k + .22 + .42 * i, .22, 1.1, hit=True) for i in range(3)]
# 6 space
hum(S["6a"], w(6, "practice") + .05, .30, 1.25); k = w(6, "practice") + .02; X("clang", k, .55, .8, hit=True, room=.2); X("pan4", k + .03, .35, .9, hit=True); X("whw", k + .15, .16, 1.0)
# 7 the diary, the boat
X("paper3", w(7, "a") - .05, .45); X("page", w(7, "a") + .18, .30); X("eat", w(7, "diary") + .28, .32); run("row", S["7b"], S["7c"] + .1, .24, 1.0, fi=.2, fo=.3); run("pencil", S["7b"] + .1, w(7, "day") - .1, .40, 1.0, fi=.05, fo=.1); X("page", w(7, "day", 2) + .1, .26)
run("row", S["7c"], S["8a"], .42, .95, fi=.1, fo=.2); [X("swim", S["7c"] + .35 + .98 * i, .34, .9 + .05 * (i % 2), (-.2, .2)[i % 2]) for i in range(4)]; X("creak2", S["7c"] + 1.6, .20, .8)
# 8 the red paint, the king
X("wind", S["8a"] + 1.1, .28, .75); X("drag1", S["8a"] + 1.6, .22, .8, fo=.3); run("camp", S["8b"], S["8c"], .22, 1.0, fi=.1, fo=.2); run("brush", S["8b"] + .15, S["8b"] + .95, .34, .9, fi=.03, fo=.1); run("brush", S["8b"] + 1.0, S["8b"] + 1.6, .30, 1.0, fi=.03, fo=.1); X("knob2", w(8, "friends") - .08, .2); X("steps", S["8b"] + 3.0, .22, b=1.0)
# 9 not slaves
X("thud", S["9a"] + .1, .24, 1.0, hit=True); run("camp", S["9b"], S["9c"], .34, 1.0, fi=.2, fo=.3); X("leaves", S["9b"] + .5, .20); X("rooster" if "rooster" in Z else "bird", S["9b"] + .15, .16, b=1.6, fo=.3); X("eat", w(9, "bakeries") + .42, .34, .95); X("goat", w(9, "bakeries") + .05 + .62, .45, 1.15, .3, .05, fo=.05) if False else None; run("lfan", S["9c"], S["10a"], .22, .8, fi=.2, fo=.2); X("crow", S["9c"] + 1.45, .22, 1.0, .4, .3)
# 10 copper and sand
X("goat", w(10, "it") + .22, .60, 1.0, .2, .05, fo=.05); run("hsaw", S["10b"] + .05, S["10c"], .36, .9, fi=.05, fo=.05); run("sprk", S["10b"] + .4, S["10c"], .20, .9, fi=.1, fo=.1); run("hsaw", S["10c"], S["11a"] - .05, .46, .8, fi=.03, fo=.08, a=2.0) if False else run("hsaw", S["10c"], S["11a"] - .05, .48, .8, fi=.03, fo=.08); run("sprk", S["10c"], S["11a"], .26, .8, fi=.05, fo=.1)
# 11 the sledge
k = S["11a"] + .45; X("slam", k, .80, .75, hit=True, room=.05); X("thunk2", k + .02, .5, .7, hit=True); X("creak2", k + .14, .34, .8)
run("drag1", S["11b"], S["11b"] + 1.4, .30, .9, fi=.1, fo=.1); run("drag3", S["11b"] + 1.35, S["12a"], .30, .85, fi=.1, fo=.15); run("pour", S["11b"] + .05, S["11b"] + 1.95, .40, 1.0, fi=.05, fo=.15); run("water1", S["11b"] + 1.9, S["12a"], .26, 1.0, fi=.1, fo=.2); k = w(11, "half"); X("thud", k + .33, .32, 1.1, hit=True); X("clink", k + .46, .34, 1.1, hit=True); X("cork", k + .1, .2)
# 12 ramps
run("drag3", S["12a"], S["12a"] + 1.6, .34, .8, fi=.05, fo=.15); run("drag1", S["12a"] + 1.5, S["12b"], .30, .75, fi=.1, fo=.1); X("creak", S["12a"] + .4, .24, .9); X("steps", S["12a"] + .1, .26, .9); [X("drag", S["12b"] + .36 * i - .42, .34, 1.15 - .1 * (i % 3)) for i in range(4)]; X("pop", w(12, "nobody") + .05, .30, .9); X("goat", w(12, "sure") + .28, .5, 1.12, .3, .05, fo=.05)
# 13 the myths
run("drag3", S["13a"] + .05, S["13a"] + .85, .60, .65, fi=.05, fo=.1, room=.2); X("zom", w(13, "myths") + .22, .42, .95, 0, .2, b=.9, fo=.2); X("gasp", w(13, "myths") + .34, .26, 1.3, fo=.1); X("zom3", w(13, "opened") + .1, .20, 1.15, .4); X("match", w(13, "lived") - .05, .32); run("appl", w(13, "seventy") + .2, S["14a"] + .1, .30, 1.0, fi=.15, fo=.25)
# 14, 15 power, razor
X("click", w(14, "power") - .05, .34, .8, hit=True); X("click", w(14, "station") + .25, .34, .75, hit=True); X("knob2", w(14, "wires") - .1, .22); X("goat", w(14, "wires") + .30, .55, .95, .3, .05, fo=.05)
X("buckle", w(15, "razor") - .02, .34, 1.1); X("buckle", w(15, "sharp") + .10, .26, 1.3); X("paper3", S["15b"] + .1, .34); X("lock", w(15, "patent") + .02, .36, .9, hit=True, b=.3); X("sheep", w(15, "joke") + .24, .50, 1.05, .2, fo=.1)
# 16 inside
X("wind", S["16a"] + .5, .34, .7); [X("st4", S["16b"] + .15 + .40 * i, .30, .9 + .05 * (i % 2), room=.35) for i in range(5)]; X("breath3", S["16b"] + .5, .26, 1.1, room=.3, b=1.2, fo=.2); X("sprk", S["16b"] + .3, .14, .9, room=.3, b=1.4, fo=.3); run("lfan", S["16c"], S["17a"], .26, .7, fi=.1, fo=.3); X("steps", S["16c"] + 1.0, .26, .9, room=.5, b=1.4); X("gasp", S["16c"] + .30, .24, fo=.1)
# 17 the king's room
X("wind", S["17a"] + .1, .24, .9); run("row", S["17b"], S["17c"], .36, .9, fi=.1, fo=.2); [X("swim", S["17b"] + .4 + 1.0 * i, .32, .85) for i in range(3)]; X("creak2", S["17b"] + 1.3, .22, .75); X("steps", S["17c"] + .1, .26, .9, room=.45, b=1.0); X("click", S["17c"] + .7, .24, room=.3, hit=True); X("goat", w(17, "empty") + .42, .95, 1.0, .1, .30, fo=.05)
# 18 robbers
run("camp", S["18a"], S["19a"], .24, 1.0, fi=.1, fo=.2); [X("step", S["18a"] + .25 + .52 * i, .26, 1.1 - .05 * (i % 2), .3 - .1 * i, .4, hit=True) for i in range(5)]; [X("chain", S["18a"] + .5 + .9 * i, .16, 1.2, b=.4, fo=.1) for i in range(3)]
# 19 the mystery
run("lfan", S["19a"], S["19b"], .24, .8, fi=.1, fo=.2); X("whup", w(19, "mystery") - .1, .16, .8); [TICK(w(19, "looked") - .3 + .17 * i + .05 * (i % 3), .20, 1.3 + .1 * (i % 3)) for i in range(16)]; [TICK(S["19c"] + .12 * i, .18, 1.5) for i in range(5)]; k = w(19, "hidden"); X("wind", k - .15, .40, .7); X("boom", k + .02, .22, 1.1, b=1.4, fo=.5, room=.3)
# 20 nobody
X("step", S["20a"] + .5, .24, room=.3, hit=True); X("knob", w(20, "inside") + .1, .2, room=.3); X("goat", w(20, "for") + .22, .55, .92, .3, .2, fo=.05); X("sheet" if False else "paper", w(20, "famous") + .1, .16); X("steps", S["20b"] + .9, .24, b=1.0); X("pop", w(20, "secret") + .03, .32); run("appl", w(20, "february") + .35, S["21a"] + .05, .20, 1.0, fi=.15, fo=.15)
# 21 people
X("whdn", w(21, "who") + .35, .12, .8); k = w(21, "people"); run("appl", k - .05, S["22a"] + .05, .50, 1.0, fi=.10, fo=.35); [X("thud", k + .30 + .449 * i, .26, .9 + .05 * (i % 2), (-.3, .3)[i % 2], hit=True) for i in range(9)]; X("leaves", w(21, "ropes"), .24); X("eat", w(21, "bread") + .25, .30)
# 22, 23 the job
run("lfan", S["22a"], S["23a"], .24, .8, fi=.15, fo=.2); X("crow", S["22a"] + .25, .20, .95, .5, .3); X("creak", S["22a"] + .5, .16, .9, fo=.2); k = w(23, "me") + .55; X("thunk3", k - .04, .30, 1.1, hit=True); run("drag1", k + .05, DUR, .46, .85, fi=.05, fo=.15); X("goat", k + .40, .95, 1.05, -.3, .05, fo=.05)
# ------------------------------------------------------------------ music
def score():
    B = Band(DUR); n = B.n; s = SC; pz = ("clarinet", "pizzicato-strings")
    B.play(0, s["0b"] - .02, 112, ["Am"], lead=("clarinet",), half=True); B.play(s["3a"], s["4a"] - .05, 112, ["Am", "E"], lead=("clarinet",), half=True, gn=1.05); B.play(s["4a"], s["4c"] - .04, 116, ["Am", "F", "E"], lead=pz); B.play(s["4c"], s["5a"] - .05, 126, ["Am", "F", "C", "E"], lead=("marimba",), gn=1.05)
    B.play(s["5a"], s["5b"] - .05, 112, ["Am", "E"], lead=("clarinet",), half=True); B.play(s["5c"], s["5d"] - .05, 116, ["Am", "F", "G"], lead=("marimba", "clarinet")); B.play(s["5d"], s["6a"] - .05, 126, ["C", "G"], lead=pz, gn=1.05); B.play(s["6a"], w(6, "practice") - .02, 118, ["F", "G"], lead=("vibraphone",) if False else ("clarinet",)); B.seq("trombone", w(6, "practice") + .12, [(0, .22, 57), (.34, .55, 53)], .36, .2, rel=.2)
    B.play(s["7a"], s["7c"] - .05, 112, ["Am", "F", "C", "G"], lead=("marimba", "clarinet")); B.play(s["7c"], s["8a"] - .05, 116, ["Am", "F", "C", "G"], lead=("clarinet", "pizzicato-strings")); B.play(s["8a"], s["8c"] - .05, 108, ["Am", "E", "F", "E"], lead=("clarinet",), half=True); B.play(s["8c"], s["9a"] - .04, 116, ["C"], lead=("trombone",) if False else ("clarinet",), gn=1.1)
    B.play(s["9a"], s["9c"] - .05, 120, ["F", "C", "G", "C"], lead=pz); B.play(s["9c"], s["10a"] - .05, 96, ["Am", "F"], lead=("clarinet",), half=True); B.play(s["10a"], s["12a"] - .05, 118, ["C", "F", "G", "C"], lead=("marimba", "clarinet")); B.play(s["12a"], s["13a"] - .08, 122, ["Am", "F", "G"], lead=pz)
    B.play(s["13b"], s["13c"] - .05, 104, ["Am", "E"], lead=("clarinet",), half=True); B.play(s["13c"], s["14a"] - .05, 126, ["C", "G"], lead=pz); B.play(s["14a"], s["16a"] - .05, 118, ["C", "F", "G", "C"], lead=("marimba", "clarinet")); B.play(s["16a"], s["16c"] - .06, 104, ["Am", "E"], lead=None, half=True); B.play(s["16c"] + .1, s["17c"] - .05, 108, ["F", "C", "G", "Am"], lead=("clarinet",))
    B.play(s["17c"], w(17, "it's") - .08, 100, ["Am"], lead=None, half=True); B.play(s["18a"], s["19a"] - .05, 112, ["Am", "E"], lead=("pizzicato-strings",), half=True); B.play(s["19a"], s["20b"] - .05, 104, ["Am", "F", "C", "E"], lead=("clarinet",), half=True); B.play(s["20b"], s["21a"] - .05, 114, ["Am", "F", "G"], lead=("marimba",)); B.play(s["21a"], s["21b"] - .06, 108, ["Am", "E"], lead=None, half=True); B.play(s["21b"], s["22a"] - .06, 130, ["C", "F", "G", "C"], lead=pz, gn=1.15); B.play(w(23, "me") + .50, DUR - .02, 128, ["C"], lead=pz, gn=1.1)
    for ln, k, m in ((5, "mistakes", 81), (8, "khufu", 84), (12, "ramps", 79), (13, "seventy", 84), (19, "hidden", 88), (20, "secret", 81), (21, "people", 84)): n("glockenspiel", m, v(ln, k) + .04, .5, .30, .2, .4, .2)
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
    L = np.array([10 * np.log10(np.mean(k[a * n:b * n] ** 2) + 1e-12) for a, b in seg]); md = np.median(L); g = np.clip(-.7 * (L - md), -3.0, 2.2); t = []; y = []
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
        ts = [d["t"] for d in WD if d["line"] == i]; a = int(max(0, ts[0] - .1) * SR); b = int(min(DUR, (min([d["t"] for d in WD if d["line"] == i + 1] or [DUR - 1.2]) - .05)) * SR); gap = db(vk[a:b]) - db(xk[a:b]); lo = {4: 11.5, 5: 11.0, 1: 11.0, 2: 11.0}.get(i, 12.5); k = 10 ** (max(-5.0, min(0.0, gap - lo)) / 20); G[a:b] = k; rep.append((i, float(round(gap, 1)), float(round(gap - 20 * np.log10(k), 1))))
    ea = np.sqrt(np.convolve(vo ** 2, np.ones(4800) / 4800, "same")); act = np.convolve(np.clip(ea / .02, 0, 1), np.ones(4800) / 4800, "same"); G = G * act + np.minimum(1.12, G * 1.35) * (1 - act); G[int((DUR - 1.0) * SR):] = .62; n = int(.10 * SR); x = x * np.convolve(G, np.ones(n) / n, "same")[:, None]
    e = np.convolve(ea, np.ones(9600) / 9600, "same"); mu = score(); mu *= 10 ** ((-29.6 - m.integrated_loudness(mu)) / 20); mu = mu * (1 - .42 * np.clip(e / .05, 0, 1))[:, None]; y = np.stack([vo, vo], 1) + x + mu; f = int(.004 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; f = int(.02 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]
    y *= 10 ** ((-13.6 - m.integrated_loudness(y)) / 20); sf.write("/tmp/m2.wav", y, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m2.wav", "-af", "aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=disabled,aresample=48000", "-ar", "48000", "-c:a", "pcm_s16le", out], check=True); z = sf.read(out)[0]
    print("loudness", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "| voice", round(m.integrated_loudness(vo), 1), "effects", round(m.integrated_loudness(x), 1), "music", round(m.integrated_loudness(mu), 1)); print(rep); json.dump({k: v.replace(Q, "") for k, v in nat.USED.items()}, open(HERE + "sounds_used.json", "w"), indent=1); print(len(nat.USED), "recordings used; done"); sf.write("/tmp/m2_fx.wav", x, SR); sf.write("/tmp/m2_mu.wav", mu, SR)
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else HERE + "mix.wav")
