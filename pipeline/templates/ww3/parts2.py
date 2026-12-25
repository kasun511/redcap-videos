"""parts2.py : the reel version in two parts (tall only). New pieces: ending of part 1, start of part 2, and the PART pill.
   still t.. | sheet name t.. | render a b out.mp4 [p1]     virtual times: 1000 = end of part 1, 2000 = start of part 2"""
import os; os.environ["FMT"] = "V"
import sys, json, film; from eng import *; from props import *; from maps import *; from people import *; import eng, cards, ch1, ch5
B1, D1 = 1000.0, 4.6; B2, D2 = 2000.0, 7.4; J = json.load(open("/home/claude/kb/ww3/rP/lines.json")); V1 = B1 + 0.55; VH = B2 + 0.06; VR = VH + J["hook"]["d"] + 0.42; CUT = 10398 / 30       # CUT = first frame of the bomb card
FIX = {"III.": "Three.", "two:": "two."}
def groups(k, t0, cut):
    ws = [(FIX.get(w, w), t0 + tt) for w, tt in J[k]["words"]]; i = 0; o = []
    for n in cut: o.append(ws[i:i + n]); i += n
    for q, g in enumerate(o): eng.CAPG.append((g[0][1] - 0.04, o[q + 1][0][1] - 0.04 if q + 1 < len(o) else t0 + J[k]["d"] + 0.25, g))
groups("end1", V1, (3, 2, 3)); groups("hook", VH, (3, 3, 2, 3)); groups("recap", VR, (4, 3, 3, 2, 2)); WT = {k: {re.sub(r"[^a-z]", "", w.lower()): t for w, t in J[k]["words"]} for k in J}
def dock(c, s, t, al=1.0):
    sz = 56; w = tw_(c, s, sz) + sz * 1.5; c.identity_matrix(); c.push_group(); c.translate(FW / 2, 150); rr(c, -w / 2 - 5, -sz * 0.86 - 5, w + 10, sz * 1.72 + 10, sz * 0.86, WHITE, 0.95); rr(c, -w / 2, -sz * 0.86, w, sz * 1.72, sz * 0.80, (0.80, 0.13, 0.13)); ell(c, -w / 2 + sz * 0.62, 0, sz * 0.17, sz * 0.17, WHITE, 0.55 + 0.45 * wig(t, 5)); txt(c, s, sz * 0.26, 0, sz, WHITE); c.pop_group_to_source(); c.identity_matrix(); c.paint_with_alpha(al)
def p1_end(c, t, lt, d):
    tw2, tb = V1 + WT["end1"]["two"], V1 + WT["end1"]["bomb"]; r = eio(clamp((lt - 0.15) / (tb - B1 - 0.05))); beat = max(bump(t, B1 + 0.9 * k, 0.45) for k in range(6)); cam(c, 0, lerp(-10, 50, eio(lt / d)), 1.0 + 0.07 * lt / d, 0, 6 * bump(t, tb, 0.5), t); bg(c, [(0.09, 0.02, 0.04), (0.34, 0.06, 0.05), (0.12, 0.03, 0.04)]); srays(c, 0, 330, t, (1.0, 0.26, 0.16), 18, 0.08); glow(c, 0, 380, 860, (1.0, 0.36, 0.18), 0.35 + 0.25 * beat)
    vband(c, [(-1500, 560), (1500, 560), (1500, 1500), (-1500, 1500)], (0.30, 0.20, 0.17), (0.10, 0.06, 0.06), 560, 960); rect(c, -1500, 556, 3000, 12, (0.46, 0.31, 0.25)); ch5.nukecase(c, 0, 610, 1.95, t, 0.0); glow(c, 0, 462, 230, (1.0, 0.78, 0.25), 0.30 + 0.45 * beat); bighand(c, 10, lerp(-330, 128, r) + 5 * wig(t, 7) * (1 - 0.4 * r), 1.12, 0.0)
    te = V1 + J["end1"]["d"] + 0.32; k = pop(t, te, 0.34); big(c, "PART 2", 0, -610, 236, WHITE, k, -0.02); tag(c, 0, -430, "IS ON MY PAGE", pop(t, te + 0.30, 0.34), RED, WHITE, 74, WHITE)
