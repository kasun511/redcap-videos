# music3.py: ONE song from start to end. same beat, chords and melody all the way; the picture only moves the volume of the layers (soft ramps) and the brightness
import numpy as np, soundfile as sf; import music2 as M; from music2 import *
def curve(*P): X, Y = zip(*P); return lambda b: float(np.interp(b, X, Y))
# volume of every layer over the beats of the film (straight ramps, nothing switches)
KI = curve((0, 0), (1.9, 0), (2, .75), (7, .75), (20, .8), (28, .7), (31.9, .75), (32, 1), (62, 1), (66, .7), (75, .7), (77, 1), (80, .85), (85, .9), (95, 1), (104, 1), (108, .32), (113, .4), (116, .75), (118, .34), (119.5, .34), (119.6, .9), (135, .95), (140, .7), (150, .8), (153, .65), (157.9, .8), (158, 1), (172, 1), (176, .7), (182, .6), (183, .6), (187, .35), (191, .1), (192, 0), (195, 0))
SN_ = curve((0, 0), (7, 0), (13, .45), (21, .7), (29, .6), (32, 1), (60, 1), (66, .55), (75, .5), (78, 1), (84, .7), (95, 1), (103, 1), (107, 0), (113, 0), (119, 0), (122, .9), (134, .9), (140, .55), (150, .75), (154, .5), (158, 1), (172, 1), (177, .45), (182, .3), (184, 0), (195, 0))
HA = curve((0, .5), (7, .6), (21, .9), (32, 1), (62, 1), (66, .7), (95, 1), (104, 1), (108, .35), (114, .5), (121, .9), (138, .7), (158, 1), (172, 1), (178, .6), (186, .35), (192, .3), (195, .25))
BA = curve((0, 0), (1.9, 0), (4, .6), (13, .75), (24, .9), (32, 1), (62, 1), (67, .8), (77, 1), (95, 1), (104, 1), (108, .5), (114, .6), (116, .7), (118.5, .5), (120.5, .9), (136, .95), (141, .75), (153, .85), (158, 1), (172, 1), (178, .7), (183, .6), (187, .45), (192, .15), (195, 0))
B16 = curve((0, 0), (22, 0), (26, .6), (32, 1), (60, .9), (65, 0), (74, 0), (79, .8), (85, .3), (96, 1), (103, .8), (106, 0), (121, 0), (126, .6), (136, .3), (142, 0), (152, .2), (158, 1), (172, 1), (176, 0), (195, 0))
AR = curve((0, 0), (2, .15), (8, .75), (20, .8), (32, .7), (50, .75), (64, .9), (80, 1), (95, .75), (106, .85), (116, .9), (122, .7), (138, .8), (152, .9), (160, .75), (176, .8), (184, .75), (190, .55), (194, .3), (195, .2))
LE = curve((0, 0), (30, 0), (32, 1), (62, 1), (66, .15), (70, 0), (92, 0), (96, 1), (103, 1), (107, 0), (121, 0), (126, .9), (137, .8), (142, 0), (156, 0), (160, 1), (173, 1), (177, 0), (195, 0))
SO = curve((0, 0), (16, 0), (20, .4), (31, .5), (33, 0), (62, 0), (67, .8), (92, .8), (97, 0), (102, 0), (107, .9), (121, .8), (126, .2), (137, .2), (142, 1), (156, .9), (160, .1), (172, .1), (177, 1), (183, .8), (188, .35), (190, 0), (195, 0))   # the same melody on a soft bell sound
PA = curve((0, .5), (8, .6), (32, .9), (64, 1), (96, .9), (107, 1.3), (118, 1.3), (122, .9), (140, 1.2), (158, 1), (176, 1.2), (190, 1.1), (195, .7))
DARK = curve((0, .55), (2, .3), (12, .2), (28, .12), (32, 0), (62, 0), (67, .3), (74, .35), (78, 0), (82, .15), (95, 0), (104, 0), (108, .5), (113, .4), (116, .4), (118.6, .7), (120.2, .2), (122, 0), (137, 0), (143, .25), (152, .35), (157, .15), (158, 0), (173, 0), (178, .25), (183, .3), (189, .6), (195, .6))
BL = "AAABABABABAAA"   # one letter for every 16 beats
def chord(b): k = int(b // 16); return (CA if BL[min(k, 12)] == "A" else CB)[int(b % 16 // 4)]
def tone(b, i): r, c = chord(b); return c[i % 3] + 12 * (i // 3)
def nbell(m, b, g, pan=0., send=.5, d=1.2): bell(m, b, g, pan, send, d)
def noise_up(b0, b1, g): n = int((S(b1) - S(b0)) * SR); u = np.linspace(0, 1, n); x = filt(rng.standard_normal(n), 1800, 9000) * u ** 2.4; x[-int(.01 * SR):] *= np.linspace(1, 0, int(.01 * SR)); put(M.dr, x, S(b0), g, 0, .25)
def song3():
    for q in range(0, 195 * 4):
        b = q / 4; p = b % 4; s = b % 1; rt, ch = chord(b)
        if s == 0 and KI(b) > .05 and b != 192: kick(b, .60 * KI(b))
        if p in (1, 3) and SN_(b) > .04: snare(b, .30 * SN_(b))
        h = HA(b) * (.11 if s == 0 else .10 if s == .5 else .055)
        if s in (0, .5) or b > 7: hat(b, h * (1 if b < 183 or s in (0, .5) else 0) + 1e-5)
        if s == .5 and SN_(b) > .3: oh(b, .075 * SN_(b))
        if BA(b) > .04:
            if s in (0, .5): bass(rt + (12 if s == .5 else 0), b, .44, .25 * BA(b), .3 + .5 * (1 - DARK(b)))
            elif B16(b) > .04: bass(rt, b, .2, .17 * B16(b), .8)
        a = (ch + (ch[0] + 12,) + (ch[1] + 12, ch[0] + 12, ch[2], ch[1]))[q % 8]   # the figure that never stops
        if AR(b) > .02: arp(a + 12, b, .24, .066 * AR(b) * (1.15 if s == 0 else .9), -.3 if q % 2 else .3, .125 if DARK(b) < .2 else .25, .35)
        if p == 0: pad(tuple(ch) + (rt + 12,), b, 4.6, .030 * PA(b), 1500)
    for k in range(1, 12):                       # the melody, over the same 16 beats as the chords
        last = None
        for a, d, m in (TA if BL[k] == "A" else TB):
            b = 16 * k + a
            if LE(b) > .05: lead(m, b, d, .15 * LE(b), last, 0, .25, .35); (lead(m - 12, b, d, .07 * LE(b), None, .3, .5, .2) if (32 <= b < 64 or b >= 158) else 0)
            if SO(b) > .05: nbell(m, b, .15 * SO(b), -.15, .7, max(1.2, d)); arp(m - 12, b, max(.4, d * .9), .045 * SO(b), .2, .5, .4)
            last = m
    # small drum fills that lead from one part to the next
    for b, g in ((12, .5), (20, .7), (31, 1.), (47, .8), (63, .7), (76, .9), (95, .9), (120.5, .7), (143, .5), (157, 1.)):
        for i, w in enumerate((.35, .5, .7, .9)): snare(b + .25 * i, .26 * g * w)
    for b0, b1, g in ((28, 32, .10), (73, 77, .07), (93, 96, .06), (119, 121, .05), (153, 158, .11)): noise_up(b0, b1, g)
    for b, g in ((2, .42), (32, .5), (77, .36), (119.6, .22), (158, .55)): boom(b, g)
    for b, g in ((48, .09), (64, .07), (96, .12), (112, .05), (128, .09), (144, .06), (176, .07)): crash(b, g)
    # notes on the action, always from the chord that is playing
    for i, b in enumerate((0, .5, 1, 1.5)): nbell((62, 62, 65, 69)[i], b, .11, 0, .5, .5)
    for b, j in ((14.5, 3), (16.5, 4), (18.5, 5), (20, 6)): [nbell(tone(b, j + i), b + .06 * i, .10, (-.3, 0, .3)[i]) for i in range(3)]
    for b in (27, 125.9, 127.6, 129.3): [nbell(tone(b, 3 + i), b, .07, (-.3, 0, .3)[i]) for i in range(3)]
    for i in range(7): nbell(tone(110 + .5 * i, 3 + i % 3), 110.1 + .5 * i, .10, 0, .9)
    nbell(86, 190.05, .15, 0, 1.); [nbell((62, 62, 65, 69)[i], 191.5 + .75 * i, .10, 0, .5, .5) for i in range(4)]
    from labels import L
    for i, l in enumerate(sorted(L, key=lambda l: l[3])): q = round(l[3] * 4) / 4; nbell(tone(q, 3 + i % 3), q, .045, max(-.6, min(.6, l[5] / 400)), .5, .6)
def render():
    for x in (M.mu, M.dr, M.wet): x[:] = 0
    M.duck[:] = 1; song3(); d = M.duck; d = 1 - (1 - d) * .8; w = M.wet.mean(1); r = np.zeros((N, 2)); k = int(.75 * BT * SR)
    for c, (o, q) in enumerate(((k, .36), (int(k * 1.33), .32))):
        for n in range(1, 6): r[n * o:, c] += (w * d)[:N - n * o] * q ** n
    y = M.mu * d[:, None] + np.stack([filt(r[:, c], 250, 5000) for c in (0, 1)], 1); low = np.stack([filt(y[:, c], 0, 900) for c in (0, 1)], 1); t = np.arange(N) / SR / BT; k = np.interp(t, np.arange(0, 200, .25), [DARK(b) for b in np.arange(0, 200, .25)])[:, None]
    y = y * (1 - k) + low * k * 1.15 + M.dr; return np.tanh(y * 1.15)[:int(DUR * SR)]
if __name__ == "__main__": render()
