import cv2, numpy as np; from cap import *
YW, WH, RD = (1.0, .84, .16), (1, 1, 1), (1.0, .36, .28)
def rd(n): return cv2.cvtColor(cv2.imread(f"o/cov_{n}.png"), cv2.COLOR_BGR2RGB)
def txt(im, s, size, col, y, w=1000):
    a = sprite(s, size, col, .22)[0]; paste(im, a, 540, y, min(1, w / (a.shape[1] - 2 * (size * .22 + 14))))
def grad(im, y0, y1, k):
    g = np.interp(np.arange(1920), [y0 - 200, y0, y1, y1 + 200], [1, k, k, 1])[:, None, None]; return (im * g).clip(0, 255).astype("u1")
def save(im, n): brand(im); cv2.imwrite(n + ".jpg", cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92]); return cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
R = []
im = rd("ca").copy(); txt(im, "UNDER YOUR LAWN", 118, WH, 1022, 960); txt(im, "1,000x SAFER", 160, YW, 1545, 930); R.append(save(im, "cover_A"))
im = rd("ps").copy(); txt(im, "THE POWER IS OUT", 100, WH, 1130, 960); txt(im, "NOW WHAT?", 200, YW, 1310, 1000); R.append(save(im, "cover_B"))
im = rd("pt").copy(); txt(im, "5 PEOPLE", 170, WH, 420, 980); txt(im, "1 BUCKET", 200, YW, 610, 1000); txt(im, "2 WEEKS UNDERGROUND", 84, WH, 1500, 980); R.append(save(im, "cover_C"))
cv2.imwrite("/tmp/cov.jpg", cv2.cvtColor(np.hstack(R), cv2.COLOR_RGB2BGR))
