# finish.py OUT [maxrate] : parts (60 fps, bt709) + mix.wav -> delivery file
import subprocess, sys, os
PD = os.environ.get('PD', 'parts2'); MX = os.environ.get('MIX', 'mix2.wav')
OUT = sys.argv[1]; MR = sys.argv[2] if len(sys.argv) > 2 else "7500k"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", PD + "/list.txt", "-i", MX, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", MR, "-bufsize", "15M", "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-r", "60", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", OUT], check=True)
print(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,nb_frames,duration,avg_frame_rate,color_space", "-show_entries", "format=size,duration,bit_rate", "-of", "default=nw=1", OUT], capture_output=True, text=True).stdout)
