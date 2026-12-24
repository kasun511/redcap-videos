import json, re, subprocess, numpy as np, soundfile as sf, math, sys
sys.path.insert(0, "/home/claude/kb/dino")
B = "/home/claude/kb/dino/"; C = "/home/claude/cruise/"; SR = 48000
TL = json.load(open(B + "timeline.json")); LINES = TL["lines"]
pn_ = lambda w: re.sub(r"[^a-z0-9%']", "", w.lower())
for e_ in LINES:
    ws_ = e_["words"]; out_ = []; i_ = 0
    while i_ < len(ws_):
        if len(out_) >= 2 and i_ + 1 < len(ws_) and [pn_(w) for w, _ in ws_[i_:i_ + 2]] == [pn_(w) for w, _ in out_[-2:]] and ws_[i_][1] - out_[-2][1] < 0.6: i_ += 2; continue
        if out_ and pn_(ws_[i_][0]) == pn_(out_[-1][0]) and ws_[i_][1] - out_[-1][1] < 0.5: i_ += 1; continue
        out_.append(ws_[i_]); i_ += 1
    e_["words"] = out_; TOTAL = TL["total"] + 0.4
T0 = lambda i: LINES[i]["t0"]; T1 = lambda i: LINES[i]["t1"]; WT = lambda i, k=0: LINES[i]["words"][k][1]
# ---------------- captions
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
GOLD = "&H0033CCFF&"; CY = "&H00FFE36F&"; ev = []
for li, e in enumerate(LINES):
    ws = e["words"]; groups = []; cur = []
    for w, t in ws:
        if cur and (len(cur) == 3 or re.search(r"[.,?!:]$", cur[-1][0]) or sum(len(x) for x, _ in cur) + len(w) > 15): groups.append(cur); cur = []
        cur.append((w, t))
    if cur: groups.append(cur)
    hi = {"nar": GOLD, "news": "&H004040FF&", "mia": "&H0080E0FF&", "out": GOLD, "insp": GOLD}[e["who"]]; base = {"nar": "&HFFFFFF&", "news": "&HFFFFFF&", "mia": "&HFFFFFF&", "out": "&HFFFFFF&", "insp": "&HFFFFFF&"}[e["who"]]
    for gi, g in enumerate(groups):
        nxt = groups[gi + 1][0][1] - 0.03 if gi + 1 < len(groups) else e["t1"] + 0.15
        for j, (w, t) in enumerate(g):
            en = g[j + 1][1] - 0.03 if j + 1 < len(g) else nxt
            txt = " ".join((("{\\c" + hi + "}" + x.upper() + "{\\c" + base + "}") if k == j else x.upper()) for k, (x, _) in enumerate(g))
            pre = "{\\fscx80\\fscy80\\t(0,90,\\fscx100\\fscy100)}" if j == 0 else ""
            ev.append((t - 0.03, en, "Cap" if e["who"] == "nar" else "Maya", pre + "{\\c" + base + "}" + txt))
hdr = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
       "Style: Cap,Poppins,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,-1,0,0,0,100,100,1,0,1,10,4,8,40,40,235,1\n"
       "Style: Maya,Poppins,100,&H00FFFFFF,&H00FFFFFF,&H00300060,&H99000000,-1,0,0,0,100,100,1,0,1,10,4,2,50,50,330,1\n\n"
       "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
NI = {e["i"]: k for k, e in enumerate(LINES) if e["who"] == "nar"}
hdr = hdr.replace("\n\n[Events]", "\nStyle: Prompt,Poppins,56,&H00FFFFFF,&H00FFFFFF,&H002020C8,&H002020C8,-1,0,0,0,100,100,1,0,3,14,0,5,60,60,0,1\n\n[Events]")
open(B + "cap.ass", "w").write(hdr + "".join(f"Dialogue: 0,{ts(a)},{ts(b)},{s},,0,0,0,,{x}\n" for a, b, s, x in ev if b > a))
# ---------------- sound design
src_ = open(C + "ep1v3/sfx3.py").read(); lib = src_[:src_.index("# ---------- place cues")]
g = {}; exec(lib.replace('T = json.load(open("/home/claude/cruise/ep1v3/timeline.json"))', 'T={"total":%f,"scene":{},"phr":{}}' % TOTAL), g)
norm, lp, hp, bp, env = g["norm"], g["lp"], g["hp"], g["bp"], g["env"]
N = int(TOTAL * SR) + SR; Lt = np.zeros(N); rng = np.random.default_rng(11)
def put(x, at, gn=1.0):
    i = int(max(0, at) * SR); x = x[:max(0, N - i)] * gn; Lt[i:i + len(x)] += x
