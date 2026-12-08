# ------------------------------------------------------------------ scenes: UNDERSEA CABLES
SC = [("hook", 0.0), ("floor", T0(1) - 0.12), ("map", T0(2) - 0.12), ("thick", T0(3) - 0.12),
      ("mud", T0(4) - 0.12), ("snap", T0(5) - 0.12), ("why", T0(6) - 0.12), ("reroute", T0(7) - 0.12),
      ("end", T0(8) - 0.12)]
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


# ================================================================== 0  HOOK
def s_hook(c, t, lt, d):
    """camera tilts up the city to the satellites, then dives for the sea."""
    dive = clamp((lt - 7.3) / 1.9)                       # the plunge on "No."
    tilt = eio(clamp(lt / 3.4))
    c.save(); c.identity_matrix()
    vgrad(c, 0, H, (0.03, 0.04, 0.10), (0.09, 0.12, 0.22))
    c.restore()
    c.save()
    c.translate(0, -90 + 300 * tilt + 1500 * eio(dive))   # tilt up, then drop away
    starfield(c, t, 0.85 - 0.5 * dive, 80, 9)
    satsky(c, t, 1.0 - dive, 3)
    skyline(c, 1560, t, 1.0, lit=1.0)
    c.restore()

    # the sea slides up from below as the camera dives
    if dive > 0:
        c.save(); c.identity_matrix(); c.translate(0, H * (1 - eio(dive)))
        seawater(c, 340, 1560, t, 1.0, dark=0.2)
        seabed(c, 1560, t)
        cablerun(c, 1620, t, 1.0, 18, 1.0)
        siltdrift(c, t)
        c.restore()

    # a big arrow pointing up at the sky, so the frame is not empty while he asks
    if dive < 0.1:
        ua = clamp((lt - 0.8) / 0.5) * (1 - clamp((lt - 4.6) / 0.5))
        if ua > 0:
            arrow(c, 846, 1300 + 14 * math.sin(t * 1.6), 846, 940 + 14 * math.sin(t * 1.6), (1, 0.82, 0.3), 16, ua)
        guy(c, 830, 1900, 0.84, t, face=1, armF=-2.0, armB=-1.5, mood="calm", alpha=max(0.02, 1 - dive))
    chip(c, "WHERE IS THE INTERNET?", (0.12, 0.3, 0.6), CHY, clamp(lt / 0.35) * (1 - clamp((lt - 4.3) / 0.4)), 50)
    ws = W_(0, "satellites", 3.6)
    if t > ws - 0.2:
        u = back(clamp((t - ws + 0.2) / 0.4)) * (1 - dive)
        c.save(); c.translate(540, 760); SS(c, u)
        shadow_rr(c, -330, -72, 660, 144, 40, (0.14, 0.32, 0.64))
        txt(c, "SATELLITES?", 0, 22, 62, WHITE); c.restore()
    if dive > 0.04:
        u = back(clamp((dive - 0.04) / 0.3))
        c.save(); c.translate(540, 980); SS(c, u)
        shadow_rr(c, -250, -86, 500, 172, 46, (0.80, 0.16, 0.14))
        txt(c, "NOPE", 0, 30, 94, WHITE); c.restore()


# ================================================================== 1  THE SEA FLOOR
def s_floor(c, t, lt, d):
    """wide cross-section. slow dolly right along the cable + gentle push in."""
    pan_ = -70 * eio(clamp(lt / d))
    zoom = 1.0 + 0.07 * clamp(lt / d)
    c.save(); c.identity_matrix()
    seawater(c, 430, 1560, t, 1.0, dark=0.1)
    c.restore()
    c.save(); c.translate(540, 1100); SS(c, zoom); c.translate(-540 + pan_, -1100)
    shiphull(c, 300 - pan_ * 0.3, 428, 0.72, t, 1.0, cable=1.0)
    fishy(c, 880 + 70 * math.sin(t * 0.5), 1080 + 24 * math.sin(t * 0.8), 0.95, t, 0.8, face=-1)
    fishy(c, 230 + 60 * math.sin(t * 0.4 + 2), 1230 + 18 * math.sin(t * 0.7), 0.7, t, 0.7, face=1,
          col=(0.55, 0.52, 0.68))
    seabed(c, 1360, t)
    cablerun(c, 1432, t, 1.0, 26, 1.0)
    siltdrift(c, t, 1300, 1880, 1.0, 30, 5)
    c.restore()

    bignum(c, "99%", 540, 700, 140, CYAN, clamp((lt - 0.6) / 0.4),
           sub="OF ALL DATA BETWEEN CONTINENTS", subsize=36)
    chip(c, "ON THE SEA FLOOR", (0.08, 0.34, 0.52), CHY, clamp((lt - 3.9) / 0.4), 50)


