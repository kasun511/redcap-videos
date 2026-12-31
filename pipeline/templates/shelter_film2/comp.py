# comp.py: parts from the graphics card + captions + sound -> delivery file. python3 comp.py DIR out.mp4
import sys, glob, subprocess, numpy as np, cv2; from lab import *
D, out = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else int(round(DUR * 60)); W, H = 1080, 1920
def rd(nm, A, B):
    for f in sorted(glob.glob(f"{D}/{nm}_[0-9]*.mp4")):
        a = int(f[-9:-4])
        if a >= B or a + 60 <= A: continue
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-vf", f"scale={W}:{H}:flags=lanczos:in_color_matrix=bt709,format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); k = 0
        while True:
            b = p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            yield a + k, np.frombuffer(b, "u1").reshape(H, W, 3); k += 1
e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "60", "-i", "-", "-i", "mix.wav", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-profile:v", "high", "-level", "4.2", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
n = 0; last = None; dup = 0
def patched(nm, A, B):   # newer pictures (zo2, zp2) replace the first ones
    P = {f: im.copy() for f, im in rd(nm + "2", A, B)} if glob.glob(f"{D}/{nm}2_*.mp4") else {}
    if P: print(nm, "new pictures", len(P), min(P), max(P), flush=True)
    for f, im in rd(nm, A, B): yield f, P.get(f, im)
for nm, a, b in SH:
    A, B = int(round(a * 60)), min(N, int(round(b * 60)))
    if A >= N: break
    for f, im in patched(nm, A, B):
        if f < A or f >= B: continue
        assert f == n, (nm, f, n); s = im[::16, ::16].astype(int)
        if last is not None and np.abs(s - last).max() == 0: dup += 1
        last = s; e.stdin.write(dress(im.copy(), f / 60).tobytes()); n += 1
while n < N: e.stdin.write(dress(im.copy(), n / 60).tobytes()); n += 1
e.stdin.close(); e.wait(); print("pictures", n, "of", N, "| same as the one before:", dup)
