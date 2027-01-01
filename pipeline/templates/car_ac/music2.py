# music2.py: retro game synth music, written for the picture (style of his reference: hard tuned kick, pulse lead, layers that follow the action). own melody
import numpy as np, soundfile as sf; from functools import lru_cache; from scipy.signal import butter, sosfilt
from tl import S, BT
SR = 48000; DUR = 106.364; N = int(DUR * SR) + SR; rng = np.random.default_rng(5)
mu = np.zeros((N, 2)); dr = np.zeros((N, 2)); wet = np.zeros((N, 2)); duck = np.ones(N)
f_ = lambda m: 440 * 2 ** ((m - 69) / 12)
def filt(x, lo=0, hi=0, o=2):
    if hi: x = sosfilt(butter(o, hi, "low", fs=SR, output="sos"), x)
    if lo: x = sosfilt(butter(o, lo, "high", fs=SR, output="sos"), x)
    return x
def env(n, a, d, s, r):
    t = np.arange(n) / SR; e = np.minimum(t / a, 1) * (s + (1 - s) * np.exp(-np.maximum(t - a, 0) / d)); k = max(1, int(r * SR)); e[-k:] *= np.linspace(1, 0, k); return e
def pulse(f, n, w=.25, K=None):   # band limited pulse: sum of harmonics. f may be an array
    f = np.broadcast_to(np.asarray(f, float), (n,)); ph = np.cumsum(f) / SR; K = K or int(min(40, 15000 / f.max())); y = np.zeros(n)
    for k in range(1, K + 1): y += np.sin(np.pi * k * w) / k * np.cos(2 * np.pi * k * ph) * (1 - (k / (K + 1)) ** 2)
    return y * 1.1
def put(b, x, t, g, pan=0., send=0.):
    i = int(round(t * SR)); 
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N - i)]; l, r = np.cos((pan + 1) * np.pi / 4) * 1.41, np.sin((pan + 1) * np.pi / 4) * 1.41; y = np.stack([x * l, x * r], 1) * g; b[i:i + len(x)] += y
    if send: wet[i:i + len(x)] += y * send
@lru_cache(None)
def lead_(m, p, n, w, vib):
    f = np.full(n, f_(m)); 
    if p is not None: k = min(n, int(.035 * SR)); f[:k] = f_(p) * (f_(m) / f_(p)) ** np.linspace(0, 1, k)
    t = np.arange(n) / SR; f = f * (1 + .006 * np.sin(2 * np.pi * 6 * t) * np.clip((t - .18) / .15, 0, 1) * vib); y = pulse(f, n, w) + .5 * pulse(f * 1.004, n, w); return filt(y, 150, 7500) * env(n, .004, .25, .6, .03)
def lead(m, b, d, g=.17, p=None, pan=0., w=.25, send=.3, vib=1): put(mu, lead_(m, p, int(d * BT * SR), w, vib), S(b), g * 1.25, pan, send)
@lru_cache(None)
def arp_(m, n, w): return filt(pulse(f_(m), n, w), 300, 8000) * env(n, .002, .07, .25, .02)
def arp(m, b, d=.25, g=.09, pan=0., w=.125, send=.25): put(mu, arp_(m, int(d * BT * SR), w), S(b), g, pan, send)
@lru_cache(None)
def bass_(m, n, br):
    y = pulse(f_(m), n, .5, 24) + .7 * pulse(f_(m) * 1.003, n, .3, 24); a = filt(y, 30, 420); c = filt(y, 30, 2600); e = np.exp(-np.arange(n) / SR / .07); return np.tanh((a * (1 - .0) + c * e * br) * 1.1) * env(n, .003, .3, .7, .02)
