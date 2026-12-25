# look.py : single frames in half size, side by side.  python3 look.py out t1,t2,...
import sys; from film import *
boot(540, 960, 2); carinit(); ts = [float(x) for x in sys.argv[2].split(",")]; per = int(sys.argv[3]) if len(sys.argv) > 3 else 4; R = []
for t in ts: im, fx, k = raw(t); im = post(im, fx, t).copy(); capt(im, t, .5); brand(im, .5); cv2.putText(im, f"{k} {t:.2f}", (8, 20), 0, .5, (0, 0, 0), 3); cv2.putText(im, f"{k} {t:.2f}", (8, 20), 0, .5, (255, 255, 0), 1); R.append(im)
while len(R) % per: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(R[i:i + per]) for i in range(0, len(R), per)])[:, :, ::-1])
