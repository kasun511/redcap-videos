import sys; from film import *
boot(216, 384, 2); carinit(); a, b, n = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); R = []
for i in range(n): t = a + (b - a) * i / n; im, fx, k = raw(t); im = post(im, fx, t).copy(); cv2.putText(im, f"{t:.2f}", (4, 14), 0, .42, (0, 0, 0), 3); cv2.putText(im, f"{t:.2f}", (4, 14), 0, .42, (255, 255, 0), 1); R.append(im)
per = 10
while len(R) % per: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(R[i:i + per]) for i in range(0, len(R), per)])[:, :, ::-1])
