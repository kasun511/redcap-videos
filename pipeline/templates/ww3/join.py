"""join.py V|W out.mp4 : join the parts without encoding again, check every part's frames, add the mix"""
import sys, json, subprocess, os
F, out = sys.argv[1], sys.argv[2]; B = "/home/claude/kb/ww3/"; P_ = json.load(open(B + f"r{F}/parts.json")); bad = 0; tot = 0
for i, a, b in P_:
    n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", B + f"r{F}/p{i:02d}.mp4"], capture_output=True, text=True).stdout.strip().strip(",") or 0); w = round(b * 30) - round(a * 30); tot += n
    if n != w: bad += 1; print("part", i, "has", n, "wants", w)
open(B + f"r{F}/list.txt", "w").write("".join(f"file '{B}r{F}/p{i:02d}.mp4'\n" for i, _, _ in P_))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B + f"r{F}/list.txt", "-i", B + "mix_full.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "volume=-0.35dB", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], check=True)
print("frames", tot, "bad parts", bad, "size", os.path.getsize(out)); print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,nb_frames,duration,r_frame_rate", "-of", "compact", out], capture_output=True, text=True).stdout)