def tone(f, d, typ="sine"):
    tt = np.arange(int(d * SR)) / SR; ph = 2 * np.pi * f * tt
    return np.sign(np.sin(ph)) * 0.5 if typ == "sq" else np.sin(ph)
def beep_alarm(d):
    n = int(d * SR); tt = np.arange(n) / SR; gate = ((tt % 0.5) < 0.1) | (((tt % 0.5) > 0.16) & ((tt % 0.5) < 0.26))
    return norm(lp(np.sign(np.sin(2 * np.pi * 1950 * tt)) * gate, 4000), 0.5)
def step(soft=False):
    n = int(0.11 * SR); tt = np.arange(n) / SR
    return norm(np.sin(2 * np.pi * 80 * tt) * np.exp(-tt * 45) + 0.5 * bp(rng.standard_normal(n), 300, 3000) * np.exp(-tt * 70), 0.5 if soft else 0.8)
def steps(t0, t1, rate, gn, soft=False):
    t = t0
    while t < t1: put(step(soft), t, gn * (0.8 + 0.4 * rng.random())); t += rate
def click(): n = int(0.04 * SR); return norm(rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 150), 0.6)
def static(d, gn=0.3): n = int(d * SR); return norm(hp(rng.standard_normal(n), 1800) * (0.6 + 0.4 * (rng.random(n) > 0.3)) * env(n, 0.03, 0.15), gn)
def squelch(): n = int(0.18 * SR); return norm(bp(rng.standard_normal(n), 1000, 5000) * env(n, 0.005, 0.1), 0.5)
def idle(d):
    n = int(d * SR); tt = np.arange(n) / SR; x = np.sin(2 * np.pi * 32 * tt) + 0.5 * np.sign(np.sin(2 * np.pi * 16 * tt)) + 0.5 * lp(rng.standard_normal(n), 200)
    return norm(lp(x, 400) * env(n, 0.4, 0.6), 0.5)
def whine():
    n = int(0.7 * SR); tt = np.arange(n) / SR; f = np.linspace(1100, 700, n) + 40 * np.sin(2 * np.pi * 7 * tt)
    return norm(np.sin(np.cumsum(2 * np.pi * f / SR)) * np.sin(np.pi * tt / 0.7) ** 2, 0.4)
def coo():
    n = int(0.5 * SR); tt = np.arange(n) / SR; f = 420 + 60 * np.sin(2 * np.pi * 5 * tt)
    return norm(np.sin(np.cumsum(2 * np.pi * f / SR)) * np.sin(np.pi * tt / 0.5) * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * tt)), 0.25)
def chirp():
    n = int(0.12 * SR); tt = np.arange(n) / SR; f = np.linspace(3800, 5200, n)
    return norm(np.sin(np.cumsum(2 * np.pi * f / SR)) * np.sin(np.pi * tt / 0.12), 0.2)
def hum(d, f=50):
    n = int(d * SR); tt = np.arange(n) / SR; return norm(sum(np.sin(2 * np.pi * f * k * tt) / k for k in (1, 2, 3, 5)) * env(n, 0.3, 0.8), 0.3)
def zap():
    n = int(0.25 * SR); return norm(bp(rng.standard_normal(n), 2000, 9000) * (rng.random(n) > 0.6) * env(n, 0.002, 0.2), 0.5)
