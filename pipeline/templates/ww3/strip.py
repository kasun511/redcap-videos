"""strip.py V|W out.png t0 t1 step cols : frames taken from the FINISHED parts"""
import sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw
F, out, t0, t1, st, nc = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:6]), int(sys.argv[6]); P_ = json.load(open(f"r{F}/parts.json")); w, h = ((150, 266) if F == "V" else (300, 168)); w = int(1950 / nc) - 4; h = int(w * (16 / 9 if F == "V" else 9 / 16)); w -= w % 2; h -= h % 2
ts = np.arange(t0, t1, st); S = Image.new("RGB", (nc * (w + 4), (len(ts) + nc - 1) // nc * (h + 4)))
for k, t in enumerate(ts):
    p = next((q for q in P_ if q[1] <= t < q[2]), None)
    try: r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t-p[1]:.3f}", "-i", f"r{F}/p{p[0]:02d}.mp4", "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; im = Image.frombytes("RGB", (w, h), r)
    except Exception as e: im = Image.new("RGB", (w, h), (90, 0, 90))
    ImageDraw.Draw(im).text((3, h - 12), f"{t:.0f}", fill=(255, 255, 0)); S.paste(im, ((k % nc) * (w + 4), (k // nc) * (h + 4)))
S.save(out); print(S.size, len(ts))
