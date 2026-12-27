# rend.py : real 60 fps.  PD=parts python3 rend.py f0 f1   -> parts of 75 pictures in 2 processes (bt709), skips parts that are already there
import sys, os, subprocess, time, multiprocessing as mp
FPS = 60; CH = 75; W_, H_ = 1080, 1920; PD = os.environ.get("PD", "parts"); os.makedirs(PD, exist_ok=True)
def work(q, done):
    import film; from film import raw, post, boot, carinit, capt, brand
    boot(W_, H_, 2); carinit()
    while True:
        j = q.get()
        if j is None: return
        a, b = j; fn = f"{PD}/{a:05d}.mp4"; tmp = f"{PD}/tmp_{a:05d}.mp4"; t0 = time.time()
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_}x{H_}", "-r", "60", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "13", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-threads", "1", tmp], stdin=subprocess.PIPE)
        for f in range(a, b): t = f / FPS; im, fx, k = raw(t); im = post(im, fx, t).copy(); capt(im, t); brand(im); p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait(); os.replace(tmp, fn); print(a, b, k, round((time.time() - t0) / (b - a), 2), "s/picture", time.strftime("%H:%M:%S"), flush=True)
if __name__ == "__main__":
    import json; N = round(json.load(open("timeline2.json"))["dur"] * FPS); f0 = int(sys.argv[1]) if len(sys.argv) > 1 else 0; f1 = min(N, int(sys.argv[2])) if len(sys.argv) > 2 else N
    P = [(a, min(a + CH, N)) for a in range(0, N, CH)]; J = [p for p in P if p[1] > f0 and p[0] < f1 and not os.path.exists(f"{PD}/{p[0]:05d}.mp4")]; q = mp.Queue(); [q.put(j) for j in J]; [q.put(None) for _ in range(2)]
    W = [mp.Process(target=work, args=(q, None)) for _ in range(2)]; [w.start() for w in W]; [w.join() for w in W]
    open(PD + "/list.txt", "w").write("".join(f"file '{a:05d}.mp4'\n" for a, b in P)); print("all parts", sum(os.path.exists(f"{PD}/{a:05d}.mp4") for a, b in P), "of", len(P), time.strftime("%H:%M:%S"))
