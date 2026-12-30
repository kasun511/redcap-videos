import json, math, os, numpy as np, cairo, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); TL = json.load(open(HERE + "/timeline.json")); WD = TL["words"]; DUR = TL["dur"]; FPS = 60
nw = lambda s: "".join(ch for ch in s.lower() if ch.isalnum())
FACE = cairo.ToyFontFace("Montserrat Black", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
def textpath(c, s, size, face=FACE): c.set_font_face(face); c.set_font_size(size); e = c.text_extents(s); return e
def sprite(s, size, col, ow=.20, ls=0.0, col2=None):
    k = (s, size, col, ow, col2)
    if k in sprite.c: return sprite.c[k]
    q = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)); e = textpath(q, s, size); pad = int(size * ow + 14); wd, ht = int(e.x_advance + 2 * pad), int(size * 1.25 + 2 * pad); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, wd, ht); c = cairo.Context(sf); textpath(c, s, size); c.set_line_join(cairo.LINE_JOIN_ROUND)
    y = pad + size * .92; c.move_to(pad, y + size * .045); c.text_path(s); c.set_line_width(size * ow * 1.0); c.set_source_rgba(.06, .04, .07, .95); c.stroke_preserve(); c.fill(); c.move_to(pad, y); c.text_path(s); c.set_line_width(size * ow); c.set_source_rgba(.06, .04, .07, 1); c.stroke(); c.move_to(pad, y); c.text_path(s); c.set_source_rgb(*col); c.fill()
    a = np.ndarray((ht, wd, 4), "u1", sf.get_data()).copy(); sprite.c[k] = (a, pad, y); return sprite.c[k]
sprite.c = {}
def paste(im, a, cx, cy, sc=1.0, alpha=1.0, rot=0.0):
    """premultiplied BGRA sprite onto an RGB picture"""
    h, w_ = a.shape[:2]; H_, W_ = im.shape[:2]
    if abs(sc - 1) > .004 or rot:
        M = cv2.getRotationMatrix2D((w_ / 2, h / 2), rot, sc); nw_, nh = int(w_ * sc * 1.08 + abs(rot) * h * .03) + 4, int(h * sc * 1.08 + abs(rot) * w_ * .02) + 4; M[0, 2] += nw_ / 2 - w_ / 2; M[1, 2] += nh / 2 - h / 2; a = cv2.warpAffine(a, M, (nw_, nh), flags=cv2.INTER_LINEAR); h, w_ = nh, nw_
    x0, y0 = int(round(cx - w_ / 2)), int(round(cy - h / 2)); xa, ya, xb, yb = max(0, x0), max(0, y0), min(W_, x0 + w_), min(H_, y0 + h)
    if xa >= xb or ya >= yb: return
    q = a[ya - y0:yb - y0, xa - x0:xb - x0]; al = q[:, :, 3:4].astype("f4") * (alpha / 255); im[ya:yb, xa:xb] = (im[ya:yb, xa:xb] * (1 - al) + q[:, :, 2::-1].astype("f4") * alpha + .5).clip(0, 255).astype("u1")
