# ------------------------------------------------------------------ scenes: THEY TESTED THE AFTERLIFE
SC = [("ward", 0.0), ("shelf", T0(1) - 0.12), ("scale", T0(2) - 0.12),
      ("zero", T0(3) - 0.12), ("caveat", T0(4) - 0.12), ("aware", T0(5) - 0.12),
      ("man", T0(6) - 0.12), ("matched", T0(7) - 0.12), ("eeg", T0(8) - 0.12),
      ("gamma", T0(9) - 0.12), ("pilot", T0(10) - 0.12), ("close", T0(11) - 0.12)]
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


def cam(c, x, y, zoom, rot=0.0):
    c.translate(W / 2, H / 2); c.rotate(rot); SS(c, zoom); c.translate(-x, -y)


def num(c, x, y, val, sub, a=1.0, size=132, col=None):
    """bignum takes the STRING first. Plate half-height ~ size*0.68 + 30, so keep
       y <= 1360 where a chip is showing (chips sit at CHY - 70)."""
    if a <= 0: return
    bignum(c, f"{val:,}", x, y, size, col or TEAL, a, sub=sub, subsize=38)


# ================================================================== 0  THE QUESTION
def s_ward(c, t, lt, d):
    """Setup A, wide: a resuscitation bay. The monitor loses its rhythm on the question."""
    u = clamp(lt / max(d, 0.1))
    die = clamp((lt - 2.0) / 1.2)
    ndebg(c, t, 0.0)
    c.save(); cam(c, 540, lerp(1130, 1075, eio(u)), lerp(0.92, 1.10, eio(u)), -0.02 + 0.03 * eio(u))
    floor(c, t, 1430, 0.0)
    bed(c, 500, 1230, 1.40, t)
    monitor(c, 905, 905, 1.30, t, alive=1 - die)
    medic(c, 140, 1420, 1.42, t, lean=0.10)
    c.restore()
    chip(c, "BEGAN IN 2008", (0.10, 0.34, 0.42), CHY - 70, clamp((lt - 3.2) / 0.5))


# ================================================================== 1  THE HIDDEN PICTURE
def s_shelf(c, t, lt, d):
    """Setup B: the camera climbs the wall and tips over the shelf, so the card
       that was a sliver from below becomes a picture from above."""
    u = clamp(lt / max(d, 0.1))
    rise = eio(clamp((lt - 1.4) / 3.0))
    ndebg(c, t, 0.0, lamp=1.2)
    c.save(); cam(c, 540, lerp(1270, 830, rise), lerp(1.00, 1.18, eio(u)), 0.02 - 0.05 * rise)
    floor(c, t, 1560, 0.0)
    bed(c, 540, 1420, 1.00, t, a=1 - rise * 0.45)
    wallshelf(c, 540, 840, 2.15, t, 1.0, reveal=rise)
    c.restore()
    chip(c, "50 TO 100 PER HOSPITAL", (0.42, 0.26, 0.10), CHY - 70, clamp((lt - 3.6) / 0.5))


# ================================================================== 2  THE SCALE OF IT
def s_scale(c, t, lt, d):
    """Setup C: the numbers the test ran to."""
    u = clamp(lt / max(d, 0.1))
    a1 = clamp((lt - 0.3) / 0.9)
    a2 = clamp((lt - 1.5) / 0.9)
    a3 = clamp((lt - 2.5) / 1.5)
    ndebg(c, t, 0.0)
    c.save(); cam(c, 540, lerp(980, 1010, eio(u)), lerp(1.02, 0.88, eio(u)), 0.015)
    roomgrid(c, 540, 1020, 0.92, t, a=0.55, lit=0.0)
    c.restore()
    num(c, 540, 560, 15, "HOSPITALS", a1, 120)
    num(c, 540, 870, 4, "YEARS", a2, 120)
    num(c, 540, 1200, int(2060 * eio(a3)), "CARDIAC ARRESTS", a3, 126)
    chip(c, "330 SURVIVED", (0.10, 0.34, 0.42), CHY - 70, clamp((lt - 3.8) / 0.5))


# ================================================================== 3  THE RESULT
def s_zero(c, t, lt, d):
    """Setup D, tight: the tally of hidden images anybody named."""
    u = clamp(lt / max(d, 0.1))
    hit = clamp((lt - 0.6) / 0.8)
    ndebg(c, t, 0.0, lamp=1.35)
    c.save(); cam(c, 540, 980, lerp(1.14, 0.98, eio(u)), -0.02 + 0.02 * eio(u))
    wallshelf(c, 540, 700, 1.30, t, 1.0, reveal=1.0)
    c.restore()
    num(c, 540, 1140, 0, "PICTURES IDENTIFIED", hit, 240, ROSE)


