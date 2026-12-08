# ------------------------------------------------------------------ scenes: IF HUMANS VANISHED
SC = [("dark", 0.0), ("subway", T0(1) - 0.12), ("streets", T0(2) - 0.12), ("towers", T0(3) - 0.12),
      ("bridge", T0(4) - 0.12), ("forest", T0(5) - 0.12), ("outlast", T0(6) - 0.12),
      ("rock", T0(7) - 0.12), ("end", T0(8) - 0.12)]
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


# ================================================================== 0  THE LIGHTS GO OUT
def s_dark(c, t, lt, d):
    """the city, lit, then dark. slow push in; the windows die in waves."""
    lit = 1.0 - clamp((lt - 3.1) / 3.4)
    zoom = 1.0 + 0.10 * eio(clamp(lt / d))
    deadsky(c, 0.0, t)
    ell(c, 840, 420, 86, 86, (0.93, 0.93, 0.88), 0.92)
    glow(c, 840, 420, 230, (0.8, 0.85, 1.0), 0.16)
    ell(c, 866, 396, 20, 20, (0.84, 0.84, 0.80), 0.9); ell(c, 812, 452, 13, 13, (0.84, 0.84, 0.80), 0.9)
    c.save(); c.translate(540, 1200); SS(c, zoom); c.translate(-540, -1200)
    cityage(c, 1560, t, age=0.0, lit=lit)
    rect(c, -40, 1600, W + 80, 400, (0.09, 0.10, 0.13))
    c.restore()
    chip(c, "EVERY HUMAN, GONE TONIGHT", (0.16, 0.18, 0.26), CHY, clamp(lt / 0.35) * (1 - clamp((lt - 2.7) / 0.4)), 46)
    u = clamp((lt - 3.3) / 0.4)
    if u > 0:
        bignum(c, "2 DAYS", 540, 660, 118, (1, 0.82, 0.3), u, sub="THEN THE FUEL RUNS OUT", subsize=36)
    chip(c, "AND THE GRID NEVER COMES BACK", (0.52, 0.14, 0.12), CHY, clamp((lt - 6.2) / 0.4), 42)


# ================================================================== 1  THE SUBWAY FILLS
def s_subway(c, t, lt, d):
    """tilt down from the dark street into the tunnel as it floods."""
    tilt = eio(clamp(lt / 2.4))
    water = clamp((lt - 1.6) / 3.4)
    deadsky(c, 0.0, t, stars=False)
    c.save(); c.translate(0, -520 * tilt)
    cityage(c, 820, t, age=0.0, lit=0.0)
    streetxs(c, 860, t, age=0.0)
    subwaybox(c, 1380, t, water=water, train=1.0)
    c.restore()
    if water > 0.25:
        bignum(c, "48 HOURS", 540, 640, 104, (0.42, 0.74, 1.0), clamp((water - 0.25) / 0.3),
               sub="AND THE SUBWAY IS A RIVER", subsize=36)
    chip(c, "THE TUNNELS SIT BELOW THE WATER TABLE", (0.10, 0.26, 0.42), CHY, clamp((lt - 1.2) / 0.4), 38)


# ================================================================== 2  THE STREET CAVES IN
def s_streets(c, t, lt, d):
    """hold on one street and run the clock: water eats the soil, the road drops in."""
    k = clamp((lt - 1.2) / 5.2)
    zoom = 1.06 + 0.20 * eio(clamp(lt / d))
    deadsky(c, 0.35 * k, t, stars=False)
    c.save(); c.translate(540, 1060); SS(c, zoom); c.translate(-540, -1060)
    cityage(c, 700, t, age=0.35 * k, lit=0.0)
    streetxs(c, 800, t, age=k, water=clamp((k - 0.35) / 0.4), collapse=clamp((k - 0.2) / 0.55))
    subwaybox(c, 1230, t, water=1.0, train=1.0)
    c.restore()
    if k > 0.4:
        bignum(c, "20 YEARS", 540, 500, 112, (0.45, 0.85, 0.55), clamp((k - 0.4) / 0.25),
               sub="THE ROADS BECOME STREAMS", subsize=36)
    chip(c, "WATER TAKES THE CITY, NOT TIME", (0.14, 0.34, 0.26), CHY, clamp((lt - 0.4) / 0.4), 44)


