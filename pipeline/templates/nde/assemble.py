"""Split narrator + Maya takes into lines, tighten pauses, interleave, write timeline.json + voice tracks."""
import json, re, subprocess, difflib, numpy as np, soundfile as sf
B = "/home/claude/kb/nde/"; SR = 48000
CLEAN = "highpass=f=75,equalizer=f=250:t=q:w=1.5:g=-2,equalizer=f=3500:t=q:w=1.2:g=2.5,equalizer=f=7000:t=q:w=2:g=-1.5,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150:makeup=2,alimiter=limit=0.97"
MAYA_CLEAN = "highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.97"
RADIO = "highpass=f=450,lowpass=f=3200,acompressor=threshold=-24dB:ratio=6:makeup=6,volume=1.1,alimiter=limit=0.9"
def load(src, fx):
    out = B + "tmp_" + src.split("/")[-1]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", fx + ",aresample=48000", "-ac", "1", out], check=True)
    return sf.read(out)[0]
def silences(x):
    # frame energy based silence detection (20 ms frames)
    f = int(0.02 * SR); n = len(x) // f; e = np.array([np.sqrt(np.mean(x[i * f:(i + 1) * f] ** 2)) for i in range(n)])
    thr = max(e.max() * 0.03, 1e-4); quiet = e < thr
    return quiet, f
def gap_split(x, t_prev_last, t_next_first):
    """ONE shared cut boundary for the gap between two adjacent lines: the
       quietest 20 ms frame between the previous line's last word and the next
       line's first word. Both lines are clamped to it, so their segments can
       never overlap and no phrase can ever be emitted twice.
       The scans below are energy-relative (thr = peak * 0.03) and run on the
       COMPRESSED copy, where the compressor lifts the pauses toward the peak;
       unclamped, the forward scan runs through the next phrase and the
       backward scan runs back through the previous one. Both were live bugs."""
    f = int(0.02 * SR)
    lo, hi = int((t_prev_last + 0.10) * SR / f), int(t_next_first * SR / f)
    if hi <= lo + 1: return (t_prev_last + t_next_first) / 2
    e = np.array([np.sqrt(np.mean(x[k * f:(k + 1) * f] ** 2)) for k in range(lo, hi)])
    return (lo + int(e.argmin())) * f / SR

_CUTS = {}
def cuts(x, al, tag):
    if tag not in _CUTS:
        _CUTS[tag] = [gap_split(x, al[k][1], al[k + 1][0]) for k in range(len(al) - 1)]
    return _CUTS[tag]

def edges(x, t_first, t_last, t_floor=None, t_ceil=None):
    """refine [start, end] of a phrase given first/last word start times,
       kept inside [t_floor, t_ceil] -- the shared boundaries of its gaps."""
    quiet, f = silences(x)
    i = int(t_first * SR / f)
    imin = 0 if t_floor is None else max(0, int(t_floor * SR / f))
    while i > imin and not quiet[i - 1]: i -= 1
    j = int(t_last * SR / f) + 2
    jmax = len(quiet) if t_ceil is None else min(len(quiet), int(t_ceil * SR / f))
    run = 0
    while j < jmax:
        run = run + 1 if quiet[j] else 0
        if run >= 6: j -= 5; break
        j += 1
    a = max(0, i * f / SR - 0.04)
    b = min(len(x) / SR, j * f / SR + 0.06)
    if t_ceil is None:
        # FINAL line of the take: everything left in the audio belongs to it.
        # Stopping at the first 120 ms gap silently drops a trailing word that
        # sits after a short pause -- the "You want them [outside]" bug, where
        # the payoff word was cut off the end of the reel. Trim trailing
        # silence instead of hunting for the first gap.
        k = len(quiet) - 1
        while k > j and quiet[k]: k -= 1
        b = min(len(x) / SR, (k + 1) * f / SR + 0.06)
    if t_floor is not None: a = max(a, t_floor)
    if t_ceil is not None: b = min(b, t_ceil)
    return a, b
def dedupe(asr):
    out = []
    for w, t in asr:
        if out and out[-1][0].lower() == w.lower() and abs(out[-1][1] - t) < 0.35: continue
        if out and t < out[-1][1] - 0.05: continue
        out.append((w, t))
    return out
norm = lambda s: re.sub(r"[^a-z0-9:'-]", "", s.lower())
def align(lines, asr, repl):
    toks = []
    for li, ln in enumerate(lines):
        s = ln
        for a, b in repl: s = s.replace(a, b)
        for w in s.split():
            if norm(w): toks.append((li, norm(w)))
    A = [t for _, t in toks]; Bw = [norm(w) for w, _ in asr]
    sm = difflib.SequenceMatcher(None, A, Bw, autojunk=False)
    m = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): m[a + k] = b + k
    res = []
    for li in range(len(lines)):
        idx = [k for k, (l, _) in enumerate(toks) if l == li]
        hit = [m[k] for k in idx if k in m]
        if not hit: raise SystemExit(f"no match line {li}: {lines[li]}")
        res.append((asr[min(hit)][1], asr[max(hit)][1], [asr[h] for h in range(min(hit), max(hit) + 1)]))
    return res
