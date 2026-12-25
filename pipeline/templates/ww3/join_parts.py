"""join the two reel parts without encoding the film again; check every piece; add the sound"""
import subprocess, os, sys
B = "/home/claude/kb/ww3/"; F = lambda i: f"{B}rV/p{i:02d}.mp4"; L = {1: [B + "rP/a0.mp4"] + [F(i) for i in range(1, 16)] + [B + "rP/a16.mp4", B + "rP/a_end.mp4"], 2: [B + "rP/b_in.mp4", B + "rP/b16.mp4"] + [F(i) for i in range(17, 32)]}
W = {1: 10398 + 138, 2: 222 + (19787 - 10398)}
cnt = lambda f: int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(","))
for k in (1, 2):
    n = sum(cnt(f) for f in L[k]); print("part", k, "frames", n, "wanted", W[k], "OK" if n == W[k] else "WRONG"); open(B + f"rP/l{k}.txt", "w").write("".join(f"file '{f}'\n" for f in L[k])); o = B + f"rP/WW3_part{k}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B + f"rP/l{k}.txt", "-i", B + f"rP/part{k}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", o], check=True); print(os.path.getsize(o), "bytes", subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,nb_frames,duration", "-of", "compact", o], capture_output=True, text=True).stdout.replace("\n", " "))
