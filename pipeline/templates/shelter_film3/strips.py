import glob, cv2, numpy as np, sys
F = sorted(glob.glob("v2/" + (sys.argv[1] if len(sys.argv) > 1 else "*") + "_*.mp4"), key=lambda f: int(f[-9:-4])); I = []; tot = 0; flag = []; prev = {}
for f in F:
    v = cv2.VideoCapture(f); a = int(f[-9:-4]); m = f.split("/")[1].split("_")[0]; n = 0
    while 1:
        ok, im = v.read()
        if not ok: break
        s = cv2.resize(im, (54, 96), interpolation=cv2.INTER_AREA).astype(float); 
        if m in prev and prev[m][0] == a + n - 1 and np.abs(s - prev[m][1]).mean() > 7: flag.append((m, round((a + n) / 60, 2), round(np.abs(s - prev[m][1]).mean(), 1)))
        if s.mean() < 6: flag.append((m, round((a + n) / 60, 2), "dark"))
        prev[m] = (a + n, s)
        if (a + n) % 12 == 0: t = cv2.resize(im, (168, 299), interpolation=cv2.INTER_AREA); cv2.putText(t, f"{m} {(a+n)/60:.1f}", (3, 15), 0, .45, (0, 255, 255), 1); I.append(t)
        n += 1; tot += 1
print(tot, len(I)); print(flag[:80])
c = 16; r = 6
for k in range(0, len(I), c * r):
    J = I[k:k + c * r]; J += [np.zeros_like(I[0])] * ((-len(J)) % c); cv2.imwrite(f"/tmp/st{k // (c * r)}.jpg", np.vstack([np.hstack(J[i:i + c]) for i in range(0, len(J), c)]))
