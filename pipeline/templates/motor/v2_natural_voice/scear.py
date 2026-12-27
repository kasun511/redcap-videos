import sys; sys.path.insert(0, "/home/claude/kb/ear"); from ear import *; import soundfile as sf
from audio4 import SC, DUR
x, sr = sf.read("/tmp/m2_fx.wav"); x = x.mean(1); K = sorted(SC, key=lambda k: SC[k])
for i, k in enumerate(K): a = SC[k]; b = SC[K[i + 1]] if i + 1 < len(K) else DUR; t = tags(x[int(a * sr):int(b * sr)] * 3, sr, 6); print(f"{k:4s} {b - a:4.2f}s ", ", ".join(f"{n} {v}" for n, v in t if v > .08))
