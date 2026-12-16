# ------------------------------------------------------------------ scenes: YOUR PHONE BATTERY IS EATING ITSELF
SC = [("desk", 0.0), ("ions", T0(1) - 0.12), ("locked", T0(2) - 0.12), ("solvent", T0(3) - 0.12),
      ("swell", T0(4) - 0.12), ("heat", T0(5) - 0.12), ("melt", T0(6) - 0.12),
      ("runaway", T0(7) - 0.12), ("warning", T0(8) - 0.12)]
STARTS = [s for _, s in SC]


def scene_at(t):
    k = max(j for j in range(len(SC)) if STARTS[j] <= t)
    t1 = STARTS[k + 1] if k + 1 < len(SC) else TOTAL
    return SC[k][0], t - STARTS[k], t1 - STARTS[k], k


def cam(c, x, y, zoom, rot=0.0):
    """Camera: look at world point (x,y) at the given zoom and roll."""
    c.translate(W / 2, H / 2); c.rotate(rot); SS(c, zoom); c.translate(-x, -y)


def bench(c, t, heat=0.0, y=1500):
    """The work surface, in WORLD space. labbg is painted separately, in screen space."""
    rect(c, -1400, y, W + 2800, 1400, mix((0.13, 0.145, 0.19), (0.30, 0.12, 0.08), heat * 0.6), 1)
    line(c, [(-400, y), (W + 800, y)], 6, mix((0.26, 0.29, 0.36), HOT, heat * 0.6), 1)
    for i in range(7):
        sx = ((t * 26 + i * 190) % (W + 600)) - 300
        line(c, [(sx - 300, y + 8), (sx - 180, y + 8)], 3, WHITE, 0.05)


# ================================================================== 0  THE PHONE ON THE BENCH
def s_desk(c, t, lt, d):
    """Setup A: phone on the bench. Camera pushes in; the shell dissolves to the cell."""
    u = clamp(lt / max(d, 0.1))
    reveal = clamp((lt - 3.5) / 1.9)                     # "it is a sandwich"
    labbg(c, t)
    c.save(); cam(c, 540, lerp(1120, 1030, eio(u)), lerp(0.80, 1.05, eio(u)), -0.02 + 0.03 * eio(u))
    bench(c, t)
    phone(c, 540, 1060, 1.5, t, pct=0.86, lit=1 - reveal * 0.75, a=1 - reveal * 0.55)
    if reveal > 0.02:
        pouch(c, 540, 1060, 330, 520, t, a=reveal, tabs=reveal)
        if reveal > 0.35:
            stack(c, 540, 1060, 300, 300, t, crust=0.0, ions=0.0,
                  a=clamp((reveal - 0.35) / 0.4) * 0.95)
    c.restore()
    chip(c, "INSIDE A PHONE", (0.18, 0.34, 0.52), CHY, clamp((lt - 1.0) / 0.5))


# ================================================================== 1  EVERY CHARGE LEAVES A CRUST
def s_ions(c, t, lt, d):
    """Setup B, macro: the sandwich side-on. Ions cross; the crust builds and stays."""
    u = clamp(lt / max(d, 0.1))
    cr = clamp((lt - 3.1) / 3.2)
    labbg(c, t)
    c.save(); cam(c, lerp(450, 630, eio(u)), 940, lerp(1.08, 1.28, eio(u)), 0.015)
    stack(c, 540, 940, 820, 880, t, crust=cr, ions=clamp(lt / 1.4))
    c.restore()
    chip(c, "IT NEVER LEAVES", (0.52, 0.40, 0.14), CHY, clamp((lt - 4.6) / 0.5))


# ================================================================== 2  LOCKED UP AT 30%
def s_locked(c, t, lt, d):
    """Setup C: pull back, front-on. The meter reads 30% and the rest is locked."""
    u = clamp(lt / max(d, 0.1))
    labbg(c, t)
    c.save(); cam(c, 540, lerp(930, 980, eio(u)), lerp(1.30, 1.00, eio(u)), 0.0)
    phone(c, 540, 980, 1.25, t, pct=0.30, lit=1.0)
    c.restore()
    if lt > 1.9:
        a = clamp((lt - 1.9) / 0.6)
        lockedbar(c, 160, 1330, 760, 92, 0.30, t, a)
        txt(c, "STILL IN THERE, JUST LOCKED UP", 540, 1470, 36, (0.78, 0.82, 0.90), a=a * 0.9)


# ================================================================== 3  THE SOLVENT TURNS TO GAS
def s_solvent(c, t, lt, d):
    """Setup B2: tilted macro, deeper. The electrolyte breaks down and gasses."""
    u = clamp(lt / max(d, 0.1))
    g = clamp((lt - 2.0) / 2.2)
    labbg(c, t)
    c.save(); cam(c, 540, lerp(960, 930, eio(u)), lerp(1.02, 1.32, eio(u)), lerp(0.05, -0.03, eio(u)))
    stack(c, 540, 940, 820, 880, t, crust=0.55, ions=0.25, gas=g)
    c.restore()
    chip(c, "SOLVENT → GAS", (0.20, 0.42, 0.58), CHY, clamp((lt - 1.4) / 0.5))


