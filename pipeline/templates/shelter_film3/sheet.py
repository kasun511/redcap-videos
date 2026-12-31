import sys, glob, cv2, numpy as np
F = [f for a in sys.argv[2:] for f in sorted(glob.glob(f"o/{a}_*.png"))]; I = []
for f in F: im = cv2.resize(cv2.imread(f), (360, 640), interpolation=cv2.INTER_AREA); cv2.putText(im, f[2:-4].split("_")[0] + " %.1f" % (int(f[-9:-4]) / 60), (6, 24), 0, .7, (0, 255, 255), 2); I.append(im)
c = 6; I += [np.zeros_like(I[0])] * ((-len(I)) % c); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(I[i:i + c]) for i in range(0, len(I), c)]))
