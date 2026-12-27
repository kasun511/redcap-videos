"""scan.py : the independent listener goes through the whole library once -> lib.npz (names, score of every class)"""
import sys, glob, os, json; sys.path.insert(0, "/home/claude/kb/snd2"); sys.path.insert(0, "/home/claude/kb/ear"); from nat import *; from ear import *; import time
m = json.load(open(Q + "esc/meta.json")); L = []
for f in sorted(glob.glob(Q + "esc/wav/*.wav")):
    b = os.path.basename(f); v = m.get(b)
    if v and v["lic"] == "CC0": L.append("esc:" + b.rsplit("-", 1)[0])
L += ["og:" + os.path.basename(f)[:-4] for f in sorted(glob.glob(GS + "opengameart/*.mp3"))] + ["fs:" + os.path.basename(f)[:-4] for f in sorted(glob.glob(GS + "freesound/*.mp3"))]
seen = set()
for f in sorted(glob.glob(Q + "cc0/*/*.ogg")) + sorted(glob.glob(Q + "cc0/bb*/*.wav")) + sorted(glob.glob(Q + "cc0/Micro*/*.wav")):
    b = os.path.splitext(os.path.basename(f))[0]; n = ("bb:" if f.endswith(".wav") else "rb:") + b.replace("bfh1_", "").replace("sfx100v2_", "")
    if n not in seen: seen.add(n); L.append(n)
L += ["mc:" + os.path.basename(f)[:-4] for f in sorted(glob.glob(Q + "npm/xmedia-cut-workbench-sounds-sfx/package/audio/*.wav"))] + ["k:" + f.split("/sfx/")[1][:-4] for f in sorted(glob.glob(N2 + "sfx/foley/*.mp3") + glob.glob(N2 + "sfx/footsteps/*.mp3") + glob.glob(N2 + "sfx/impact/*.mp3") + glob.glob(N2 + "sfx/doors/*.mp3"))]
N = []; S = []; t0 = time.time(); D = []
for i, n in enumerate(L):
    try: x = src(n); src.cache_clear()
    except Exception as e: continue
    x = x[:int(8 * SR)]; pk = np.abs(x).max()
    if pk < 1e-4: continue
    s = scores(x / pk * .5, SR, .48).max(0); N.append(n); S.append(s.astype("f2")); D.append(len(x) / SR)
    if i % 300 == 0: print(i, len(L), n, round(time.time() - t0), "s", flush=True)
np.savez("/home/claude/kb/ear/lib.npz", N=np.array(N), S=np.array(S), D=np.array(D)); print("done", len(N), round(time.time() - t0), "s")
