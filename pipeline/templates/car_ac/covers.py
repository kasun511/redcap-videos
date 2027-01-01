# three covers, three different hooks, on pictures of the film itself. python3 covers.py
import cv2, glob, numpy as np; from lab import *
YW, WH, RD = (1.0, .84, .16), (1, 1, 1), (1.0, .36, .28)
def fr(t):
    f = round(t * 60); m = next(k for k, a, b in SH if a <= t < b); F = [p for p in sorted(glob.glob(f"v2/{m}_[0-9]*.mp4")) if int(p[-9:-4]) <= f]; v = cv2.VideoCapture(F[-1]); v.set(1, f - int(F[-1][-9:-4])); ok, im = v.read()
    im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_LANCZOS4); im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 2), -.35, 0); return cv2.cvtColor(im, cv2.COLOR_BGR2RGB).copy()
def lift(im, g, k=1.): return ((im / 255.) ** g * 255 * k).clip(0, 255).astype("u1")
def txt(im, s, size, col, y, w=1000, x=540): a = sprite(s, size, col, .22)[0]; paste(im, a, x, y, min(1, w / (a.shape[1] - 2 * (size * .22 + 14))))
def arrow(im, p, q, col=(255, 214, 40)):
    for w, c in ((34, (12, 10, 10)), (18, col)): cv2.arrowedLine(im, p, q, c, w, cv2.LINE_AA, tipLength=.32)
def save(im, n): brand(im); cv2.imwrite(n + ".jpg", cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92]); return cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    R = []
    im = lift(grade(fr(15.95), 15.95), .72, 1.05); txt(im, "THIS LIVES IN", 150, WH, 300, 1000); txt(im, "YOUR WALLET", 190, YW, 1330, 1010); arrow(im, (540, 410), (520, 590)); R.append(save(im, "cover_A"))
    im = lift(grade(fr(2.9), 2.9), .66, 1.05); txt(im, "WHO TOLD IT", 170, WH, 300, 1000); txt(im, "TO PAY YOU?", 190, YW, 1560, 1010); R.append(save(im, "cover_B"))
    im = lift(grade(fr(53.5), 53.5), .66, 1.05); txt(im, "TOO SLOW?", 190, WH, 420, 1000); txt(im, "IT TAKES IT BACK", 150, YW, 1380, 1010); R.append(save(im, "cover_C"))
    cv2.imwrite("/tmp/cov.jpg", cv2.cvtColor(np.hstack(R), cv2.COLOR_RGB2BGR))
