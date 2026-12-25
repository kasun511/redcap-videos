import cv2, numpy as np, sys
F = sys.argv[1]; c = cv2.VideoCapture(F); print("fps", c.get(5), "frames", int(c.get(7))); prev = None; D = []; keep = {}; want = {61, 62, 63, 1203, 1204, 2077, 3521, 3522, 5167, 5168}
i = 0
while True:
    ok, im = c.read()
    if not ok: break
    s = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA).astype("i2")
    if prev is not None: D.append(float(np.abs(s - prev).mean()))
    prev = s
    if i in want: keep[i] = im
    i += 1
D = np.array(D); print("read", i, "| pictures that do not change:", int((D < .02).sum()), "| at", np.where(D < .02)[0][:20] / 60)
sys.argv = ["x"]; sys.path.insert(0, "/home/claude/kb/motor"); from film import *
boot(1080, 1920, 2); carinit()
for n in sorted(keep):
    e = []
    for k in (-1, 0, 1): t = (n + k) / 60; im, fx, _ = raw(t); im = post(im, fx, t).copy(); capt(im, t); brand(im); e.append(round(float(np.abs(keep[n][:, :, ::-1].astype("i2") - im.astype("i2")).mean()), 2))
    print("picture", n, "difference to the drawing at -1, 0, +1 steps:", e, "ok" if e[1] == min(e) else "WRONG ORDER")
