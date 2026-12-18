# ------------------------------------------------------------------ scenes: YOU CAN TURN LEAD INTO GOLD
SC = [("vault", 0.0), ("count", T0(1) - 0.12), ("shells", T0(2) - 0.12),
      ("harvard", T0(3) - 0.12), ("berkeley", T0(4) - 0.12), ("price", T0(5) - 0.12),
      ("market", T0(6) - 0.12), ("lhc", T0(7) - 0.12), ("pass", T0(8) - 0.12),
      ("tally", T0(9) - 0.12), ("grain", T0(10) - 0.12), ("close", T0(11) - 0.12)]
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


def cam(c, x, y, zoom, rot=0.0):
    """Camera: look at world point (x,y) at the given zoom and roll."""
    c.translate(W / 2, H / 2); c.rotate(rot); SS(c, zoom); c.translate(-x, -y)


def num(c, x, y, val, sub, a=1.0, size=132, col=None):
    """bignum wrapper: bignum takes the STRING first. Plate half-height is
       size*0.68 + 30, so y stays <= 1360 to clear the chip at CHY-70 and the
       watermark band at y 1730-1790."""
    if a <= 0: return
    bignum(c, f"{val:,}", x, y, size, col or GOLD, a, sub=sub, subsize=40)


# ================================================================== 0  THE CIRCLE WORKS
def s_vault(c, t, lt, d):
    """Setup A, wide: the alchemist's circle on the forge floor, a lead bar at its heart.
       'We first did it in 1941' lands as the bar turns."""
    u = clamp(lt / max(d, 0.1))
    turn = clamp((lt - 2.9) / 1.6)
    goldbg(c, t, 0.0)
    c.save(); cam(c, 540, lerp(1000, 940, eio(u)), lerp(0.74, 0.95, eio(u)), -0.025 + 0.035 * eio(u))
    bench(c, t, 1420)
    sigil(c, 540, 1010, 560, t, 1.0, glowk=turn)
    ingot(c, 540, 1000, 1.25, t, goldk=turn, lift=turn * 36)
    if turn > 0.05:
        sparks(c, 540, 1000, t, n=18, r=300, seed=3, a=turn * 0.8)
    c.restore()
    chip(c, "IT IS REAL", (0.52, 0.34, 0.06), CHY - 70, clamp((lt - 1.2) / 0.5))


# ================================================================== 1  GOLD IS A COUNT
def s_count(c, t, lt, d):
    """Setup B, macro: the nucleus itself, protons counting up to 79."""
    u = clamp(lt / max(d, 0.1))
    build = clamp((lt - 2.6) / 2.4)
    goldbg(c, t, 0.0, lamp=1.2)
    c.save(); cam(c, lerp(470, 600, eio(u)), 930, lerp(0.96, 1.18, eio(u)), 0.02)
    nucleus(c, 540, 930, 520, t, 79, 0, 1.0, hl=build * 0.8, show=0.14 + 0.86 * eio(build))
    c.restore()
    if build > 0.08:
        num(c, 540, 1360, int(1 + 78 * eio(build)), "PROTONS", clamp(build * 3), 150)
    chip(c, "NOT A RECIPE", (0.42, 0.22, 0.30), CHY - 70, clamp((lt - 1.0) / 0.5) * (1 - clamp(build * 3)))


# ================================================================== 2  CHEMISTRY CANNOT REACH IT
def s_shells(c, t, lt, d):
    """Setup C, front-on: electrons swarm, then fade; the nucleus lights instead."""
    u = clamp(lt / max(d, 0.1))
    fade = clamp((lt - 1.9) / 1.5)
    goldbg(c, t, 0.0)
    c.save(); cam(c, 540, 980, lerp(1.02, 0.90, eio(u)), -0.02)
    shells(c, 540, 980, 1.34, t, 1.0, edim=fade * 0.88, nhl=fade)
    c.restore()
    chip(c, "THE NUCLEUS", (0.50, 0.20, 0.12), CHY - 70, clamp((lt - 2.9) / 0.5))


# ================================================================== 3  1941, HARVARD
def s_harvard(c, t, lt, d):
    """Setup D: the cyclotron fires neutrons at mercury. Gold comes out radioactive."""
    u = clamp(lt / max(d, 0.1))
    fire = clamp((lt - 1.5) / 1.0)
    made = clamp((lt - 3.4) / 1.3)
    hot = clamp((lt - 4.6) / 1.1)
    goldbg(c, t, 1.0)
    c.save(); cam(c, lerp(620, 560, eio(u)), 980, lerp(0.78, 0.86, eio(u)), 0.02 - 0.03 * eio(u))
    bench(c, t, 1330, 1.0)
    cyclotron(c, 420, 900, 1.00, t, fire, 1.0)
    beampipe(c, 760, 920, 400, t, 1.0, flow=fire, col=(0.62, 0.86, 1.0))
    elemtile(c, 965, 920, 1.16 * (1 - made * 0.1), 80, "Hg", "mercury", MERC, 1 - made)
    elemtile(c, 965, 920, 1.16 * made, 79, "Au", "gold", GOLD, made, flash=clamp((made - 0.1) * 3) * 0.3, dead=hot)
    c.restore()
    chip(c, "EVERY ATOM RADIOACTIVE", (0.22, 0.46, 0.16), CHY - 70, hot)