def siren(d):
    n = int(d * SR); tt = np.arange(n) / SR; f = 750 + 350 * np.sin(2 * np.pi * 0.3 * tt)
    return norm(lp(np.sin(np.cumsum(2 * np.pi * f / SR)) + 0.3 * np.sin(np.cumsum(4 * np.pi * f / SR)), 2500) * env(n, 1.0, 1.0), 0.35)
def bell(d):
    n = int(d * SR); tt = np.arange(n) / SR; x = (np.sin(2 * np.pi * 3100 * tt) + 0.6 * np.sin(2 * np.pi * 4300 * tt)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * tt)))
    return norm(x * env(n, 0.02, 0.2), 0.3)
def tick(): n = int(0.03 * SR); return norm(np.sin(2 * np.pi * 2400 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 160), 0.4)
def clink(): n = int(0.5 * SR); tt = np.arange(n) / SR; return norm((np.sin(2 * np.pi * 2600 * tt) + 0.5 * np.sin(2 * np.pi * 4100 * tt)) * np.exp(-tt * 9), 0.4)
def creak(d=1.2): return g["creak"](d)
def pad(d, f=110):
    n = int(d * SR); tt = np.arange(n) / SR; return norm(sum(np.sin(2 * np.pi * f * m * tt + m) for m in (1, 1.5, 2, 3)) * env(n, 0.8, 1.0), 0.25)
def rev_whoosh(d=1.2): x = g["whoosh"](d); return x[::-1]
tt = np.arange(N) / SR
Lt += lp(rng.standard_normal(N), 400) * 0.03
def gravel():
    n = int(0.28 * SR); return norm(bp(rng.standard_normal(n), 800, 6000) * (rng.random(n) > 0.5) * env(n, 0.02, 0.2) + 0.4 * lp(rng.standard_normal(n), 300) * env(n, 0.01, 0.15), 0.6)
def scrape(d=1.2): n = int(d * SR); return norm(bp(rng.standard_normal(n), 1500, 7000) * env(n, 0.05, 0.3) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * np.arange(n) / SR)), 0.45)
def crackle(d):
    n = int(d * SR); x = hp(rng.standard_normal(n), 3000) * 0.08; idx = rng.integers(0, n, int(d * 40)); x[idx] += rng.standard_normal(len(idx)) * 1.2; return norm(x, 0.25)
def birds(d):
    out = np.zeros(int(d * SR))
    for k in range(int(d * 2)):
        c = chirp(); i = int(rng.random() * (len(out) - len(c))); out[i:i + len(c)] += c
    return out
import scenes as S1
ST = {n: t for n, t in S1.SC}; WD = S1.WORD; T0 = S1.T0; T1 = S1.T1
def vib(d=0.42, f=175):
    n = int(d * SR); tt = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * f * tt)) * 0.6 + np.sin(2 * np.pi * 2 * f * tt) * 0.3
    x = bp(x * (0.75 + 0.25 * np.sin(2 * np.pi * 23 * tt)), 90, 1800)
    rattle = bp(rng.standard_normal(n), 800, 3500) * 0.15 * (np.sin(2 * np.pi * f * tt) > 0.7)
    return norm((x + rattle) * env(n, 0.015, 0.05), 0.45)
def alert_tone(d=2.4):
    n = int(d * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * 853 * tt) + np.sin(2 * np.pi * 960 * tt)
    gate = ((tt % 0.6) < 0.45).astype(float); gate = lp(gate, 60)
    return norm(lp(x * gate, 5000) * env(n, 0.01, 0.15), 0.32)
def chaching():
    n = int(0.9 * SR); tt = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1568 * tt) + np.sin(2 * np.pi * 2093 * tt) * (tt > 0.08)) * np.exp(-tt * 5); x[:int(0.06 * SR)] += bp(rng.standard_normal(int(0.06 * SR)), 2000, 8000) * 0.6
    return norm(x, 0.5)
