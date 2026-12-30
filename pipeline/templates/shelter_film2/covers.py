import cv2, numpy as np; from cap import *
YW, WH, RD = (1.0, .84, .16), (1, 1, 1), (1.0, .36, .28)
def rd(n): return cv2.cvtColor(cv2.imread(f"o/cov_{n}.png"), cv2.COLOR_BGR2RGB)
def txt(im, s, size, col, y, w=1000):
    a = sprite(s, size, col, .22)[0]; paste(im, a, 540, y, min(1, w / (a.shape[1] - 2 * (size * .22 + 14))))
def grad(im, y0, y1, k):
    g = np.interp(np.arange(1920), [y0 - 200, y0, y1, y1 + 200], [1, k, k, 1])[:, None, None]; return (im * g).clip(0, 255).astype("u1")
def save(im, n): brand(im); cv2.imwrite(n + ".jpg", cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92]); return cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
R = []
im = rd("cva").copy(); im = grad(im, -300, -250, 1.); txt(im, "HONEYMOON", 168, YW, 300, 1010); txt(im, "IN A BUNKER", 128, WH, 455, 1000); txt(im, "14 DAYS LOCKED IN", 92, WH, 1530, 980); R.append(save(im, "cover_A"))
im = rd("zj").copy(); txt(im, "99 MEN", 210, YW, 420, 1000); txt(im, "1 SHELTER", 150, WH, 600, 1000); txt(im, "2 WEEKS LATER...", 104, WH, 1500, 980); R.append(save(im, "cover_B"))
im = rd("zk").copy(); txt(im, "DAY 4", 230, YW, 430, 1000); txt(im, "THE BUCKET", 150, WH, 620, 1000); txt(im, "COULD YOU DO 14 DAYS?", 84, WH, 1500, 980); R.append(save(im, "cover_C"))
cv2.imwrite("/tmp/cov.jpg", cv2.cvtColor(np.hstack(R), cv2.COLOR_RGB2BGR))
