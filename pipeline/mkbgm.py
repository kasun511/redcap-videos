"""Regenerate cruise/ep1v3/bgm.wav (the music bed). Kept as a generator, not a 17MB wav."""
import numpy as np, soundfile as sf
SR = 48000; D = 90.0; n = int(D * SR); t = np.arange(n) / SR
out = np.zeros(n)
for f, g in [(110.0, 0.9), (146.83, 0.6), (164.81, 0.5), (220.0, 0.45), (329.63, 0.22)]:
    for det in (-0.12, 0.0, 0.12):
        out += g * np.sin(2 * np.pi * (f + det) * t + 0.5 * np.sin(2 * np.pi * 0.07 * t + f))
out *= (0.55 + 0.45 * np.sin(2 * np.pi * 0.035 * t - 1.2))
X = np.fft.rfft(out); fr = np.fft.rfftfreq(n, 1 / SR)
out = np.fft.irfft(X * (1.0 / np.sqrt(1.0 + (fr / 900.0) ** 4)), n)
out *= np.minimum(1.0, t / 4.0); out /= np.max(np.abs(out)); out *= 0.22
sf.write("/home/claude/cruise/ep1v3/bgm.wav", np.stack([out, out], 1), SR)
print("bgm ok")
