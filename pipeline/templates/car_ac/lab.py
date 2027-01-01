# lab.py: the finish of every picture: glow around bright things, darker edges, then words
from cap import *
from tags import tags
from tl import K, S
SH = [(n, round(S(a) * 60) / 60, round(S(b) * 60) / 60) for n, (a, b) in K.items()]
CUTS = [S(k) for k in (4, 7, 13, 21, 25.5, 29, 33, 37, 41, 46, 50, 53, 55.5, 58.5, 64, 71, 75, 76.5, 81, 85, 89, 95, 98, 102, 106, 110, 114, 117, 121, 125.5, 131, 138, 142.5, 147, 152, 158, 163, 168, 173, 181, 184.5, 187, 189, 191)]
HITS = [S(k) for k in (2, 10.5, 14.5, 16.5, 18.5, 20, 22, 27, 32, 77, 117.5, 119.6, 133, 183, 185.2)]
_v = {}
def grade(im, t):
    H, W = im.shape[:2]
    if "v" not in _v:
        y, x = np.mgrid[0:H, 0:W].astype("f4"); r = np.hypot((x - W / 2) / (W * .82), (y - H * .52) / (H * .66)); v = np.clip(1.06 - .42 * np.clip(r - .45, 0, 9) ** 1.5, .35, 1.06); _v["v"] = v[:, :, None]
    s = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype("f4"); m = s.max(2, keepdims=True); b = s * np.clip((m - 175) / 70, 0, 1); g = cv2.GaussianBlur(b, (0, 0), 5) * .30 + cv2.GaussianBlur(b, (0, 0), 20) * .34 + cv2.GaussianBlur(b, (0, 0), 52) * .26; g *= np.array([1.08, .92, .72], "f4"); f = im.astype("f4") * _v["v"]; g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR); f = 255 - (255 - f) * (255 - np.clip(g, 0, 255)) / 255
    z = t - S(27)
    if 0 <= z < .22: f += (255 - f) * .22 * math.exp(-z * 22) * np.array([1., .86, .6], "f4")
    return f.clip(0, 255).astype("u1")
def zoomfx(im, t):
    """a tiny push at every cut, so that the picture hits together with the beat"""
    u = min([t - c for c in CUTS + HITS if t >= c] or [9]); k = 1 + .045 * math.exp(-u * 13)
    if k < 1.002: return im
    H, W = im.shape[:2]; return cv2.warpAffine(im, np.float32([[k, 0, W / 2 * (1 - k)], [0, k, H / 2 * (1 - k)]]), (W, H), flags=cv2.INTER_LINEAR)
def dress(im, t): im = grade(zoomfx(im, t), t).copy(); tags(im, t); capt(im, t); brand(im); return im
