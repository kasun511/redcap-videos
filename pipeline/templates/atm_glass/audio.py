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
    beat(20.5, 24.2, hook=True, g=1.05)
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
def main(out=HERE + "mix.wav"):
    import pyloudnorm as pl; m = pl.Meter(SR); N = int(DUR * SR); vo = sf.read(HERE + "vo.wav")[0]; vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo = filt(vo, 75); vo *= 10 ** ((-16. - m.integrated_loudness(vo)) / 20); a = fx.out(.5)[:N]; b = mu.out(.6)[:N]; a *= 10 ** ((-28.5 - m.integrated_loudness(a)) / 20); b *= 10 ** ((-26.0 - m.integrated_loudness(b)) / 20)
    e = np.sqrt(np.convolve(vo ** 2, np.ones(7200) / 7200, "same")); d = np.clip(e / .05, 0, 1); d = np.convolve(d, np.ones(4800) / 4800, "same"); a *= (1.5 - .5 * d)[:, None]; b *= (1.35 - .5 * d)[:, None]; y = np.stack([vo, vo], 1) + a + b; f = int(.35 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]; y *= 10 ** ((-13.2 - m.integrated_loudness(y)) / 20); sf.write("/tmp/m2.wav", y, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/m2.wav", "-af", "aresample=192000,alimiter=limit=0.80:attack=3:release=70:level=disabled,aresample=48000", "-c:a", "pcm_s16le", out], check=True); z = sf.read(out)[0]; print("loud", round(m.integrated_loudness(z), 2), "peak", round(20 * np.log10(np.abs(z).max()), 2), "voice", round(m.integrated_loudness(vo), 1), "fx", round(m.integrated_loudness(a), 1), "music", round(m.integrated_loudness(b), 1))
main()
