# ------------------------------------------------------------------ scenes: NOT ONE ATOM STARTED HERE
SC = [("hook", 0.0), ("hyd", T0(1) - 0.12), ("bang", T0(2) - 0.12), ("water", T0(3) - 0.12),
      ("onestar", T0(4) - 0.12), ("fuse", T0(5) - 0.12), ("oxy", T0(6) - 0.12),
      ("iron", T0(7) - 0.12), ("wall", T0(8) - 0.12), ("nova", T0(9) - 0.12),
      ("fall", T0(10) - 0.12), ("amino", T0(11) - 0.12), ("hand", T0(12) - 0.12),
      ("dead", T0(13) - 0.12), ("end", T0(14) - 0.12)]
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


def cam(c, cx, cy, z):
    c.translate(cx, cy); SS(c, z); c.translate(-cx, -cy)


# ================================================================== 0  THE HOOK
def s_hook(c, t, lt, d):
    """a person standing, made entirely of drifting atoms. slow push in."""
    voidbg(c, t)
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 980, 0.92 + 0.14 * eio(u))
    atomfig(c, 540, 980, 1500, t, 1.0, hyd=0.0, drift=0.0)
    c.restore()
    # a few atoms peel away early so the idea reads before the words land
    R = random.Random(2)
    for i in range(9):
        v = clamp((lt - 1.0 - i * 0.18) / 2.4)
        if v <= 0: continue
        an = R.uniform(0, TAU); dd = 180 + v * 620
        ell(c, 540 + math.cos(an) * dd, 980 + math.sin(an) * dd * 0.8,
            6, 6, mix(CAR, WHITE, 0.3), (1 - v) * 0.9)


# ================================================================== 1  TWO THIRDS HYDROGEN
def s_hyd(c, t, lt, d):
    """the same figure, closer. two thirds of the dots light up as hydrogen."""
    voidbg(c, t)
    k = clamp((lt - 1.1) / 1.6)
    c.save(); cam(c, 540, 930, 1.10 + 0.13 * eio(clamp(lt / d)))
    atomfig(c, 540, 930, 1420, t, 1.0, hyd=0.66 * k)
    c.restore()
    if k > 0.2:
        pctbar(c, 190, 1420, 700, 50, 0.66 * k, HYD, clamp((k - 0.2) / 0.3))
        txt(c, "HYDROGEN", 190, 1372, 38, HYD, anchor="l", a=clamp((k - 0.2) / 0.3))
        txt(c, "2 IN EVERY 3 ATOMS", 890, 1372, 32, (0.78, 0.81, 0.88), anchor="r", a=clamp((k - 0.2) / 0.3))
    bignum(c, "13.8 BILLION", 540, 1150, 92, HYD, clamp((lt - 4.4) / 0.45),
           sub="YEARS OLD, EVERY ONE", subsize=36)


# ================================================================== 2  THE FIRST THREE MINUTES
def s_bang(c, t, lt, d):
    """the first light, then the first nuclei. nothing else exists yet."""
    c.save(); c.identity_matrix(); vgrad(c, 0, H, (0.01, 0.01, 0.03), (0.0, 0.0, 0.01)); c.restore()
    k = clamp(lt / 2.6)
    c.save(); cam(c, 540, 900, 1.30 - 0.34 * eio(clamp(lt / d)))
    bbflash(c, 540, 900, t, k)
    # hydrogen nuclei condensing out of the fireball
    glow(c, 540, 900, 520, (0.35, 0.45, 0.80), 0.16 * clamp((lt - 1.2) / 1.0))
    glow(c, 540, 900, 190, (0.85, 0.90, 1.0), 0.20 * clamp((lt - 1.4) / 1.2))
    R = random.Random(17)
    for i in range(26):
        v = clamp((lt - 1.3 - i * 0.055) / 1.4)
        if v <= 0: continue
        an = R.uniform(0, TAU); dd = 90 + v * R.uniform(120, 430)
        nucleus(c, 540 + math.cos(an) * dd, 900 + math.sin(an) * dd * 0.84,
                R.uniform(12, 19), t, HYD, v * 0.95, shell=0.0, n=0)
    c.restore()
    bignum(c, "FIRST 3 MINUTES", 540, 500, 84, STARH, clamp((lt - 3.3) / 0.4),
           sub="ONLY THE LIGHTEST ELEMENTS", subsize=34)


