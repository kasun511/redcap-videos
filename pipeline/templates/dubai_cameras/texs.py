# texs.py : hand painted, seamless textures (cairo)
import cairo, numpy as np, math, random, cv2
N = 1024
def surf(col):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, N, N); c = cairo.Context(s); c.set_source_rgb(*col); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s, c
def out(s): a = np.ndarray((N, N, 4), "u1", s.get_data()); return a[:, :, 2::-1].copy()
def wrap(c, fn):  # draw nine times so the edges match
    for dx in (-N, 0, N):
        for dy in (-N, 0, N): c.save(); c.translate(dx, dy); fn(c); c.restore()
def stroke(c, pts, w, col, a=1):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.set_line_width(w); c.set_source_rgba(*col, a); c.stroke()
mix = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b))
def planks(base=(.84, .60, .36), n=4, seed=1, line=(.36, .20, .13), joints=True, var=.12):
    R = random.Random(seed); s, c = surf(base); w = N / n
    for i in range(n):
        x = i * w; js = sorted(R.uniform(0, N) for _ in range(1 if joints else 0)) or [0]
        t = R.uniform(-1, 1); col = mix(base, (1, .86, .62) if t > 0 else (.50, .29, .16), abs(t) * var * 2.2); c.rectangle(x, 0, w, N); c.set_source_rgb(*col); c.fill()
        c.save(); c.rectangle(x, 0, w, N); c.clip()
        for k in range(26):
            gx = x + R.uniform(0, w); ph = R.uniform(0, 6.28); am = R.uniform(2, 9); fr = R.choice([1, 1, 2]); dark = R.random() < .62; cc = mix(col, line, R.uniform(.25, .6)) if dark else mix(col, (1, .93, .76), .5); y0, L = R.uniform(0, N), R.uniform(200, 900)
            for dy in (-N, 0, N): stroke(c, [(gx + am * math.sin(ph + fr * 6.283 * (y0 + L * q / 24) / N), y0 + dy + L * q / 24) for q in range(25)], R.uniform(1.5, 5), cc, R.uniform(.35, .8))
        if R.random() < .75:
            kx, ky = x + w * R.uniform(.3, .7), R.uniform(80, N - 80)
            for q in range(4, 0, -1): c.save(); c.translate(kx, ky); c.scale(1, 1.7); c.arc(0, 0, 6 + q * 7, 0, 6.283); c.restore(); c.set_source_rgba(*mix(col, line, .75 - .14 * q), .9); c.set_line_width(4); c.stroke()
            c.save(); c.translate(kx, ky); c.scale(1, 1.6); c.arc(0, 0, 9, 0, 6.283); c.restore(); c.set_source_rgb(*mix(col, line, .8)); c.fill()
        c.rectangle(x + 5, 0, 7, N); c.set_source_rgba(1, .95, .8, .28); c.fill()
        c.restore()
        if joints:
            for y in js: stroke(c, [(x, y), (x + w, y)], 7, line); [(c.arc(x + w * q, y + d, 5, 0, 6.283), c.set_source_rgb(*line), c.fill()) for q in (.2, .8) for d in (-22, 22)]
        for dx in (0, N): stroke(c, [(x + dx, -5), (x + dx, N + 5)], 8, line)
    return out(s)
def blot(base, cols, n, r, seed, a=.25, speck=900, cracks=0, strokes=0):
    R = random.Random(seed); s, c = surf(base)
    L = [(R.uniform(0, N), R.uniform(0, N), R.uniform(*r), R.choice(cols), R.uniform(.4, 1) * a, R.uniform(.4, 1), R.uniform(0, 3.14)) for _ in range(n)]
    def f(c):
        for x, y, q, col, al, sy, an in L: c.save(); c.translate(x, y); c.rotate(an); c.scale(1, sy); c.arc(0, 0, q, 0, 6.283); c.restore(); c.set_source_rgba(*col, al); c.fill()
    wrap(c, f); im = cv2.copyMakeBorder(out(s), 64, 64, 64, 64, cv2.BORDER_WRAP); im = cv2.GaussianBlur(im, (0, 0), 7)[64:-64, 64:-64]; s2 = cairo.ImageSurface(cairo.FORMAT_RGB24, N, N); b = np.ndarray((N, N, 4), "u1", s2.get_data()); b[:, :, 2::-1] = im; s2.mark_dirty(); c = cairo.Context(s2); c.set_line_cap(cairo.LINE_CAP_ROUND)
    P = [(R.uniform(0, N), R.uniform(0, N), R.uniform(1, 3.4), R.choice(cols)) for _ in range(speck)]
    for x, y, q, col in P: c.arc(x, y, q, 0, 6.283); c.set_source_rgba(*col, .55); c.fill()
    K = []
    for _ in range(strokes): x, y, L_, an = R.uniform(0, N), R.uniform(0, N), R.uniform(60, 260), R.gauss(0, .12); K.append(([(x + L_ * q / 6 * math.cos(an), y + L_ * q / 6 * math.sin(an) + 4 * math.sin(q)) for q in range(7)], R.uniform(3, 14), R.choice(cols), R.uniform(.12, .35)))
    wrap(c, lambda c: [stroke(c, *k) for k in K])
    for _ in range(cracks):
        x, y, an = R.uniform(150, N - 150), R.uniform(150, N - 150), R.uniform(0, 6.28); p = [(x, y)]
        for _ in range(9): an += R.uniform(-.6, .6); x += 26 * math.cos(an); y += 26 * math.sin(an); p.append((x, y))
        stroke(c, p, 3.2, (.42, .36, .34), .7)
    return out(s2)
