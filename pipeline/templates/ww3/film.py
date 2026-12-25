"""film.py still t..   |  sheet name t..  |  render a b out.mp4   (FMT=V or W)"""
import sys, importlib
CH = [m for m in ("ch1", "ch2", "ch3", "ch4", "ch5", "ch6") if __import__("os").path.exists(f"/home/claude/kb/ww3/{m}.py")]; SC_ = []
sys.path.insert(0, "/home/claude/kb/ww3"); _a = sys.argv
for m in CH: SC_ += importlib.import_module(m).SCN
import cards; globals().update({k: v for k, v in vars(cards).items() if not k.startswith("__")}); SC_ += cards.SCN; SC_.sort(key=lambda s: s[0]); END_ = TOTAL
def scene_at(t):
    k = max([i for i, s in enumerate(SC_) if s[0] <= t + 1e-6] or [0]); t1 = SC_[k + 1][0] if k + 1 < len(SC_) else END_; return SC_[k][2], t - SC_[k][0], max(0.2, t1 - SC_[k][0]), SC_[k][1]
def frame(t, over=True):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH); c = cairo.Context(s); f, lt, d, n = scene_at(t); f(c, t, lt, d); vig(c, 0.34); c.identity_matrix()
    if over: caption(c, t); cards.clock(c, t); mark(c)
    return s
if __name__ == "__main__":
    sys.argv = _a; m = sys.argv[1]
    if m == "still":
        for a in sys.argv[2:]: frame(float(a)).write_to_png(f"/home/claude/kb/ww3/st/{FMT}_{float(a):07.2f}.png")
    elif m == "sheet":
        ts = [float(a) for a in sys.argv[3:]]; nc = P(6, 4); w = P(300, 480); h = int(w * FH / FW); nr = (len(ts) + nc - 1) // nc; S_ = cairo.ImageSurface(cairo.FORMAT_RGB24, nc * (w + 6), nr * (h + 6)); q = cairo.Context(S_)
        for i, t in enumerate(ts): q.save(); q.translate((i % nc) * (w + 6), (i // nc) * (h + 6)); q.scale(w / FW, h / FH); q.set_source_surface(frame(t), 0, 0); q.get_source().set_filter(cairo.FILTER_GOOD); q.paint(); q.restore(); q.set_source_rgb(1, 1, 0); q.select_font_face("DejaVu Sans", 0, 1); q.set_font_size(15); q.move_to((i % nc) * (w + 6) + 5, (i // nc) * (h + 6) + h - 6); q.show_text(f"{t:.1f}")
        S_.write_to_png(f"/home/claude/kb/ww3/st/{sys.argv[2]}.png")
    else:
        a0, a1, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; crf = sys.argv[5] if len(sys.argv) > 5 else "18"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{FW}x{FH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", crf, "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709", "-video_track_timescale", "15360", out], stdin=subprocess.PIPE)
        for i in range(int(round(a0 * FPS)), int(round(a1 * FPS))): p.stdin.write(bytes(frame(i / FPS).get_data()))
        p.stdin.close(); p.wait(); print("rendered", out)