def thud(): n = int(0.5 * SR); tt = np.arange(n) / SR; return norm(np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 14) + 0.3 * lp(rng.standard_normal(n), 400) * np.exp(-tt * 25), 0.7)
def clank(): n = int(0.9 * SR); tt = np.arange(n) / SR; return norm((np.sin(2 * np.pi * 410 * tt) + 0.7 * np.sin(2 * np.pi * 1130 * tt) + 0.5 * np.sin(2 * np.pi * 2210 * tt)) * np.exp(-tt * 6) + 0.4 * bp(rng.standard_normal(n), 1000, 6000) * np.exp(-tt * 30), 0.7)
def engine(d, f=38):
    n = int(d * SR); tt = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * f * h * tt) / h for h in range(1, 7)) * (0.7 + 0.3 * np.sin(2 * np.pi * 6 * tt))
    return norm(lp(x + 0.4 * lp(rng.standard_normal(n), 300), 900) * env(n, 0.5, 0.8), 0.5)
def beep_rev(d):
    n = int(d * SR); tt = np.arange(n) / SR; return norm(np.sin(2 * np.pi * 1200 * tt) * ((tt % 1.0) < 0.5), 0.15)
def rainfx(d): n = int(d * SR); return norm(hp(rng.standard_normal(n), 900) * env(n, 1.5, 0.5) * (0.7 + 0.3 * lp(rng.standard_normal(n), 3)), 0.5)
def water_rush(d): n = int(d * SR); return norm(bp(rng.standard_normal(n), 200, 2500) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * np.arange(n) / SR)) * env(n, 0.4, 0.5), 0.6)
def bark(): n = int(0.28 * SR); tt = np.arange(n) / SR; f = 520 - 300 * tt / 0.28; return norm(np.sign(np.sin(np.cumsum(2 * np.pi * f / SR))) * np.exp(-tt * 9) * (1 - np.exp(-tt * 200)), 0.5)
def typing(d):
    out = np.zeros(int(d * SR)); t_ = 0
    while t_ < d - 0.05: c = click(); i = int(t_ * SR); out[i:i + len(c)] += c * (0.5 + 0.5 * rng.random()); t_ += 0.08 + 0.12 * rng.random()
    return out * 0.6
def rumble(d): n = int(d * SR); return norm(lp(rng.standard_normal(n), 90) * env(n, 0.8, 0.3) * np.linspace(0.3, 1, n), 0.8)
def rustle_(d): return g["rustle"](d)
def suck(d): n = int(d * SR); tt = np.arange(n) / SR; return norm(bp(rng.standard_normal(n), 300, 1500) * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * tt)) * env(n, 0.5, 0.5), 0.5)
def pull_start(): n = int(0.6 * SR); tt = np.arange(n) / SR; f = 200 + 600 * tt; return norm(bp(rng.standard_normal(n), 400, 3000) * np.exp(-tt * 4) + 0.3 * np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt * 5), 0.5)
def co_alarm(d):
    n = int(d * SR); tt = np.arange(n) / SR; gate = ((tt % 0.5) < 0.12) | (((tt % 0.5) > 0.2) & ((tt % 0.5) < 0.32))
    return norm(np.sin(2 * np.pi * 3100 * tt) * gate, 0.35)
def spray_fx(d): n = int(d * SR); return norm(hp(rng.standard_normal(n), 2500) * env(n, 0.2, 0.3), 0.35)
def ding(f=1318): n = int(0.8 * SR); tt = np.arange(n) / SR; return norm((np.sin(2 * np.pi * f * tt) + 0.6 * np.sin(2 * np.pi * f * 1.5 * tt)) * np.exp(-tt * 5), 0.35)
def twang():
    n = int(0.9 * SR); tt = np.arange(n) / SR; f = 900 * np.exp(-tt * 3) + 180
    return norm(np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt * 4) + 0.5 * bp(rng.standard_normal(n), 2000, 8000) * np.exp(-tt * 25), 0.8)
def whir(d, f0, f1, gn=0.4):
    n = int(d * SR); tt = np.arange(n) / SR; f = np.linspace(f0, f1, n)
    return norm(lp(np.sin(np.cumsum(2 * np.pi * f / SR)) + 0.4 * np.sign(np.sin(np.cumsum(2 * np.pi * f * 0.5 / SR))), 2500) * env(n, 0.2, 0.15), gn)