# ================================================================== 4  NOWHERE TO VENT
def s_swell(c, t, lt, d):
    """Setup D: low angle along the phone's edge. The screen lifts off the frame."""
    u = clamp(lt / max(d, 0.1))
    sw = clamp((lt - 1.8) / 3.6)
    labbg(c, t)
    c.save(); cam(c, lerp(600, 540, eio(u)), lerp(1190, 1020, eio(u)),
                  lerp(0.95, 1.22, eio(u)), lerp(0.10, 0.02, eio(u)))
    bench(c, t, y=1460)
    pouch(c, 470, 1080, 300, 470, t, swell=sw, a=0.95)
    phone(c, 620, 1040, 1.45, t, swell=sw, pct=0.30, lit=0.85)
    c.restore()
    chip(c, "NOWHERE TO VENT", (0.46, 0.22, 0.26), CHY, clamp((lt - 1.1) / 0.5))


# ================================================================== 5  HEAT FEEDS ITSELF
def s_heat(c, t, lt, d):
    """Setup E: the gauge and the loop. Camera tilts across from one to the other."""
    u = clamp(lt / max(d, 0.1))
    temp = lerp(30, 95, ease(clamp((lt - 1.2) / 4.4)))
    labbg(c, t, heat=clamp((temp - 40) / 160) * 0.5)
    c.save(); cam(c, lerp(400, 680, eio(u)), 940, lerp(1.10, 0.98, eio(u)), lerp(-0.04, 0.03, eio(u)))
    stack(c, 560, 1000, 900, 980, t, crust=0.6, gas=0.25,
          heat=clamp((temp - 50) / 180), a=0.30)
    tempgauge(c, 250, 940, 740, temp, t)
    if lt > 2.4:
        a = clamp((lt - 2.4) / 0.7)
        feedbackloop(c, 800, 900, 205, t, a)
        txt(c, "HEAT", 790, 668, 40, WHITE, a=a)
        txt(c, "BREAKS THE CRUST", 790, 1132, 32, (0.86, 0.72, 0.42), a=a)
    c.restore()


# ================================================================== 6  THE SEPARATOR MELTS
def s_melt(c, t, lt, d):
    """Setup B3, hard push in: the separator goes and the two sides touch."""
    u = clamp(lt / max(d, 0.1))
    m = clamp((lt - 1.3) / 2.4)
    sh = clamp((lt - 3.6) / 1.2)
    labbg(c, t, heat=0.35 + 0.4 * m)
    c.save(); cam(c, 540, 940, lerp(1.00, 1.46, eio(u)), lerp(-0.02, 0.02, eio(u)))
    stack(c, 540, 940, 820, 880, t, crust=0.75, gas=0.5, melt=m, short=sh, heat=0.45 + 0.4 * m)
    c.restore()
    chip(c, "THE TWO SIDES TOUCH", (0.56, 0.20, 0.14), CHY, clamp((lt - 4.0) / 0.5))


# ================================================================== 7  THERMAL RUNAWAY
def s_runaway(c, t, lt, d):
    """Setup F: pull back wide. The cell is its own fuel and its own oxygen."""
    u = clamp(lt / max(d, 0.1))
    hot = clamp(0.35 + lt / 1.1)
    labbg(c, t, heat=0.75 * hot)
    c.save(); cam(c, 540, lerp(975, 960, eio(u)), lerp(1.12, 0.88, eio(u)), lerp(0.03, -0.02, eio(u)))
    pouch(c, 540, 980, 360, 560, t, swell=0.75, heat=hot, a=1.0)
    if lt > 1.5:
        o2burst(c, 540, 960, t, clamp((lt - 1.5) / 0.8), n=12, r=330)
    sparks(c, 540, 980, t, n=16, r=250 * hot, seed=6, a=hot * 0.8)
    c.restore()
    if lt > 3.4:
        bignum(c, "+300°C", 540, 1330, 96, HOT, clamp((lt - 3.4) / 0.6),
               sub="IN SECONDS", subsize=34)


# ================================================================== 8  THE ONLY WARNING
def s_warning(c, t, lt, d):
    """Back to Setup A, swollen. Camera pulls back and settles."""
    u = clamp(lt / max(d, 0.1))
    labbg(c, t)
    c.save(); cam(c, 540, lerp(1010, 1040, eio(u)), lerp(1.22, 0.96, eio(u)), lerp(0.02, -0.015, eio(u)))
    bench(c, t)
    phone(c, 540, 980, 1.42, t, swell=0.85, pct=0.22, lit=0.9)
    c.restore()
    if lt > 1.6:
        a = clamp((lt - 1.6) / 0.6)
        txt(c, "THAT BULGE IS THE WARNING", 540, 1480, 46, WHITE, a=a)
    chip(c, "SWOLLEN? STOP CHARGING IT", (0.46, 0.22, 0.26), CHY, clamp((lt - 2.8) / 0.6))


FN = {"desk": s_desk, "ions": s_ions, "locked": s_locked, "solvent": s_solvent,
      "swell": s_swell, "heat": s_heat, "melt": s_melt, "runaway": s_runaway,
      "warning": s_warning}
FLASH = {"melt", "runaway"}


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
