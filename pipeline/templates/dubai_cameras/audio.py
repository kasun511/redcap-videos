# audio.py : the Dubai camera film: real recorded sounds, a small real band, natural voice.   python3 audio.py [out.wav]
import sys, json, re, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat
HERE = "/home/claude/kb/dxb/"; TL = json.load(open(HERE + "timeline.json")); WD = TL["words"]; DUR = TL["dur"]; nw = lambda s: "".join(c for c in s.lower() if c.isalnum()); PI = np.pi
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
    shut=("k:doors/metal-click", 0, None), shut2=("og:typewriter-3", 0, None), typ=("og:typing-1", .1, 1.5), horn=("og:car_horn-1", 0, None), traffic=("fs:traffic-1", 1.0, 3.6), highway=("rb:loop_highway", .5, 3.0), paper=("rb:paper_04", 0, None), paper3=("rb:paper_03", 0, None), belt_=("og:zipper-1", .3, .75), buckle=("k:foley/sword-slide-2", 0, None), mine=("k:impact/mining-3", 0, None), steamr=("rb:air_01", .12, .6))
SKIP = {q for q in os.environ.get('SKIP', '').split(',') if q}
def X(k, at, g=1.0, rate=1.0, pan=0.0, room=0.0, hit=False, a=None, b=None, **q):
    n, p, r = Z[k]
    if at > DUR - .05 or any(e.split('@')[0] == k and abs(float(e.split('@')[1]) - at) < .15 for e in SKIP): return
    P(n, max(0, at), g, a=p if a is None else a, b=r if b is None else b, rate=rate, pan=pan, room=room, hit=hit, **q)
