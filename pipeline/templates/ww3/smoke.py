"""every scene at its start, middle and end: catches crashes and bad joins"""
import film; globals().update({k: v for k, v in vars(film).items() if not k.startswith("__")}); import time
S = film.SC_; w = P(92, 164); h = int(w * FH / FW); nc = P(21, 12); T = []
for k, s in enumerate(S):
    t1 = S[k + 1][0] if k + 1 < len(S) else TOTAL; d = t1 - s[0]; T += [(s[1], s[0] + 0.05), (s[1], s[0] + d * 0.5), (s[1], t1 - 0.05)]
    if d < 0.7 or d > 9: print("length", s[1], round(d, 2))
nr = (len(T) + nc - 1) // nc; I = cairo.ImageSurface(cairo.FORMAT_RGB24, nc * (w + 2), nr * (h + 2)); q = cairo.Context(I); slow = []
for i, (n, t) in enumerate(T):
    t0 = time.time()
    try: f = frame(t)
    except Exception as e: print("ERROR", n, round(t, 2), repr(e)); continue
    slow.append((time.time() - t0, n)); q.save(); q.translate((i % nc) * (w + 2), (i // nc) * (h + 2)); q.scale(w / FW, h / FH); q.set_source_surface(f, 0, 0); q.get_source().set_filter(cairo.FILTER_GOOD); q.paint(); q.restore()
I.write_to_png(f"/home/claude/kb/ww3/st/smoke_{FMT}.png"); slow.sort(reverse=True); print(FMT, len(S), "scenes; mean", round(sum(a for a, _ in slow) / len(slow), 3), "s; slowest", [(round(a, 2), n) for a, n in slow[:8]])