# ================================================================== 2  THE WEB
def s_map(c, t, lt, d):
    """world map, cables drawing in. camera pushes in then drifts left."""
    k = clamp(lt / d)
    zoom = 1.04 + 0.12 * eio(clamp(lt / 2.6))
    c.save(); c.identity_matrix(); vgrad(c, 0, H, (0.04, 0.06, 0.12), (0.02, 0.03, 0.07))
    starfield(c, t, 0.3, 40, 3); c.restore()
    c.save(); c.translate(540, 940); SS(c, zoom); c.translate(-540 - 40 * eio(clamp((lt - 2.0) / 3.0)), -940)
    coastmap(c, t, 1.0)
    cableweb(c, t, 1.0, grow=clamp(lt / 2.2))
    c.restore()

    bignum(c, "500 CABLES", 540, 470, 86, (1, 0.82, 0.3), clamp((lt - 0.5) / 0.35))
    u = clamp((lt - 2.5) / 0.4)
    bignum(c, "1,700,000 km", 540, 1480, 80, GLASS, u, sub="OF GLASS ON THE SEABED", subsize=34)
    # the Moon comparison bar, drawn above the chip line
    v = clamp((lt - 4.4) / 0.45)
    if v > 0:
        c.save(); c.translate(540, 1650); SS(c, back(v))
        shadow_rr(c, -470, -52, 940, 104, 30, (0.08, 0.10, 0.16))
        txt(c, "= FOUR TRIPS TO THE MOON", 0, 16, 42, WHITE)
        c.restore()


# ================================================================== 3  HOW THICK
def s_thick(c, t, lt, d):
    """CLOSE-UP. push hard into the cross-section, then pull out to the hose beside it."""
    push = eio(clamp(lt / 2.4))
    pull = eio(clamp((lt - 4.3) / 1.8))
    zoom = 0.96 + 0.40 * push - 0.46 * pull
    c.save(); c.identity_matrix()
    vgrad(c, 0, H, (0.05, 0.10, 0.18), (0.02, 0.04, 0.09))
    glow(c, 540, 900, 760, (0.2, 0.45, 0.8), 0.18)
    c.restore()
    cx = 540 - 236 * pull
    c.save(); c.translate(cx, 900); SS(c, zoom); c.translate(-cx, -900)
    cablexs(c, cx, 900, 1.55, t, 1.0, labels=0.0)
    if pull > 0.06:
        hosexs(c, cx + 472, 900, 1.55, t, pull)
    c.restore()

    # labels drawn outside the zoom, clamped well inside the frame
    lu = clamp((lt - 1.4) / 0.5) * (1 - clamp(pull / 0.12))
    if lu > 0:
        lab(c, 300, 500, "OPTICAL FIBRES", INK, lu, 32, GLASS)
        lab(c, 800, 1270, "STEEL ARMOUR", INK, lu, 32, (0.72, 0.76, 0.82))
        lab(c, 262, 1270, "PLASTIC SKIN", WHITE, lu, 32, (0.2, 0.22, 0.28))
        arrowline(c, 300, 556, 470, 826, GLASS, 7, lu)
        arrowline(c, 790, 1214, 646, 1010, (0.72, 0.76, 0.82), 7, lu)
    if pull > 0.22:
        lab(c, 304, 1300, "DEEP-SEA CABLE", WHITE, clamp((pull - 0.22) / 0.3), 34, (0.18, 0.2, 0.26))
        lab(c, 776, 1300, "GARDEN HOSE", INK, clamp((pull - 0.22) / 0.3), 34, (0.32, 0.72, 0.44))
    chip(c, "THIS ONE CARRIES A CONTINENT", (0.1, 0.36, 0.6), CHY, clamp((lt - 0.4) / 0.4) * (1 - pull), 44)
    if pull > 0.4:
        u = back(clamp((pull - 0.4) / 0.4))
        c.save(); c.translate(540, 1490); SS(c, u)
        shadow_rr(c, -400, -62, 800, 124, 34, (0.80, 0.16, 0.14))
        txt(c, "SAME THICKNESS", 0, 20, 56, WHITE); c.restore()