def screech(d):
    n = int(d * SR); tt = np.arange(n) / SR; f = np.linspace(2600, 1500, n) + 80 * np.sin(2 * np.pi * 31 * tt)
    return norm((np.sin(np.cumsum(2 * np.pi * f / SR)) * 0.6 + bp(rng.standard_normal(n), 1500, 7000) * 0.6) * env(n, 0.05, 0.3), 0.5)
def crowd(d, gn=0.3):
    n = int(d * SR); tt = np.arange(n) / SR; return norm(bp(rng.standard_normal(n), 300, 2200) * (0.6 + 0.4 * lp(rng.standard_normal(n), 4)) * env(n, 0.6, 0.6), gn)
def hiss(d): n = int(d * SR); return norm(hp(rng.standard_normal(n), 3000) * env(n, 0.1, 0.4), 0.3)
E = lambda n: ST[n]
def drone(d): n = int(d * SR); tt = np.arange(n) / SR; return norm((np.sin(2 * np.pi * 41 * tt) + 0.6 * np.sin(2 * np.pi * 61.5 * tt) + 0.3 * lp(rng.standard_normal(n), 200)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.12 * tt)) * env(n, 1.5, 1.5), 0.5)
def boing(d=0.7): n = int(d * SR); tt = np.arange(n) / SR; f = 180 + 520 * tt / d + 60 * np.sin(2 * np.pi * 14 * tt); return norm(np.sin(np.cumsum(2 * np.pi * f / SR)) * env(n, 0.01, 0.2), 0.45)
def slide(d=1.2, up=False): n = int(d * SR); tt = np.arange(n) / SR; f = (400 + 1200 * tt / d) if up else (1600 - 1200 * tt / d); return norm(np.sin(np.cumsum(2 * np.pi * f / SR)) * env(n, 0.02, 0.15), 0.4)
def warble(d): n = int(d * SR); tt = np.arange(n) / SR; f = 300 * np.exp(-tt * 1.2) + 60; return norm(np.sin(np.cumsum(2 * np.pi * f / SR)) * env(n, 0.1, 0.4), 0.4)
def pop_(): n = int(0.12 * SR); tt = np.arange(n) / SR; return norm(np.sin(2 * np.pi * (600 + 1500 * tt / 0.12) * tt) * np.exp(-tt * 30), 0.5)
def suction(d): n = int(d * SR); tt = np.arange(n) / SR; return norm(bp(rng.standard_normal(n), 150, 2500) * np.linspace(0.2, 1, n) * env(n, 0.3, 0.2), 0.5)
def bubbles_fx(d, gn=0.5):
    out = np.zeros(int(d * SR))
    for k in range(int(d * 14)):
        n = int(0.06 * SR); tt_ = np.arange(n) / SR; f = rng.uniform(300, 900) * (1 + tt_ * 8); x = np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt_ * 40)
        i = int(rng.random() * (len(out) - n)); out[i:i + n] += x * rng.uniform(0.3, 1)
    return norm(lp(out, 3000), gn)
def sonar(): n = int(2.2 * SR); tt_ = np.arange(n) / SR; return norm(np.sin(2 * np.pi * 1180 * tt_) * np.exp(-tt_ * 2.2) * (1 - np.exp(-tt_ * 300)), 0.3)
# ---------------- cues (AUDIO-MIX-STANDARD: no continuous bed, no per-scene whoosh)
def roar(d=1.1, f0=92, rough=1.0):
    """A big animal: falling growl with a chest resonance and a rasp on top."""
    n = int(d * SR); tt = np.arange(n) / SR; f = f0 * (1.25 - 0.45 * tt / d) * (1 + 0.05 * np.sin(2 * np.pi * 27 * tt)); ph = np.cumsum(f / SR)
    saw = 2 * (ph % 1) - 1; x = lp(saw, 900) + 0.6 * bp(saw, 250, 700) + 0.45 * rough * bp(rng.standard_normal(n), 200, 1800) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * tt))
    return norm(x * env(n, 0.10, 0.45), 0.6)