# ================================================================== 4  1980, BERKELEY
def s_berkeley(c, t, lt, d):
    """Setup E, reverse angle: four protons knocked off bismuth. A few thousand atoms."""
    u = clamp(lt / max(d, 0.1))
    hit = clamp((lt - 2.0) / 0.9)
    knock = clamp((lt - 2.7) / 1.3)
    goldbg(c, t, 1.0)
    c.save(); cam(c, lerp(480, 600, eio(u)), 990, lerp(0.86, 1.0, eio(u)), -0.02)
    bench(c, t, 1350, 1.0)
    beampipe(c, 300, 920, 760, t, 1.0, flow=hit, col=(1.0, 0.70, 0.34))
    elemtile(c, 790, 920, 0.95, 83 - int(4 * eio(knock)), "Bi" if knock < 0.55 else "Au",
             "bismuth" if knock < 0.55 else "gold", mix(BISM, GOLD, clamp((knock - 0.45) * 3)), 1.0,
             flash=clamp((knock - 0.45) * 3) * 0.35)
    if knock > 0.04:
        for k in range(4):
            an = -TAU / 4 + (k - 1.5) * 0.46
            dd = 150 + eio(knock) * 330
            px, py = 790 + math.cos(an) * dd, 920 + math.sin(an) * dd
            ell(c, px, py, 30, 30, PROTON, knock)
            ell(c, px - 9, py - 10, 11, 11, WHITE, knock * 0.7)
    c.restore()
    if knock > 0.45:
        # The source says "several thousand atoms". Do not invent a precise count.
        bignum(c, "SEVERAL THOUSAND", 540, 1345, 84, GOLD,
               clamp((knock - 0.45) * 3), sub="ATOMS OF GOLD", subsize=40)
    chip(c, "MINUS FOUR PROTONS", (0.34, 0.22, 0.48), CHY - 70,
         clamp((lt - 1.0) / 0.5) * (1 - clamp((knock - 0.45) * 3)))


# ================================================================== 5  THE BILL
def s_price(c, t, lt, d):
    """Setup F: the cost cards stack up against a single bar of gold."""
    u = clamp(lt / max(d, 0.1))
    hr = clamp((lt - 1.3) / 0.6)
    quad = clamp((lt - 3.6) / 0.7)
    goldbg(c, t, 0.0)
    c.save(); cam(c, 540, lerp(1010, 970, eio(u)), lerp(0.88, 1.0, eio(u)), 0.015)
    bench(c, t, 1470, 0.0)
    ingot(c, 540, 1330, 1.05, t, goldk=1.0, a=1 - quad * 0.25)
    pricecard(c, 540, 660, 720, 290, "$5,000", "per hour of beam", (0.36, 0.26, 0.52), hr, hr)
    if quad > 0.02:
        pricecard(c, 540, 1010, 960, 330, "$1,000,000,000,000,000", "per ounce", (0.62, 0.20, 0.16), quad, quad)
    c.restore()
    chip(c, "A QUADRILLION AN OUNCE", (0.58, 0.18, 0.14), CHY - 70, clamp((lt - 4.6) / 0.5))


# ================================================================== 6  WHAT GOLD ACTUALLY COST
def s_market(c, t, lt, d):
    """Setup G, tight: the real 1980 price, dwarfed."""
    u = clamp(lt / max(d, 0.1))
    show = clamp((lt - 0.7) / 0.7)
    goldbg(c, t, 0.0, lamp=1.3)
    c.save(); cam(c, 540, 1000, lerp(1.08, 0.96, eio(u)), -0.02 + 0.02 * eio(u))
    pricecard(c, 540, 700, 960, 320, "$1,000,000,000,000,000", "the lab price", (0.62, 0.20, 0.16), 0.80, 1.0)
    pricecard(c, 540, 1160, 560, 270, "$560", "the real price", (0.20, 0.46, 0.26), show, show)
    ingot(c, 540, 1420, 0.72, t, goldk=1.0, a=show)
    c.restore()
    chip(c, "SAME METAL", (0.20, 0.44, 0.26), CHY - 70, clamp((lt - 1.7) / 0.5))


