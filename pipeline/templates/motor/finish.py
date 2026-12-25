# finish.py : parts + mix -> the delivery file
import subprocess, sys, json
OUT = sys.argv[1]; PD = "parts_a"; MR = sys.argv[2] if len(sys.argv) > 2 else "9M"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", PD + "/list.txt", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-vf", "scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-maxrate", MR, "-bufsize", "18M", "-profile:v", "high", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", OUT], check=True)
r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,nb_frames,duration,r_frame_rate", "-show_entries", "format=size,duration,bit_rate", "-of", "json", OUT], capture_output=True, text=True).stdout; print(r)