def caw():
    n = int(0.30 * SR); tt = np.arange(n) / SR; ph = np.cumsum((760 - 340 * tt / 0.30) * (1 + 0.04 * np.sin(2 * np.pi * 70 * tt)) / SR)
    return norm((bp(2 * (ph % 1) - 1, 700, 3200) + 0.35 * bp(rng.standard_normal(n), 900, 3500)) * env(n, 0.02, 0.12), 0.45)
def cluck():
    n = int(0.11 * SR); tt = np.arange(n) / SR; ph = np.cumsum((620 - 2300 * tt) / SR); return norm(bp(2 * (ph % 1) - 1, 350, 2600) * env(n, 0.006, 0.05), 0.4)
def squeak(): n = int(0.09 * SR); tt = np.arange(n) / SR; return norm(np.sin(np.cumsum(2 * np.pi * (2600 + 900 * np.sin(np.pi * tt / 0.09)) / SR)) * np.sin(np.pi * tt / 0.09), 0.25)
def gust(d): n = int(d * SR); return norm(bp(rng.standard_normal(n), 250, 1400) * np.sin(np.pi * np.arange(n) / n) ** 1.5 * (0.8 + 0.2 * np.sin(2 * np.pi * 0.9 * np.arange(n) / SR)), 0.4)
# the rock comes down
put(rumble(2.3), 0.0, 0.17); put(crackle(2.0), 0.2, 0.10); put(roar(0.9, 105), 1.85, 0.16)
# the shove
put(gust(0.55), E("push"), 0.24); put(thud(), E("push") + 0.56, 0.34); put(g["boom"](0.9), E("push") + 0.56, 0.16); put(slide(0.9, up=True), E("push") + 0.66, 0.13)
# the unlucky 13 percent
put(ding(1046), E("zone") + 0.62, 0.16)
for k in range(8): put(tick(), E("zone") + 0.75 + 0.22 * k, 0.16)
put(whir(0.7, 300, 520, 0.4), E("zone") + 3.80, 0.12); put(water_rush(0.9), E("zone") + 4.62, 0.30)
for k in range(3): put(pop_(), E("zone") + 4.58 + 0.12 * k, 0.24)
# bones, then the living thing
for _t in (0.5, 1.2, 2.0, 2.7): put(scrape(0.32), E("herd") + _t, 0.09)
put(slide(0.7, up=True), E("herd") + 3.6, 0.14); put(birds(1.7), E("herd") + 4.0, 0.20); put(roar(1.0, 88), E("herd") + 4.55, 0.22)
# the Arctic
put(gust(1.7), E("arctic") + 0.0, 0.26); put(gust(1.5), E("arctic") + 3.7, 0.18)
for k, _t in enumerate((1.55, 1.98, 2.40, 3.1, 3.35)): put(squeak(), E("arctic") + _t, 0.30)
# today
for _t in (0.35, 0.62): put(tone(415, 0.16, "sq"), E("today") + _t, 0.10)
for _t in (1.2, 1.95, 2.7): put(thud(), E("today") + _t, 0.17)
put(rumble(1.6), E("today") + 3.30, 0.24); put(gravel(), E("today") + 3.55, 0.17); put(gravel(), E("today") + 3.95, 0.15); put(birds(0.8), E("today") + 4.35, 0.18)
# under their feet
for _t in (0.42, 1.30, 2.45, 3.75, 4.95): put(thud(), E("burrow") + _t, 0.46); put(gravel(), E("burrow") + _t + 0.08, 0.10)
for _t in (0.75, 1.62, 2.0): put(squeak(), E("burrow") + _t, 0.18)
# the growth spurt
put(crackle(1.6), E("grow") + 0.1, 0.20); put(birds(1.4), E("grow") + 2.0, 0.14); put(slide(2.6, up=True), E("grow") + 2.2, 0.10); put(ding(1318), E("grow") + 4.85, 0.18)
# no apes, no you
put(pop_(), E("gone") + 1.18, 0.42); put(gravel(), E("gone") + 1.22, 0.12); put(pop_(), E("gone") + 3.36, 0.42); put(slide(0.5), E("gone") + 3.70, 0.10); put(thud(), E("gone") + 4.14, 0.26)
# finders keepers
put(squeak(), E("heir") + 0.22, 0.22); put(pop_(), E("heir") + 0.64, 0.36); put(ding(1568), E("heir") + 0.74, 0.16)
# the 1982 idea
put(ding(784), E("person") + 0.15, 0.18); put(crowd(1.5), E("person") + 3.6, 0.12)
# the clever one
put(caw(), E("crow") + 0.10, 0.24); put(scrape(0.5), E("crow") + 0.8, 0.07); put(pop_(), E("crow") + 1.62, 0.30)
# the one branch
put(g["boom"](1.1), E("branch") + 1.15, 0.30); put(crackle(0.9), E("branch") + 1.2, 0.14)
for k, f_ in enumerate((880, 1046, 1175, 1318)): put(ding(f_), E("branch") + 1.85 + 0.42 * k, 0.13)
# eleven thousand kinds
put(birds(2.5), E("flock"), 0.26); put(gust(1.4), E("flock") + 0.2, 0.14)
# dinner
for _t in (0.15, 0.48, 0.60, 1.05): put(cluck(), E("dinner") + _t, 0.26)
put(clink(), E("dinner") + 0.82, 0.12); put(roar(1.3, 82), E("dinner") + 1.78, 0.36)
sf.write(B + "sfx.wav", np.stack([Lt, Lt], 1)[:int(TOTAL * SR)], SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", B + "vo_nar.wav", "-stream_loop", "-1", "-i", C + "ep1v3/bgm.wav", "-i", B + "sfx.wav", "-filter_complex",
                ("[0:a]aformat=channel_layouts=stereo,volume=1.5,apad,atrim=duration=%.2f,asplit=3[v][vs][vs2];"
                 "[1:a]aformat=channel_layouts=stereo,volume=0.11[m];[2:a]aformat=channel_layouts=stereo,volume=1.15[s];"
                 "[m][vs]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=400[md];"
                 "[s][vs2]sidechaincompress=threshold=0.10:ratio=3:attack=15:release=300[sd];"
                 "[md][sd][v]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=9[a]") % TOTAL,
                "-map", "[a]", "-t", f"{TOTAL:.2f}", "-ar", "48000", B + "mix.wav"], check=True)
