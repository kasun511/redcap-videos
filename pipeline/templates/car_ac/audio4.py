# audio.py: a real beat at 110 BPM (recorded drum machines, bass, keys), every cut and every effect sits on it
import sys, json, numpy as np, soundfile as sf, subprocess; sys.path.insert(0, "/home/claude/kb/snd2"); from nat import *; import nat, os
import importlib.util; S_ = importlib.util.spec_from_file_location("old", "/home/claude/kb/sh4/audio.py")
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; TL = json.load(open(HERE + "timeline.json")); DUR = TL["dur"]; BT = 60 / 110; ES = Q + "npm/x_storytype_sounds-earshot/package/files/"
_find = nat.find
def find(n): return ES + n[3:] + ".mp3" if n.startswith("es:") else _find(n)
nat.find = find; nat.src.cache_clear()
fx = Track(DUR); mu = Track(DUR); rng = np.random.default_rng(3)
SKIP = ("success", "ui_pop", "hover_tick", "note-metal", "error", "zap-laser", "shine", "riser", "rise", "sub_drop", "impact-deep", "power_", "sparkle", "warning")   # tonal effects: the music plays these itself
def X(name, t, g=1., rate=1., pan=0., room=0., hit=False, a=0., b=None, hp=0, lp=0, fi=.003, fo=.05): 
    if name.startswith(SKIP): return
    if name.startswith(("whoosh", "swish")): g *= .32
    fx.put(R("es:" + name if ":" not in name else name, a, b, rate, hp, lp, fi, fo), t, g, pan, room, hit)
def rise(name, t_end, g, rate=1., **k):
    return
    x = R("es:" + name, 0, None, rate, fo=.02); fx.put(x, t_end - len(x) / SR, g, 0, .1) if t_end > len(x) / SR else fx.put(x[int(len(x) - t_end * SR):], 0, g)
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
from tl import S
HOOK2 = [(0, 76), (.5, 74), (1, 72), (1.5, 69), (2.5, 72), (3, 74), (3.5, 69)]; HOOK3 = [(0, 81), (.75, 79), (1.5, 76), (2, 79), (2.75, 76), (3.25, 74), (3.5, 72)]
def tune(b0, b1, H, g=1., hi="marimba", lo="pizzicato-strings"):
    q = b0
    while q < b1 - 1e-6:
        for a, m in H:
            if abs(q % 4 - a) < 1e-6: nt_(hi, m, q * BT, .2, .36 * g, -.28, .22); nt_(lo, m - 12, q * BT, .2, .22 * g, .3, .2)
        q += .25