def run(k, a, b, g, rate=1.0, fi=.05, fo=.12, **q): p = Z[k][1]; X(k, a, g, rate, b=min(Z[k][2] or 9, p + (b - a) * rate), fi=fi, fo=fo, **q)
def CLICK(at, g=1.0, r=1.0): X("shut", at, .75 * g, r, hit=True); X("shut2", at + .05, .45 * g, 1.1 * r, hit=True)      # a camera shutter
def TICK(at, g=.2, r=1.0): X("click", at, g, r, hit=True)
v = w
# 0 the tower bends down
X("creak", .02, .55, .75, fo=.3); X("slamm", .03, .55, .55, hit=True, room=.2); X("gasp", .62, .35, fo=.1); X("knob", 1.3, .15); X("idle", .3, .22, 1.0, b=2.0, fi=.3, fo=.4); k = w(0, "dark"); X("wind", k + .02, .32, .8); X("goat", w(0, "glass") + .55, .8, 1.05, .2, .08, fo=.05)
# 1 four things
run("highway", S["1a"], S["1b"], .42, 1.0, fi=.05, fo=.4); X("horn", S["1a"] + .9, .22, 1.0, -.5, .2)
for i, q in enumerate(("speed", "phone", "seat", "red")): X("pop", w(1, q) - .12, .32, (1, 1.12, .94, 1.2)[i]); 
X("rev", w(1, "speed") + .05, .20, 1.15, fo=.3); X("buckle", w(1, "belt") + .22, .24); X("rat2", S["1c"] + .1, .26); X("step", S["1c"] + .45, .3, .95, hit=True)
# 2, 3, 4 the laser: a light has no sound, so only a very small tick when it goes out
run("idle", S["2a"], S["2b"], .30, 1.1, fi=.2, fo=.2); [TICK(w(2, "tiny") + .30 * i, .16, 1.5) for i in range(7) if w(2, "tiny") + .3 * i < S["2b"]]; run("traffic", S["2b"], S["3a"], .26, fi=.1, fo=.2)
k = w(3, "hits"); X("mine", k, .30, 1.0, hit=True); X("wind", max(w(3, "jumps"), k + .12) - .02, .34, 1.1); X("wind", S["3b"] + .10, .30, .62, .2); X("wind", S["3c"] + .10, .30, 1.35, -.2); [TICK(S["4a"] + .24 * i, .20, 1.4) for i in range(int((S["4b"] - S["4a"]) / .24))]
run("rolling", w(4, "far") - .5, w(4, "far") + .5, .20, 1.0, fi=.15, fo=.2); [X("clock", w(4, "long") - .1, .34, b=1.2, fo=.2)]; run("rev", S["4c"], S["4c"] + 1.3, .40, .95, fi=.05, fo=.25)
# 5 brakes
k = w(5, "braking"); run("rev", S["5a"], k + .1, .26, .95, fi=.05, fo=.1); X("skid", k + .02, .62, 1.0, fi=.02, fo=.4, b=3.7); X("goat", w(5, "tower") + .38, .70, 1.12, .3, .08, fo=.05); X("rat2", S["5b"] + .06, .30, .8); X("rat2", S["5b"] + .42, .26, .75); X("wind", w(5, "seventy") - .2, .28, .8)
# 6, 7 the red light
X("thunk3", w(6, "red") - .02, .30, 1.1, hit=True); run("idle", S["6a"], S["6b"], .20, .95, fi=.1, fo=.3); X("knob2", w(6, "stop"), .26, hit=True); [X("knob", w(6, q) - .10, .24, 1 + .1 * i, hit=True) for i, q in enumerate(("follows", "every", "car"))]
run("idle", S["7a"], S["7b"], .24, 1.0, fi=.05, fo=.05); X("knob2", w(7, "over") + .2, .2); CLICK(S["7b"] + .06, 1.3, .9); [(CLICK(w(7, q, n) - .16, .75, 1 + .06 * i), X("paper", w(7, q, n) + .02, .16)) for i, (q, n) in enumerate((("light", 2), ("car", 2), ("number", 1)))]
# 8 green
run("rev", S["8a"] + .05, S["8a"] + 1.5, .46, .95, fi=.05, fo=.3); X("moto", S["8a"] + .9, .30, 1.0, fi=.2, fo=.3, b=1.5); X("wind", w(8, "green") - .05, .36, .8); run("idle", S["8b"], S["9a"] - .1, .22, 1.1, fi=.1, fo=.3); X("gasp", w(8, "too") + .32, .30, fo=.1)
# 9 the phone
X("step", S["9a"] + .15, .34, hit=True); X("step", S["9a"] + .50, .30, .95, hit=True); [X("pop1", w(9, "dark") + .25 * i, .18, .9 + .08 * i) for i in range(3)]; X("air", w(9, "infrared") - .05, .24, 1.2, fi=.1, fo=.3); CLICK(S["9c"] + .12, 1.2); X("paper3", S["9c"] + .30, .28); run("idle", S["9d"], S["10a"], .22, 1.0, fi=.05, fo=.2)
# 10 the computer
X("typ", S["10a"] + .1, .34, b=1.7, fo=.2); X("knob", w(10, "picture") + .1, .24, hit=True); a0, a1 = S["10b"] + .15, .11; [X("click" if i % 2 else "knob2", a0 + a1 * i, .18, .9 + .03 * i, hit=True) for i in range(12)]; X("squish", w(10, "looks") + .1, .2)
# 11 the belt
X("belt_", S["11a"] + .3, .22, .9, fo=.1); X("buckle", w(11, "line") - .02, .40, hit=True); X("pop1", w(11, "hard") - .3, .22, .8); [X("lock", w(11, "three") - .25 + .22 * i, .34, 1 + .08 * i, hit=True, b=.3) for i in range(3)]; CLICK(w(11, "angles") + .4, .8)
# 12 the report
X("wind", S["12a"] + .3, .18, .9); X("lock", w(12, "number") - .05, .32, hit=True); [X("paper", w(12, q), .34, 1 + .1 * i, hit=True) for i, q in enumerate(("time", "place"))]; X("clock", w(12, "time") + .05, .24, b=.8, fo=.1); X("thunk2", w(12, "place") - .02, .26, 1.1, hit=True); X("wind", w(12, "sends") - .06, .50, .75); X("paper3", w(12, "sends"), .30)
# 13 the officer
X("knob2", S["13a"] + .12, .2); X("thunk2", w(13, "wrong") - .06, .52, .85, hit=True); X("typ", S["13b"] + .3, .20, b=1.4, fo=.2); X("lock", w(13, "fine") - .02, .52, .9, hit=True, b=.35); X("thunk3", w(13, "fine"), .30, 1.1, hit=True)
# 14 ding
X("goat", w(14, "phone", 2) + .42, .85, 1.08, .2, .08, fo=.05)
# 15 the price
k = w(15, "thousand"); [X("paper" if i % 2 else "paper3", k - .40 + .11 * i, .26, .95 + .05 * i, (-.3, .3)[i % 2]) for i in range(7)]; [X("thud" if i % 3 == 0 else "knob2", S["15b"] + .05 + .075 * i + .21, .34, .9 + .02 * i, (-.2, .2)[i % 2], hit=True) for i in range(0, 12, 2)]
X("chain", S["15c"] + .12, .50, .95, fo=.3); X("creak", S["15c"] + .55, .36, .8, fo=.2); X("goat", w(15, "days") + .45, .9, 1.0, .2, .1, fo=.05)
# 16 the best trick
X("belt_", w(16, "on") - .42, .26, 1.0, fo=.1); X("buckle", w(16, "on") + .05, .55, hit=True); X("thunk3", w(16, "down") + .20, .34, 1.1, hit=True); run("idle", S["16c"], S["16c"] + 1.3, .26, .95, fi=.05, fo=.4); X("squeak", S["16c"] + .85, .16, 1.0, fo=.1, b=2.0); X("thrush", w(16, "red") + .55, .30, pan=.4); X("lock", w(16, "red") + .38, .24, 1.2, hit=True, b=.25)
# ------------------------------------------------------------------ music
def score():
    B = Band(DUR); n = B.n; s = SC; pz = ("clarinet", "pizzicato-strings")
    B.play(0, s["1a"] - .04, 116, ["Am", "E"], lead=("clarinet",), half=True, gn=1.05); B.play(s["1a"], s["2a"] - .05, 120, ["Am", "F", "C", "G"], lead=pz); B.play(s["2a"], s["4a"] - .05, 116, ["Am", "F", "C", "G"], lead=("marimba", "clarinet")); B.play(s["4a"], s["5a"] - .05, 124, ["F", "G", "C"], lead=("pizzicato-strings",))
    B.play(s["5a"], w(5, "braking") - .02, 124, ["C"], lead=None); B.seq("trombone", s["5b"] + .02, [(0, .22, 57), (.34, .55, 53)], .40, .2, rel=.2); B.play(s["5c"], s["6a"] - .05, 116, ["Am", "E"], lead=("clarinet",)); B.play(s["6a"], s["7a"] - .05, 112, ["Am", "F", "G"], lead=("marimba",)); B.play(s["7a"], s["7b"] - .1, 112, ["Am", "E"], lead=None, half=True)
    B.play(s["7b"] + .5, s["8a"] - .05, 116, ["F", "C"], lead=("pizzicato-strings",)); B.play(s["8a"], s["9a"] - .05, 136, ["C", "G"], lead=("clarinet",), gn=1.05); B.play(s["9a"], s["9c"] - .05, 108, ["Am", "F", "E"], lead=("clarinet",), half=True); B.play(s["9d"], s["11a"] - .05, 118, ["C", "F", "G", "C"], lead=pz); B.play(s["11a"], s["12a"] - .05, 112, ["Am", "F", "C", "G"], lead=("marimba", "clarinet"))
    B.play(s["12a"], s["13a"] - .05, 120, ["F", "G", "C"], lead=("pizzicato-strings",)); B.play(s["13b"], s["14a"] - .08, 112, ["Am", "F", "G"], lead=("clarinet",)); B.play(s["14b"], s["15a"] - .05, 108, ["Am"], lead=None, half=True); B.play(s["15a"], s["15c"] - .05, 104, ["Am", "E"], lead=("clarinet",), half=True); B.play(s["15c"], s["16a"] - .1, 104, ["Am", "E"], lead=None, half=True); B.play(s["16a"], DUR - .02, 124, ["C", "F", "G", "C"], lead=pz, gn=1.05)
    d = w(14, "ding") - .02; n("glockenspiel", 84, d, 1.2, .95, .1, .5, .3); n("glockenspiel", 88, d + .13, 1.4, .95, .1, .5, .3)          # the phone: two notes of a real glockenspiel
    for ln, k, m in ((4, "speed", 81), (11, "line", 84), (13, "fine", 79), (16, "belt", 81), (16, "phone", 84), (16, "stop", 88)): n("glockenspiel", m, v(ln, k) + .04, .5, .30, .2, .4, .2)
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
        ts = [d["t"] for d in WD if d["line"] == i]; a = int(max(0, ts[0] - .1) * SR); b = int(min(DUR, (min([d["t"] for d in WD if d["line"] == i + 1] or [DUR - 1.2]) - .05)) * SR); gap = db(vk[a:b]) - db(xk[a:b]); lo = {0: 11.0, 5: 11.0, 7: 11.0}.get(i, 12.5); k = 10 ** (max(-5.0, min(0.0, gap - lo)) / 20); G[a:b] = k; rep.append((i, float(round(gap, 1)), float(round(gap - 20 * np.log10(k), 1))))
    ea = np.sqrt(np.convolve(vo ** 2, np.ones(4800) / 4800, "same")); act = np.convolve(np.clip(ea / .02, 0, 1), np.ones(4800) / 4800, "same"); G = G * act + np.minimum(1.12, G * 1.35) * (1 - act); G[int((DUR - 1.0) * SR):] = .62; n = int(.10 * SR); x = x * np.convolve(G, np.ones(n) / n, "same")[:, None]
    e = np.convolve(ea, np.ones(9600) / 9600, "same"); mu = score(); mu *= 10 ** ((-29.6 - m.integrated_loudness(mu)) / 20); mu = mu * (1 - .42 * np.clip(e / .05, 0, 1))[:, None]; y = np.stack([vo, vo], 1) + x + mu; f = int(.004 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; f = int(.02 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]
    y *= 10 ** ((-13.6 - m.integrated_loudness(y)) / 20); sf.write("/tmp/m2.wav", y, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m2.wav", "-af", "aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=disabled,aresample=48000", "-ar", "48000", "-c:a", "pcm_s16le", out], check=True); z = sf.read(out)[0]
    print("loudness", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "| voice", round(m.integrated_loudness(vo), 1), "effects", round(m.integrated_loudness(x), 1), "music", round(m.integrated_loudness(mu), 1)); print(rep); json.dump({k: v.replace(Q, "") for k, v in nat.USED.items()}, open(HERE + "sounds_used.json", "w"), indent=1); print(len(nat.USED), "recordings used; done"); sf.write("/tmp/m2_fx.wav", x, SR); sf.write("/tmp/m2_mu.wav", mu, SR)
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else HERE + "mix.wav")
