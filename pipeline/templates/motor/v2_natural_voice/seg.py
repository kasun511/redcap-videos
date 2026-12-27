# seg.py t0 t1 : which sound covers a word between t0 and t1 (phone in a noisy room)
import sys, os, subprocess, json, re; sys.path.append("/home/claude/kb/ww3"); import asr2, numpy as np, soundfile as sf; from scipy.signal import butter, sosfilt
a, b = float(sys.argv[1]), float(sys.argv[2])
def hear(f, nz):
    x, sr = sf.read(f); x = x.mean(1); x = x[int(max(0, a - 2) * sr):int((b + 2) * sr)]; x = sosfilt(butter(4, [350, 6500], "band", fs=sr, output="sos"), x)
    if nz is not None: r = np.random.default_rng(1).standard_normal(len(x)); r = sosfilt(butter(1, 1200, fs=sr, output="sos"), r); r *= np.sqrt(np.mean(x ** 2)) * 10 ** (nz / 20) / np.sqrt(np.mean(r ** 2)); x = x + r
    sf.write("/tmp/sg.wav", x / np.abs(x).max() * .8, sr); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/sg.wav", "-ar", "16000", "/tmp/sg16.wav"], check=True); return " ".join(w for w, t in asr2.run("/tmp/sg16.wav") if a - .05 <= t + max(0, a - 2) <= b)
for sk in [""] + sys.argv[3:]: subprocess.run([sys.executable, "audio4.py", "/tmp/sg_mix.wav"], env=dict(os.environ, SKIP=sk), check=True, capture_output=True); print(f"without [{sk}]:", hear("/tmp/sg_mix.wav", None), "|", hear("/tmp/sg_mix.wav", -10), flush=True)
