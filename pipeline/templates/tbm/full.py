# full.py out.jpg t : one picture in full size
import sys, time; from film import *
boot(1080, 1920, 2)
for i in range(1, len(sys.argv), 2):
    t = float(sys.argv[i + 1]); t0 = time.time(); im, fx, k = raw(t); im = post(im, fx, t).copy(); capt(im, t); brand(im); print(k, t, round(time.time() - t0, 2)); cv2.imwrite(sys.argv[i], im[:, :, ::-1], [1, 92])