# ------------------------------------------------------------------ captions: one to three words at a time
KEY = {"2", "weeks", "locked", "1959", "honeymoon", "door", "count", "bin", "90", "dust", "nobody", "dead", "radio", "hot", "you", "bulb", "breath", "water", "pump", "navy", "99", "rash", "1", "3", "bucket", "lid", "8", "4", "litres", "beans", "scissors", "hand", "loud", "snoring", "vacuum", "nothing", "sun", "phone", "window", "calendar", "needle", "1000", "zero", "garden", "mexico", "41", "married", "who"}
def cards():
    SUB = [(0, "two", ["2"]), (0, "nineteen fiftynine", ["1959"]), (2, "ninety percent", ["90%"]), (7, "nineteen sixtytwo", ["1962"]), (7, "ninetynine", ["99"]), (7, "two", ["2"]), (7, "one in three", ["1", "in", "3"]), (9, "eight", ["8"]), (9, "four", ["4"]), (9, "four", ["4"]), (10, "two", ["2"]), (13, "a thousand", ["1,000"]), (15, "fortyone", ["41"]), (16, "two", ["2"]), (2, "hour one", ["Hour", "1"]), (3, "day one", ["Day", "1"]), (4, "day two", ["Day", "2"]), (8, "day four", ["Day", "4"]), (9, "day five", ["Day", "5"]), (10, "day seven", ["Day", "7"]), (12, "day ten", ["Day", "10"]), (13, "day fourteen", ["Day", "14"])]
    WW = [dict(d) for d in WD]; got = 0
    for ln, a, b in SUB:
        a = a.split()
        for i in range(len(WW)):
            if WW[i]["line"] == ln and [nw(x["w"]) for x in WW[i:i + len(a)]] == a:
                tail = WW[i + len(a) - 1]["w"][-1]; b = b + [""] * (len(a) - len(b)); b[-1 if len([x for x in b if x]) == len(a) else 0] += tail if tail in ".,?!" else ""
                for k, x in enumerate(b): WW[i + k]["w"] = x
                got += 1; break
        else: raise SystemExit(("not found", ln, a))
    WW = [d for d in WW if d["w"]]
    PH = []                                                 # phrases: the words between two marks (. , ? !) of one line
    for d in WW:
        if not PH or PH[-1][-1]["line"] != d["line"] or (PH[-1][-1]["w"] and PH[-1][-1]["w"][-1] in ".,?!"): PH.append([])
        PH[-1].append(d)
    i = 0
    while i < len(PH) - 1:                                  # a very short phrase ("Oh,") goes with the next one
        if PH[i + 1][0]["t"] - PH[i][0]["t"] < .35 and PH[i][0]["line"] == PH[i + 1][0]["line"]: PH[i:i + 2] = [PH[i] + PH[i + 1]]
        else: i += 1
    WEAK = {"a", "the", "and", "of", "to", "with", "in", "for", "is", "its", "it's", "from", "that", "against", "an", "as", "but"}; KK = {nw(q) for q in KEY}; C = []
    for p in PH:
        n = len(p); txt = lambda i, j: " ".join(x["w"].strip(".,?") for x in p[i:j] if x["w"]); best = [(0.0, [])] + [None] * n
        for j in range(1, n + 1):
            for i in range(max(0, j - 4), j):
                q = [x for x in p[i:j] if x["w"]]; T_ = txt(i, j)
                if best[i] is None or (len(T_) > 15 and len(q) > 1) or (len(q) > 3 and len(T_) > 14): continue
                c = 1 + (.9 if len(q) == 1 and n > 1 and nw(q[0]["w"]) not in KK else 0) + (.3 if j < n and nw(p[j - 1]["w"]) in {nw(z) for z in WEAK} else 0) + (2.0 if j < n and nw(p[j - 1]['w']) in ('10', '4', '30', '20', '1000', '100', '2') else 0) + .02 * abs(len(T_) - 11) + (.8 if not q else 0); c += best[i][0]
                if best[j] is None or c < best[j][0]: best[j] = (c, best[i][1] + [(i, j)])
        for i, j in best[n][1]: q = p[i:j]; C.append(dict(words=[x["w"] for x in q if x["w"]], t=q[0]["t"], line=q[0]["line"], last=q[-1]["t"]))
    for i, c in enumerate(C):
        nx = C[i + 1]["t"] if i + 1 < len(C) else DUR; c["end"] = min(nx, c["last"] + 1.15)
    C[0]["t"] = 0.0; return C
CARDS = cards(); CY = 1338; CYS = []
def capt(im, t, k=1.0):
    for c in CARDS:
        if c["t"] - .02 <= t < c["end"] - .02:
            ws = [x.strip(".,?") for x in c["words"]]; sp = []; W_ = 0
            for x in ws: key = nw(x) in {nw(q) for q in KEY}; sz = (92 if key else 78) * k; a, pad, y = sprite(x, int(sz), (1.0, .84, .16) if key else (1, 1, 1)); sp.append((a, pad, W_, sz)); W_ += a.shape[1] - 2 * pad + int(25 * k)
            W_ -= int(25 * k); u = t - c["t"] + .02; s = 1 + .16 * math.exp(-u * 17) * math.cos(u * 26); lim = im.shape[1] * .93; s = min(s, lim / max(W_, 1)) if W_ > lim else s
            cy = next((y for a_, b_, y in CYS if a_ <= t < b_), CY)
            for a, pad, x0, sz in sp: cx = im.shape[1] / 2 + (x0 - pad + a.shape[1] / 2 - W_ / 2) * s; paste(im, a, cx, cy * k, s)
            return
_br = {}
def brand(im, k=1.0, badge=True, wm=True):
    if not _br:
        b = cv2.imread("/home/claude/cruise/brand/badge_explains2.png", -1); w_ = cv2.imread("/home/claude/cruise/brand/wm.png", -1)
        for n, a in (("b", b), ("w", w_)): a = a.astype("f4"); a[:, :, :3] *= a[:, :, 3:4] / 255; _br[n] = a.astype("u1")
    H_, W_ = im.shape[:2]
    if badge: a = _br["b"]; paste(im, cv2.resize(a, None, fx=k * BS, fy=k * BS, interpolation=cv2.INTER_AREA) if k * BS != 1 else a, W_ / 2, 112 * k)
    if wm: a = _br["w"]; paste(im, cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k != 1 else a, W_ / 2, 1762 * k, 1.0, .85)
BS = 420 / 880
