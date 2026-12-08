# ------------------------------------------------------------------ scenes: IF ALL THE INSECTS VANISHED
SC = [("wish", 0.0), ("dayone", T0(1) - 0.12), ("pollen", T0(2) - 0.12), ("gone", T0(3) - 0.12),
      ("bread", T0(4) - 0.12), ("birds", T0(5) - 0.12), ("dung", T0(6) - 0.12),
      ("piles", T0(7) - 0.12), ("share", T0(8) - 0.12), ("end", T0(9) - 0.12)]
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


FLOWERS = [(120, 20, 1.15, 0), (330, 55, 1.30, 1), (540, 10, 1.10, 2),
           (745, 60, 1.25, 3), (945, 20, 1.18, 1), (430, 95, 1.00, 0),
           (845, 105, 1.02, 2)]


def _flowers(c, t, base=1180, dead=0.0, a=1.0):
    for (fx, dy, fs, ci) in FLOWERS:
        flowerhead(c, fx, base + dy, fs, t, PETAL[ci], a, dead=dead)


# ================================================================== 0  THE WISH
def s_wish(c, t, lt, d):
    """a meadow full of insects. on the line, they all stop existing."""
    k = clamp((lt - 4.2) / 1.5)                 # the vanishing
    zoom = 1.0 + 0.09 * eio(clamp(lt / d))
    meadowsky(c, 0.5 * k, t)
    c.save(); c.translate(540, 1100); SS(c, zoom); c.translate(-540, -1100)
    meadow(c, 1180, t, k * 0.4)
    _flowers(c, t, 1180, dead=0.0)
    swarm(c, t, 1.0, 11, 3, 430, 1120, k)
    c.restore()
    if k > 0.1:
        for i in range(8):                       # little poofs where they were
            R = random.Random(i + 40)
            px = R.uniform(90, 990); py = R.uniform(450, 1120)
            u = clamp((k - i * 0.06) * 3) * (1 - clamp((k - i * 0.06 - 0.2) * 3))
            if u > 0: pollenpuff(c, px, py, t, u * 0.8, 70, 9, i)
    chip(c, "EVERYONE SAYS THEY WANT THIS", (0.20, 0.42, 0.20), CHY,
         clamp(lt / 0.35) * (1 - clamp((lt - 3.4) / 0.4)), 46)
    if k > 0.25:
        bignum(c, "NO BUGS", 540, 620, 128, (0.96, 0.28, 0.22), clamp((k - 0.25) / 0.3),
               sub="ALL OF THEM, GONE", subsize=36)


# ================================================================== 1  DAY ONE
def s_dayone(c, t, lt, d):
    """the same field, empty. drift right. nothing is wrong yet."""
    pan_ = -90 * eio(clamp(lt / d))
    meadowsky(c, 0.2, t)
    c.save(); c.translate(pan_, 0)
    meadow(c, 1180, t, 0.2)
    _flowers(c, t, 1180, dead=0.0)
    c.restore()
    bignum(c, "DAY ONE", 540, 700, 132, (0.42, 0.78, 0.40), clamp(lt / 0.4),
           sub="NOTHING HAPPENS. ENJOY IT.", subsize=36)
    chip(c, "THE QUIET PART", (0.22, 0.46, 0.24), CHY, clamp((lt - 1.4) / 0.4), 50)


# ================================================================== 2  THE POLLEN
def s_pollen(c, t, lt, d):
    """CLOSE-UP. a bee carries pollen between two flowers, then it is not there."""
    zoom = 0.92 + 0.26 * eio(clamp(lt / d))
    bee_x = 280 + 520 * eio(clamp((lt - 1.0) / 2.0))
    fade = clamp((lt - 3.9) / 0.8)
    meadowsky(c, 0.1 + 0.4 * fade, t)
    c.save(); c.translate(540, 1080); SS(c, zoom); c.translate(-540, -1080)
    meadow(c, 1360, t, 0.2 * fade)
    flowerhead(c, 280, 1360, 3.2, t, PETAL[1], 1.0)
    flowerhead(c, 800, 1360, 3.2, t, PETAL[0], 1.0)
    if fade < 1:
        beebug(c, bee_x, 950 - 80 * math.sin(clamp((lt - 1.0) / 2.0) * math.pi), 2.1, t, 1 - fade)
        pollenpuff(c, bee_x, 980, t, (1 - fade) * 0.9, 80, 12, 2)
    c.restore()
    bignum(c, "75%", 540, 560, 136, (0.98, 0.74, 0.16), clamp((lt - 0.5) / 0.4),
           sub="OF OUR FOOD CROPS NEED A POLLINATOR", subsize=34)
    chip(c, "AND NEARLY ALL OF THEM ARE INSECTS", (0.52, 0.36, 0.06), CHY, clamp((lt - 2.6) / 0.4), 42)


