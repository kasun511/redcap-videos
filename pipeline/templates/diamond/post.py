import json, re, subprocess, numpy as np, soundfile as sf, math, sys
sys.path.insert(0, "/home/claude/kb/diamond")
B = "/home/claude/kb/diamond/"; C = "/home/claude/cruise/"; SR = 48000
TL = json.load(open(B + "timeline.json")); LINES = TL["lines"]
pn_ = lambda w: re.sub(r"[^a-z0-9%']", "", w.lower())
for e_ in LINES:
    ws_ = e_["words"]; out_ = []; i_ = 0
    while i_ < len(ws_):
        if len(out_) >= 2 and i_ + 1 < len(ws_) and [pn_(w) for w, _ in ws_[i_:i_ + 2]] == [pn_(w) for w, _ in out_[-2:]] and ws_[i_][1] - out_[-2][1] < 0.6: i_ += 2; continue
        if out_ and pn_(ws_[i_][0]) not in ['very'] and pn_(ws_[i_][0]) == pn_(out_[-1][0]) and ws_[i_][1] - out_[-1][1] < 0.5: i_ += 1; continue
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
L_ = S1.L
def kettle_w(d=1.1):
    n = int(d * SR); tt = np.arange(n) / SR; f = np.minimum(2350, 1500 + 1500 * tt) + 25 * np.sin(2 * np.pi * 23 * tt); return norm((np.sin(np.cumsum(2 * np.pi * f / SR)) + 0.15 * hp(rng.standard_normal(n), 3500)) * env(n, 0.25, 0.25), 0.4)
def cricket(d=0.5, f=4300):
    n = int(d * SR); tt = np.arange(n) / SR; return norm(np.sin(2 * np.pi * f * tt) * (np.sin(2 * np.pi * 17 * tt) > 0.1) * env(n, 0.05, 0.12), 0.16)
def buzz(d=0.3, f=150): return norm(lp(tone(f, d, "sq") + 0.6 * tone(f * 1.01, d, "sq"), 1600) * env(int(d * SR), 0.01, 0.08), 0.4)
def music_box(f):
    n = int(1.3 * SR); tt = np.arange(n) / SR; return norm((np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 3.01 * tt) * np.exp(-tt * 9)) * np.exp(-tt * 3.6), 0.4)
def snore(d=1.1):
    n = int(d * SR); tt = np.arange(n) / SR; ph = np.cumsum((66 + 14 * np.sin(np.pi * tt / d)) / SR); return norm(bp(2 * (ph % 1) - 1 + 0.5 * rng.standard_normal(n), 120, 900) * np.sin(np.pi * tt / d) ** 1.4, 0.4)
def yawn(d=1.1):
    n = int(d * SR); tt = np.arange(n) / SR; f = 210 + 120 * np.sin(np.pi * tt / d) - 70 * tt / d; ph = np.cumsum(f / SR); return norm(bp(2 * (ph % 1) - 1, 350, 1500) * env(n, 0.25, 0.5) + 0.25 * bp(rng.standard_normal(n), 500, 2500) * env(n, 0.3, 0.5), 0.4)
def flushfx(d=1.7):
    n = int(d * SR); tt = np.arange(n) / SR; return norm(bp(rng.standard_normal(n), 180, 2600) * np.interp(tt / d, [0, .08, .55, 1], [0, 1, .7, 0]) * (0.7 + 0.3 * np.sin(2 * np.pi * (3 + 9 * tt / d) * tt)), 0.6)
