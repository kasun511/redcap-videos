# audio.py: a real beat at 110 BPM (recorded drum machines, bass, keys), every cut and every effect sits on it
import sys, json, numpy as np, soundfile as sf, subprocess; sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat, os
import importlib.util; S_ = importlib.util.spec_from_file_location("old", "/home/claude/kb/sh4/audio.py")
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; TL = json.load(open(HERE + "timeline.json")); DUR = TL["dur"]; BT = 60 / 110; ES = Q + "npm/x_storytype_sounds-earshot/package/files/"
_find = nat.find
def find(n): return ES + n[3:] + ".mp3" if n.startswith("es:") else _find(n)
nat.find = find; nat.src.cache_clear()
fx = Track(DUR); mu = Track(DUR); rng = np.random.default_rng(3)
def X(name, t, g=1., rate=1., pan=0., room=0., hit=False, a=0., b=None, hp=0, lp=0, fi=.003, fo=.05): fx.put(R("es:" + name if ":" not in name else name, a, b, rate, hp, lp, fi, fo), t, g, pan, room, hit)
def rise(name, t_end, g, rate=1., **k): x = R("es:" + name, 0, None, rate, fo=.02); fx.put(x, t_end - len(x) / SR, g, 0, .1) if t_end > len(x) / SR else fx.put(x[int(len(x) - t_end * SR):], 0, g)
D8, D9 = "808/", "909/"
def dr(k, t, g, pan=0., room=.05):
    if 0 <= t < DUR - .05: mu.put(drum(k), t, g, pan, room)
def nt_(i, m, t, d, g, pan=0., room=.12, rel=.06):
    if 0 <= t < DUR - .05: mu.put(note(i, m, d, rel), t, g, pan, room)