# ================================================================== 4  ON THE MUD
def s_mud(c, t, lt, d):
    """CLOSE-UP, low angle. the lens tracks along the mud past a very thick cable."""
    track = -180 * eio(clamp(lt / d))
    c.save(); c.identity_matrix()
    seawater(c, -300, 1020, t, 1.0, dark=0.8)
    c.restore()
    # mid-water debris + a fish high in frame so the top half is not dead
    siltdrift(c, t, 300, 1000, 1.0, 22, 12)
    fishy(c, 740 + 150 * math.sin(t * 0.45), 560 + 34 * math.sin(t * 0.9), 1.15, t, 0.9, face=-1)
    fishy(c, 230 + 110 * math.sin(t * 0.6 + 2), 860 + 26 * math.sin(t * 1.1), 0.8, t, 0.75, face=1,
          col=(0.52, 0.5, 0.66))
    c.save(); c.translate(track, 0)
    seabed(c, 1020, t, 1.0, lumps=5, seed=9)
    cablerun(c, 1210, t, 1.0, 58, 0.9, sag=46)
    siltdrift(c, t, 1000, 1880, 1.0, 34, 5)
    c.restore()
    glow(c, 540, 1240, 520, (0.1, 0.3, 0.55), 0.20)
    lab(c, 540, 420, "NO TRENCH.  NO ARMOUR.", WHITE, clamp((lt - 0.4) / 0.4), 46, (0.14, 0.16, 0.22))
    chip(c, "JUST LYING THERE", (0.30, 0.25, 0.18), CHY, clamp((lt - 1.6) / 0.4), 50)


# ================================================================== 5  THE BREAK
def s_snap(c, t, lt, d):
    """anchor falls, drags, snags. the camera shakes on the hit."""
    drop = eio(clamp(lt / 1.5))
    hit = clamp((lt - 1.5) / 0.08)
    shake = math.exp(-max(0.0, lt - 1.5) * 5) * 26 * hit
    c.save(); c.identity_matrix()
    seawater(c, 240, 1430, t, 1.0, dark=0.45)
    c.restore()
    c.save()
    c.translate(math.sin(t * 60) * shake, math.cos(t * 51) * shake * 0.7)
    seabed(c, 1476, t, 1.0, lumps=4, seed=3)
    cut = 620 if hit >= 1 else None
    cablerun(c, 1424, t, 1.0, 36, 1.0 if hit < 1 else 0.0, cut=cut, sag=34, col=(0.20, 0.22, 0.28))
    siltdrift(c, t, 1300, 1880, 1.0, 30, 7)
    ay = -420 + 1760 * drop
    anchorprop(c, 470, ay, 0.92, t, 1.0, rot=0.18 * math.sin(t * 1.3) + 0.5 * clamp((lt - 1.5) / 1.2))
    if hit >= 1:
        for k in range(14):
            an = random.Random(k + int(lt * 20)).uniform(0, TAU)
            r0 = 20 + 90 * clamp((lt - 1.5) / 0.9)
            ell(c, 560 + math.cos(an) * r0, 1440 + math.sin(an) * r0 * 0.5,
                random.Random(k * 3).uniform(5, 16), 7, MUD_L, 0.5 * (1 - clamp((lt - 1.5) / 1.4)))
    c.restore()
    if hit >= 1:
        bignum(c, "200 A YEAR", 540, 620, 96, (1, 0.35, 0.28), clamp((lt - 1.9) / 0.4),
               sub="ROUGHLY FOUR BREAKS EVERY WEEK", subsize=34)
    chip(c, "ANCHORS AND FISHING GEAR", (0.62, 0.16, 0.14), CHY, clamp((lt - 4.6) / 0.4), 46)