# ================================================================== 3  THE TOWERS GO
def s_towers(c, t, lt, d):
    """tilt up the skyline; one tower lets go. camera shakes on the hit."""
    fall = clamp((lt - 1.9) / 1.5)
    hit = clamp((lt - 3.3) / 0.08)
    shake = math.exp(-max(0.0, lt - 3.3) * 4) * 22 * hit
    rise = -170 * eio(clamp(lt / 2.6))
    deadsky(c, 0.5, t, stars=False)
    c.save(); c.translate(math.sin(t * 58) * shake, rise + math.cos(t * 47) * shake * 0.6)
    cityage(c, 1620, t, age=0.35 + 0.3 * fall, lit=0.0)
    # the one that goes over
    c.save(); c.translate(430, 1620); c.rotate(-0.42 * eio(fall)); c.translate(-430, -1620)
    rect(c, 360, 880, 142, 740, mix(GLASSB, CONC_D, 0.4))
    rect(c, 360, 880, 32, 740, mix(GLASSB, WHITE, 0.12))
    for ry in range(13):
        for cx_ in range(4):
            rect(c, 374 + cx_ * 34, 906 + ry * 54, 16, 26, (0.08, 0.10, 0.14))
    c.restore()
    if hit >= 1:
        R = random.Random(int(lt * 10))
        for q in range(26):
            px = 120 + R.uniform(0, 700); py = 1620 - R.uniform(0, 260) * (1 - clamp((lt - 3.3) / 1.6))
            ell(c, px, py, R.uniform(22, 80), R.uniform(16, 50), (0.55, 0.54, 0.52),
                0.35 * (1 - clamp((lt - 3.3) / 1.8)))
    rect(c, -40, 1660, W + 80, 400, (0.26, 0.27, 0.30))
    c.restore()
    bignum(c, "50 YEARS", 540, 560, 112, (1, 0.62, 0.26), clamp((lt - 0.4) / 0.4),
           sub="FOUNDATIONS SCOURED OUT FROM BELOW", subsize=34)
    chip(c, "THEY COME DOWN ON THEIR OWN", (0.56, 0.28, 0.10), CHY, clamp((lt - 2.3) / 0.4), 44)


# ================================================================== 4  THE BRIDGE
def s_bridge(c, t, lt, d):
    """a suspension bridge rusting through. slow dolly in, then the deck drops."""
    decay = clamp((lt - 0.7) / 3.0)
    zoom = 0.98 + 0.16 * eio(clamp(lt / d))
    deadsky(c, 0.72, t, stars=False)
    c.save(); c.translate(540, 1140); SS(c, zoom); c.translate(-540, -1140)
    bridgeprop(c, 540, 1180, 1.32, t, decay=decay)
    c.restore()
    bignum(c, "300 YEARS", 540, 520, 112, RUST_HEAD, clamp((lt - 0.4) / 0.4),
           sub="STEEL DOES NOT SURVIVE WITHOUT PAINT", subsize=34)
    chip(c, "THE BRIDGES ARE IN THE WATER", (0.46, 0.24, 0.12), CHY, clamp((lt - 2.4) / 0.4), 44)


RUST_HEAD = (0.92, 0.52, 0.30)


# ================================================================== 5  THE FOREST
def s_forest(c, t, lt, d):
    """the same skyline, 500 years on. pull back to show how little is left."""
    zoom = 1.22 - 0.22 * eio(clamp(lt / d))
    deadsky(c, 1.0, t, stars=False)
    c.save(); c.translate(540, 1240); SS(c, zoom); c.translate(-540, -1240)
    cityage(c, 1620, t, age=1.0, lit=0.0)
    rect(c, -40, 1660, W + 80, 400, (0.20, 0.36, 0.20))
    R = random.Random(2)
    for k in range(22):
        bx = R.uniform(-20, W + 20); by = 1700 + R.uniform(0, 240)
        ell(c, bx, by, R.uniform(30, 70), R.uniform(16, 34), mix(IVY, IVY_L, R.random()))
    c.restore()
    bignum(c, "500 YEARS", 540, 520, 112, (0.42, 0.88, 0.48), clamp((lt - 0.4) / 0.4),
           sub="A MATURE FOREST OVER MANHATTAN", subsize=34)
    chip(c, "THE CITY IS A HILL WITH TREES ON IT", (0.14, 0.38, 0.22), CHY, clamp((lt - 1.8) / 0.4), 40)