NL = json.load(open(B + "nar_lines.json"))
# Script spelling -> what the ASR actually emitted.
# ⚠️ str.replace is CASE-SENSITIVE. A spoken number that OPENS a line is
# capitalised, so the lower-case entry never matches, align() finds no token,
# and edges() cuts the number off the FRONT of the line. That silently removed
# three numbers from the 18 Dec build. Every line-initial number needs its
# capitalised form here too.
# Script spelling -> what the ASR actually emitted.
# WARNING: str.replace is CASE-SENSITIVE. A spoken number that OPENS a line is
# capitalised, so a lower-case entry never matches, align() finds no token, and
# edges() cuts the number off the FRONT of the line. Three numbers were lost that
# way on 18 Dec. Lines 3, 6 here open with spoken numbers - hence the first three.
REPL = [("Fifteen hospitals. Four years. Two thousand and sixty cardiac arrests.",
         "15 hospitals, four years, 2,060 cardiac arrests."),
        ("Thirty nine percent", "39%"),
        ("Two thousand and sixty", "2,060"),
        ("Fifteen hospitals", "15 hospitals"),
        ("thirty nine percent", "39%"),
        ("A thousand shelves, high on", "A thousand shelves high on"),
        ("no shelf. The test barely", "no shelf, the test barely"),
        ("Yet spin a pilot", "Yet, spin a pilot"),
        ("his heart was stopped. The robot voice of the defibrillator. A man in a blue hat.",
         "his heart was stopped: the robot voice of the defibrillator, a man in a blue hat."),
        ("\u2026", " ")]
nar = load(B + "nar_raw.wav", CLEAN)
NA = align(NL, dedupe(json.load(open(B + "asr_nar_raw.json"))), REPL)
TV = "highpass=f=200,lowpass=f=6000,equalizer=f=2500:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=4:makeup=3,alimiter=limit=0.9"
MIA_FX = "highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.97"
INSP_FX = "highpass=f=100,equalizer=f=2500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:makeup=2,alimiter=limit=0.95"
MAYA = {}
MREPL = [("one year","1 year"),("…", " ")]
maya = {}
for k, (lines, f, fx) in MAYA.items():
    x = load(B + f, fx); al = align(lines, json.load(open(B + f"asr_{MAYA[k][1][:-4]}.json")), MREPL)
    maya[k] = (x, lines, al)
INS = {}
BLOCK_END = {0, 1, 2, 4, 5, 6, 7, 8}
seq = []
for i in range(len(NL)):
    seq.append(("nar", None, i))
    seq += INS.get(i, [])
track = {k: np.zeros(int(90 * SR)) for k in ("nar",)}
tl = []; t = 0.4
for who, key, i in seq:
    if who == "nar":
        x = nar; t0w, t1w, ws = NA[i]; text = NL[i]; al = NA; tag = "nar"
    else:
        x, lines, al = maya[key]; t0w, t1w, ws = al[i]; text = lines[i]; tag = key
    cl = cuts(x, al, tag)
    lo = cl[i - 1] if i > 0 else None
    hi = cl[i] if i < len(cl) else None
    a, b = edges(x, t0w, t1w, lo, hi); seg = x[int(a * SR):int(b * SR)]
    tr = track[who]; s = int(t * SR); tr[s:s + len(seg)] += seg
    tl.append({"who": who, "key": key, "i": i, "text": text, "t0": round(t, 3), "t1": round(t + len(seg) / SR, 3),
               "words": [(w, round(t + (tw - a), 3)) for w, tw in ws]})
    gap = 0.18
    if who != "nar" or (seq.index((who, key, i)) + 1 < len(seq) and seq[seq.index((who, key, i)) + 1][0] != "nar"): gap = 0.4
    if who == "nar" and i in BLOCK_END: gap = 0.32
    if who == "nar": gap += {0: 0.3, 1: 0.2, 7: 0.25, 8: 0.25}.get(i, 0)
    t += len(seg) / SR + gap
TOTAL = t + 0.7
for k in track: sf.write(B + f"vo_{k}.wav", track[k][:int(TOTAL * SR)], SR)
json.dump({"total": TOTAL, "lines": tl}, open(B + "timeline.json", "w"), indent=1)
print("total", round(TOTAL, 2))
for e in tl: print(f'{e["t0"]:7.2f} {e["t1"]:7.2f} {e["who"]:4s} {e["text"][:60]}')