# ================================================================== 4  THE HONEST CAVEAT
def s_caveat(c, t, lt, d):
    """Setup E, overhead: most rooms never had a shelf, so the test barely ran."""
    u = clamp(lt / max(d, 0.1))
    lit = clamp((lt - 1.1) / 1.3)
    ndebg(c, t, 0.0)
    c.save(); cam(c, 540, lerp(960, 1000, eio(u)), lerp(0.86, 1.00, eio(u)), 0.03 - 0.05 * eio(u))
    roomgrid(c, 540, 1000, 1.08, t, 1.0, lit=lit)
    c.restore()
    if lit > 0.1:
        num(c, 540, 1420, 5, "ROOMS IN THIRTY HAD ONE", clamp((lit - 0.1) / 0.5), 104)


# ================================================================== 5  SOMETHING REAL
def s_aware(c, t, lt, d):
    """Setup F: the survivors, and the share who came back sensing they were aware."""
    u = clamp(lt / max(d, 0.1))
    frac = eio(clamp((lt - 1.4) / 1.8))
    ndebg(c, t, 0.0, lamp=1.15)
    c.save(); cam(c, 540, lerp(1000, 960, eio(u)), lerp(0.88, 1.02, eio(u)), -0.02)
    people(c, 540, 1060, 1.05, t, 1.0, frac=frac * 0.39, n=20, col=TEAL)
    c.restore()
    num(c, 540, 610, int(39 * frac), "PERCENT FELT AWARE", clamp(frac * 2), 150)
    chip(c, "NO MEMORY OF IT", (0.10, 0.34, 0.42), CHY - 70, clamp((lt - 3.6) / 0.5))


# ================================================================== 6  THE ONE ACCOUNT
def s_man(c, t, lt, d):
    """Setup G: the room the verified patient described — the AED's voice, the blue hat."""
    u = clamp(lt / max(d, 0.1))
    shock = clamp((lt - 2.1) / 0.6)
    hat = clamp((lt - 4.1) / 0.9)
    ndebg(c, t, 0.0)
    c.save(); cam(c, lerp(540, 640, eio(u)), 1075, lerp(0.90, 1.02, eio(u)), 0.02 - 0.03 * eio(u))
    floor(c, t, 1450, 0.0)
    bed(c, 520, 1265, 1.22, t)
    aed(c, 205, 1430, 1.06, t, fire=shock, speak=clamp((lt - 1.9) / 0.7))
    medic(c, 905, 1185, 1.26, t, hat=True, lean=-0.08)
    if hat > 0.1:
        glow(c, 905, 1030, 290, BLUEH, 0.34 * hat)
    c.restore()


# ================================================================== 7  IT CHECKED OUT
def s_matched(c, t, lt, d):
    """Setup H: the clock. Three minutes of awareness after the heart stopped."""
    u = clamp(lt / max(d, 0.1))
    run = eio(clamp((lt - 1.0) / 2.0))
    ndebg(c, t, 0.0, lamp=1.25)
    c.save(); cam(c, 540, lerp(930, 980, eio(u)), lerp(1.00, 0.90, eio(u)), 0.02)
    monitor(c, 540, 820, 1.35, t, alive=0.0, label="ASYSTOLE")
    # the clock running past the heartbeat
    cxx, cyy, rr_ = 540, 1290, 210
    ell(c, cxx, cyy, rr_ + 16, rr_ + 16, mix(STEEL2, INK, 0.45), 1)
    ell(c, cxx, cyy, rr_, rr_, (0.04, 0.10, 0.13), 1)
    for k in range(12):
        an = k * TAU / 12 - TAU / 4
        line(c, [(cxx + math.cos(an) * rr_ * 0.80, cyy + math.sin(an) * rr_ * 0.80),
                 (cxx + math.cos(an) * rr_ * 0.92, cyy + math.sin(an) * rr_ * 0.92)],
             7, mix(TEAL, WHITE, 0.3), 0.8)
    swa = -TAU / 4 + run * TAU * 3.0
    line(c, [(cxx, cyy), (cxx + math.cos(swa) * rr_ * 0.74, cyy + math.sin(swa) * rr_ * 0.74)],
         11, mix(AMBER, WHITE, 0.2), 1)
    ell(c, cxx, cyy, 20, 20, mix(AMBER, WHITE, 0.4), 1)
    c.restore()
    num(c, 540, 1600, 3, "MINUTES AWARE", clamp((run - 0.5) * 3), 92)   # plate half-height = size*0.68+30 = 93, so bottom 1693 clears the
    # watermark band at 1730-1790. Do not push this lower.