def p2_open(c, t, lt, d):
    wq = VH + WT["hook"]["worst"]; u = eio(clamp(lt / d)); cam(c, 0, lerp(-60, 60, u), lerp(1.0, 1.13, u), 0, 4 * (1 - u), t); bg(c, [(0.36, 0.13, 0.14), (0.93, 0.46, 0.20), (1.0, 0.84, 0.50)], Y0, 300); hills(c, 250, (0.34, 0.15, 0.14), 7, 60, -1500, 1500, 1300, 240); glow(c, 0, -330, 980, (1.0, 0.80, 0.40), 0.45); mushroom(c, 0, 330, 1.02, 1.0, 0.6 + t % 100 * 0.6, 1.0); skyline(c, "p2c", 330, t, (0.22, 0.10, 0.11), 0.0, 17, (60, 190))
    red(c, 0, 500, 1.70, t, phase=0.4, mood="worried", armF=0.55, elbF=0.9, armB=-0.55, elbB=-0.9); ch1.table(c, 380); ch1.plate(c, 0, 402, 430, 3); ch1.fork_(c, -330, 370, 1.1, 1.35); ch1.knife_(c, 330, 370, 1.1, -1.35)
    q = pop(t, wq, 0.3); qmark(c, 0, 380 - 6 * wig(t, 5), 1.45 * q, t) if q > 0 else None
def orig(c, to): f, lt, d, n = film.scene_at(to); f(c, to, lt, d)
def p2_recap(c, t, lt, d):
    a, b = VR + WT["recap"]["the"] - 0.10, VR + WT["recap"]["and"] - 0.10
    if t < a: orig(c, min(36.34, 35.10 + (t - VR + 0.2))); c.identity_matrix(); c.translate(OX, OY); k = pop(t, VR + 0.02, 0.32); big(c, "PART 2", 0, 470, 240, WHITE, k, -0.02)
    elif t < b: orig(c, 56.02 + (t - a))
    else: orig(c, min(103.55, 101.84 + (t - b) * 1.15))
SCP = [(B1, p1_end, B1 + D1), (B2, p2_open, VR - 0.20), (VR - 0.20, p2_recap, B2 + D2)]
def frame(t, part=0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH); c = cairo.Context(s)
    if t >= 999: a, f, b = [q for q in SCP if q[0] <= t + 1e-6][-1]; f(c, t, t - a, b - a)
    else: f, lt, d, n = film.scene_at(t); f(c, t, lt, d)
    vig(c, 0.34); c.identity_matrix(); caption(c, t)
    if t >= 2000: dock(c, "PART 2 OF 2", t)
    elif t >= 1000: cards.badge(c, 330, 60, 420, 1.0)
    elif part == 1 and t < 4.95: k = clamp((t - 4.6) / 0.3); cards.badge(c, 330, 60, 420, k); dock(c, "PART 1 OF 2", t, 1 - k)
    else: cards.clock(c, t)
    mark(c); return s
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "sheet":
        ts = [float(a) for a in sys.argv[3:]]; nc = 7; w = 270; h = 480; S_ = cairo.ImageSurface(cairo.FORMAT_RGB24, nc * (w + 6), ((len(ts) + nc - 1) // nc) * (h + 6)); q = cairo.Context(S_)
        for i, t in enumerate(ts): q.save(); q.translate((i % nc) * (w + 6), (i // nc) * (h + 6)); q.scale(w / FW, h / FH); q.set_source_surface(frame(t, 1), 0, 0); q.get_source().set_filter(cairo.FILTER_GOOD); q.paint(); q.restore(); q.set_source_rgb(1, 1, 0); q.set_font_size(15); q.move_to((i % nc) * (w + 6) + 5, (i // nc) * (h + 6) + h - 6); q.show_text(f"{t:.2f}")
        S_.write_to_png(f"/home/claude/kb/ww3/st/{sys.argv[2]}.png")
    elif m == "render":
        a0, a1, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; part = 1 if "p1" in sys.argv else 0; n0, n1 = round(a0 * 30), round(a1 * 30)
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{FW}x{FH}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", "19", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709", "-video_track_timescale", "15360", out], stdin=subprocess.PIPE)
        for n in range(n0, n1): p.stdin.write(bytes(frame(n / 30, part).get_data()))
        p.stdin.close(); p.wait(); print("rendered", out, n1 - n0)
