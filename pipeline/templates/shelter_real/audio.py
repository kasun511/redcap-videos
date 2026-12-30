# audio.py : the pyramid film: real recorded sounds, a small real band, natural voice.   python3 audio.py [out.wav]
import sys, json, re, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat
HERE = "/home/claude/kb/shs/"; TL = json.load(open(HERE + "timeline.json")); WD = TL["words"]; DUR = TL["dur"]; nw = lambda s: "".join(c for c in s.lower() if c.isalnum()); PI = np.pi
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
J2 = json.load(open(HERE + "times2.json")); J3 = json.load(open(HERE + "times3.json"))
# 0: grass, wind and a bird; then the ground closes over us and only a fan is left
run("gwind", 0, 1.3, .40, 1.0, fi=.02, fo=.5); X("thrush", .05, .16, b=None); run("drag3", .75, 2.0, .42, .7, fi=.15, fo=.3); X("st2", 1.0, .26, .8); X("thud", 1.95, .42, .7, hit=True, room=.3); run("lfan", 1.9, 3.9, .22, .8, fi=.4, fo=.2, room=.2)
# digging
run("diesel", 3.72, 7.6, .52, 1.0, fi=.12, fo=.35)
for k, y in ((4.70, -.1), (5.72, 0), (6.72, .2)): X("rbreak", k - .06, .46, .62, y); X("drag", k + .06, .55, .62, y); X("st3", k + .30, .34, .7, y); X("rock9", k + .80, .40, .62, -.5)
# gravel, floor, walls, roof, soil
[X("st%d" % (1 + i % 4), 7.46 + .055 * i, .34, .8 + .06 * (i % 5), (-.5, .4, -.1, .5, 0)[i % 5]) for i in range(13)]; run("sprk", 7.42, 8.25, .30, .7, fi=.05, fo=.15)
for i, t in enumerate(J2["floor"]): X("slam", t, .55, .62 + .03 * (i % 3), (-.2, .2)[i % 2], .15, hit=True)
for i, t in enumerate(J2["outer"]): X("thud" if i % 2 else "slam", t, .60, .68 + .05 * (i % 3), (-.5, -.4, -.3, .5, .4, .3, 0, 0)[i % 8], .15, hit=True)
for i, t in enumerate(J2["part"][::2]): X("thunk2", t, .34, .8 + .05 * (i % 2), (-.3, .3)[i % 2], .15, hit=True)
for i, t in enumerate(J2["roof"]): X("gslam" if i % 2 else "slam", t, .62, .6 + .03 * i, 0, .2, hit=True)
run("chain", 8.2, 10.6, .16, 1.0, fi=.1, fo=.2); run("drag3", 10.75, 12.3, .60, .7, fi=.12, fo=.25); [X("rock%d" % (3, 5, 9)[i % 3], 10.8 + .33 * i, .26, .7, (-.4, .4)[i % 2]) for i in range(4)]; run("leaves", 12.1, 13.0, .34, 1.1, fi=.1, fo=.2) if False else X("leaves", 12.15, .36, 1.1)
# the lid opens
X("boom", 13.08, .34, .8, b=1.6, fo=.5); run("drag1", 13.1, 14.55, .52, .65, fi=.06, fo=.15); X("slam", 14.58, .36, .6, hit=True, room=.2); [X("click", 14.55 + .08 * i, .16, .9 + .05 * i, (-.4, .4)[i % 2], .2, hit=True) for i in range(6)]
# the turn and the door
[X("whup", 15.9 + .52 * i, .09, 1.5) for i in range(3)]; X("creak", 17.35, .32, .62, 0, .4); X("slamm", J3["door"] - .02, .66, .72, 0, .35, hit=True); X("gate", J3["door"], .5, .7, 0, .3, hit=True); X("ratchet4", J3["door"] + .10, .30, .8, 0, .3)
# rooms
for i, t in enumerate(J3["water"]): i % 2 == 0 and X("thunk3", t, .24, 1.15 + .06 * (i % 4), -.4 + .8 * (i % 10) / 9, .25, hit=True)
X("bubbles", 19.4, .30, .9, 0, .2)
for i, t in enumerate(J3["food"]): i % 2 == 0 and X(("clink", "pan4", "clink")[i % 3], t, .20, 1.0 + .07 * (i % 4), .4 - .8 * (i % 6) / 5, .25, hit=True)
run("fan", 22.8, 24.5, .34, .85, fi=.15, fo=.3); run("gears", 22.95, 24.3, .30, .9, fi=.08, fo=.15)
for i, t in enumerate(J3["beds"]): X("smash" if i % 2 else "sheet2", t, .36, .95 + .05 * i, (-.4, .3)[i % 2], .25, hit=True)
for i, t in enumerate(J3["radio"]): X("thunk3", t, .24, 1.2, .2, .2, hit=True)
[TICK(25.35 + .11 * i + .03 * (i % 3), .20, 1.5) for i in range(6)]
# sand, lid, outside again
run("drag3", 26.42, 27.55, .30, 1.3, fi=.05, fo=.25, room=.2); run("sprk", 26.45, 27.6, .55, .8, fi=.05, fo=.3, room=.2); X("gate", J3["lid"], .40, .8, 0, .4, hit=True); X("slamm", J3["lid"] + .55, .44, .85, 0, .1, hit=True); run("gwind", 28.0, DUR, .40, 1.0, fi=.6, fo=.4); X("thrush", 28.75, .30); X("steps", 28.05, .18, 1.0, 0, .4, b=.8)
# ------------------------------------------------------------------ music
def score():
    B = Band(DUR); n = B.n
    B.play(0, 3.7, 92, ["Am", "F"], lead=None, half=True); B.play(3.75, 7.4, 112, ["Am", "E"], lead=("clarinet",), half=True); B.play(7.45, 12.9, 120, ["Am", "F", "C", "G"], lead=("marimba",)); B.play(13.0, 15.2, 104, ["F", "G"], lead=("clarinet",), half=True); B.play(15.25, 19.3, 100, ["Am", "E", "Am"], lead=None, half=True); B.play(19.35, 26.0, 118, ["C", "F", "G", "Am"], lead=("marimba", "clarinet")); B.play(26.1, 28.2, 92, ["Am"], lead=None, half=True); B.play(28.3, DUR - .5, 100, ["C"], lead=("clarinet",), half=True)
    for t, m in ((14.55, 79), (18.45, 76), (29.0, 84)): n("glockenspiel", m, t, .5, .30, .2, .4, .2)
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
