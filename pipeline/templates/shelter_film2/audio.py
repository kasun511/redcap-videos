# audio.py : the pyramid film: real recorded sounds, a small real band, natural voice.   python3 audio.py [out.wav]
import sys, json, re, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat
HERE = "/home/claude/kb/sh3p/"; TL = json.load(open(HERE + "timeline.json")); WD = TL["words"]; DUR = TL["dur"]; nw = lambda s: "".join(c for c in s.lower() if c.isalnum()); PI = np.pi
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
# 0: the hatch slams, down through the ground
X("creak2", 0., .24, .7, b=3.70); X("slamm", .33, .95, .60, 0, .1, hit=True); X("boom", .34, .60, .7, b=1.7, fo=.7); X("gate", .36, .5, .6, 0, .2, hit=True); run("cricket", .85, 1.3, .14); run("drag3", 1.15, 2.2, .46, .75, fi=.12, fo=.3); X("rock5", 1.3, .22, .7); X("st2", 1.55, .24, .8); X("thud", 2.12, .36, .7, hit=True, room=.3); run("lfan", 2.0, 3.0, .18, .8, fi=.3, fo=.2, room=.2)
# 1959: mugs, rings
for t in (3.55, 3.95): X("clink", t, .34, 1.0 + .1 * (t > 3.8), .15 if t < 3.8 else -.1, .15, hit=True)
X("knob", 4.75, .22, 1.5, -.3, .15); X("pop", 5.35, .16, 1.0)
# the door
X("creak", 7.30, .42, .62, 0, .45); X("slamm", 8.24, .80, .70, 0, .4, hit=True); X("boom", 8.26, .22, .8, b=1.4, fo=.5); lock(8.40); [X("shut", 8.6 + .22 * i, .28, .7, 0, .3, hit=True) for i in range(3)]
# clothes and dust
for t, g in ((11.95, .34), (12.45, .32), (12.95, .32), (13.75, .48)): X("bookd", t, g, .75, 0, .2, hit=True); X("paper3", t - .25, .16, .6)
run("sprk", 13.5, 15.4, .10, 1.3, fi=.3, fo=.6); X("whup", 14.5, .10, 1.4)
# nobody opens the door, phone dies, radio
X("thud", 18.62, .30, .55, 0, .5, hit=True); X("thud", 18.95, .24, .55, 0, .5, hit=True); X("knob2", 20.88, .30, 1.2, .2, .15, hit=True); X("whdn", 20.86, .10, .9); X("knob", 21.28, .30, 1.0, -.1, .2, hit=True); run("fry", 21.35, 22.6, .10, 1.3, fi=.05, fo=.3); run("fry", 22.7, 23.9, .07, 1.35, fi=.1, fo=.3)
# heat: thermometer, five bulbs
run("fire", 24.6, 28.4, .07, .6, fi=.8, fo=.6); [X("click", 25.1 + .28 * i, .11, 1.3 + .04 * i, .2, .1, hit=True) for i in range(9)]
for i, t in enumerate((29.0, 29.45, 29.9, 30.35, 30.8)): X("knob2", t, .30, 1.0 + .06 * i, (-.3, -.3, -.3, .3, .3)[i], .25, hit=True)
run("fan", 29.1, 32.6, .10, .6, fi=.6, fo=.3)
# wet walls
[X("drip", 32.95 + .43 * i + rr.uniform(0, .16), .30, rr.uniform(.8, 1.25), rr.uniform(-.5, .5), .45) for i in range(8)]; run("stream", 33.6, 36.5, .10, 1.1, fi=.7, fo=.3)
# the pump, day and night
t = 36.65
while t < 40.7: run("gears", t, t + 1.05, .28, .9, fi=.08, fo=.12); t += 1.0
run("lfan", 36.6, 40.95, .22, 1.0, fi=.3, fo=.3); [X("knob2", t, .26, .9, 0, .3, hit=True) for t in (38.66, 39.48, 40.29)]
# the Navy shelter
run("fan", 40.95, 49.35, .16, .8, fi=.4, fo=.4, room=.3) ; run("lfan", 44.8, 49.3, .14, .9, fi=.6, fo=.4, room=.3); X("steps", 41.3, .22, .9, 0, .5); X("steps", 43.0, .16, .85, 0, .5)
[X("pop1" if i % 2 else "pop", 46.45 + 1.35 * i / 34, .10, .9 + .012 * i, (-.5, .5)[i % 2]) for i in range(0, 34, 2)]
# the bucket
X("creak2", 50.2, .16, 1.1, 0, .2); X("paper", 51.4, .30, .8, -.2, .2); X("squish", 51.5, .16, .8); X("bookd", 52.63, .40, .7, .1, .3, hit=True); X("pan4", 52.92, .50, .7, .1, .35, hit=True); X("pan", 53.02, .30, .7, .1, .35); X("knob2", 54.38, .36, .8, 0, .4, hit=True)
# water
[X("clink", 56.25 + .16 * i, .20, .8 + .05 * i, .4 - .1 * i, .15, hit=True) for i in range(8)]; X("drag", 58.55, .22, 1.5, -.3, .1); X("drag", 59.35, .22, 1.5, .3, .1); X("clink", 59.0, .28, 1.1, 0, .15, hit=True); X("bookd", 59.85, .18, 1.2, .1, .1, hit=True); X("bookd", 60.05, .18, 1.0, .1, .1, hit=True); X("pour2", 58.9, .18, 1.0)
# beans, the opener, scissors, plaster, two openers
[X("pan4" if i % 2 else "clink", 62.15 + .16 * i, .28, .85 + .06 * i, (-.1, .1)[i % 2], .15, hit=True) for i in range(6)]
X("knob", 64.30, .26, .9, .1, .15, hit=True); run("gears", 64.55, 65.65, .22, 1.3, fi=.05, fo=.05); X("squeak", 65.2, .12, 1.1); X("pan4", 65.94, .50, .9, .2, .2, hit=True); X("pan", 66.05, .24, 1.0, .25, .2); [X("buckle", 66.62 + .45 * i, .30, 1.5, -.1, .1) for i in range(2)]; X("tool", 67.62, .26, 1.1, -.1, .15, hit=True); X("bookd", 67.75, .22, 1.1, .3, .1, hit=True); X("paper3", 67.95, .16, 1.3)
for t in (69.05, 69.35): X("tool9", t, .34, 1.0 + .1 * (t > 69.2), 0, .15, hit=True); X("thunk3", t, .22, 1.2, 0, .1, hit=True)
# the night: a real snore, then a real vacuum cleaner
X("snore", 70.95, .30, 1.0, -.1, .25, b=2.6, fo=.3); X("snore2", 73.1, .20, .95, -.1, .25, b=2.0, fo=.3); run("vac", 74.75, 76.75, .26, .95, fi=.25, fo=.25, room=.2)
# nothing to do
run("fan", 76.85, 78.6, .10, .6, fi=.2, fo=.2); [X("knob2", t, .20, 1.3, .2, .2, hit=True) for t in (77.09, 77.60, 77.76)]; run("pencil", 78.75, 80.72, .30, 1.0, fi=.04, fo=.1)
[X("paper3", 81.12 + .10 * i, .13, 1.5 + .05 * i, (-.1, .1)[i % 2]) for i in range(8)]; [X("shut2", 82.05 + .13 * i, .15, 1.3, 0) for i in range(10)]; X("paper", 83.22, .40, 1.2); X("page", 83.30, .34, 1.2); X("paper3", 83.45, .24, 1.0)
# day 14: the meter
run("gwind", 84.0, 88.2, .20, 1.0, fi=.5, fo=.6); run("gwind", 87.9, 92.1, .20, 1.05, fi=.5, fo=.4); t = 84.1
while t < 91.9: TICK(t, .17, 1.5); t += (.10 if t < 85. else .10 + .5 * min(1, (t - 85.) / 2.) if t < 87.5 else .8) * (.45 + 1.1 * rr.random())
[TICK(90.86 + .05 * i, .16, 1.5) for i in range(3)]; [TICK(91.47 + .06 * i, .16, 1.5) for i in range(2)]
# the hatch opens on a grey garden, vegetables
X("creak", 92.52, .34, .8, 0, .2); X("slamm", 93.14, .44, .85, 0, .1, hit=True); run("gwind", 92.1, 97.35, .32, .9, fi=.4, fo=.4); [TICK(95.0 + .30 * i + rr.uniform(0, .1), .14, 1.5) for i in range(7)]; X("whdn", 95.05, .08, .8)
# a sunny garden
bird(97.6, 98.6, 100.9, 102.7, 103.7); X("creak", 98.72, .22, 1.0, 0, .1); X("slamm", 99.34, .34, 1.0, 0, .1, hit=True); X("thud", 100.05, .44, .8, .3, 0, hit=True); X("bookd", 100.55, .26, .9, .3, 0, hit=True); X("gate", 101.55, .26, 1.4, -.4, 0, hit=True); X("gate", 101.85, .26, 1.5, -.3, 0, hit=True); [X("pop1", 99.0 + .26 * i, .08, 1.1 + .04 * i) for i in range(8)]
# one table, two stools
run("lfan", 104.25, 108.4, .10, .7, fi=.3, fo=.4, room=.2); X("drag", 106.55, .34, .9, .3, .3); X("thunk3", 107.48, .26, .9, .3, .3, hit=True); X("clink", 107.75, .30, 1.0, .1, .25, hit=True); X("knob2", 108.40, .44, .7, 0, .45, hit=True)
# ------------------------------------------------------------------ music
def score():
    B = Band(DUR); n = B.n
    B.play(.9, 6.6, 100, ["C", "Am", "F", "G"], lead=("clarinet",), half=True); B.play(6.9, 10.1, 88, ["Am", "E"], lead=None, half=True); B.play(10.3, 24.1, 116, ["C", "F", "G", "Am"] * 2, lead=("marimba",)); B.play(24.3, 36.5, 112, ["Am", "F", "C", "G"] * 2, lead=("marimba", "clarinet"))
    B.play(36.7, 40.8, 118, ["C", "G"], lead=("marimba",)); B.play(41.0, 49.3, 104, ["Am", "F", "Am", "E"], lead=("clarinet",), half=True); B.play(49.5, 54.2, 96, ["C", "G"], lead=("clarinet",), half=True); B.play(55.2, 70.7, 118, ["C", "Am", "F", "G"] * 2, lead=("marimba", "clarinet"))
    B.play(76.9, 83.1, 80, ["Am", "F"], lead=("clarinet",), half=True); B.play(84.1, 92.0, 90, ["Am", "F", "Am", "G"], lead=None, half=True); B.play(92.1, 97.2, 88, ["Am", "E"], lead=None, half=True); B.play(97.4, 104.1, 116, ["C", "F", "G", "C"], lead=("marimba", "clarinet")); B.play(104.4, 108.3, 88, ["F", "C"], lead=("clarinet",), half=True)
    for t, m in ((5.35, 84), (14.6, 79), (69.4, 76), (87.7, 84), (102.3, 88)): n("glockenspiel", m, t, .5, .28, .2, .4, .2)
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