# ================================================================== 3  MOST OF IT IS WATER
def s_water(c, t, lt, d):
    """close on a droplet. the oldest matter you own, sitting in your water."""
    voidbg(c, t, 0.75)
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 900, 1.26 - 0.20 * eio(u))
    dx, dy, s_ = 540, 880, 300
    droplet(c, dx, dy, s_, 1.0)
    # hydrogen atoms suspended inside it
    R = random.Random(8)
    for i in range(16):
        an = R.uniform(0, TAU); dd = R.uniform(0.1, 0.55) * s_
        px = dx + math.cos(an) * dd * 0.78 + math.sin(t * 0.8 + i) * 7
        py = dy + s_ * 0.16 + math.sin(an) * dd * 0.72 + math.cos(t * 0.7 + i) * 7
        v = clamp((lt - 0.7 - i * 0.07) / 0.8)
        if v <= 0: continue
        nucleus(c, px, py, 11, t, HYD, v * 0.9, shell=0.0)
    c.restore()
    txt(c, "unchanged since the universe was minutes old", 540, 1430, 34,
        (0.80, 0.84, 0.92), a=clamp((lt - 2.3) / 0.5))


# ================================================================== 4  ONLY ONE PLACE
def s_onestar(c, t, lt, d):
    """empty space, then a star ignites. push toward it."""
    voidbg(c, t)
    k = clamp((lt - 0.7) / 1.5)
    c.save(); cam(c, 540, 940, 0.88 + 0.30 * eio(clamp(lt / d)))
    if k > 0:
        starcut(c, 540, 940, 150 + 110 * ease(k), t, k, heat=k, shells=k * 0.5)
    else:
        for i in range(5):                       # cold gas drawing together before it lights
            px = 300 + i * 120 + math.sin(t * 0.4 + i) * 26
            py = 900 + math.cos(t * 0.5 + i * 1.7) * 60
            glow(c, px, py, 230 - i * 14, (0.34, 0.42, 0.66), 0.30)
            ell(c, px, py, 26, 26, (0.52, 0.62, 0.86), 0.45)
    c.restore()
    txt(c, "nothing else gets hot enough", 540, 1430, 36, (0.80, 0.84, 0.92),
        a=clamp((lt - 3.5) / 0.5))


# ================================================================== 5  INSIDE THE CORE
def s_fuse(c, t, lt, d):
    """macro: inside the star. carbon, oxygen and calcium come out of the core."""
    c.save(); c.identity_matrix(); vgrad(c, 0, H, (0.06, 0.03, 0.015), (0.015, 0.008, 0.006)); c.restore()
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 860, 1.05 + 0.22 * eio(u))
    starcut(c, 540, 860, 355, t, 1.0, heat=1.0, shells=clamp(lt / 1.6))
    # hydrogen feeding in from the edges
    R = random.Random(13)
    for i in range(14):
        an = R.uniform(0, TAU); ph = (t * 0.5 + i / 14.0) % 1.0
        dd = 640 - ph * 300
        ell(c, 540 + math.cos(an) * dd, 860 + math.sin(an) * dd, 7, 7, HYD, 0.75 * (1 - ph))
    c.restore()
    for i, (sym, name, col) in enumerate([("C", "CARBON", CAR), ("O", "OXYGEN", OXY), ("Ca", "CALCIUM", CAL)]):
        v = clamp((lt - 2.9 - i * 0.95) / 0.5)
        etile(c, 300 + i * 240, 1370, 1.0, sym, name, col, v, t)


