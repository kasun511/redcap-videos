"""Contact sheet of stills: strip.py out.jpg cols t t t ..."""
import sys, cv2, numpy as np, subprocess
out, cols, ts = sys.argv[1], int(sys.argv[2]), [float(x) for x in sys.argv[3:]]
subprocess.run(["python3", "scenes.py", "still"] + [str(x) for x in ts], check=True)
im = []
for x in ts:
    a = cv2.resize(cv2.imread(f"st/{x:06.2f}.png"), (432, 768), interpolation=cv2.INTER_AREA)
    cv2.putText(a, f"{x:.2f}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 4); cv2.putText(a, f"{x:.2f}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2); im.append(a)
while len(im) % cols: im.append(np.zeros_like(im[0]))
cv2.imwrite(out, np.vstack([np.hstack(im[i:i + cols]) for i in range(0, len(im), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