# ================================================================== 8  STILL RUNNING
def s_eeg(c, t, lt, d):
    """Setup I: EEG channels still carrying rhythm deep into CPR."""
    u = clamp(lt / max(d, 0.1))
    mins = eio(clamp((lt - 0.8) / 2.3))
    ndebg(c, t, 0.0)
    c.save(); cam(c, 540, lerp(1010, 970, eio(u)), lerp(0.90, 1.04, eio(u)), -0.02 + 0.02 * eio(u))
    eegstrip(c, 540, 760, 880, 420, t, 1.0, live=0.55 + 0.45 * math.sin(t * 1.3) ** 2)
    medic(c, 300, 1430, 0.96, t, lean=0.22 + 0.06 * math.sin(t * 7))
    bed(c, 700, 1430, 0.96, t)
    c.restore()
    num(c, 540, 1190, int(60 * mins), "MINUTES INTO CPR", clamp(mins * 2), 120)
    chip(c, "TEN MINUTES WAS THE LIMIT", (0.18, 0.44, 0.26), CHY - 70, clamp((lt - 2.8) / 0.5))


# ================================================================== 9  THE SURGE
def s_gamma(c, t, lt, d):
    """Setup J, inside the head: the accidental recording. First warm scene."""
    u = clamp(lt / max(d, 0.1))
    burst = clamp((lt - 1.6) / 1.4)
    ndebg(c, t, 1.0, lamp=1.2)
    c.save(); cam(c, 540, lerp(1000, 950, eio(u)), lerp(0.84, 1.02, eio(u)), 0.02 - 0.04 * eio(u))
    brain(c, 540, 905, 1.55, t, 1.0, burst=burst)
    eegstrip(c, 540, 1420, 820, 250, t, 1.0, live=0.25 + 0.75 * burst, rows=3, col=VIOLET)
    if burst > 0.1:
        sparks(c, 540, 900, t, n=16, r=420, seed=4, a=burst * 0.7)
    c.restore()
    chip(c, "A SINGLE RECORDED CASE", (0.40, 0.18, 0.50), CHY - 70, clamp((lt - 3.2) / 0.5))


# ================================================================== 10  WITHOUT DYING
def s_pilot(c, t, lt, d):
    """Setup K: the centrifuge. The tunnel closes on the frame itself."""
    u = clamp(lt / max(d, 0.1))
    spin = clamp((lt - 0.6) / 1.6)
    tun = clamp((lt - 2.6) / 2.0)
    ndebg(c, t, 1.0)
    c.save(); cam(c, 540, lerp(1020, 975, eio(u)), lerp(0.76, 0.88, eio(u)), -0.03 + 0.05 * eio(u))
    floor(c, t, 1480, 1.0)
    centrifuge(c, 540, 985, 1.14, t, 1.0, spin=spin)
    c.restore()
    tunnel(c, tun * 0.9)
    chip(c, "NEARLY A THOUSAND RUNS", (0.40, 0.18, 0.50), CHY - 70, clamp((lt - 4.4) / 0.5))


# ================================================================== 11  WHERE IT STOPS
def s_close(c, t, lt, d):
    """Setup L: back to the shelf, still holding its picture, with nobody to read it."""
    u = clamp(lt / max(d, 0.1))
    ndebg(c, t, 0.0, lamp=1.1)
    c.save(); cam(c, 540, lerp(930, 1010, eio(u)), lerp(1.04, 0.80, eio(u)), 0.015 - 0.03 * eio(u))
    floor(c, t, 1520, 0.0)
    wallshelf(c, 540, 760, 1.32, t, 1.0, reveal=1.0)
    bed(c, 500, 1330, 0.92, t)
    monitor(c, 930, 1105, 0.92, t, alive=0.0, label="NO OUTPUT")
    redcap(c, 170, 1330, 1.08, t=t, mode="stand", mood="calm", talk=0.3, look=0.35)
    c.restore()
    chip(c, "RED CAP EXPLAINS", (0.10, 0.34, 0.42), CHY - 70, clamp((lt - 4.2) / 0.6))


FN = {"ward": s_ward, "shelf": s_shelf, "scale": s_scale, "zero": s_zero,
      "caveat": s_caveat, "aware": s_aware, "man": s_man, "matched": s_matched,
      "eeg": s_eeg, "gamma": s_gamma, "pilot": s_pilot, "close": s_close}
FLASH = {"zero", "gamma"}


def render(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    name, lt, d, k = scene_at(t)
    FN[name](c, t, lt, d); c.identity_matrix()
    if name in FLASH and lt < 0.14: c.set_source_rgba(1, 1, 1, 0.3 * (1 - lt / 0.14)); c.paint()
    elif lt < 0.1 and k > 0: c.set_source_rgba(0, 0, 0, 0.45 * (1 - lt / 0.1)); c.paint()
    return surf


if __name__ == "__main__":
    if sys.argv[1] == "still":
        import os; os.makedirs(B + "st", exist_ok=True)
        for a in sys.argv[2:]: render(float(a)).write_to_png(B + f"st/{float(a):06.2f}.png")
    else:
        a0, a1, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(int(round(a0 * FPS)), int(round(a1 * FPS))): p.stdin.write(bytes(render(i / FPS).get_data()))
        p.stdin.close(); p.wait(); print("rendered", out)