# ================================================================== 6  SIXTY FIVE PERCENT
def s_oxy(c, t, lt, d):
    """the body again, oxygen lit, and the star that made it now cold."""
    voidbg(c, t, 0.8)
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 700, 940, 1.02 + 0.12 * eio(u))
    k = clamp((lt - 0.9) / 1.4)
    atomfig(c, 700, 950, 1180, t, 1.0, hyd=0.65 * k, hcol=OXY, dotr=0.95)
    c.restore()
    # the dead star behind, top left
    v = clamp((lt - 4.4) / 0.8)
    starcut(c, 215, 620, 125, t, 0.85, heat=1 - v * 0.85, shells=0.8, dead=v)
    pctbar(c, 150, 1372, 780, 52, 0.65 * k, OXY, clamp(k * 2))
    txt(c, "OXYGEN", 150, 1322, 38, OXY, anchor="l", a=clamp(k * 2))
    txt(c, "65% OF YOUR MASS", 930, 1322, 32, (0.80, 0.84, 0.92), anchor="r", a=clamp(k * 2))


# ================================================================== 7  FOUR GRAMS
def s_iron(c, t, lt, d):
    """macro: inside a vessel. cells go past, one of them tagged."""
    vessel(c, t)
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 950, 1.16 - 0.16 * eio(u))
    R = random.Random(6)
    for i in range(9):
        sp = R.uniform(150, 240); yy = R.uniform(560, 1340)
        xx = (R.uniform(0, W) + t * sp) % (W + 520) - 260
        rbc(c, xx, yy, R.uniform(0.75, 1.15), t, 1.0,
            fe=clamp((lt - 1.6) / 0.7) if i % 3 == 0 else 0.0, phase=i)
    c.restore()
    etile(c, 540, 1360, 1.05, "Fe", "IRON", IRON, clamp((lt - 0.8) / 0.5), t)
    txt(c, "about 4 grams in all of you", 540, 1470, 34, (0.92, 0.80, 0.80),
        a=clamp((lt - 2.5) / 0.5))


# ================================================================== 8  WHERE FUSION STOPS
def s_wall(c, t, lt, d):
    """schematic: the ladder up to iron, and the wall past it."""
    c.save(); c.identity_matrix(); vgrad(c, 0, H, (0.05, 0.05, 0.09), (0.02, 0.02, 0.04)); c.restore()
    voidbg(c, t, 0.35)
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 480, 930, 0.95 + 0.08 * eio(u))
    ladder(c, 480, 930, t, clamp(lt / 2.4) * 6.2, 1.0, wall=clamp((lt - 3.4) / 0.9))
    c.restore()
    txt(c, "every step up releases energy", 540, 1300, 36, (0.80, 0.84, 0.92),
        a=clamp((lt - 1.2) / 0.5) * (1 - clamp((lt - 3.3) / 0.4)))
    txt(c, "past iron, every step costs it", 540, 1300, 36, (1.0, 0.66, 0.56),
        a=clamp((lt - 3.7) / 0.5))


# ================================================================== 9  THE STAR HAS TO DIE
def s_nova(c, t, lt, d):
    """the core collapses. iron is thrown out and crosses the dark."""
    voidbg(c, t)
    k = clamp((lt - 1.5) / 3.4)
    sh = math.sin(t * 46) * 13 * clamp((lt - 1.5) / 0.3) * (1 - clamp((lt - 2.6) / 0.9))
    c.save(); cam(c, 540, 880, 1.22 - 0.34 * eio(clamp(lt / d))); c.translate(sh, sh * 0.5)
    if k < 0.06:
        starcut(c, 540, 880, 250 * (1 - clamp(lt / 1.5) * 0.30), t, 1.0, heat=1.0, shells=1.0)
    novaburst(c, 540, 880, 230, t, k)
    c.restore()
    if k > 0.45:                                  # iron drifting on, and the glowing remains
        v = clamp((k - 0.45) / 0.55)
        glow(c, 540, 880, 300 + v * 180, (0.90, 0.45, 0.20), 0.26 * (1 - v * 0.45))
        R = random.Random(31)
        for i in range(22):
            an = R.uniform(0, TAU); sp = R.uniform(0.55, 1.0)
            ell(c, 540 + math.cos(an) * (260 + v * sp * 330), 880 + math.sin(an) * (230 + v * sp * 290),
                R.uniform(6, 11), R.uniform(6, 11), mix(IRON, WHITE, R.random() * 0.4), (1 - v * 0.35) * 0.95)
    txt(c, "the core collapses in a fraction of a second", 540, 1430, 34, (1.0, 0.72, 0.62),
        a=clamp((lt - 4.1) / 0.5))