# ================================================================== 6  WHAT OUTLASTS US
def s_outlast(c, t, lt, d):
    """CLOSE-UP row of three. all in frame; each lights up in turn. slow push in."""
    zoom = 1.0 + 0.10 * eio(clamp(lt / d))
    deadsky(c, 0.95, t, stars=False)
    c.save(); c.identity_matrix()
    rect(c, -40, 1320, W + 80, 700, (0.32, 0.40, 0.28))
    rect(c, -40, 1320, W + 80, 28, (0.46, 0.56, 0.36))
    R0 = random.Random(8)
    for q in range(30):
        gx = R0.uniform(-20, W + 20)
        line(c, [(gx, 1352), (gx + R0.uniform(-12, 12), 1352 - R0.uniform(16, 50))], 5,
             mix(IVY, IVY_L, R0.random()), 0.9)
    c.restore()
    c.save(); c.translate(540, 1150); SS(c, zoom); c.translate(-540, -1150)
    items = [("stone", 206, 1.12, 1156, 1.3, "STONE", (0.36, 0.34, 0.30), WHITE),
             ("bronze", 540, 1.20, 1226, 2.9, "BRONZE", (0.78, 0.60, 0.26), INK),
             ("plastic", 876, 1.20, 1250, 4.3, "PLASTIC", (0.55, 0.82, 0.88), INK)]
    for (kind, ix, sc, iy, at, nm, col, tc) in items:
        on = clamp((lt - at) / 0.5)
        live = clamp((lt - at) / 0.4) * (1 - clamp((lt - at - 1.45) / 0.5) * 0.55)
        if on <= 0: continue
        glow(c, ix, 1120, 250, (1, 0.95, 0.75), 0.24 * live)
        survivor(c, ix, iy, sc, kind, t, 0.45 + 0.55 * live)
    c.restore()
    for (kind, ix, sc, iy, at, nm, col, tc) in items:
        lab(c, ix, 1434, nm, tc, clamp((lt - at - 0.35) / 0.4), 38, col)
    bignum(c, "SO WHAT OUTLASTS US?", 540, 520, 68, WHITE, clamp(lt / 0.4))
    chip(c, "NOT ONE SKYSCRAPER", (0.18, 0.2, 0.28), CHY, clamp((lt - 0.9) / 0.4), 48)


# ================================================================== 7  GRANITE
def s_rock(c, t, lt, d):
    """CLOSE-UP on the rock face. push in slowly; the erosion scale lands."""
    zoom = 1.0 + 0.16 * eio(clamp(lt / d))
    c.save(); c.translate(540, 1300); SS(c, zoom); c.translate(-540, -1300)
    granite(c, t, 1.0, inch=clamp((lt - 1.9) / 0.5))
    c.restore()
    bignum(c, "1 INCH", 540, 470, 96, (0.96, 0.34, 0.28), clamp((lt - 2.4) / 0.4),
           sub="EVERY TEN THOUSAND YEARS", subsize=36)
    u = clamp((lt - 4.6) / 0.45)
    if u > 0:
        bignum(c, "7,000,000 YEARS", 540, 1500, 84, (0.20, 0.22, 0.28), u,
               sub="THAT CARVING IS STILL THERE", subsize=34)
    chip(c, "GRANITE BARELY NOTICES US", (0.38, 0.36, 0.34), CHY, clamp((lt - 0.5) / 0.4), 44)


# ================================================================== 8  END
def s_end(c, t, lt, d):
    """pyramid standing, glass tower a stub. then the card."""
    deadsky(c, 1.0, t, stars=False)
    rect(c, -40, 1520, W + 80, 500, (0.62, 0.56, 0.40))
    rect(c, -40, 1520, W + 80, 22, (0.72, 0.66, 0.48))
    pyramidprop(c, 300, 1540, 0.96, t, clamp(lt / 0.4))
    glassstub(c, 820, 1540, 0.96, t, clamp((lt - 0.4) / 0.4))
    lab(c, 440, 1636, "STILL HERE", INK, clamp((lt - 0.6) / 0.4), 34, (0.95, 0.80, 0.34))
    lab(c, 820, 1636, "NOT", WHITE, clamp((lt - 0.9) / 0.4), 34, (0.62, 0.18, 0.16))
    guy(c, 150, 1890, 0.56, t, face=1, armF=1.2, armB=-0.2, mood="happy")
    k = back(clamp((lt - 1.3) / 0.4))
    if k > 0:
        c.save(); c.translate(540, 820); SS(c, k)
        shadow_rr(c, -492, -150, 984, 300, 56, (0.74, 0.16, 0.14))
        txt(c, "THE PYRAMIDS WERE", 0, -58, 58, (1, 0.9, 0.86))
        txt(c, "THE RIGHT IDEA", 0, 22, 82, WHITE)
        txt(c, "THE GLASS TOWER WAS NOT", 0, 104, 48, (1, 0.86, 0.4)); c.restore()


FN = {n: globals()["s_" + n] for n, _ in SC}
FLASH = {"towers"}


def render(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    name, lt, d, k = scene_at(t)
    z = 1 + 0.05 * clamp(lt / max(d, 0.1)); c.translate(W / 2, H / 2); SS(c, z); c.translate(-W / 2, -H / 2)
    FN[name](c, t, lt, d); c.identity_matrix()
    if name in FLASH and lt < 0.14: c.set_source_rgba(1, 1, 1, 0.3 * (1 - lt / 0.14)); c.paint()
    elif lt < 0.1 and k > 0: c.set_source_rgba(0, 0, 0, 0.5 * (1 - lt / 0.1)); c.paint()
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
