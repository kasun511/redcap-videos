"""Rebuild narration sent from the browser pane as length-prefixed Opus packets (WebCodecs, 24 kHz mono, 20 ms).
   usage: opus_pull.py out.wav expected_b64_len tag"""
import sys, glob, os, re, json, base64, struct, subprocess
out, want = sys.argv[1], int(sys.argv[2]); TAG = sys.argv[3]; D = "/tmp/claude-tool-results/"          # results read "OPUS:<tag>:<n>|...|END"
fs = sorted(glob.glob(D + "*/mcp-remote-devices-Claude_Browser__javascript_tool-*.txt"), key=os.path.getmtime, reverse=True)[:40]; parts = {}
for f in fs:
    m = re.search(r"OPUS:" + TAG + r":(\d+)\|([A-Za-z0-9+/=]*)\|END", open(f, encoding="utf-8").read())
    if m and int(m[1]) not in parts: parts[int(m[1])] = m[2]
b = "".join(parts[k] for k in sorted(parts)); assert len(b) == want, (len(b), want, {k: len(v) for k, v in parts.items()})
raw = base64.b64decode(b); pk = []; i = 0
while i < len(raw): n = raw[i] | raw[i + 1] << 8; pk.append(raw[i + 2:i + 2 + n]); i += 2 + n
T = []
for i in range(256):
    r = i << 24
    for _ in range(8): r = ((r << 1) ^ 0x04c11db7) & 0xffffffff if r & 0x80000000 else (r << 1) & 0xffffffff
    T.append(r)
def crc(x):
    c = 0
    for v in x: c = ((c << 8) & 0xffffffff) ^ T[((c >> 24) & 255) ^ v]
    return c
def page(pkts, gp, seq, fl):
    seg = b"".join(bytes([255] * (len(p) // 255) + [len(p) % 255]) for p in pkts); h = b"OggS" + struct.pack("<BBqIII", 0, fl, gp, 7, seq, 0) + bytes([len(seg)]) + seg; d = h + b"".join(pkts); return d[:22] + struct.pack("<I", crc(d)) + d[26:]
o = page([b"OpusHead" + struct.pack("<BBHIhB", 1, 1, 312, 24000, 0, 0)], 0, 0, 2) + page([b"OpusTags" + struct.pack("<I", 3) + b"rcs" + struct.pack("<I", 0)], 0, 1, 0); gp = 0; seq = 2
for i in range(0, len(pk), 40): g = pk[i:i + 40]; gp += 960 * len(g); o += page(g, gp, seq, 4 if i + 40 >= len(pk) else 0); seq += 1
open("/tmp/nar.ogg", "wb").write(o); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/nar.ogg", "-ar", "48000", "-ac", "1", out], check=True); print("packets", len(pk), "seconds", round(len(pk) * .02, 2))