# ================================================================== 10  MURCHISON, 1969
def s_fall(c, t, lt, d):
    """night sky over a dark horizon. something lands."""
    voidbg(c, t, 0.9)
    c.save(); c.identity_matrix()
    vgrad(c, 1180, H, (0.05, 0.06, 0.10), (0.02, 0.03, 0.05))
    poly(c, [(0, 1285), (280, 1240), (620, 1266), (1080, 1222), (1080, H), (0, H)], (0.10, 0.11, 0.15))
    line(c, [(0, 1285), (280, 1240), (620, 1266), (1080, 1222)], 5, (0.26, 0.30, 0.40), 0.8)
    c.restore()
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 1000, 0.94 + 0.16 * eio(u))
    f = clamp((lt - 0.5) / 1.5)
    if f < 1:
        streak(c, 150 + f * 250, 280 + f * 540, 215 + f * 300, 350 + f * 630, t, 1.0, 15)
    else:
        g = clamp((lt - 2.0) / 0.5)
        ell(c, 548, 1268, 300, 46, (0.05, 0.05, 0.08), 0.75 * g)
        rock(c, 548, 1178, 258, t, 1.0, cut=0.0, glowk=1 - g)
        if g > 0.3:
            for i in range(8):                    # dust kicked up on impact
                R = random.Random(i + 70); an = R.uniform(3.4, 6.0)
                dd = (g - 0.3) * R.uniform(60, 240)
                ell(c, 548 + math.cos(an) * dd, 1200 + math.sin(an) * dd * 0.4,
                    R.uniform(4, 10), R.uniform(3, 7), (0.45, 0.42, 0.40), (1 - g) * 0.8)
    c.restore()
    chip(c, "MURCHISON, AUSTRALIA  ·  1969", (0.22, 0.30, 0.52), CHY - 70,
         clamp((lt - 2.6) / 0.45), 44)


# ================================================================== 11  OVER SEVENTY
def s_amino(c, t, lt, d):
    """macro: the stone sawn open. the chemistry of life, already assembled."""
    c.save(); c.identity_matrix(); vgrad(c, 0, H, (0.07, 0.07, 0.10), (0.03, 0.03, 0.05)); c.restore()
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 880, 1.00 + 0.22 * eio(u))
    rock(c, 540, 880, 330, t, 1.0, cut=0.62 * clamp((lt - 0.4) / 1.3))
    R = random.Random(12)
    for i in range(5):                            # molecules lifting off the cut face
        v = clamp((lt - 1.5 - i * 0.26) / 0.7)
        if v <= 0: continue
        an = R.uniform(0.6, 2.6)
        molec(c, 470 + math.cos(an) * (150 + v * 300), 860 - math.sin(an) * (90 + v * 290),
              0.58, t, 1, v * 0.95, spin=i)
    c.restore()
    n = int(clamp((lt - 2.2) / 1.6) * 70)
    if n > 0:
        bignum(c, f"{n}+", 540, 1330, 92, (0.60, 0.88, 0.62), 1.0,
               sub="AMINO ACIDS IN ONE STONE", subsize=34)