PROG = [33, 33, 29, 31]       # A A F G
RIFF = [(0, 0), (.75, 0), (1.5, 12), (2.5, 0), (3, 7), (3.5, 10)]
KEYS = {33: (57, 60, 64, 67), 29: (57, 60, 65, 69), 31: (55, 59, 62, 65)}
HOOK = [(0, 69), (.5, 72), (.75, 76), (1.5, 74), (2, 72), (2.75, 69), (3.25, 67)]
def beat(b0, b1, kick=True, clap=True, hats=True, bass=True, keys=True, hook=False, g=1.):
    q = b0
    while q < b1 - 1e-6:
        t = q * BT; p = q % 4; bar = int(q // 4); rt = PROG[bar % 4]
        if kick and p in (0, .75, 2.5): dr(D9 + "36", t, (.62 if p == 0 else .46) * g)
        if kick and p == 2: dr(D9 + "36", t, .50 * g)
        if clap and p in (1, 3): dr(D8 + "39", t, .34 * g, 0, .16); dr(D9 + "38", t, .20 * g)
        if hats: dr(D8 + "42", t, (.17 if (q * 2) % 1 == 0 else .10) * g, .22)
        if hats and p in (.5, 1.5, 2.5, 3.5): dr(D9 + "46", t, .085 * g, -.2)
        if bass:
            for a, s in RIFF:
                if abs(p - a) < 1e-6: nt_("electric-bass", rt + s, t, .30 if a != 2.5 else .42, .62 * g, 0, .03)
        if keys and p in (.5, 1.75, 3.25): [nt_("electric-piano", m, t + .004 * i, .16, .20 * g, .25, .16) for i, m in enumerate(KEYS[rt])]
        if hook:
            for a, m in HOOK:
                if abs(p - a) < 1e-6: nt_("marimba", m, t, .2, .36 * g, -.28, .22); nt_("pizzicato-strings", m - 12, t, .2, .20 * g, .3, .2)
        q += .25
def song():
    beat(0, 2.5, clap=False, keys=False, g=.85); beat(2.5, 8.5, hook=True); beat(8.5, 11.25, kick=False, clap=False, keys=True, hats=True, g=.7)
    beat(12.5, 17.75, hook=False); beat(17.75, 19.25, kick=False, bass=False, clap=False, keys=False, g=.8); [dr(D8 + "38", (18 + .25 * i) * BT, .10 + .035 * i) for i in range(6)]
    beat(20.5, 30, hook=True, g=1.05); beat(30, 34, hook=False, g=.95); [dr(D8 + "38", (34 + .25 * i) * BT, .12 + .05 * i) for i in range(4)]
    beat(35, 42.75, hook=True); beat(43, 45.5, kick=False, clap=False, bass=False, keys=False, hats=True, g=.7); beat(45.5, 53.5, hook=False); beat(54, 59.25, keys=False, hats=True, g=1.05)
    beat(59.5, 62, kick=False, clap=False, bass=False, g=.7); [dr(D8 + "38", (61 + .25 * i) * BT, .10 + .05 * i) for i in range(4)]; beat(62.25, 67.5, hook=True, g=1.05); beat(67.75, 72.75, hook=False); beat(72.75, 83, hook=True)
    beat(83, 86, kick=True, clap=False, bass=False, keys=False, g=.9); beat(86, 92.5, hook=False, g=1.05); [dr(D8 + "38", (92.5 + .25 * i) * BT, .10 + .05 * i) for i in range(5)]; beat(93.75, 97, hook=True, g=1.1); beat(97, 102.25, hook=False, bass=True, keys=False, g=.85)
    beat(102.5, 111.5, hook=True, g=1.1); [nt_("sweep-pad", m, 106.5 * BT, 2.6, .20, 0, .3, .6) for m in (45, 57, 64)]; [nt_("electric-piano", m, 111.5 * BT, .7, .34, .1, .3) for m in (57, 60, 64, 69)]; nt_("electric-bass", 33, 111.5 * BT, .8, .7); dr(D9 + "36", 111.5 * BT, .6); dr(D9 + "49", 111.5 * BT, .16, .1, .3)
    for b in (35, 54, 62.25, 93.75, 102.5): dr(D9 + "49", b * BT, .18, .1, .3)
    for b in (2.5, 12.5, 20.5): dr(D9 + "49", b * BT, .20, .1, .3)
    [nt_("sweep-pad", m, 8.5 * BT, 1.9, .20, 0, .3, .5) for m in (45, 57, 64)]
song()
# ---- effects, on the beat
X("slide-panel", .02, .34, .9, .1); X("shine-glint", .10, .30, 1., .1, .2); X("whoosh_fast-tight", 1.24, .50, 1., 0, .1, True); X("sub_drop-punch", 1.40, .62); X("impact-deep", 1.40, .34, 1.1)
X("cards-shuffle", 1.62, .52, 1.12, .1, .1, b=1.35); X("flick-paper", 2.18, .40, 1.1, .3); X("flick-paper", 2.45, .40, 1.25, -.2); X("flick-paper", 2.72, .40, 1.4, .3)
X("whoosh_fast-crisp", 2.96, .46, 1., 0, .1, True); [X("click-snap", 3.0 + .1364 * i, .34, .85 + .09 * i, (-.3, .3)[i % 2], .15, True) for i in range(5)]; X("shine-air", 3.6, .20, 1., .2, .2)
X("swish-soft", 4.60, .42, .9, 0, .1, True); [X("tick-key", 4.64 + .1364 * i, .28, 1.1 - .08 * i, (.3, -.3)[i % 2], .1, True) for i in range(4)]; X("toggle-latch", 5.15, .42, .9, 0, .1, True)
X("power_down-fall", 5.98, .44, .9, 0, .2); X("sigh-person", 6.28, .16, 1., 0, .2, b=.5)
X("whoosh_fast-heavy", 6.80, .48, 1., 0, .1, True); X("slide-panel", 6.86, .50, 1.1); X("pro_click-snap", 6.82, .42, .8, 0, .1, True); X("fax-machine", 6.98, .26, 1.2, .1, .05, a=.3, b=1.6, hp=200); X("toggle-latch", 8.05, .52, .8, 0, .12, True)
X("swish-fast", 8.18, .40, 1., 0, .1, True); X("elevator-ding", 99, .1) if 0 else None; X("switch-electronic", 8.9, .30, .8, .1, .1)
[X("tick-metal", 9.27 + .0341 * i, .40, .9 + .05 * i, -.4 + .11 * i, .15, True) for i in range(8)]; X("click-tink", 9.545, .30, 1.1, 0, .2, True)
rise("riser-snatch", 10.60, .52); X("cut_hit-air", 9.80, .32, 1., 0, .1, True)
X("zap-laser", 10.62, .30, .7); X("og:electric-1", 10.62, .70, 1.05, 0, .15, b=.55); X("impact-blast", 10.636, .56, 1.1); X("sub_drop-pro", 10.636, .50)
X("whoosh_big-thump", 11.18, .52, 1., 0, .1, True); X("power_up-rise", 11.2, .42, 1.0, 0, .2); [X("ui_pop-blip", 11.5909 + .1364 * i, .26, .9 + .12 * i, (-.35, .35)[i % 2], .15, True) for i in range(8)]; X("sparkle-burst", 11.6, .16, 1., .2, .25)
# 7 the gold square lifts and turns over: a computer
X("whoosh_fast-crisp", 13.06, .42, 1., 0, .1, True); X("metal-drop", 13.36, .22, 1.5, 0, .15, True); X("rise-air", 13.4, .26, 1.1); X("swish-bright", 14.1, .40, .9, 0, .15, True); X("toggle-latch", 14.72, .36, .9, 0, .1, True); [X("ui_pop-blip", 15.27 + .1364 * i, .30, .9 + .12 * i, (-.3, .3)[i % 2], .15, True) for i in range(5)]; X("power_up-rise", 15.3, .28, 1.2)
# 8 copies
X("whoosh_fast-tight", 16.34, .46, 1., 0, .1, True); X("cards-shuffle", 16.40, .30, 1.2, 0, .1, b=.5); X("laser-beam", 16.78, .12, .8, 0, .2); [X("error-knock", 16.95 + .2727 * i, .34, 1., (-.3, .3)[i % 2], .1, True) for i in (0, 1, 3, 4)]; X("success-click", 17.495, .50, 1., 0, .15, True); X("whoosh_big-gust", 18.0, .34, 1.1, 0, .1, True); X("shine-glint", 18.5, .26, 1., 0, .2)
# 9 the code
X("whoosh_fast-crisp", 19.07, .42, 1., 0, .1, True); [X("dial-click", 19.5 + .0909 * i, .20 + .006 * i, .9 + .03 * i, (-.3, .3)[i % 2], .08, True) for i in range(9)]; [X("lock-latch", 20.18 + .1364 * i, .40, .92 + .05 * i, -.35 + .1 * i, .12, True) for i in range(8)]; X("impact-deep", 21.28, .36, 1.2, 0, .1, True); X("shine-blade", 21.3, .20, 1., .1, .2)
# 10 the gate
X("whoosh_fast-heavy", 21.93, .42, 1., 0, .1, True); rise("rise-tension", 23.44, .30, 1.2); X("gate-metal", 23.10, .40, 1.2, 0, .15, True); X("impact-metal", 23.45, .66, .9, 0, .2, True); X("sub_drop-punch", 23.45, .55); X("buzzer-deny", 23.52, .30, 1., 0, .1); [X("glass-clink", 23.50 + .09 * i, .24, .9 + .08 * i, (-.5, .5)[i % 2], .2, True) for i in range(5)]; [X("tap-glass", 23.98 + .07 * i, .30, .8 + .1 * i, (.5, -.5)[i % 2], .2, True) for i in range(6)]
# 11 the keypad
X("swish-fast", 24.80, .38, 1., 0, .1, True)
for k_, t_ in enumerate((25.36, 26.18, 26.73, 27.27)): X("keyboard-space", t_, .56, .8 + .05 * k_, 0, .08, True); X("drip-bloop", t_ + .30, .22, 1. + .1 * k_, 0, .15, True); X("glitch-short", t_ + .60, .34, .9 + .08 * k_, (-.3, .3)[k_ % 2], .15, True)
X("swish-soft", 26.03, .40, .9, 0, .1, True); X("glitch-scramble", 27.0, .16, 1., .2, .2)
# 12 broken open
X("whoosh_fast-tight", 28.58, .40, 1., 0, .1, True); X("metal-drop", 29.02, .40, .8, 0, .1, True); X("ratchet-wrench", 29.1, .22, .8, 0, .1, b=.35); X("break-crate", 29.45, .56, 1.1, 0, .15, True); X("hit-metal", 29.45, .50, .8, 0, .2, True); [X("warning-pulse", 29.45 + 1.0909 * i, .22, 1., 0, .1, b=.5) for i in range(3)]; X("glitch-dropout", 30.95, .36, .9, 0, .15); X("delete-sweep", 30.95, .46, .9, 0, .15); X("power_down-fall", 31.15, .44, .9, 0, .2)
# 13 yes, the safe
X("whoosh_big-thump", 32.40, .36, 1.1, 0, .1, True); [X("hover_tick-ping", 32.42 + .1364 * i, .26, .9 + .1 * i, 0, .15, True) for i in range(5)]; X("success-triad", 33.15, .46, 1., 0, .2); X("whoosh_fast-heavy", 33.90, .42, 1., 0, .1, True); X("boom-door", 34.64, .46, 1., 0, .2, True); X("shine-sweep", 34.85, .30, 1., 0, .2); X("lock-latch", 35.45, .40, .7, 0, .15, True); [X("click-snap", 35.45 + .1364 * i, .26, .9 + .08 * i, (-.3, .3)[i % 2], .15, True) for i in range(4)]
# 14 the cups
X("whoosh_fast-crisp", 36.93, .36, 1., 0, .1, True); X("pop-mouth", 37.33, .60, .8, 0, .05, True); X("suck-in", 37.45, .44, 1.1, 0, .05); X("flick-paper", 37.60, .46, .9, 0, .05, True); X("slide-paper", 37.98, .56, 1., 0, .05); X("pop-soft", 38.20, .40, 1.1, 0, .05, True); X("swish-soft", 38.60, .34, 1., 0, .1, True); X("shredder-paper", 38.62, .12, 1.3, 0, .05, a=.3, b=1.2); X("note-bubble", 38.99, .24, 1., 0, .2)
# 15 stick together, the sensor
X("paper-page", 39.70, .46, 1.1, 0, .05, True); X("flick-thin", 40.05, .40, 1., .2, .05, True); X("flick-thin", 40.45, .36, 1.1, .2, .05, True); X("hit-slap", 40.90, .40, 1.2, 0, .1, True); X("whoosh_fast-tight", 41.64, .36, 1., 0, .1, True); X("swipe-paper", 41.9, .40, .9, 0, .05); X("toggle-micro", 43.12, .60, .9, 0, .08, True); X("success-click", 43.26, .44, 1.1, 0, .15, True); X("slide-paper", 43.3, .34, .9, 0, .05); X("swipe-paper", 44.5, .40, 1.1, 0, .05)
# 16 two notes
X("whoosh_fast-crisp", 45.25, .30, 1., 0, .1, True); X("toggle-latch", 45.42, .50, .8, 0, .08, True); X("error-double", 45.50, .46, 1., 0, .15); X("sub_drop-punch", 45.50, .40); [X("warning-knock", 45.97 + .2727 * i, .28, 1., 0, .1, True) for i in range(2)]; X("switch-industrial", 46.12, .50, 1., 0, .1, True); X("whoosh_fast-heavy", 46.78, .40, 1., 0, .1, True); X("slide-paper", 46.9, .50, 1.1, 0, .05); X("swipe-paper", 47.35, .44, .9, -.2, .05); X("paper-card", 47.96, .60, .8, -.2, .1, True); X("swish-fast", 48.40, .36, 1., 0, .1, True); X("toggle-micro", 48.80, .56, .9, 0, .08, True); X("success-click", 48.92, .46, 1.1, 0, .15, True)
# 17 the pack, the door, the money
X("swish-soft", 49.43, .30, 1., 0, .1, True); [X("flick-paper", 49.42 + .1364 * (i + 1), .46, .9 + .04 * i, (-.25, .25)[i % 2], .05, True) for i in range(9)]; X("whoosh_fast-tight", 50.64, .36, 1., 0, .1, True); X("slide-panel", 51.12, .56, 1.1, 0, .1); X("lock-latch", 51.17, .44, .9, 0, .1, True); X("slide-paper", 51.42, .46, .8, 0, .05); X("cash_register-open", 51.82, .44, 1., 0, .15, True); X("coins-handful", 52.05, .18, 1., .1, .15)
X("whoosh_fast-heavy", 52.88, .32, 1., 0, .1, True); [X("timer-done", 52.98 + .2727 * i, .13, 1., 0, .15, b=.22) for i in range(4)]; X("suck-in", 53.96, .40, .8, 0, .1); X("slide-paper", 53.98, .52, 1.1, 0, .05); X("door-shut", 54.88, .60, 1.1, 0, .15, True); X("lock-latch", 55.09, .46, .8, 0, .12, True)
# 19 only a secret
X("whoosh_big-thump", 55.93, .44, 1., 0, .1, True); X("shine-glint", 56.2, .26, 1., 0, .2); X("magic-cast", 57.10, .22, 1., 0, .25); X("glass-tap", 57.17, .36, .9, 0, .2, True); X("whoosh_big-gust", 58.25, .34, .9, 0, .1); [X("ui_pop-blip", 59.45 + .2727 * i, .20, .9 + .1 * i, (-.3, .3)[i % 2], .2, True) for i in range(5)]; X("sparkle-burst", 59.5, .18, 1., 0, .25); X("sub_drop-pro", 60.82, .46); X("logo_sting-soft_bloom", 60.82, .18, 1., 0, .2)
def main(out=HERE + "mix.wav"):
    import pyloudnorm as pl; m = pl.Meter(SR); N = int(DUR * SR); vo = sf.read(HERE + "vo.wav")[0]; vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo = filt(vo, 75); vo *= 10 ** ((-16. - m.integrated_loudness(vo)) / 20); a = fx.out(.5)[:N]; b = mu.out(.6)[:N]; a *= 10 ** ((-28.5 - m.integrated_loudness(a)) / 20); b *= 10 ** ((-26.0 - m.integrated_loudness(b)) / 20)
    e = np.sqrt(np.convolve(vo ** 2, np.ones(7200) / 7200, "same")); d = np.clip(e / .05, 0, 1); d = np.convolve(d, np.ones(4800) / 4800, "same"); a *= (1.5 - .5 * d)[:, None]; b *= (1.35 - .5 * d)[:, None]; y = np.stack([vo, vo], 1) + a + b; f = int(.35 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]; y *= 10 ** ((-13.2 - m.integrated_loudness(y)) / 20); sf.write("/tmp/m2.wav", y, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m2.wav", "-af", "aresample=192000,alimiter=limit=0.80:attack=3:release=70:level=disabled,aresample=48000", "-c:a", "pcm_s16le", out], check=True); z = sf.read(out)[0]; print("loud", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "voice", round(m.integrated_loudness(vo), 1), "fx", round(m.integrated_loudness(a), 1), "music", round(m.integrated_loudness(b), 1))
main()