def bass(m, b, d=.24, g=.26, br=.7): put(mu, bass_(m, int(d * BT * SR), br), S(b), g)
@lru_cache(None)
def bell_(m, n):
    t = np.arange(n) / SR; f = f_(m); return (np.sin(2 * np.pi * f * t + 1.6 * np.exp(-t / .05) * np.sin(2 * np.pi * 3.01 * f * t)) * np.exp(-t / .22) + .35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / .09)) * env(n, .001, 9, 1, .05)
def bell(m, b, g=.14, pan=0., send=.6, d=1.2): put(mu, bell_(m, int(d * BT * SR)), S(b), g, pan, send)
def pad(ms, b, d, g=.05, hi=1400):
    n = int(d * BT * SR); y = sum(pulse(f_(m) * k, n, .5, 14) for m in ms for k in (.997, 1.003)); put(mu, filt(y, 120, hi) * env(n, min(.4, d * BT * .3), 9, 1, .25), S(b), g, 0, .5)
t = np.arange(int(.5 * SR)) / SR; KICK = np.tanh(1.7 * np.sin(2 * np.pi * np.cumsum(36.71 * 2 + 300 * np.exp(-t / .018)) / SR) * np.exp(-t / .16)) * np.minimum(1, (.5 - t) / .05) + .25 * filt(rng.standard_normal(len(t)), 2500) * np.exp(-t / .004)
t = np.arange(int(.3 * SR)) / SR; SN = np.repeat(rng.standard_normal(len(t) // 4 + 1), 4)[:len(t)]; SNARE = filt(SN, 700, 9000) * np.exp(-t / .07) * .7 + .6 * np.sin(2 * np.pi * np.cumsum(190 + 160 * np.exp(-t / .012)) / SR) * np.exp(-t / .05)
t = np.arange(int(.12 * SR)) / SR; HAT = .8 * filt(np.repeat(rng.standard_normal(len(t) // 2 + 1), 2)[:len(t)], 7000) * np.exp(-t / .018); t = np.arange(int(.3 * SR)) / SR; OH = .75 * filt(rng.standard_normal(len(t)), 6500) * np.exp(-t / .07)
def kick(b, g=.62):
    put(dr, KICK, S(b), g); i = int(S(b) * SR); n = int(.26 * SR); k = min(n, N - i); duck[i:i + k] = np.minimum(duck[i:i + k], 1 - .55 * np.clip(1 - np.arange(n) / n, 0, 1)[:k] ** 1.3 * min(1, g / .5))
def snare(b, g=.34): put(dr, SNARE, S(b), g, 0, .18)
def hat(b, g=.11, pan=.25): put(dr, HAT, S(b), g, pan)
def oh(b, g=.10): put(dr, OH, S(b), g, -.2)
def boom(b, g=.5, d=2.4): n = int(d * BT * SR); t = np.arange(n) / SR; put(dr, np.tanh(1.6 * np.sin(2 * np.pi * np.cumsum(34 + 75 * np.exp(-t / .28)) / SR) * np.exp(-t / .5)) * env(n, .002, 9, 1, .1), S(b), g); crash(b, g * .30)
def crash(b, g=.14): n = int(1.6 * SR); t = np.arange(n) / SR; put(dr, filt(rng.standard_normal(n), 3500) * np.exp(-t / .38), S(b), g, 0, .3)
def riser(b0, b1, g=.10, m0=50, m1=74):
    n = int((S(b1) - S(b0)) * SR); u = np.linspace(0, 1, n); f = f_(m0 + (m1 - m0) * u ** 1.4); put(mu, filt(pulse(f, n, .5, 12), 200, 6000) * u ** 1.3, S(b0), g, 0, .3); put(dr, filt(rng.standard_normal(n), 2500) * u ** 2.2, S(b0), g * .9, 0, .2)
def fall(b0, d, g=.16, m0=74, m1=38): n = int(d * BT * SR); u = np.linspace(0, 1, n); put(mu, filt(pulse(f_(m0 + (m1 - m0) * u ** .7), n, .5, 20), 60, 5000) * (1 - u) ** .8, S(b0), g, 0, .4)
def roll(b0, b1, g=.24, fast=True):
    b = b0
    while b < b1 - 1e-6: u = (b - b0) / (b1 - b0); snare(b, g * (.3 + .7 * u)); b += .5 if u < .4 else .25 if (u < .75 or not fast) else .125
def climb(b0, b1, ms, g=.11, pan=True, st=.25, w=.25):
    n = int(round((b1 - b0) / st))
    for i in range(n): m = ms[i % len(ms)] + 12 * (i // len(ms)); arp(m, b0 + i * st, st, g, (-.5 + 1. * i / max(1, n - 1)) if pan else 0, w)
# chords of D minor: Dm Bb F C, and a second set for the B part: Gm Dm Bb A
CA = [(38, (62, 65, 69)), (34, (58, 62, 65)), (41, (60, 65, 69)), (36, (60, 64, 67))]; CB = [(43, (62, 67, 70)), (38, (62, 65, 69)), (34, (62, 65, 70)), (33, (61, 64, 69))]
TA = [(0, .5, 74), (.5, .25, 77), (.75, .75, 81), (1.5, .5, 79), (2, 1, 77), (3, .5, 76), (3.5, .5, 72), (4, .75, 74), (4.75, .75, 70), (5.5, .5, 72), (6, 1.5, 74), (8, .5, 77), (8.5, .25, 79), (8.75, .75, 81), (9.5, .5, 84), (10, 1, 81), (11, .5, 79), (11.5, .5, 77), (12, .75, 79), (12.75, .75, 76), (13.5, .5, 72), (14, 1.5, 76)]
TB = [(0, .25, 79), (.5, .25, 79), (.75, .5, 82), (1.5, .25, 81), (2, .25, 79), (2.5, .75, 74), (4, .25, 77), (4.5, .25, 77), (4.75, .5, 81), (5.5, .25, 79), (6, .25, 77), (6.5, .75, 74), (8, .25, 77), (8.5, .25, 77), (8.75, .5, 82), (9.5, .25, 81), (10, .25, 77), (10.5, .75, 79), (12, .5, 81), (12.75, .5, 79), (13.5, .25, 76), (14, 1.25, 73)]
def theme(T, b0, b1, g=.16, tr=0, harm=False, w=.25):
    p = None; L = 16; k = 0
    while b0 + k * L < b1:
        for a, d, m in T:
            b = b0 + k * L + a
            if b < b1 - .05:
                lead(m + tr, b, min(d, b1 - b), g, p, 0, w); p = m + tr
                if harm: lead(m + tr - 12, b, min(d, b1 - b), g * .5, None, .35, .5)
        k += 1
def groove(b0, b1, C=CA, kick_="four", sn=True, hats=2, bs="oct", ar=0, pd=0, g=1.):
    b = b0
    while b < b1 - 1e-6:
        q = round((b - b0) * 4); p = (q % 16) / 4; rt, ch = C[(q // 16) % 4]
        if kick_ == "four" and p % 1 == 0 or kick_ == "half" and p in (0, 2.5) or kick_ == "one" and p == 0 or kick_ == "two" and p in (0, 2): kick(b, .62 * g)
        if sn and p in ((1, 3) if kick_ != "half" else (2,)): snare(b, .32 * g)
        if hats and (q % (4 // hats) == 0 if hats < 4 else True): hat(b, (.12 if q % 2 == 0 else .07) * g)
        if hats >= 2 and p % 1 == .5: oh(b, .085 * g)
        if bs == "oct" and q % 2 == 0: bass(rt + (12 if p % 1 == .5 else 0), b, .42, .25 * g)
        if bs == "six": bass(rt + (12 if q % 4 == 2 else 0), b, .2, (.27 if q % 4 == 0 else .20) * g, .9)
        if bs == "off" and p % 1 == .5: bass(rt + 12, b, .35, .24 * g)
        if bs == "long" and p == 0: bass(rt, b, min(3.8, b1 - b), .24 * g, .3)
        if ar: a = (ch + (ch[0] + 12,) + (ch[2],))[(q * 1) % 4]; arp(a + 12 * (ar - 1), b, .24, .075 * g, -.35 if q % 2 else .35)
        if pd and p == 0: pad(ch, b, min(4, b1 - b), .032 * pd)
        b += .25
def song():
    # the button
    for i, b in enumerate((0, .5, 1, 1.5)): bell((62, 62, 65, 69)[i], b, .13, 0, .5, .5); hat(b + .25, .07)
    boom(2, .55); kick(2, .7); climb(2, 4, (62, 65, 69, 74), .12); [kick(k, .55) for k in (3, 4, 5, 6)]; bell(86, 2, .12); bass(38, 2, 1.8, .24, .6); [(hat(4 + .5 * i, .10), bass(38, 4 + .5 * i, .3, .2)) for i in range(6)]; [bell((74, 77, 81)[i], 4 + i, .12) for i in range(3)]
    # the signal runs along the wire
    groove(7, 13, hats=4, sn=False, bs="off", g=.85); climb(7, 10.5, (62, 65, 69, 72), .10, True, .25, .125); snare(10.5, .3); [arp((74, 77, 81, 86, 81, 77)[i % 6], 10.5 + .25 * i, .25, .10, (-.4, .4)[i % 2]) for i in range(10)]
    # three checks: one step higher each time, then GO
    for b, ch in ((13, (62, 65, 69)), (15, (65, 69, 72)), (17, (67, 70, 74))): kick(b, .6); bass(ch[0] - 24, b, .9, .24, .6); [arp(ch[0] + 12, b + .25 * i, .2, .05 + .012 * i, (-.3, .3)[i % 2], .5) for i in range(1, 6)]; [lead(m, b + 1.5, .45, .085, None, p, .5) for m, p in zip(ch, (-.4, 0, .4))]; bell(ch[2] + 12, b + 1.5, .14); snare(b + 1.5, .2)
    roll(19, 20, .22); [lead(m, 20, .9, .10, None, p, .25) for m, p in zip((62, 69, 74, 77), (-.5, -.2, .2, .5))]; kick(20, .65); crash(20, .12)
    # the engine turns, then faster
    groove(21, 23, hats=2, bs="oct", g=.9); groove(23, 25.5, hats=4, bs="six", g=1.); climb(23, 25.5, (50, 53, 57, 60, 62), .08, False, .25)
    # relay: empty, the coil fills up, click
    kick(25.5, .55); [arp((50, 53, 57, 62, 65, 69)[i], 25.5 + .25 * i, .22, .07 + .012 * i, 0, .5) for i in range(6)]; snare(27, .36); bell(81, 27, .18); kick(27, .6); bass(38, 27, 1.6, .22, .5); [hat(27.5 + .25 * i, .08) for i in range(6)]
    # the magnet: build up, and the drop when the plate snaps on
    riser(29, 32, .13); roll(29, 31.75, .28); pad((50, 57, 62), 29, 3, .03, 2000); boom(32, .55); groove(32, 41, kick_="four", bs="six", hats=4, ar=1, pd=1); theme(TA, 32, 41, .17, 0, True)
    groove(41, 46, CB, bs="six", hats=2); [arp((62, 65, 69, 74)[i % 4] - 12 * 0, 41 + .5 * i, .3, .10, (-.4, .4)[i % 2], .5) for i in range(10)]; groove(46, 50, CA, bs="six", hats=4, ar=1); climb(46, 50, (62, 64, 65, 67, 69, 70, 72, 74), .10, False, .25)
    # condenser: hot and bright, then the melody steps down while the gas becomes liquid
    crash(50); groove(50, 58.5, CB, bs="oct", hats=4, pd=1); theme(TB, 50, 58.5, .16, 0, True); groove(58.5, 64, CA, bs="oct", hats=2, sn=True, g=.9); [(lead(m, 58.5 + .5 * i, .45, .13, None, 0, .5), bell(m, 58.5 + .5 * i, .07)) for i, m in enumerate((86, 84, 81, 79, 77, 76, 74, 72, 69, 67, 65))]
    # drier: slow, drops fall through the beads. sensor: a pulse
    groove(64, 71, CA, kick_="half", bs="long", hats=2, g=.85); [bell((86, 81, 77, 74, 84, 79, 76, 72)[i % 8], 64 + .5 * i, .13, (-.4, .4)[i % 2]) for i in range(14)]; [(kick(b, .5), bass(33, b, .8, .22, .5)) for b in (71, 72, 73, 74)]; [arp(69 + (i % 2) * 3 + i // 4, 71 + .25 * i, .2, .05 + .005 * i, 0, .5) for i in range(14)]; snare(74.5, .2)
    # the tiny opening: nearly silent, then the spray
    riser(75, 76.9, .15, 57, 81); [kick(b, .4) for b in (75, 75.5, 76, 76.25, 76.5)]; boom(77, .6); groove(77, 81, CB, bs="six", hats=4, ar=2); [lead(m, 77 + a, d, .16, None, 0) for a, d, m in ((0, .5, 86), (.5, .5, 82), (1, .5, 79), (1.5, .5, 77), (2, 1.9, 74))]
    # cold
    pad((62, 65, 69, 76), 81, 4, .035, 3500); [bell((93, 88, 86, 81)[i % 4] - (2 if i // 4 % 2 else 0), 81 + .25 * i, .09, (-.6, .6)[i % 2], .9) for i in range(16)]; kick(81, .5); kick(83, .5); bass(34, 81, 1.9, .22, .3); bass(36, 83, 1.9, .22, .3)
    # boiling: bubbles go up
    groove(85, 89, CA, bs="oct", hats=2, pd=1, g=.95); groove(89, 95, CA, bs="oct", hats=4, pd=1, g=1.); [[arp(c + 12, 85 + k + .25 * i, .22, .085, -.5 + .33 * i, .5) for i, c in enumerate((62, 65, 69, 74) if k < 8 else (58, 62, 65, 70))] for k in range(10)]; theme([(a, d, m - 12) for a, d, m in TA], 89, 95, .12, 0, False, .5)
    # filter, blower, fins
    crash(95, .12); groove(95, 97.5, CB, kick_="two", bs="off", hats=2, g=.9); roll(97.5, 98, .2); groove(98, 106, CA, bs="six", hats=4, ar=1, pd=1); theme(TA, 98, 106, .165, 0, True)
    # water: only drops, then a slow beat; each falling drop is a note
    pad((58, 62, 65, 69), 106, 4, .035); pad((60, 64, 67, 72), 110, 4, .035); [bell((81, 77, 74, 86, 79, 76, 72, 84)[i % 8], 106 + .5 * i, .15, (-.5, .5)[i % 2], .9) for i in range(8)]; bass(34, 106, 3.8, .20, .2); bass(36, 110, 3.8, .20, .2); [kick(b, .42) for b in (110, 112)]; [hat(110 + .5 * i, .07) for i in range(8)]; [bell(74 + 5 * (i % 3), 110.1 + .5 * i, .17, 0, 1.) for i in range(7)]
    # ice grows: tighter and higher, the clutch lets go, silence, and on again
    kick(114, .5); [arp((74, 75, 77, 78, 80, 81, 83, 84, 86, 87, 89, 90)[i], 114 + .25 * i, .2, .05 + .008 * i, (-.5, .5)[i % 2], .125) for i in range(12)]; pad((62, 65, 68), 114, 3.2, .04, 2600); [kick(b, .5) for b in (115, 116, 116.5, 117)]; fall(117.5, 1.6, .18); boom(119.6, .45, 1.2); climb(119.75, 121, (62, 65, 69, 74, 77), .12, False)
    # flaps: three doors, three chords. recirculation: the same small figure goes round
    crash(121, .12); groove(121, 131, CB, bs="oct", hats=4, pd=1); theme(TB, 121, 125.5, .16); [[lead(m, b, 1.1, .10, None, p, .5) for m, p in zip(c, (-.5, 0, .5))] for b, c in ((125.9, (62, 65, 69)), (127.6, (65, 69, 74)), (129.3, (65, 70, 74)))]
    groove(131, 138, CA, bs="off", hats=2, g=.9); [arp((74, 77, 81, 77, 72, 77)[i % 6], 131 + .25 * i, .24, .11, np.sin(2 * np.pi * i / 12), .25) for i in range(28)]
    # seats: softer, relaxed
    groove(138, 147, CB, kick_="two", bs="long", hats=2, pd=1.4, g=.85); theme([(a * 1, d, m - 12) for a, d, m in TB], 138, 147, .12, 0, False, .5); [bell((74, 77, 81, 84)[i % 4], 142.5 + .5 * i, .10, (-.4, .4)[i % 2]) for i in range(9)]; groove(147, 152, CB, bs="oct", hats=4, ar=2, g=.9)
    # the gas goes home: build up. the whole car: everything
    kick(152, .5); pad((57, 61, 64), 152, 6, .03, 2200); riser(153, 158, .14, 45, 81); roll(154, 157.75, .30); [bass(33, 152 + .5 * i, .3, .2 + .006 * i) for i in range(11)]; boom(158, .65); groove(158, 173, CA, bs="six", hats=4, ar=2, pd=1.3, g=1.05); theme(TA, 158, 173, .175, 0, True)
    # it never made cold: calm answer
    crash(173, .12); groove(173, 181, CA, kick_="two", bs="long", hats=1, pd=1.4, g=.8); [lead(m, 173 + a, d, .13, None, 0, .5) for a, d, m in ((0, 1, 81), (1, .5, 79), (1.5, .5, 77), (2, 1.5, 74), (4, 1, 77), (5, .5, 74), (5.5, .5, 70), (6, 1.8, 74))]
    # off
    [bell((74, 74, 77, 81)[i], 181 + .5 * i, .13, 0, .5, .5) for i in range(4)]; kick(183, .65); fall(183, 2.0, .20, 81, 38); kick(185.25, .55); bass(38, 185.25, 1.6, .22, .3)
    b = 187; [(arp((81, 77, 74, 69, 65, 62, 57)[i], b + sum(.16 * 1.28 ** j for j in range(i)), .22, .11 - .008 * i, (-.3, .3)[i % 2], .25)) for i in range(7)]
    bell(86, 190.05, .2, 0, 1.); bell(74, 190.55, .12, 0, 1.); [(bell((62, 62, 65, 69)[i], 191.5 + .75 * i, .12, 0, .5, .5), hat(191.875 + .75 * i, .06)) for i in range(4)]
def labels():   # every name label that pops up is a small note of the chord
    from labels import L
    for i, l in enumerate(sorted(L, key=lambda l: l[3])): bell((86, 81, 88, 81)[i % 4], l[3] + .05, .07, max(-.6, min(.6, l[5] / 400)), .5, .6)
def render():
    song(); labels(); w = wet.mean(1); r = np.zeros((N, 2)); k = int(.75 * BT * SR)
    for c, (o, q) in enumerate(((k, .34), (int(k * 1.33), .30))):
        y = w * duck
        for n in range(1, 5): r[n * o:, c] += y[:N - n * o] * q ** n
    y = mu * duck[:, None] + dr + np.stack([filt(r[:, c], 250, 5500) for c in (0, 1)], 1); return np.tanh(y * 1.15)[:int(DUR * SR)]
if __name__ == "__main__": y = render(); sf.write("/tmp/mu2.wav", y / np.abs(y).max() * .9, SR); print("ok", np.abs(y).max())
