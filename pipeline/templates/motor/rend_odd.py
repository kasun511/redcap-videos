# rend.py : python3 rend.py OUT t0 t1 [brand 0/1]  -> parts in 2 processes, then one file with the voice
import sys, os, subprocess, time, multiprocessing as mp
OUT, A, B = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); BR = len(sys.argv) < 5 or sys.argv[4] != "0"; FPS = 30; f0, f1 = round(A * FPS), round(B * FPS); CH = 75; W_, H_ = 1080, 1920
PD = os.environ.get("PD", "parts"); os.makedirs(PD, exist_ok=True); P = [(a, min(a + CH, f1)) for a in range(f0, f1, CH)]
def work(q):
    import film; from film import raw, post, boot, carinit, capt, brand
    boot(W_, H_, 2); carinit()
    while True:
        j = q.get()
        if j is None: return
        a, b = j; fn = f"{PD}/{a:05d}.mp4"; t0 = time.time(); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_}x{H_}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "13", "-pix_fmt", "yuv420p", "-threads", "1", fn], stdin=subprocess.PIPE)
        for f in range(a, b): t = (f + .5) / FPS; im, fx, k = raw(t); im = post(im, fx, t); im = im.copy(); capt(im, t); BR and brand(im); p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait(); print(a, b, round((time.time() - t0) / (b - a), 2), "s/frame", flush=True)
if __name__ == "__main__":
    q = mp.Queue(); [q.put(j) for j in P]; [q.put(None) for _ in range(2)]; W = [mp.Process(target=work, args=(q,)) for _ in range(2)]; [w.start() for w in W]; [w.join() for w in W]
    open(PD + "/list.txt", "w").write("".join(f"file '{a:05d}.mp4'\n" for a, b in P)); vo = sys.argv[5] if len(sys.argv) > 5 else "vo.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", PD + "/list.txt", "-ss", str(A), "-t", str(B - A), "-i", vo, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", OUT], check=True); print("done", OUT)