# ================================================================== 6  SO WHY NO OUTAGE
def s_why(c, t, lt, d):
    """phone in the dark, loading perfectly. slow push in."""
    zoom = 0.96 + 0.14 * eio(clamp(lt / d))
    c.save(); c.identity_matrix()
    vgrad(c, 0, H, (0.05, 0.06, 0.11), (0.02, 0.02, 0.05))
    glow(c, 540, 980, 600, (0.25, 0.4, 0.7), 0.16); c.restore()
    c.save(); c.translate(540, 1000); SS(c, zoom); c.translate(-540, -1000)
    phonecard(c, 540, 1060, 1.22, t, 1.0, loading=0.0, ok=1.0)
    c.restore()
    u = back(clamp(lt / 0.4))
    c.save(); c.translate(540, 500); SS(c, u)
    shadow_rr(c, -440, -92, 880, 184, 48, (0.10, 0.12, 0.18))
    txt(c, "SO WHY HAS IT", 0, -16, 56, WHITE)
    txt(c, "NEVER GONE OUT?", 0, 56, 60, (1, 0.82, 0.3)); c.restore()
    chip(c, "FOUR BREAKS A WEEK. NO OUTAGE.", (0.12, 0.3, 0.6), CHY, clamp((lt - 1.9) / 0.4), 42)


# ================================================================== 7  IT REROUTES
def s_reroute(c, t, lt, d):
    """back to the web. one route dies red, the rest light green and speed up."""
    zoom = 1.18 - 0.16 * eio(clamp(lt / d))              # pull back
    die = clamp((lt - 0.9) / 0.3)
    flow = clamp((lt - 1.7) / 0.6)
    c.save(); c.identity_matrix(); vgrad(c, 0, H, (0.04, 0.06, 0.12), (0.02, 0.03, 0.07))
    starfield(c, t, 0.3, 40, 3); c.restore()
    c.save(); c.translate(540, 940); SS(c, zoom); c.translate(-540, -940)
    coastmap(c, t, 1.0)
    cableweb(c, t, 1.0, grow=1.0, dead=(0 if die > 0 else None), reroute=flow)
    c.restore()
    if die > 0:
        bignum(c, "ONE CABLE CUT", 540, 470, 70, (1, 0.35, 0.28), die)
    if flow > 0:
        bignum(c, "EVERYTHING REROUTES", 540, 1490, 60, LIME, flow,
               sub="IN LESS TIME THAN A BLINK", subsize=34)
    chip(c, "THERE IS NEVER JUST ONE", (0.14, 0.44, 0.28), CHY, clamp((lt - 3.0) / 0.4), 46)


# ================================================================== 8  END
def s_end(c, t, lt, d):
    """split frame: the 1% above, the 99% below. then the card."""
    c.save(); c.identity_matrix()
    vgrad(c, 0, 660, (0.03, 0.04, 0.10), (0.07, 0.10, 0.20)); c.restore()
    starfield(c, t, 0.6, 40, 15)
    satsky(c, t, 1.0, 3, 0.55)
    c.save(); c.identity_matrix(); c.translate(0, 220)
    seawater(c, 440, 1560, t, 1.0, dark=0.15); c.restore()
    c.save(); c.translate(0, 220)
    seabed(c, 1560, t)
    cablerun(c, 1626, t, 1.0, 20, 1.0)
    siltdrift(c, t)
    c.restore()
    lab(c, 300, 450, "SATELLITES: UNDER 1%", WHITE, clamp(lt / 0.4), 40, (0.30, 0.33, 0.46))
    lab(c, 740, 1420, "CABLES: OVER 99%", INK, clamp((lt - 0.5) / 0.4), 40, CYAN)
    guy(c, 184, 1980, 0.92, t, face=1, armF=1.5, armB=-0.3, mood="happy")
    k = back(clamp((lt - 1.5) / 0.4))
    if k > 0:
        c.save(); c.translate(540, 900); SS(c, k)
        shadow_rr(c, -490, -150, 980, 300, 56, (0.80, 0.16, 0.14))
        txt(c, "IT IS NOT", 0, -56, 62, (1, 0.9, 0.86))
        txt(c, "IN THE CLOUD", 0, 24, 76, WHITE)
        txt(c, "IT IS IN THE MUD", 0, 104, 62, (1, 0.86, 0.4)); c.restore()


FN = {n: globals()["s_" + n] for n, _ in SC}
FLASH = {"snap", "map"}


def render(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    name, lt, d, k = scene_at(t)
    z = 1 + 0.05 * clamp(lt / max(d, 0.1)); c.translate(W / 2, H / 2); SS(c, z); c.translate(-W / 2, -H / 2)
    FN[name](c, t, lt, d); c.identity_matrix()
    if name in FLASH and lt < 0.14: c.set_source_rgba(1, 1, 1, 0.35 * (1 - lt / 0.14)); c.paint()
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
