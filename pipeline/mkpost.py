"""mkpost.py <reel> <Output_Name>: post.py = the shared sound library + this reel's cues.py + levelling, captions and the single final encode."""
import sys, pathlib
r, name = sys.argv[1], sys.argv[2]; s = pathlib.Path("/home/claude/kb/oil/post.py").read_text().replace("/kb/oil", f"/kb/{r}")
kp = pathlib.Path(f"/home/claude/kb/{r}/keep.txt"); KEEP = kp.read_text().split() if kp.exists() else []          # words the script really says twice in a row
old = "if out_ and pn_(ws_[i_][0]) == pn_(out_[-1][0]) and"; assert old in s; s = s.replace(old, f"if out_ and pn_(ws_[i_][0]) not in {KEEP!r} and pn_(ws_[i_][0]) == pn_(out_[-1][0]) and")
a, b = s[:s.index("# pull it out of the car")], s[s.index("# level the effects line by line"):]
a += '''def cricket(d=0.5, f=4300):
    n = int(d * SR); tt = np.arange(n) / SR; return norm(np.sin(2 * np.pi * f * tt) * (np.sin(2 * np.pi * 17 * tt) > 0.1) * env(n, 0.05, 0.12), 0.16)
def buzz(d=0.3, f=150): return norm(lp(tone(f, d, "sq") + 0.6 * tone(f * 1.01, d, "sq"), 1600) * env(int(d * SR), 0.01, 0.08), 0.4)
def music_box(f):
    n = int(1.3 * SR); tt = np.arange(n) / SR; return norm((np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 3.01 * tt) * np.exp(-tt * 9)) * np.exp(-tt * 3.6), 0.4)
def snore(d=1.1):
    n = int(d * SR); tt = np.arange(n) / SR; ph = np.cumsum((66 + 14 * np.sin(np.pi * tt / d)) / SR); return norm(bp(2 * (ph % 1) - 1 + 0.5 * rng.standard_normal(n), 120, 900) * np.sin(np.pi * tt / d) ** 1.4, 0.4)
def yawn(d=1.1):
    n = int(d * SR); tt = np.arange(n) / SR; f = 210 + 120 * np.sin(np.pi * tt / d) - 70 * tt / d; ph = np.cumsum(f / SR); return norm(bp(2 * (ph % 1) - 1, 350, 1500) * env(n, 0.25, 0.5) + 0.25 * bp(rng.standard_normal(n), 500, 2500) * env(n, 0.3, 0.5), 0.4)
def flushfx(d=1.7):
    n = int(d * SR); tt = np.arange(n) / SR; return norm(bp(rng.standard_normal(n), 180, 2600) * np.interp(tt / d, [0, .08, .55, 1], [0, 1, .7, 0]) * (0.7 + 0.3 * np.sin(2 * np.pi * (3 + 9 * tt / d) * tt)), 0.6)
def flashfx(): n = int(0.32 * SR); tt = np.arange(n) / SR; x = hp(rng.standard_normal(n), 2500) * np.exp(-tt * 16); x[:int(0.02 * SR)] *= 2.2; return norm(x, 0.5)
def scrub(d=0.22): n = int(d * SR); return norm(bp(rng.standard_normal(n), 900, 5200) * np.sin(np.pi * np.arange(n) / n), 0.35)
def fizz(d): n = int(d * SR); x = hp(rng.standard_normal(n), 3500) * (rng.random(n) > 0.55); return norm(x * env(n, 0.15, 0.4), 0.35)
def magma(d): n = int(d * SR); return norm((lp(rng.standard_normal(n), 140) * 1.4 + 0.5 * lp(rng.standard_normal(n), 600)) * (0.75 + 0.25 * np.sin(2 * np.pi * 5 * np.arange(n) / SR)) * env(n, 0.3, 0.4), 0.7)
def boom(d=1.8): n = int(d * SR); tt = np.arange(n) / SR; return norm(np.sin(2 * np.pi * (46 + 40 * np.exp(-tt * 7)) * tt) * np.exp(-tt * 2.6) + 0.7 * lp(rng.standard_normal(n), 700) * np.exp(-tt * 3.4), 0.9)
'''
b = b.replace("RedCapExplains_Where_Oil_And_Gas_Come_From", name).replace("range(8)", "range(PARTS)")
pathlib.Path(f"/home/claude/kb/{r}/post.py").write_text(a + pathlib.Path(f"/home/claude/kb/{r}/cues.py").read_text() + "import glob as _gl\nPARTS = len(_gl.glob(B + 'part[0-9]*.mp4'))\n" + b)
for f in ("qa.py",):
    p = pathlib.Path(f"/home/claude/kb/{r}/{f}"); p.write_text(p.read_text().replace("RedCapExplains_Where_Oil_And_Gas_Come_From", name).replace("if D and D[-1][0]==w and", f"if w not in {KEEP!r} and D and D[-1][0]==w and"))
print("post.py built for", r)