def bricks(base=(.80, .40, .28), mortar=(.86, .80, .72), seed=3, rows=8, cols=4):
    R = random.Random(seed); s, c = surf(mortar); h = N / rows; w = N / cols
    for j in range(rows):
        for i in range(-1, cols + 1):
            t = R.Random if False else random.Random(seed * 991 + j * 37 + (i % cols)); x = i * w + (w / 2 if j % 2 else 0); y = j * h; q = t.uniform(-1, 1); col = mix(base, (.95, .60, .42) if q > 0 else (.55, .24, .18), abs(q) * .5); g = 7
            c.rectangle(x + g, y + g, w - 2 * g, h - 2 * g); c.set_source_rgb(*col); c.fill_preserve(); c.set_line_width(5); c.set_source_rgba(.33, .16, .13, .85); c.stroke()
            stroke(c, [(x + 22, y + 22), (x + w * t.uniform(.4, .8), y + 21)], 7, mix(col, (1, .9, .75), .5), .8)
            for _ in range(6): a, b = x + t.uniform(20, w - 40), y + t.uniform(30, h - 24); stroke(c, [(a, b), (a + t.uniform(6, 26), b + 2)], 4, mix(col, (.3, .12, .1), .5), .6)
    return out(s)
def grass(seed=5):
    R = random.Random(seed); s, c = surf((.42, .68, .28)); L = []
    for _ in range(2600): x, y = R.uniform(0, N), R.uniform(0, N); L.append(([(x, y), (x + R.uniform(-9, 9), y - R.uniform(14, 40))], R.uniform(3, 7), R.choice([(.30, .56, .22), (.52, .77, .33), (.62, .83, .38), (.36, .62, .26)]), .85))
    wrap(c, lambda c: [stroke(c, *k) for k in L]); return out(s)
def all_tex():
    return dict(wood=planks(), bench=planks((.90, .66, .38), 5, 7, var=.10), mint=planks((.44, .70, .66), 6, 11, line=(.17, .33, .33), joints=False, var=.03), floor=blot((.80, .76, .70), [(.70, .66, .61), (.87, .84, .78), (.74, .71, .68)], 90, (40, 170), 2, .5, 700, 5, 40),
        wall=blot((.97, .92, .80), [(1, .97, .88), (.92, .85, .70), (.95, .89, .76)], 70, (50, 190), 4, .5, 80, 2, 120), brick=bricks(), grass=grass(), metal=blot((.95, .95, .96), [(.86, .86, .88), (1, 1, 1), (.90, .90, .92)], 60, (30, 120), 6, .5, 500, 0, 220), cast=blot((.93, .93, .94), [(.80, .80, .83), (1, 1, 1), (.86, .86, .88)], 160, (8, 40), 8, .6, 5200, 0, 0), road=blot((.42, .42, .46), [(.36, .36, .40), (.50, .50, .53), (.33, .33, .37)], 80, (30, 130), 9, .5, 5200, 3, 10))
if __name__ == "__main__":
    t = all_tex(); r = [cv2.resize(v, (320, 320), interpolation=cv2.INTER_AREA) for v in t.values()]
    while len(r) % 5: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st/tex.png", np.vstack([np.hstack(r[i:i + 5]) for i in range(0, len(r), 5)])[:, :, ::-1])
