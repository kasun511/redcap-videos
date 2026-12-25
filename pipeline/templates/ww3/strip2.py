"""strip2.py V|W out cols t.. : listed times from the finished parts"""
import sys, json, subprocess
from PIL import Image, ImageDraw
F, out, nc = sys.argv[1], sys.argv[2], int(sys.argv[3]); ts = [float(a) for a in sys.argv[4:]]; P_ = json.load(open(f"r{F}/parts.json")); w = int(1950 / nc) - 4; h = int(w * (16 / 9 if F == "V" else 9 / 16)); w -= w % 2; h -= h % 2; S = Image.new("RGB", (nc * (w + 4), (len(ts) + nc - 1) // nc * (h + 4)))
for k, t in enumerate(ts):
    p = next(q for q in P_ if q[1] <= t < q[2] or q is P_[-1])
    try: im = Image.frombytes("RGB", (w, h), subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t-p[1]:.3f}", "-i", f"r{F}/p{p[0]:02d}.mp4", "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout)
    except Exception: im = Image.new("RGB", (w, h), (90, 0, 90))
    ImageDraw.Draw(im).text((3, h - 12), f"{t:.1f} p{p[0]}", fill=(255, 255, 0)); S.paste(im, ((k % nc) * (w + 4), (k // nc) * (h + 4)))
S.save(out); print(S.size)
