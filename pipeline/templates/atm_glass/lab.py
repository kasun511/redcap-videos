# lab.py: the finish of every picture: glow around bright things, darker edges, then words
from cap import *
SH = [("s1", 0, 1.40), ("s2", 1.40, 2.99), ("s3", 2.99, 6.82), ("s4", 6.82, 8.20), ("s5", 8.20, 11.18), ("s6", 11.18, 13.08), ("s7", 13.08, 16.36), ("s8", 16.36, 19.09), ("s9", 19.09, 21.95), ("s10", 21.95, 24.82), ("s11", 24.82, 28.60), ("s12", 28.60, 32.42), ("s13", 32.42, 36.95), ("s14", 36.95, 39.68), ("s15", 39.68, 45.27), ("s16", 45.27, 49.45), ("s17", 49.45, 55.95), ("s19", 55.95, 61.68)]
CUTS = [1.40, 2.99, 4.65, 6.82, 8.20, 9.72, 11.18, 13.08, 16.36, 19.09, 21.95, 24.82, 26.05, 28.60, 32.42, 33.92, 36.95, 38.62, 39.68, 41.66, 45.27, 46.80, 48.42, 49.45, 50.66, 52.90, 55.95, 57.17]
HITS = [9.40, 10.62, 21.28, 23.45, 29.45, 30.95, 33.15, 37.33, 45.50, 47.50, 51.17, 54.88]
_v = {}
def grade(im, t):
    H, W = im.shape[:2]
    if "v" not in _v:
        y, x = np.mgrid[0:H, 0:W].astype("f4"); r = np.hypot((x - W / 2) / (W * .82), (y - H * .52) / (H * .66)); v = np.clip(1.06 - .42 * np.clip(r - .45, 0, 9) ** 1.5, .35, 1.06); _v["v"] = v[:, :, None]
    s = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype("f4"); m = s.max(2, keepdims=True); b = s * np.clip((m - 175) / 70, 0, 1); g = cv2.GaussianBlur(b, (0, 0), 5) * .30 + cv2.GaussianBlur(b, (0, 0), 20) * .34 + cv2.GaussianBlur(b, (0, 0), 52) * .26; g *= np.array([1.08, .92, .72], "f4"); f = im.astype("f4") * _v["v"]; g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR); f = 255 - (255 - f) * (255 - np.clip(g, 0, 255)) / 255
    z = t - 10.62
    if 0 <= z < .22: f += (255 - f) * .55 * math.exp(-z * 22) * np.array([1., .86, .6], "f4")
    return f.clip(0, 255).astype("u1")
def zoomfx(im, t):
    """a tiny push at every cut, so that the picture hits together with the beat"""
    u = min([t - c for c in CUTS + HITS if t >= c] or [9]); k = 1 + .045 * math.exp(-u * 13)
    if k < 1.002: return im
    H, W = im.shape[:2]; return cv2.warpAffine(im, np.float32([[k, 0, W / 2 * (1 - k)], [0, k, H / 2 * (1 - k)]]), (W, H), flags=cv2.INTER_LINEAR)
def dress(im, t): im = grade(zoomfx(im, t), t).copy(); capt(im, t); brand(im); return im