def flashfx(): n = int(0.32 * SR); tt = np.arange(n) / SR; x = hp(rng.standard_normal(n), 2500) * np.exp(-tt * 16); x[:int(0.02 * SR)] *= 2.2; return norm(x, 0.5)
def scrub(d=0.22): n = int(d * SR); return norm(bp(rng.standard_normal(n), 900, 5200) * np.sin(np.pi * np.arange(n) / n), 0.35)
def fizz(d): n = int(d * SR); x = hp(rng.standard_normal(n), 3500) * (rng.random(n) > 0.55); return norm(x * env(n, 0.15, 0.4), 0.35)
def magma(d): n = int(d * SR); return norm((lp(rng.standard_normal(n), 140) * 1.4 + 0.5 * lp(rng.standard_normal(n), 600)) * (0.75 + 0.25 * np.sin(2 * np.pi * 5 * np.arange(n) / SR)) * env(n, 0.3, 0.4), 0.7)
def boom(d=1.8): n = int(d * SR); tt = np.arange(n) / SR; return norm(np.sin(2 * np.pi * (46 + 40 * np.exp(-tt * 7)) * tt) * np.exp(-tt * 2.6) + 0.7 * lp(rng.standard_normal(n), 700) * np.exp(-tt * 3.4), 0.9)
# the press
HIT = WD(0, "not", 1, 0.9); XX = WD(0, "coal", 1, 1.6)
put(whir(1.15, 60, 95, 0.4), 0.02, 0.34); put(creak(0.9), 0.15, 0.16); put(squeak(), 0.35, 0.24); put(squeak(), 0.75, 0.30); put(thud(), HIT - 0.02, 0.85); put(gravel(), HIT, 0.50); put(gravel(), HIT + 0.12, 0.34); put(boom(0.9), HIT - 0.01, 0.42); put(hiss(0.7), HIT + 0.40, 0.24); put(clank(), XX - 0.02, 0.34); put(buzz(0.26, 140), XX + 0.02, 0.20)
# dead plants
put(birds(0.5), E("swamp") + 0.02, 0.14); put(creak(0.7), E("swamp") + 0.42, 0.26); put(thud(), E("swamp") + 0.94, 0.40); put(rumble(0.6), E("swamp") + 0.50, 0.30); put(pop_(), E("swamp") + 0.92, 0.40); put(squeak(), E("swamp") + 1.05, 0.26)
# the old crystal and the first plant
for k in range(3): put(creak(0.7), E("old") + 0.25 + 1.25 * k, 0.13)
put(pop_(), E("old") + L_("old", 1, "diamonds", 1, 0.5), 0.26); PL = E("old") + L_("old", 1, "plant", 1, 2.0) - 0.30; put(pop_(), PL + 0.06, 0.50); put(slide(0.32, up=True), PL, 0.20); put(squeak(), PL + 0.34, 0.26); put(ding(1568), PL + 0.48, 0.18)
# the cake
for k in range(10): put(click(), E("cake") + 0.12 + 0.05 * k, 0.24)
put(crackle(2.2), E("cake") + 0.4, 0.30); BL = E("cake") + L_("cake", 2, "billion", 1, 1.1); steps(BL - 0.15, BL + 0.2, 0.09, 0.22); put(hiss(1.0), BL + 0.36, 0.52)
# straight down
GO = E("dive") + L_("dive", 3, "go", 1, 1.6)
for q_ in (GO - 1.55, GO - 1.05, GO - 0.52): put(tone(880, 0.12) * env(int(0.12 * SR), 0.004, 0.05), q_, 0.20)
put(tone(1320, 0.30) * env(int(0.30 * SR), 0.004, 0.12), GO, 0.20); put(whir(1.5, 90, 170, 0.4), GO + 0.1, 0.30); put(gravel(), GO + 0.42, 0.40); put(rumble(1.4), GO + 0.3, 0.30)
CO = E("dive") + L_("dive", 3, "coal", 1, 3.0); [put(squeak(), CO + 0.02 + 0.13 * k, 0.22) for k in range(3)]; MI = E("dive") + L_("dive", 3, "mine", 1, 4.6); put(clank(), MI - 0.25, 0.22); put(bell(0.4), MI - 0.10, 0.10); KE = E("dive") + L_("dive", 3, "keep", 1, 5.3); put(whir(2.3, 110, 420, 0.4), KE + 0.05, 0.26); put(gust(2.0), KE + 0.2, 0.30); put(thud(), E("dive") + L_("dive", 3, "kilometres", 1, 7.3) + 0.12, 0.55)
# hot
put(crackle(2.2), E("mantle") + 0.1, 0.30); put(magma(2.2), E("mantle"), 0.22); put(kettle_w(0.8), E("mantle") + L_("mantle", 4, "hot", 1, 1.3) - 0.1, 0.12)
# forty five oceans
SQ = E("squeeze") + L_("squeeze", 4, "squeeze", 1, 0.3)
for k in range(45): put(pop_() if k % 3 else click(), SQ + 0.26 + 0.047 * k, 0.24 + 0.004 * k); put(thud(), SQ + 0.26 + 0.047 * k, 0.10) if k % 5 == 4 else None
put(creak(1.2), SQ + 1.0, 0.30); put(bubbles_fx(1.2), SQ + 2.4, 0.20); put(creak(0.7), SQ + 2.7, 0.22)
# the lock
LK = E("lattice") + L_("lattice", 5, "locks", 1, 1.0); put(rumble(0.95), LK - 0.95, 0.34); put(clank(), LK, 0.44); put(thud(), LK, 0.38); put(ding(2093), LK + 0.04, 0.26); DI = E("lattice") + L_("lattice", 5, "diamond", 1, 2.3); [put(ding(f_), DI + 0.07 * k, 0.15) for k, f_ in enumerate((1568, 1976, 2349, 3136))]
put(pop_(), E("pencil") + 0.06, 0.40); PE = E("pencil") + L_("pencil", 5, "pencil", 1, 1.4) - 0.12; put(pop_(), PE - 0.04, 0.42); put(boing(0.4), PE, 0.22); [put(scrub(0.13), E("pencil") + 0.35 + 0.17 * k, 0.16) for k in range(4)]
# the wait
for k in range(18): put(tick(), E("wait") + 0.10 + 0.27 * k, 0.36)
for w_, n_ in (("billion", 1), ("two", 1), ("three", 1)): put(pop_(), E("wait") + L_("wait", 6, w_, n_, 2.5), 0.44); put(boing(0.4), E("wait") + L_("wait", 6, w_, n_, 2.5) + 0.02, 0.16)
put(snore(1.0), E("wait") + L_("wait", 6, "three", 1, 4.2) + 0.30, 0.26)
# the crack, the fizz, the ride
CR = E("fizz") + L_("fizz", 7, "crack", 1, 0.7) - 0.10; put(gravel(), CR, 0.70); put(creak(0.6), CR, 0.44); put(thud(), CR + 0.42, 0.44); put(squeak(), CR + 0.16, 0.30); FI = E("fizz") + L_("fizz", 7, "fizzy", 1, 2.4); put(fizz(1.6), FI - 0.35, 0.52); put(bubbles_fx(1.5), FI - 0.3, 0.34); SH = E("fizz") + L_("fizz", 7, "shoots", 1, 3.4) - 0.04; put(boom(1.2), SH, 0.62); put(gust(2.6), SH + 0.05, 0.40); put(fizz(2.7), SH, 0.34); put(magma(2.7), SH, 0.24)
GR = E("fizz") + L_("fizz", 7, "grabs", 1, 4.3)
for k in range(3): put(pop_(), GR + 0.06 + 0.52 * k, 0.56); put(slide(0.28, up=True), GR + 0.04 + 0.52 * k, 0.24)
# the race
put(engine(3.0, 58), E("race") + 0.02, 0.34); put(gust(2.6), E("race") + 0.1, 0.24); put(fizz(3.0), E("race") + 0.05, 0.22); put(ding(1760), E("race") + L_("race", 8, "car", 1, 1.4) - 0.12, 0.14)
put(slide(0.7), E("slow") + 0.05, 0.24); put(creak(0.8), E("slow") + 0.6, 0.20); PC = E("slow") + L_("slow", 8, "pencil", 1, 1.3); put(pop_(), PC, 0.62); put(warble(0.6), PC + 0.02, 0.20); put(tone(262, 0.26) * env(int(0.26 * SR), 0.01, 0.12), PC + 0.55, 0.12); put(tone(208, 0.34) * env(int(0.34 * SR), 0.01, 0.16), PC + 0.80, 0.12)
# nobody saw it
BW = E("boom") + L_("boom", 9, "blows", 1, 0.5); put(rumble(0.5), BW - 0.46, 0.50); put(boom(2.0), BW, 0.80); put(gravel(), BW + 0.05, 0.60); put(gravel(), BW + 0.25, 0.44); put(magma(4.2), BW + 0.1, 0.34); put(roar(0.9, 118, 0.6), E("seats") + 0.35, 0.22)
for k in range(7): put(click(), E("seats") + 0.5 + 0.31 * k, 0.24)
HU = E("seats") + L_("seats", 9, "human", 1, 1.4) - 0.28; put(pop_(), HU + 0.02, 0.50); put(cricket(0.4), HU + 0.75, 0.30); put(cricket(0.4), HU + 1.30, 0.30)
# the carrot
put(slide(0.32, up=True), E("carrot") + 0.02, 0.26); put(boing(0.4), E("carrot") + 0.2, 0.26); put(squeak(), E("carrot") + 0.7, 0.22); BU = E("carrot") + L_("carrot", 10, "blue", 1, 1.8) - 0.10; put(scrape(0.5), BU, 0.40); put(gravel(), BU + 0.1, 0.44); [put(ding(f_), BU + 0.36 + 0.09 * k, 0.12) for k, f_ in enumerate((2093, 2637, 3136))]
for k in range(8): put(clink(), E("pit") + 0.22 + 0.40 * k, 0.22); put(gravel(), E("pit") + 0.26 + 0.40 * k, 0.18)
# the scales
RK = E("scales") + L_("scales", 10, "million", 1, 0.9) - 0.20; put(slide(0.24), RK, 0.24); put(thud(), RK + 0.24, 0.48); put(gravel(), RK + 0.26, 0.40); put(boom(0.9), RK + 0.24, 0.20); put(creak(0.9), RK + 0.34, 0.24); put(gust(0.7), E("scales") + L_("scales", 10, "less", 1, 2.6) - 0.10, 0.20); [put(ding(f_), E("scales") + L_("scales", 10, "diamonds", 1, 3.5) - 0.12 + 0.08 * k, 0.16) for k, f_ in enumerate((1568, 2093, 2637, 3136))]
# not forever
put(hum(1.0, 100), E("forever") + 0.02, 0.24); NT = E("forever") + L_("forever", 11, "not", 1, 1.0) - 0.04; put(zap(), NT, 0.80); put(clank(), NT + 0.05, 0.40); put(zap(), NT + 0.30, 0.44); put(creak(0.6), NT + 0.35, 0.30); put(zap(), NT + 0.80, 0.30)
for k in range(20): put(tick(), E("slowly") + 0.10 + 0.255 * k, 0.26)
TU = E("slowly") + L_("slowly", 11, "turning", 1, 3.4); put(scrape(1.3), TU, 0.22); [put(gravel(), TU + 0.2 + 0.34 * k, 0.16) for k in range(4)]
SW = E("bones") + L_("bones", 11, "not", 3, 1.4) - 0.06; put(ding(1568), E("bones") + 0.25, 0.14); put(pop_(), SW, 0.50); put(gust(0.5), SW, 0.40); [put(clink(), SW + 0.18 + 0.08 * k, 0.24) for k in range(5)]; put(creak(0.7), SW + 0.6, 0.20); put(ding(2349), SW + 0.95, 0.16)
# tell them
put(crowd(2.4, 0.3), E("tell") + 0.02, 0.24); put(pop_(), E("tell") + L_("tell", 12, "diamond", 1, 1.4) - 0.06, 0.40); put(buzz(0.24, 140), E("tell") + L_("tell", 12, "coal", 1, 2.7) - 0.24, 0.16); steps(E("tell") + L_("tell", 12, "coal", 1, 2.7) - 0.34, E("again") - 0.05, 0.12, 0.22)
put(whir(2.2, 95, 60, 0.4), E("again") + 0.05, 0.32); put(creak(0.9), E("again") + 0.6, 0.20); put(squeak(), E("again") + 0.9, 0.22); put(squeak(), E("again") + 1.6, 0.26)
import glob as _gl
PARTS = len(_gl.glob(B + 'part[0-9]*.mp4'))
# level the effects line by line: 12 to 18 dB under the voice (AUDIO-MIX-STANDARD), never by ear alone
vo_, vsr_ = sf.read(B + "vo_nar.wav"); vo_ = vo_ if vo_.ndim == 1 else vo_.mean(1); db_ = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); G_ = np.ones(N)
if vsr_ != SR: vo_ = np.interp(np.arange(int(len(vo_) * SR / vsr_)) / SR, np.arange(len(vo_)) / vsr_, vo_)
for e_ in LINES:
    a_, b_ = int(e_["t0"] * SR), int(e_["t1"] * SR); gap_ = db_(vo_[a_:b_] * 1.5) - db_(Lt[a_:b_] * 1.15); G_[a_:b_] = 10 ** ((gap_ - 14.0) / 20) if gap_ < 14.0 else min(1.6, 10 ** ((gap_ - 17.0) / 20)) if gap_ > 17.0 else 1.0