# ================================================================== 3  THE SHOPPING LIST
def s_gone(c, t, lt, d):
    """CLOSE-UP row of produce. dolly right; each one is crossed off as it is named."""
    pan_ = -2100 * eio(clamp((lt - 0.7) / 3.6))
    meadowsky(c, 0.55, t)
    c.save(); c.identity_matrix()
    rect(c, -40, 1330, W + 80, 700, (0.46, 0.36, 0.25))
    rect(c, -40, 1330, W + 80, 30, (0.60, 0.48, 0.34))
    c.restore()
    items = [("coffee", 300, 0.0), ("cocoa", 850, 0.8), ("apple", 1400, 1.7),
             ("almond", 1900, 2.4), ("mango", 2400, 3.0)]
    c.save(); c.translate(pan_, 0)
    for (kind, ix, at) in items:
        produce(c, ix, 1240, 2.4, kind, t, clamp((lt - at) / 0.3), gone=clamp((lt - at - 0.5) / 0.8))
    c.restore()
    for (kind, ix, at) in items:
        lx = ix + pan_
        if -200 < lx < W + 200:
            lab(c, lx, 1450, kind.upper(), WHITE, clamp((lt - at - 0.3) / 0.35), 40, (0.28, 0.20, 0.14))
    bignum(c, "OFF THE LIST", 540, 560, 84, (0.96, 0.28, 0.22), clamp(lt / 0.4))
    chip(c, "EVERY ONE OF THEM NEEDS AN INSECT", (0.60, 0.18, 0.14), CHY, clamp((lt - 1.2) / 0.4), 42)


# ================================================================== 4  BREAD, FOREVER
def s_bread(c, t, lt, d):
    """wheat in the wind, then pull back to the plate."""
    pull = eio(clamp((lt - 2.3) / 2.0))
    zoom = 1.22 - 0.34 * pull
    meadowsky(c, 0.3, t)
    c.save(); c.translate(540, 1150); SS(c, zoom); c.translate(-540, -1150)
    meadow(c, 1300, t, 0.25, blades=46)
    croprow(c, 1300, t, 1.0, 17, 0.1)
    croprow(c, 1390, t, 1.0, 15, 0.1, seed=19)
    for k in range(4):                                     # wind lines, not insects
        yy = 720 + k * 110
        xx = ((t * 150 + k * 260) % (W + 600)) - 300
        line(c, [(xx, yy), (xx + 170, yy - 14)], 7, (0.95, 0.97, 1.0), 0.32)
    c.restore()
    if pull > 0.1:
        plateprop(c, 540, 1560, 1.55 * pull, t, pull)
        lab(c, 540, 1400, "DINNER", INK, clamp((pull - 0.3) / 0.3), 38, (0.92, 0.78, 0.46))
    bignum(c, "WIND POLLINATED", 540, 520, 76, (0.42, 0.80, 0.42), clamp(lt / 0.4),
           sub="SO YOU DO NOT STARVE", subsize=34)
    chip(c, "YOU JUST EAT BREAD. FOREVER.", (0.48, 0.34, 0.14), CHY, clamp((lt - 2.8) / 0.4), 44)


# ================================================================== 5  THE CHICKS
def s_birds(c, t, lt, d):
    """CLOSE-UP nest. the parent arrives with nothing in its beak."""
    zoom = 0.94 + 0.20 * eio(clamp(lt / d))
    arrive = eio(clamp((lt - 2.2) / 1.6))
    meadowsky(c, 0.4, t)
    c.save(); c.identity_matrix()
    rect(c, 20, 1330, 230, 700, (0.34, 0.25, 0.16))        # trunk
    rect(c, 20, 1330, 58, 700, (0.44, 0.33, 0.21))
    for _q in range(5):
        ell(c, 52 + _q * 40, 1380 + (_q % 3) * 210, 28, 15, (0.28, 0.20, 0.13))
    c.restore()
    c.save(); c.translate(540, 1150); SS(c, zoom); c.translate(-540, -1150)
    nestprop(c, 610, 1320, 2.10, t, 1.0, 3, fed=1 - clamp((lt - 3.2) / 1.2), open_=1.0)
    if arrive > 0.02:
        parentbird(c, 1360 - 520 * arrive, 900 + 90 * arrive, 1.95, t, 1.0, carry=0.0)
    c.restore()
    bignum(c, "96%", 540, 520, 136, (0.42, 0.68, 0.96), clamp((lt - 0.4) / 0.4),
           sub="OF LAND BIRDS FEED INSECTS TO THEIR CHICKS", subsize=32)
    chip(c, "NOT SEED. INSECTS.", (0.14, 0.32, 0.56), CHY, clamp((lt - 2.9) / 0.4), 48)


