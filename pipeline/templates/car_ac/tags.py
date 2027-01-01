# tags.py: draws the name tags: a small gold ring on the part, a thin line, a dark plate with the name
import json, math, os, numpy as np, cv2, cairo
from cap import CYS, sprite, paste, textpath, FACE
from labels import L; from tl import S
H_ = os.path.dirname(os.path.abspath(__file__)); _P = {}; _C = {}
def pos(nm, i, f):
    if nm not in _P: _P[nm] = json.load(open(f"{H_}/lab_{nm}.json"))
    return _P[nm][str(i)].get(str(f))
def plate(s, size=45):
    if s in _C: return _C[s]
    q = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)); e = textpath(q, s, size); w, h = int(e.x_advance + 52), int(size * 1.72); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w + 12, h + 12); c = cairo.Context(sf); r = h * .30; x, y = 6, 6
    def rr():
        c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
    rr(); c.set_source_rgba(.035, .030, .032, .88); c.fill(); rr(); c.set_line_width(3.2); c.set_source_rgb(1., .70, .26); c.stroke(); textpath(c, s, size); c.move_to(x + 26, y + h * .5 + size * .36); c.set_source_rgb(1, 1, 1); c.show_text(s); _C[s] = (np.ndarray((h + 12, w + 12, 4), "u1", sf.get_data()).copy() if sf.get_stride() == (w + 12) * 4 else np.ndarray((h + 12, sf.get_stride() // 4, 4), "u1", sf.get_data())[:, :w + 12].copy(), w, h); return _C[s]
def tags(im, t):
    f = int(round(t * 60)); Q = []
    for i, (nm, s, _, k0, k1, dx, dy) in enumerate(L):
        t0, t1 = S(k0), S(k1)
        if not t0 <= t < t1: continue
        p = pos(nm, i, f)
        if p is None: continue
        u = min(1, (t - t0) / .22); u = 1 - (1 - u) ** 3; o = min(1., u * 1.4, (t1 - t) / .10); a, w, h = plate(s); cx = min(max(p[0] + dx * u, w / 2 + 36), 1044 - w / 2); cy = min(max(p[1] + dy * u, 210 if any(a <= t < b for a, b, _ in CYS) else 600), 1650); (-10 < p[0] < 1090 and -10 < p[1] < 1930) and Q.append((p, cx, cy, a, w, h, o))
    if not Q: return
    ov = im.copy()
    for p, cx, cy, a, w, h, o in Q:
        if not (-20 < p[0] < 1100 and -20 < p[1] < 1940): continue
        x = min(max(p[0], cx - w / 2 + 24), cx + w / 2 - 24); y = cy - h / 2 if p[1] < cy else cy + h / 2; A, B = (int(p[0] * 8), int(p[1] * 8)), (int(x * 8), int(y * 8))
        for c, wd in (((10, 8, 8), 9), ((255, 205, 110), 4)): cv2.line(ov, A, B, c, wd, cv2.LINE_AA, 3)
        cv2.circle(ov, A, 15 * 8, (10, 8, 8), 9, cv2.LINE_AA, 3); cv2.circle(ov, A, 15 * 8, (255, 205, 110), 4, cv2.LINE_AA, 3); cv2.circle(ov, A, 6 * 8, (255, 255, 255), -1, cv2.LINE_AA, 3)
    al = min(q[6] for q in Q); im[:] = cv2.addWeighted(ov, 1., im, 0., 0) if al >= 1 else cv2.addWeighted(ov, al, im, 1 - al, 0)
    for p, cx, cy, a, w, h, o in Q: paste(im, a, cx, cy, 1.0, o)