# ================================================================== 12  LEFT AND RIGHT
def s_hand(c, t, lt, d):
    """the same molecule and its mirror image, side by side."""
    c.save(); c.identity_matrix(); vgrad(c, 0, H, (0.05, 0.06, 0.11), (0.02, 0.02, 0.05)); c.restore()
    voidbg(c, t, 0.3)
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 900, 0.98 + 0.14 * eio(u))
    mirrorplane(c, 540, 600, 1210, t, clamp((lt - 0.4) / 0.5))
    molec(c, 290, 890, 1.02, t, 1, clamp(lt / 0.6), spin=0.0)
    molec(c, 790, 890, 1.02, t, -1, clamp((lt - 0.5) / 0.6), spin=1.4)
    c.restore()
    a1 = clamp((lt - 1.5) / 0.5)
    txt(c, "LEFT", 290, 1270, 48, (0.70, 0.88, 1.0), a=a1)
    txt(c, "RIGHT", 790, 1270, 48, (0.70, 0.88, 1.0), a=a1)
    # on earth, only one of them survives
    k = clamp((lt - 4.6) / 0.9)
    if k > 0:
        c.save(); c.identity_matrix(); c.set_source_rgba(0.02, 0.02, 0.05, 0.72 * k)
        c.rectangle(540, 0, 540, H); c.fill(); c.restore()
        txt(c, "life on Earth builds only the left one", 540, 1440, 36, (0.60, 0.92, 0.70), a=k)
    txt(c, "in the stone, near enough half and half", 540, 1350, 34, (0.80, 0.84, 0.92), a=a1)


# ================================================================== 13  A LOT OF DEAD ONES
def s_dead(c, t, lt, d):
    """pull back: the figure, and the graveyard of stars that supplied it."""
    voidbg(c, t)
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 1000, 1.24 - 0.32 * eio(u))
    R = random.Random(23)
    for i in range(7):
        v = clamp((lt - 0.5 - i * 0.22) / 0.6)
        if v <= 0: continue
        rx = 150 + R.uniform(0, 780); ry = 430 + R.uniform(0, 420)
        remnant(c, rx, ry, R.uniform(16, 30), t, v * 0.9)
    atomfig(c, 540, 1050, 1180, t, 1.0, hyd=0.30, dotr=0.9)
    c.restore()


# ================================================================== 14  EARTH JUST COLLECTED YOU
def s_end(c, t, lt, d):
    """the planet below, the atoms arriving, the mascot looking up."""
    voidbg(c, t)
    u = clamp(lt / max(d, 0.1))
    c.save(); cam(c, 540, 1120, 1.18 - 0.26 * eio(u))
    earthball(c, 540, 1620, 560, t, 1.0, 0.0, 1.0)
    # atoms still coming in
    R = random.Random(29)
    for i in range(16):
        ph = ((t * 0.17) + i / 16.0) % 1.0
        an = R.uniform(-2.5, -0.6); dd = 1150 * (1 - ph)
        col = [HYD, OXY, CAR, IRON][i % 4]
        ell(c, 540 + math.cos(an) * dd, 1120 + math.sin(an) * dd,
            7, 7, col, 0.85 * clamp(ph * 3) * (1 - clamp((ph - 0.8) / 0.2)))
    atomfig(c, 540, 930, 980, t, clamp(lt / 0.6), hyd=0.35, dotr=0.85)
    c.restore()
    guy(c, 858, 1268, 0.56, t, face=-1, armF=-0.9, armB=0.1, mouth=0.0,
        alpha=clamp((lt - 1.1) / 0.6))
    chip(c, "SEND THIS TO SOMEONE WHO LOOKS UP", (0.20, 0.34, 0.58), CHY - 70,
         clamp((lt - 1.8) / 0.45), 44)


SC_NAMES = [n for n, _ in SC]
FN = {n: globals()["s_" + n] for n, _ in SC}
FLASH = {"bang", "nova"}


def render(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    name, lt, d, k = scene_at(t)
    z = 1 + 0.05 * clamp(lt / max(d, 0.1)); c.translate(W / 2, H / 2); SS(c, z); c.translate(-W / 2, -H / 2)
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