# ================================================================== 6  THE DUNG BEETLES
def s_dung(c, t, lt, d):
    """low tracking shot across a pasture. the beetles work, then they are gone."""
    track = -200 * eio(clamp(lt / d))
    fade = clamp((lt - 3.6) / 1.0)
    meadowsky(c, 0.35, t)
    c.save(); c.translate(track, 0)
    meadow(c, 980, t, 0.1, blades=58)
    pats = [(190, 1330, 1.9), (640, 1130, 1.5), (1060, 1420, 2.0), (1420, 1200, 1.6)]
    for i, (px, py, ps) in enumerate(pats):
        cowpat(c, px, py, ps, t, 1.0, old=0.2, flies=0.0)
        if fade < 1:
            dungbeetle(c, px - 120 * ps, py - 16 * ps, 1.05 * ps, t, 1 - fade, 1.0, i * 1.4)
    c.restore()
    bignum(c, "$380 MILLION", 540, 560, 96, (0.84, 0.60, 0.22), clamp((lt - 0.8) / 0.4),
           sub="A YEAR, JUST FOR BURYING MANURE", subsize=34)
    chip(c, "INSECTS TAKE APART THE DUNG AND THE DEAD", (0.36, 0.26, 0.14), CHY,
         clamp((lt - 2.6) / 0.4), 38)


# ================================================================== 7  IT JUST SITS THERE
def s_piles(c, t, lt, d):
    """pull back. the pasture is covered and nothing is clearing it."""
    zoom = 1.30 - 0.36 * eio(clamp(lt / d))
    meadowsky(c, 0.6, t)
    c.save(); c.translate(540, 1200); SS(c, zoom); c.translate(-540, -1200)
    meadow(c, 960, t, 0.45, blades=52)
    R = random.Random(14)
    for i in range(34):
        px = R.uniform(-80, W + 80); py = 1000 + R.uniform(0, 880)
        cowpat(c, px, py, 0.9 + 0.9 * R.random(), t, 1.0, old=0.7, flies=0.0)
    c.restore()
    bignum(c, "IT JUST SITS THERE", 540, 620, 84, (0.86, 0.56, 0.20), clamp(lt / 0.4))
    chip(c, "NOTHING IS COMING TO CLEAR IT", (0.40, 0.28, 0.14), CHY, clamp((lt - 1.0) / 0.4), 44)


# ================================================================== 8  THE SHARE
def s_share(c, t, lt, d):
    """two thirds of every named animal, and falling. push in on the bar."""
    zoom = 0.96 + 0.14 * eio(clamp(lt / d))
    meadowsky(c, 0.75, t)
    c.save(); c.translate(540, 1150); SS(c, zoom); c.translate(-540, -1150)
    sharebar(c, 150, 700, 500, 760, 0.667, t, 1.0)
    # the fall
    u = clamp((lt - 2.6) / 0.6)
    if u > 0:
        arrowline(c, 830, 820, 830, 1320, (0.95, 0.26, 0.22), 17, u)
        lab(c, 838, 1400, "UP TO 2% A YEAR", WHITE, u, 38, (0.74, 0.18, 0.16))
        lab(c, 838, 752, "AND FALLING", WHITE, u, 36, (0.30, 0.32, 0.38))
    c.restore()
    bignum(c, "TWO THIRDS", 540, 520, 96, (0.96, 0.74, 0.18), clamp(lt / 0.4),
           sub="OF EVERY ANIMAL SPECIES WE HAVE NAMED", subsize=32)
    chip(c, "AND IT IS HAPPENING NOW", (0.62, 0.18, 0.14), CHY, clamp((lt - 3.4) / 0.4), 46)


# ================================================================== 9  END
def s_end(c, t, lt, d):
    """the meadow back, with everything in it."""
    back_ = eio(clamp(lt / 1.2))
    meadowsky(c, 0.4 * (1 - back_), t)
    meadow(c, 1180, t, 0.3 * (1 - back_))
    _flowers(c, t, 1180, dead=0.0)
    swarm(c, t, back_, 11, 3, 430, 1120, 0.0)
    guy(c, 220, 1900, 0.72, t, face=1, armF=1.4, armB=-0.2, mood="happy")
    k = back(clamp((lt - 1.1) / 0.4))
    if k > 0:
        c.save(); c.translate(540, 820); SS(c, k)
        shadow_rr(c, -496, -142, 992, 284, 54, (0.16, 0.44, 0.22))
        txt(c, "YOU DO NOT WANT A WORLD", 0, -46, 50, (0.92, 1.0, 0.92))
        txt(c, "WITHOUT BUGS", 0, 34, 80, WHITE)
        txt(c, "YOU WANT THEM OUTSIDE", 0, 108, 48, (1, 0.88, 0.42)); c.restore()


FN = {n: globals()["s_" + n] for n, _ in SC}
FLASH = {"wish", "gone"}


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
