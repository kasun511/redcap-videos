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
from tl import S
KEY = {"this", "computer", "pressure", "ice", "faster", "relay", "magnet", "pistons", "hot", "condenser", "liquid", "drier", "sensor", "opening", "cold", "boils", "filter", "blower", "water", "freeze", "off", "on", "flap", "recirculation", "seats", "oil", "together", "outside", "silence"}
W_ = [(.05, 3.9, "What happens when"), (.05, 3.9, "|you press THIS?"), (7.2, 10.2, "The signal runs"), (10.5, 12.9, "to the computer"), (13.1, 14.4, "Fan running?"), (15.0, 16.4, "Pressure OK?"), (17.0, 18.4, "No ice?"), (19.9, 20.95, "GO!"), (21.3, 25.3, "Engine turns faster"), (25.7, 28.9, "A relay clicks"), (29.3, 32.9, "A magnet grabs the wheel"), (33.1, 36.9, "Now the compressor turns"), (37.2, 40.9, "A tilted disc pushes pistons"), (41.2, 45.9, "They squeeze the gas"), (46.1, 49.9, "Squeezed gas gets HOT"), (50.2, 52.9, "Hot gas goes to the front"), (53.1, 55.4, "CONDENSER"), (55.6, 58.4, "The fan blows the heat out"), (58.7, 63.8, "Hot gas turns into liquid"), (64.2, 66.9, "DRIER"), (67.1, 70.9, "It catches water and dirt"), (71.2, 74.9, "A sensor feels the pressure"), (75.2, 76.9, "One tiny opening"), (77.1, 80.9, "Pressure drops"), (81.1, 84.9, "Suddenly very COLD"), (85.2, 88.9, "The cold liquid boils"), (89.1, 94.8, "and takes in the heat"), (95.2, 97.9, "Cabin FILTER"), (98.1, 101.9, "BLOWER"), (102.1, 105.9, "Hot air in, cold air out"), (106.2, 109.9, "Water from the air"), (110.1, 113.9, "drips under the car"), (114.2, 116.9, "Before the fins freeze..."), (117.4, 119.3, "Clutch OFF"), (119.6, 120.95, "Clutch ON"), (121.2, 125.4, "A flap mixes in warm air"), (125.9, 127.5, "Window"), (127.6, 129.2, "Face"), (129.3, 130.9, "Feet"), (131.2, 132.9, "RECIRCULATION"), (133.1, 137.9, "The same cool air again"), (138.2, 142.4, "In some cars, the SEATS too"), (142.6, 146.9, "Cold air from below"), (147.1, 151.9, "through tiny holes"), (152.2, 154.9, "The gas goes home"), (155.1, 157.9, "The oil rides along"), (158.2, 162.9, "Everything works together"), (168.2, 172.9, "Round and round"), (173.2, 176.9, "It never made cold"), (177.1, 180.9, "It moved the heat outside"), (181.5, 182.9, "Press again"), (183.1, 184.4, "Light OFF"), (185.2, 186.9, "Clutch lets go"), (187.1, 188.9, "Fan slows down"), (189.1, 190.9, "The last drop")]
def cards(): return [dict(words=w.lstrip("|").split(), t=S(a), end=S(b), row=1 if w[0] == "|" else 0) for a, b, w in W_]
CARDS = cards(); CY = 392; CYS = [(S(110.1), S(113.9), 1500), (S(189.1), S(190.9), 1560)]
def capt(im, t, k=1.0):
    for c in CARDS:
        if c["t"] - .02 <= t < c["end"] - .02:
            ws = c["words"]; tx = " ".join(ws); L = [ws]
            if len(tx) > 18: n = min(range(1, len(ws)), key=lambda n: max(len(" ".join(ws[:n])), len(" ".join(ws[n:]))) + (.5 if len(" ".join(ws[:n])) > len(" ".join(ws[n:])) else 0)); L = [ws[:n], ws[n:]]
            for r, ln in enumerate(L):
                sp = []; W = 0
                for x in ln: key = nw(x) in KEY; sz = (88 if key else 74) * k; a, pad, y = sprite(x, int(sz), (1.0, .84, .16) if key else (1, 1, 1)); sp.append((a, pad, W)); W += a.shape[1] - 2 * pad + int(25 * k)
                W -= int(25 * k); u = t - c["t"] + .02; s = 1 + .16 * math.exp(-u * 17) * math.cos(u * 26); lim = im.shape[1] * .93; s = min(s, lim / max(W, 1)) if W > lim else s; cy = next((y for a_, b_, y in CYS if a_ <= t < b_), CY) + 104 * (r + c["row"]); o = min(1, (c["end"] - t) / .08)
                for a, pad, x0 in sp: paste(im, a, im.shape[1] / 2 + (x0 - pad + a.shape[1] / 2 - W / 2) * s, cy * k, s, max(0, o))
_br = {}
def brand(im, k=1.0, badge=True, wm=True):
    if not _br:
        b = cv2.imread("/home/claude/cruise/brand/badge_explains2.png", -1); w_ = cv2.imread("/home/claude/cruise/brand/wm.png", -1)
        for n, a in (("b", b), ("w", w_)): a = a.astype("f4"); a[:, :, :3] *= a[:, :, 3:4] / 255; _br[n] = a.astype("u1")
    H_, W_ = im.shape[:2]
    if badge: a = _br["b"]; paste(im, cv2.resize(a, None, fx=k * BS, fy=k * BS, interpolation=cv2.INTER_AREA) if k * BS != 1 else a, W_ / 2, 112 * k)
    if wm: a = _br["w"]; paste(im, cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k != 1 else a, W_ / 2, 1762 * k, 1.0, .85)
BS = 340 / 880