print("audio ok")
if len(sys.argv) > 1 and sys.argv[1] == "audio": sys.exit()
open(B + "parts.txt", "w").write("".join(f"file '{B}part{k}.mp4'\n" for k in range(7)))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B + "parts.txt", "-c", "copy", B + "base.mp4"], check=True)
vfc = (f"[0:v]noise=alls=2:allf=t,ass={B}cap.ass:fontsdir=/usr/share/fonts/truetype/google-fonts[v3];[1:v]format=rgba,scale=420:-1[bd];[v3][bd]overlay=(W-w)/2:60[v4];"
       f"[2:v]format=rgba,colorchannelmixer=aa=0.8[wm];[v4][wm]overlay=(W-w)/2:H-h-130,format=yuv420p[vo]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", B + "base.mp4", "-loop", "1", "-i", C + "brand/badge_explains.png", "-loop", "1", "-i", C + "brand/wm.png",
                "-filter_complex", vfc, "-map", "[vo]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "11M", "-bufsize", "22M", B + "vid.mp4"], check=True)
OUT = B + "full.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", B + "vid.mp4", "-i", B + "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT)
FIN = "/mnt/user-data/outputs/RedCapExplains_What_If_The_Asteroid_Missed.mp4"
# Single-pass loudnorm does NOT guarantee true peak -- it measured -0.8 dBTP on the
# first gold build, over the -1.0 ceiling in AUDIO-MIX-STANDARD. Hard-limit after it.
VF_FINAL = ("[0:v]setpts=PTS/1.08[v];"
            "[0:a]atempo=1.08,loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=0.85:level=disabled[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-filter_complex", VF_FINAL, "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "11M", "-bufsize", "22M", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", FIN], check=True)
print("final", FIN)
