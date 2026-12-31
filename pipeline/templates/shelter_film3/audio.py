# audio.py : the pyramid film: real recorded sounds, a small real band, natural voice.   python3 audio.py [out.wav]
import sys, json, re, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat
HERE = "/home/claude/kb/sh4/"; TL = json.load(open(HERE + "timeline.json")); WD = TL["words"]; DUR = TL["dur"]; nw = lambda s: "".join(c for c in s.lower() if c.isalnum()); PI = np.pi
def w(line, key, n=1):
    k = 0
    for d in WD:
        if d["line"] == line and nw(d["w"]).startswith(nw(key)):
            k += 1
            if k == n: return d["t"]
    raise KeyError((line, key, n))
SC = {}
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
Z.update(diesel=("esc:2-125520-A", .2, 4.8), gwind=("og:wind-2", 0, None))
Z.update(snore=("esc:2-52001-A", 0, 4.9), snore2=("esc:2-52001-B", 0, 4.9), snore3=("esc:1-20545-A", 0, 4.9), vac=("esc:2-141681-A", .3, 4.8), vac2=("esc:2-141682-A", .3, 4.8), thun=("rb:thunder_01", 0, None))
rr = __import__("random").Random(5)
def bird(*ts):
    for t in ts: X("thrush", t, .13)
def lock(t, g=1.): X("ratchet4", t, .36 * g, .8, 0, .3); X("gate", t + .55, .42 * g, .7, 0, .3, hit=True)
Z.update(rainy=("og:rain-1", .3, None), rainy2=("og:rain-2", .3, None), elec=("og:electric-1", 0, None), hiss=("og:hiss-1", 0, None), hiss2=("og:hiss-2", 0, None), spray=("og:spray-1", 0, None), spray2=("og:spray-2", 0, None), expl=("rb:explosion", 0, None))
def loop(k, a, b, step, g, rate=1.0, fi=.10, fo=.15, **q):
    t = a
    while t < b - .1: run(k, t, min(b, t + step + .12), g, rate, fi=fi, fo=fo, **q); t += step