def roll(b, n=4, g=1.): [dr(D8 + "38", (b + .25 * i) * BT, (.10 + .05 * i) * g) for i in range(n)]
def crash(b, g=.18): dr(D9 + "49", b * BT, g, .1, .3)
def pad(b, n, ms=(45, 57, 64), g=.20): [nt_("sweep-pad", m, b * BT, n * BT, g, 0, .3, .5) for m in ms]
def song():
    beat(0, 1.75, kick=False, clap=False, bass=False, keys=False, g=1.); pad(0, 2); crash(2); beat(2, 7, g=1.); beat(7, 13, hook=True); beat(13, 19, clap=False, keys=False, bass=True, g=.8); roll(20, 4); crash(21); beat(21, 29, hook=True); beat(29, 31, kick=True, clap=False, bass=False, keys=False, g=.8); roll(31, 4, 1.2); crash(32, .24)
    beat(32, 41, hook=True, g=1.05); beat(41, 50); tune(41, 50, HOOK2); crash(50); beat(50, 58.5); tune(53, 58.5, HOOK3, .9); beat(58.5, 64); tune(58.5, 64, HOOK, .9); beat(64, 71, kick=True, clap=True, keys=True, bass=True, g=.9); tune(67, 71, HOOK2, .8); beat(71, 75, clap=False, keys=False, g=.85); roll(74, 4)
    pad(75, 2, (44, 56, 63)); beat(75, 76.75, kick=False, clap=False, bass=False, keys=False, g=.9); crash(77, .24); beat(77, 85, g=1.05); tune(77, 85, HOOK3); beat(85, 95); tune(85, 95, HOOK2); crash(95); beat(95, 106, hook=True, g=1.05)
    pad(106, 4); pad(110, 4, (41, 53, 60)); beat(106, 114, kick=False, clap=True, bass=True, keys=False, g=.75); tune(106, 114, HOOK2, .7, "marimba", "marimba"); beat(114, 117.25, clap=False, g=.9); beat(119.75, 121, g=1.); roll(119, 3, 1.2); crash(121)
    beat(121, 131, hook=True, g=1.); beat(131, 138); tune(131, 138, HOOK2, .9); crash(138); pad(138, 4); pad(142, 4, (41, 53, 60)); beat(138, 147, clap=True, g=.9); tune(138, 147, HOOK3, .9); beat(147, 152, g=1.); tune(147, 152, HOOK, .9); beat(152, 156, clap=False, keys=False, g=.85); roll(156, 8, .8); crash(158, .26)
    beat(158, 173, hook=True, g=1.1); tune(162, 173, HOOK3, .6, "electric-piano", "electric-piano"); pad(173, 4); pad(177, 4, (41, 53, 60)); beat(173, 181, clap=True, g=.85); tune(173, 181, HOOK2, .8); beat(181, 182.75, kick=True, clap=False, bass=False, keys=False, g=.8)
    for b, m in ((183, 33), (185.25, 29), (187, 31), (189, 33)): nt_("electric-bass", m, b * BT, .8, .6)
    for b, m in ((183, (57, 60, 64)), (185.25, (57, 60, 65)), (187, (55, 59, 62)), (189, (57, 60, 64)), (191, (57, 64, 69))): [nt_("electric-piano", q, b * BT + .01 * i, .9, .26, .15, .3) for i, q in enumerate(m)]
    for q in np.arange(183, 190.9, .5): dr(D8 + "42", q * BT, .13 * (1 - (q - 183) / 9), .2)
    for b, m in ((191.5, 76), (192, 72), (192.75, 69), (193.5, 64)): nt_("marimba", m, b * BT, .3, .30, -.2, .3)