# ================================================================== 7  AND THEN, BY ACCIDENT
def s_lhc(c, t, lt, d):
    """Setup H, wide: the collider ring. Cool steel after five warm scenes."""
    u = clamp(lt / max(d, 0.1))
    spin = clamp(lt / 1.2)
    goldbg(c, t, 1.0)
    c.save(); cam(c, 540, lerp(1030, 990, eio(u)), lerp(0.82, 0.94, eio(u)), 0.03 - 0.04 * eio(u))
    bench(c, t, 1430, 1.0)
    collider(c, 540, 1010, 600, t, spin, spark=clamp((lt - 1.6) / 0.9))
    c.restore()
    chip(c, "BY ACCIDENT", (0.16, 0.38, 0.60), CHY - 70, clamp((lt - 1.1) / 0.5))


# ================================================================== 8  THE NEAR MISS
def s_pass(c, t, lt, d):
    """Setup I, macro: two lead nuclei pass; the field alone strips three protons."""
    u = clamp(lt / max(d, 0.1))
    goldbg(c, t, 1.0, lamp=1.2)
    c.save(); cam(c, 540, 980, lerp(0.96, 1.10, eio(u)), -0.02)
    nearmiss(c, 540, 980, 1.0, t, u, 1.0)
    c.restore()
    chip(c, "MINUS THREE PROTONS", (0.56, 0.20, 0.16), CHY - 70, clamp((lt - 3.0) / 0.5))


# ================================================================== 9  THE TALLY
def s_tally(c, t, lt, d):
    """Setup J: the counter runs. 89,000 a second, 86 billion over four years."""
    u = clamp(lt / max(d, 0.1))
    a1 = clamp(lt / 1.8)
    a2 = clamp((lt - 2.6) / 1.9)
    goldbg(c, t, 1.0)
    c.save(); cam(c, 540, lerp(960, 1000, eio(u)), lerp(1.0, 0.88, eio(u)), 0.02)
    collider(c, 540, 1330, 420, t, 0.55, spark=0.8)
    for k in range(26):
        an = t * 1.1 + k * TAU / 26
        rad = 240 + (k % 6) * 48
        ell(c, 540 + math.cos(an) * rad, 820 + math.sin(an) * rad * 0.7, 13, 13,
            GOLD, 0.55 * a1)
    c.restore()
    num(c, 540, 660, int(89000 * eio(a1)), "ATOMS EVERY SECOND", a1, 128)
    if a2 > 0.02:
        num(c, 540, 1000, int(86 * eio(a2)), "BILLION OVER FOUR YEARS", a2, 128)
    chip(c, "AT PEAK", (0.52, 0.34, 0.06), CHY - 70, clamp((lt - 1.3) / 0.5) * (1 - a2))


# ================================================================== 10  WHAT IT ADDS UP TO
def s_grain(c, t, lt, d):
    """Setup K, extreme close: the whole haul is a grain, and it does not survive."""
    u = clamp(lt / max(d, 0.1))
    br = clamp((lt - 2.9) / 1.5)
    goldbg(c, t, 1.0, lamp=1.4)
    c.save(); cam(c, lerp(600, 520, eio(u)), 980, lerp(0.88, 1.08, eio(u)), 0.02)
    speck(c, 430, 1210, 1.15, t, 1.0, shatter=br)
    c.restore()
    num(c, 540, 630, 29, "TRILLIONTHS OF A GRAM", clamp((lt - 0.8) / 0.7), 136)
    chip(c, "GONE AT ONCE", (0.56, 0.20, 0.16), CHY - 70, clamp((lt - 4.1) / 0.5))


# ================================================================== 11  THE ALCHEMISTS WERE RIGHT
def s_close(c, t, lt, d):
    """Setup L, back to the circle, pulled wide. The bar is gold and it is worthless."""
    u = clamp(lt / max(d, 0.1))
    goldbg(c, t, 0.0)
    c.save(); cam(c, 540, lerp(960, 1000, eio(u)), lerp(1.0, 0.80, eio(u)), 0.015 - 0.03 * eio(u))
    bench(c, t, 1430)
    sigil(c, 540, 1010, 560, t, 1.0, glowk=0.85)
    ingot(c, 540, 1000, 1.22, t, goldk=1.0, lift=26)
    redcap(c, 905, 1315, 1.15, t=t, mode="stand", mood="calm", talk=0.35, look=-0.3)
    c.restore()
    chip(c, "RED CAP EXPLAINS", (0.52, 0.34, 0.06), CHY - 70, clamp((lt - 3.2) / 0.6))


FN = {"vault": s_vault, "count": s_count, "shells": s_shells, "harvard": s_harvard,
      "berkeley": s_berkeley, "price": s_price, "market": s_market, "lhc": s_lhc,
      "pass": s_pass, "tally": s_tally, "grain": s_grain, "close": s_close}
FLASH = {"harvard", "lhc"}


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