k_ = int(0.08 * SR); G_ = np.convolve(G_, np.ones(k_) / k_, "same"); Lt = Lt * G_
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
open(B + "parts.txt", "w").write("".join(f"file '{B}part{k}.mp4'\n" for k in range(PARTS)))
FIN = "/mnt/user-data/outputs/RedCapExplains_Diamonds_Do_Not_Come_From_Coal.mp4"
# One encode, not three: parts -> captions, badge, watermark, x1.08 -> the light delivery file. Hard-limit the peak after loudnorm.
vf = (f"[0:v]noise=alls=2:allf=t,ass={B}cap.ass:fontsdir=/usr/share/fonts/truetype/google-fonts[v3];[1:v]format=rgba,scale=420:-1[bd];[v3][bd]overlay=(W-w)/2:60[v4];"
      f"[2:v]format=rgba,colorchannelmixer=aa=0.8[wm];[v4][wm]overlay=(W-w)/2:H-h-130,trim=duration={TOTAL:.3f},setpts=PTS/1.08,fps=30,format=yuv420p[vo];"
      f"[3:a]atrim=duration={TOTAL:.3f},atempo=1.08,loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=0.85:level=disabled[ao]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B + "parts.txt", "-loop", "1", "-framerate", "30", "-i", C + "brand/badge_explains.png", "-loop", "1", "-framerate", "30", "-i", C + "brand/wm.png", "-i", B + "mix.wav",
                "-filter_complex", vf, "-map", "[vo]", "-map", "[ao]", "-t", f"{TOTAL / 1.08:.3f}", "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-maxrate", "6M", "-bufsize", "12M", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", FIN], check=True)
print("final", FIN)