import music3
b = S
# button, wire, computer
X("clock-tick", b(.5), .30, 1., 0, .1, True); X("clock-tick", b(1), .36, 1., 0, .1, True); X("clock-tick", b(1.5), .42, 1., 0, .1, True); X("click-thock", b(2), .9, .85, 0, .1, True); X("switch-push", b(2), .6, 1., 0, .1, True); X("sub_drop-punch", b(2), .6); X("power_up-rise", b(2.05), .30, 1.1, 0, .2); X("shine-glint", b(2.5), .24, 1., 0, .2); X("whoosh_fast-crisp", b(4) - .03, .42, 1., 0, .1, True)
X("whoosh_fast-tight", b(7) - .03, .46, 1., 0, .1, True); X("zap-laser", b(7.2), .16, .6); X("whoosh-pass", b(7.3), .40, 1.1, -.3, .1); X("whoosh-pass", b(9), .36, 1.3, .2, .1); X("lock-latch", b(10.5), .5, .9, 0, .12, True); [X("ui_pop-blip", b(10.75 + .25 * i), .28, .9 + .1 * i, (-.3, .3)[i % 2], .15, True) for i in range(8)]
for k, r in ((13, .9), (15, 1.), (17, 1.1)): X("hover_tick-ping", b(k), .36, r, 0, .15, True); X("success-click", b(k + 1.5), .62, .9 + .08 * (k - 13) / 2, 0, .15, True)
X("whoosh_fast-crisp", b(13) - .03, .36); X("error-knock", b(18), .30, 1.2, 0, .1, True); X("success-triad", b(20), .50, 1., 0, .2); X("sub_drop-punch", b(20), .4)
# engine, relay, clutch
X("whoosh_fast-heavy", b(21) - .03, .46, 1., 0, .1, True); X("tractor-idle", b(21), .34, 1.3, 0, .05, b=.8, fo=.2); X("riser-rush", b(21.8), .26, 1.3, 0, .1, b=1.1); X("motorcycle-pass", b(22), .30, 1., 0, .1, b=1.8, fo=.5); [X("tick-metal", b(21 + .5 * i), .24, 1. + .03 * i, .2, .1, True) for i in range(9)]
X("swish-fast", b(25.5) - .03, .40); X("switch-electronic", b(26.4), .36, .8, 0, .1); X("toggle-rocker_on", b(27), .9, .9, 0, .1, True); X("click-snap", b(27), .6, .8, 0, .1, True); X("og:electric-1", b(27) + .02, .5, 1.3, 0, .15, b=.3); X("whoosh_fast-tight", b(29) - .03, .42); X("power_up-synth" if 0 else "power_up-rise", b(30.5), .36, .9, 0, .15)
X("hit-metal", b(32), .85, .8, 0, .2, True); X("toggle-latch", b(32), .7, .7, 0, .1, True); X("impact-deep", b(32), .55, 1.); X("sub_drop-pro", b(32), .5); X("whoosh_big-gust", b(33) - .02, .40, 1.1, 0, .1)
# compressor: one soft thud for every piston beat
X("whoosh_big-thump", b(37) - .03, .42); [X("knock-hollow", b(37 + .5 * i), .30, .8 + .05 * (i % 4), (-.35, .35)[i % 2], .1, True) for i in range(26)]; [X("blow-puff", b(41.5 + i), .22, 1.2, .1, .1, b=.35) for i in range(5)]; X("whoosh_fast-tight", b(41) - .03, .44); X("whoosh_fast-crisp", b(46) - .03, .44); rise("riser-snatch", b(50), .36); X("match-light", b(46.3), .30, 1., 0, .1, b=.8)
# condenser
X("whoosh-pipe", b(50), .44, 1., -.3, .15); X("whoosh_fast-heavy", b(53) - .03, .44); X("whoosh-airy", b(53.2), .36, .8, 0, .1); X("whoosh_fast-crisp", b(55.5) - .03, .40); X("wind-window", b(54), .30, 1.2, 0, .05, a=.5, b=4.6, fi=.5, fo=.6); [X("whoosh-spin", b(55.6 + i), .30, 1.2, (-.3, .3)[i % 2], .1) for i in range(3)]; X("water-sizzle", b(58.6), .22, 1., 0, .1, b=1.2); X("whoosh_fast-tight", b(58.5) - .03, .40); [X("drip-plink", b(60 + .5 * i), .28, .9 + .05 * (i % 5), (-.4, .4)[i % 2], .2, True) for i in range(8)]
# drier, sensor
X("whoosh_fast-crisp", b(64) - .03, .40); X("water-pour", b(64.2), .30, 1.1, 0, .1, b=2.2, fo=.4); [X("beads" if 0 else "drip-tiny", b(64.5 + .5 * i), .30, 1. + .07 * (i % 4), (-.3, .3)[i % 2], .15, True) for i in range(12)]; X("shaker-tick", b(67), .30); X("shaker-roll", b(67), .20, 1., 0, .1, b=.8); X("whoosh_fast-tight", b(71) - .03, .40); [X("note-metal_ping", b(71.5 + i), .16, .8, 0, .2, True) for i in range(3)]; [X("ui_pop-blip", b(72 + .5 * i), .24, 1. + .1 * i, .2, .15, True) for i in range(6)]
# expansion valve, evaporator
X("whoosh_fast-heavy", b(75) - .03, .38); rise("rise-tension", b(77) - .02, .36, 1.2); X("spray_can-spray", b(77), .62, .9, 0, .1, b=1.1, fo=.3); X("hose-spray", b(77.2), .34, 1.1, .1, .1, b=2.2, fo=.5); X("sub_drop-punch", b(77), .5); X("impact-blast", b(77), .34, 1.2); X("whoosh_fast-crisp", b(81) - .03, .42); [X("ice-crack", b(81.2 + .8 * i), .32, 1. + .1 * i, (-.3, .3)[i % 2], .15, True) for i in range(5)]; X("shine-air", b(82), .24, 1., 0, .25)
X("whoosh_fast-tight", b(85) - .03, .40); X("kettle-boil", b(85.1), .20, 1., 0, .1, b=4.8, fi=.3, fo=.6); [X("bubble-rise", b(85.5 + 1. * i), .34, .9 + .08 * (i % 4), (-.35, .35)[i % 2], .15, True) for i in range(9)]; X("whoosh_fast-crisp", b(89) - .03, .40)
# filter, blower, fins
X("whoosh_big-gust", b(95) - .03, .42); X("swipe-paper", b(95.5), .36); [X("tap-soft", b(95.5 + .25 * i), .26, 1. + .06 * (i % 5), (-.4, .4)[i % 2], .05, True) for i in range(10)]; X("whoosh_fast-tight", b(98) - .03, .42); X("vacuum-cleaner", b(97.8), .16, 1.1, 0, .05, a=.3, b=2.6, fi=.4, fo=.5); [X("whoosh-spin", b(98.5 + i), .30, 1.3, (-.3, .3)[i % 2], .1) for i in range(3)]; X("whoosh_fast-crisp", b(102) - .03, .42); X("wind-open", b(102), .24, 1.1, .1, .1, a=.5, b=2.6, fi=.3, fo=.6); X("shine-sweep", b(103), .24, 1., 0, .25)
# water
X("whoosh_fast-tight", b(106) - .03, .36); [X("water-drop", b(106.5 + .5 * i), .44, .9 + .06 * (i % 5), (-.4, .4)[i % 2], .2, True) for i in range(7)]; X("stream-trickle", b(108.2), .34, 1., 0, .1, b=1.4, fi=.2, fo=.3); X("whoosh_fast-crisp", b(110) - .03, .36); [X("water-plop" if i % 2 == 0 else "drip-drop", b(110) + .14 + .2727 * i, .62, .95 + .04 * (i % 3), (-.1, .1)[i % 2], .3, True) for i in range(7)]
# freeze: everything stops for a moment
X("whoosh_fast-tight", b(114) - .03, .40); [X("ice-crack", b(114.25 + .5 * i), .36, 1.1 + .06 * i, (-.3, .3)[i % 2], .15, True) for i in range(5)]; [X("warning-knock", b(116 + .5 * i), .34, 1., 0, .1, True) for i in range(2)]; X("toggle-rocker_off", b(117.5), .9, .8, 0, .15, True); X("power_down-fall", b(117.5), .50, 1., 0, .2); X("hit-metal", b(119.6), .7, .85, 0, .2, True); X("toggle-latch", b(119.6), .6, .8, 0, .1, True)
# flaps, recirculation
X("whoosh_fast-heavy", b(121) - .03, .42); X("door-slide" if 0 else "slide-panel", b(122.2), .50, 1., 0, .1); X("match-light", b(122.6), .26, .9, 0, .1, b=.7); X("whoosh_fast-crisp", b(125.5) - .03, .36); [(X("door-shut", b(k), .50, 1.2 + .1 * i, p, .12, True), X("whoosh-airy", b(k) + .05, .40, 1.1, p, .1)) for i, (k, p) in enumerate(((125.9, -.1), (127.6, .3), (129.3, .1)))]; X("whoosh_fast-tight", b(131) - .03, .40); X("door-shut", b(133) + .1, .66, 1., -.2, .12, True); [X("whoosh-sweep", b(133.5 + 1.1 * i), .34, 1., (-.6, .6)[i % 2], .1) for i in range(4)]
# seats
X("whoosh_big-thump", b(138) - .03, .40); X("leather-grab", b(138.4), .50, 1., 0, .1); X("whoosh-pipe", b(140), .36, 1., .2, .1); X("whoosh_fast-tight", b(142.5) - .03, .38); X("sofa-sit", b(142.8), .36, 1.1, 0, .1); X("whoosh-spin", b(143.5), .30, 1.2, 0, .1); X("whoosh-airy", b(144), .34, .9, 0, .1); X("leather-grab", b(146), .34, 1.1); X("whoosh_fast-crisp", b(147) - .03, .38); [X("blow-puff", b(147.5 + i), .24, 1.1, (-.3, .3)[i % 2], .15, b=.5) for i in range(4)]; X("sparkle-burst", b(148), .16, 1., 0, .25)
# home, the whole car, the vent
X("whoosh_fast-heavy", b(152) - .03, .38); X("whoosh-pipe", b(152.2), .38, .9, .4, .15); [X("drip-bloop", b(153 + .75 * i), .26, .8 + .05 * i, 0, .15, True) for i in range(5)]; rise("riser-build", b(158), .36); X("impact-deep", b(158), .5); X("whoosh_big-gust", b(158), .46); X("shine-sweep", b(158.5), .26, 1., 0, .25); X("whoosh_fast-tight", b(163) - .03, .42); X("whoosh_fast-crisp", b(168) - .03, .42); [X("knock-hollow", b(163 + .5 * i), .18, .9, (-.3, .3)[i % 2], .1, True) for i in range(10)]
X("whoosh_big-gust", b(173) - .03, .36, .9); X("wind-open", b(173), .26, 1.1, 0, .1, a=.5, b=4., fi=.3, fo=.8); X("shine-air", b(177), .26, 1., 0, .3)
# and off
X("whoosh_fast-tight", b(181) - .03, .34); X("click-thock", b(183), .9, .8, 0, .1, True); X("switch-push", b(183), .6, .9, 0, .1, True); X("power_down-fall", b(183.05), .42, 1., 0, .2); X("swish-soft", b(184.5) - .03, .30); X("toggle-latch", b(185.2), .75, .75, 0, .2, True); X("hit-metal", b(185.2), .36, .7, 0, .25, True); X("swish-soft", b(187) - .03, .28); [X("whoosh-spin", b(187.1 + .55 * i * (1 + .18 * i)), .32 - .05 * i, 1.2 - .12 * i, (-.3, .3)[i % 2], .15) for i in range(4)]; X("swish-soft", b(189) - .03, .26); X("water-plop", b(189.8) + .24, .9, .9, 0, .45, True); X("swish-soft", b(191) - .03, .24)
def main(out=HERE + "mix.wav"):
    import pyloudnorm as pl; m = pl.Meter(SR); N = int(DUR * SR); fit = lambda q: np.pad(q, [(0, max(0, N - len(q)))] + [(0, 0)] * (q.ndim - 1))[:N]; L = m.integrated_loudness
    vo = filt(fit(sf.read(HERE + "vo.wav")[0]), 75); vo *= 10 ** ((-16. - L(vo)) / 20); a = fit(fx.out(.5)); b = fit(music3.render()); a *= 10 ** ((-27.5 - L(a)) / 20); b *= 10 ** ((-25. - L(b)) / 20)
    w = int(.15 * SR); e = np.sqrt(np.convolve(vo ** 2, np.ones(w) / w, "same")); d = np.clip(e / .045, 0, 1); k = int(.35 * SR); d = np.convolve(np.maximum.reduce([np.roll(d, q) for q in (-k // 2, 0, k // 2, k)]), np.ones(k) / k, "same")   # slow and soft: the music does not pump between words
    a *= (1.5 - .5 * d)[:, None]; b *= (1.75 - .75 * d)[:, None]; y = np.stack([vo, vo], 1) + a + b; f = int(.06 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]; y *= 10 ** ((-13.4 - L(y)) / 20); sf.write("/tmp/m2.wav", y, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m2.wav", "-af", "aresample=192000,alimiter=limit=0.74:attack=2:release=60:level=disabled,aresample=48000", "-c:a", "pcm_s16le", out], check=True); z = sf.read(out)[0]; print("loud", round(L(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "voice", round(L(vo), 1), "fx", round(L(a), 1), "music", round(L(b), 1))
main()
