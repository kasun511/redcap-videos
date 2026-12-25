"""sheet.py out.jpg cols scale t t t ... : small stills, one process"""
import sys, cv2, numpy as np
out, cols, sc, ts = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4:]
src = open("scenes.py").read().split('if __name__ == "__main__":')[0]; exec(src)
if ts[0] == "auto":
    n = float(ts[1]); st = [s for _, s in SC] + [TOTAL]; ts = []
    for a, b in zip(st, st[1:]): k = max(2, int(round((b - a) / n))); ts += [a + 0.12 + (b - a - 0.20) * j / (k - 1) for j in range(k)]
else: ts = [float(x) for x in ts]
im = []
for t in ts:
    s = render(t); a = np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, :3].copy(); a = cv2.resize(a, (int(W * sc), int(H * sc)), interpolation=cv2.INTER_AREA); cv2.putText(a, f"{t:.2f}", (4, 15), 0, 0.45, (0, 0, 0), 3); cv2.putText(a, f"{t:.2f}", (4, 15), 0, 0.45, (255, 255, 255), 1); im.append(a)
while len(im) % cols: im.append(np.zeros_like(im[0]))
rows = [np.hstack(im[i:i + cols]) for i in range(0, len(im), cols)]; per = 4
for p in range(0, len(rows), per): cv2.imwrite(out.replace(".jpg", f"{p // per}.jpg"), np.vstack(rows[p:p + per]), [cv2.IMWRITE_JPEG_QUALITY, 88])
print(len(ts), "stills,", (len(rows) + per - 1) // per, "sheets")