def motor(a, b, g=.20, r=1.0): loop("lfan", a, b, 3.0, g, r, .25, .25); loop("vac", a, b, 3.0, g * .35, .62 * r, .25, .25)
# 0 night: lamps die one after the other, water keeps coming
motor(0, 1.66, .16, .8); X("knob2", 1.72, .62, .7, .3, .2, hit=True); X("whdn", 1.74, .16, .7); X("knob2", 1.93, .46, .8, -.4, .2, hit=True); X("knob2", 2.06, .40, .6, 0, .3, hit=True); loop("stream", 0, 6.4, 3.0, .32, .75); [X("bubbles", t, .22, .7, p) for t, p in ((2.5, -.3), (4.2, .3), (5.4, 0))]; run("cricket", 2.4, 2.9, .12); run("cricket", 3.4, 3.9, .12); X("splash", 3.2, .16, .6)
# the bunker cut open
X("wind", 6.3, .26, .6); X("boom", 6.4, .20, .7, b=1.5, fo=.6); X("thud", 8.6, .24, .7, hit=True, room=.3); motor(6.6, 12.6, .11, .9); [X("knob", 9.62 + .16 * i, .26, .9 + .05 * i, (-.3, .3)[i % 2], .1, hit=True) for i in range(8)]
# 1 water: the full hole, two wells go down, pumps on, the water sinks
loop("stream", 12.6, 17.4, 3.0, .20, .7); X("bubbles", 13.3, .24, .6); X("bubbles", 15.0, .22, .7)
for t, p in ((17.0, -.5), (17.45, .5)): run("machine", t - .95, t, .30, .9, fi=.06, fo=.1, pan=p); X("gslam", t, .44, .8, p, .1, hit=True); X("gate", t + .02, .24, .9, p, .1, hit=True)
motor(17.35, 20.6, .20, .95); loop("gush", 17.6, 20.5, 1.1, .16, .7, .2, .3); loop("stream", 17.6, 20.6, 2.9, .22, .9)
for t in (20.98, 21.28): X("slam", t, .40, .9, -.3, .05, hit=True); X("clang", t + .02, .18, .8, -.3)
X("gate", 21.68, .28, 1.3, .1, 0, hit=True); X("bubble", 22.0, .26, 1.0, .1); X("click", 22.46, .30, 1.0, .1, hit=True); X("slam", 22.72, .42, .8, .4, .05, hit=True); [X("knob", 22.87 + .11 * i, .18, 1.1 + .06 * i, .4, hit=True) for i in range(4)]; run("cricket", 23.7, 24.2, .16); run("cricket", 24.4, 24.9, .16); motor(21.2, 25.0, .10, .9)
# 2 the wall, the scanner, the red holes
run("gears", 26.2, 27.4, .18, .8, fi=.1, fo=.2, room=.2); X("ratchet2", 28.05, .24, 1.0, .2, .2); loop("fan", 28.2, 31.2, 1.45, .20, 1.3, room=.1); [TICK(28.3 + .085 * i, .10, 1.7) for i in range(33)]
for t in (28.95, 29.35, 29.75, 30.0, 30.55): X("bubble", t, .20, .6, .1, .2)
# the water jet robot
run("gears", 32.75, 33.5, .18, .8, fi=.1, fo=.1, room=.2); loop("spray", 33.5, 35.85, .48, .34, .8, .05, .12); loop("hiss", 33.5, 35.85, .8, .26, .8, .05, .12); rs = __import__("random").Random(8); [X(("st1", "st2", "st3", "st4")[i % 4], 33.7 + .17 * i, .20 + .06 * rs.random(), .8 + .3 * rs.random(), rs.uniform(-.4, .4), .2) for i in range(14)]; X("rock5", 34.4, .24, .7, 0, .2); X("rock3", 35.3, .24, .8, 0, .2); X("clang", 36.2, .24, 1.1, 0, .3)
X("squish", 37.0, .30, .55); X("squish", 37.6, .26, .6); [run("brush", 37.75 + .42 * i, 38.13 + .42 * i, .20, .85, pan=(-.2, .2)[i % 2]) for i in range(3)]
# 3 the wet walls, boards, air, the drying machine
[X("drip", 39.4 + .47 * i + rr.uniform(0, .18), .32, rr.uniform(.8, 1.25), rr.uniform(-.5, .5), .45) for i in range(12)]; run("stream", 41.0, 45.1, .08, 1.1, fi=.8, fo=.3)
[X("thunk2" if i % 2 else "smash", 45.75 + .15 * i, .30, .85 + .04 * i, (-.3, 0, .3)[i % 3], .15, hit=True) for i in range(6)]; X("gate", 46.72, .20, 1.4, .3, .1, hit=True); loop("fan", 46.8, 51.0, 1.45, .16, .9); X("thud", 47.85, .30, .9, .1, .1, hit=True); X("click", 48.02, .28, .9, .1, hit=True); motor(48.1, 51.1, .15, .8); [X("drip", 48.7 + .33 * i, .20, 1.2 + .04 * i, .1, .15) for i in range(7)]
# 4 no signal
for i, t in enumerate((52.44, 53.38, 54.32)): X("knob2", t, .36, 1.3 - .1 * i, (-.2, 0, .2)[i], .1, hit=True); X("whdn", t, .10, 1.1 - .08 * i)
[X("whup", 55.15 + .33 * i, .09, .8) for i in range(6)]; X("wind", 57.15, .24, .8); X("gslam", 57.95, .42, .9, -.2, .1, hit=True); X("gate", 58.0, .28, 1.0, -.2, .1, hit=True); X("drag", 58.05, .24, .9, -.2); run("belt_", 58.6, 59.0, .20, .8); run("rolling", 58.65, 59.95, .20, 1.1, fi=.1, fo=.1); X("click", 60.0, .34, 1.0, -.1, .1, hit=True); X("whup", 60.05, .10, 1.2)
# 5 the hollow drill, cables, the leak
for i, t in enumerate((62.62, 62.98, 63.34)): p = (-.3, 0, .3)[i]; X("driller", t - .22, .42, .85 + .05 * i, p, .15); run("hsaw", t - .1, t + .35, .16, 1.4, fi=.04, fo=.1, pan=p); X("st3", t + .05, .26, .9, p, .2); X("rock9", t + 1.0, .24, .9, p, .2, hit=True); run("rolling", t + .75, t + 1.45, .12, 1.3, fi=.05, fo=.1, pan=p)
loop("hiss2", 64.2, 66.1, .9, .20, .9, .2, .3); loop("hiss", 64.6, 66.1, .9, .12, .7, .2, .3)
# the rubber blocks, the bolts
[X("bookd", 66.2 + .075 * i + .34, .24, .95 + .03 * (i % 3), (-.2, 0, .2)[i % 3], .05, hit=True) for i in range(9)]; X("gate", 67.6, .28, 1.2, 0, .1, hit=True); X("ratchet4", 67.75, .36, 1.0, 0, .1); X("ratchet", 68.25, .24, .9, 0, .1)
# a sound you cannot hear: only soft air, then the leak shows
[X("whup", 69.75 + .28 * i, .05, 1.5) for i in range(6)]; loop("hiss2", 70.8, 73.9, .9, .10, 1.1, .1, .2); X("click", 71.6, .26, 1.1, -.1, .1, hit=True); X("bubble", 71.75, .22, .8); X("ratchet2", 73.92, .30, 1.0, .1, .1); X("click", 74.32, .34, .9, -.1, .1, hit=True)
# 6 the battery
motor(74.85, 80.2, .08, .75); X("creak2", 77.4, .22, .6, 0, .2); [X("knob2", 77.35 + .24 * i, .16, 1.5, 0, .2, hit=True) for i in range(11)]; loop("fry", 77.7, 80.3, 1.2, .20, .8, .2, .2); loop("hiss", 77.9, 80.3, .85, .24, .8, .2, .2); X("creak", 79.3, .26, .6, 0, .2)
X("expl", 80.31, .85, .75); X("boom", 80.33, .62, .7, b=1.8, fo=.7); X("falls3", 80.7, .24, .9, .2, .3); X("clang", 80.95, .20, .8, -.3, .3)
# the battery room
X("creak", 82.75, .26, .7, -.1, .35); X("slamm", 84.02, .62, .75, 0, .35, hit=True); X("gate", 84.04, .40, .7, 0, .35, hit=True); [X("bike", 84.58 + .42 * i, .13, 1.25, -.2, .15) for i in range(3)]; motor(85.05, 86.25, .28, 1.05); run("gwind", 86.2, 88.3, .30, 1.3, fi=.05, fo=.4); loop("air", 86.2, 88.2, .7, .20, .8, .05, .15); bird(87.6)
# 7 the pulse
run("cricket", 88.6, 89.1, .16); run("cricket", 89.3, 89.8, .16); X("whw", 90.16, .20, .5); X("boom", 90.2, .30, .45, b=1.8, fo=.8); X("elec", 90.25, .16, .7); run("gwind", 90.4, 92.6, .22, .7, fi=.6, fo=.2)
for t in (91.05, 91.22, 91.38, 91.52): X("knob2", t, .34, .7, rr.uniform(-.4, .4), .3, hit=True)
X("elec", 93.18, .46, 1.0); X("elec", 93.32, .30, 1.3, .3); X("knob2", 93.2, .50, .7, 0, .2, hit=True); X("fry", 93.4, .22, 1.2); X("whdn", 93.3, .16, .6)
# the steel skin, welding, the honeycomb
for i, t in enumerate([95.55 + .10 * i for i in range(3)] + [95.80 + .11 * i for i in range(6)] + [96.35 + .12 * i for i in range(3)] + [96.70 + .12 * i for i in range(3)]): X(("sheet", "sheet2", "slamm")[i % 3], t, .26, .85 + .05 * (i % 4), (-.3, .3, 0)[i % 3], .25, hit=True)
loop("fry", 97.35, 98.6, .62, .34, 1.5, .03, .08); X("elec", 97.36, .20, 1.4, -.2); X("elec", 97.75, .18, 1.2, .2); loop("gwind", 98.8, 102.0, 3.3, .26, 1.5); loop("fan", 98.8, 102.0, 1.45, .10, 1.2); [X("whw", 99.25 + .44 * i, .05, .6) for i in range(6)]
# 8 the door, the CO2
X("creak", 103.1, .36, .62, 0, .45); X("slamm", 104.04, .72, .70, 0, .4, hit=True); lock(104.2, .8); X("breath3", 105.0, .22, 1.0, 0, .3); X("breath3", 107.2, .20, .95, 0, .3); [X("clock", 105.6 + 1.4 * i, .14, 1.0, 0, .2) for i in range(3)]; [X("click", 105.7 + .42 * i, .20, 1.0 + .06 * i, .1, .1, hit=True) for i in range(1, 7)]
# fresh air through the filters; the power dies; the hand pump
[X("smash", 110.05 + .16 * i, .26, 1.0, (-.2, 0, .2)[i], .1, hit=True) for i in range(3)]; X("click", 110.75, .36, .9, .1, .1, hit=True); motor(110.8, 113.55, .26, 1.05); loop("gwind", 111.2, 113.55, 3.0, .16, 1.4)
X("knob2", 113.62, .55, .7, 0, .35, hit=True); X("whdn", 113.62, .16, .6); X("click", 114.4, .34, .8, -.2, .2, hit=True); t = 114.62
while t < 116.9: run("gears", t, t + .92, .30, .95, fi=.08, fo=.12); t += .88
run("lfan", 114.9, 117.0, .18, 1.0, fi=.4, fo=.3)
# the storm
loop("rainy", 117.0, 121.5, 4.0, .34, 1.0, .15, .3); run("gwind", 117.0, 121.5, .22, .8, fi=.3, fo=.3); X("thun", 118.95, .62, .8); X("knob2", 119.92, .44, .7, 0, .1, hit=True); X("thun", 120.0, .50, .65); X("whdn", 119.95, .10, .7)
# everything wakes up
loop("rainy", 121.5, 127.3, 4.0, .14, .8, .1, .3); X("thun", 124.75, .24, .6); [X("knob", 122.0 + .11 * i, .30, .9 + .07 * i, -.3, .1, hit=True) for i in range(5)]; X("knob2", 122.64, .34, 1.1, 0, .2, hit=True); [X("click", t, .34, .9, p, .1, hit=True) for t, p in ((123.0, -.5), (123.2, .5))]; motor(123.05, 127.3, .17, .95); loop("stream", 123.3, 127.2, 3.0, .14, .9); loop("fan", 124.1, 127.3, 1.45, .20, 1.0)
# the last question; the lights go out again
X("wind", 127.25, .18, .7); motor(127.3, 130.4, .10, .9); [X("knob", 127.72 + .13 * i, .22, 1.0 + .05 * i, (-.3, .3)[i % 2], .1, hit=True) for i in range(8)]; X("knob2", 130.43, .60, .7, 0, .35, hit=True); X("whdn", 130.44, .14, .6)
# ------------------------------------------------------------------ music
def score():
    B = Band(DUR); n = B.n
    B.play(2.3, 6.3, 84, ["Am", "E"], lead=None, half=True); B.play(6.5, 12.5, 112, ["Am", "F", "C", "G"], lead=("marimba",)); B.play(12.8, 16.2, 88, ["Am", "E"], lead=None, half=True); B.play(16.4, 25.0, 116, ["C", "F", "G", "Am"], lead=("marimba", "clarinet")); B.play(25.2, 32.4, 92, ["Am", "F", "Am", "E"], lead=("clarinet",), half=True); B.play(32.8, 38.9, 118, ["C", "G", "Am", "F"], lead=("marimba",))
    B.play(39.3, 45.1, 86, ["Am", "E"], lead=None, half=True); B.play(45.3, 50.9, 116, ["C", "F", "G", "C"], lead=("marimba", "clarinet")); B.play(51.3, 55.0, 90, ["Am", "E"], lead=("clarinet",), half=True); B.play(55.3, 60.6, 114, ["F", "G", "C", "G"], lead=("marimba",)); B.play(60.9, 66.0, 96, ["Am", "E"], lead=None, half=True); B.play(66.3, 74.6, 112, ["C", "Am", "F", "G"], lead=("marimba",)); B.play(75.0, 79.9, 84, ["Am", "E"], lead=None, half=True)
    B.play(81.8, 88.2, 116, ["C", "F", "G", "C"], lead=("marimba", "clarinet")); B.play(88.5, 94.7, 82, ["Am", "F"], lead=None, half=True); B.play(95.0, 101.9, 114, ["F", "G", "C", "Am"], lead=("marimba",)); B.play(102.3, 109.6, 84, ["Am", "F", "Am", "E"], lead=("clarinet",), half=True); B.play(110.0, 113.5, 114, ["C", "G"], lead=("marimba",)); B.play(114.6, 116.9, 100, ["Am"], lead=("clarinet",), half=True)
    B.play(117.3, 121.4, 80, ["Am", "E"], lead=None, half=True); B.play(121.9, 127.2, 118, ["F", "G", "C", "G"], lead=("marimba", "clarinet")); B.play(127.4, 130.3, 112, ["C", "F"], lead=("marimba",))
    for t, m in ((22.5, 84), (38.7, 79), (60.05, 84), (74.35, 84), (102.0, 79), (126.3, 88)): n("glockenspiel", m, t, .5, .28, .2, .4, .2)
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
        ts = [d["t"] for d in WD if d["line"] == i]; a = int(max(0, ts[0] - .1) * SR); b = int(min(DUR, (min([d["t"] for d in WD if d["line"] == i + 1] or [DUR - 1.2]) - .05)) * SR); gap = db(vk[a:b]) - db(xk[a:b]); lo = {4: 11.5, 5: 11.0, 1: 11.0, 2: 11.0}.get(i, 12.5); k = 10 ** ((max(-5.0, gap - lo) if gap < lo else min(5.0, max(0.0, gap - 16.0))) / 20); G[a:b] = k; rep.append((i, float(round(gap, 1)), float(round(gap - 20 * np.log10(k), 1))))
    ea = np.sqrt(np.convolve(vo ** 2, np.ones(4800) / 4800, "same")); act = np.convolve(np.clip(ea / .02, 0, 1), np.ones(4800) / 4800, "same"); G = G * act + np.minimum(1.12, G * 1.35) * (1 - act); G[int((DUR - 1.0) * SR):] = .62; n = int(.10 * SR); x = x * np.convolve(G, np.ones(n) / n, "same")[:, None]
    e = np.convolve(ea, np.ones(9600) / 9600, "same"); mu = score(); mu *= 10 ** ((-29.6 - m.integrated_loudness(mu)) / 20); mu = mu * (1 - .42 * np.clip(e / .05, 0, 1))[:, None]; y = np.stack([vo, vo], 1) + x + mu; f = int(.004 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; f = int(.02 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]
    y *= 10 ** ((-12.75 - m.integrated_loudness(y)) / 20); sf.write("/tmp/m2.wav", y, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m2.wav", "-af", "aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=disabled,aresample=48000", "-ar", "48000", "-c:a", "pcm_s16le", out], check=True); z = sf.read(out)[0]
    print("loudness", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "| voice", round(m.integrated_loudness(vo), 1), "effects", round(m.integrated_loudness(x), 1), "music", round(m.integrated_loudness(mu), 1)); print(rep); json.dump({k: v.replace(Q, "") for k, v in nat.USED.items()}, open(HERE + "sounds_used.json", "w"), indent=1); print(len(nat.USED), "recordings used; done"); sf.write("/tmp/m2_fx.wav", x, SR); sf.write("/tmp/m2_mu.wav", mu, SR)
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else HERE + "mix.wav")
