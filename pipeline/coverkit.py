"""Shared cover builder for Red Cap Explains — new look, 8 Dec 2026.

Owner's instruction: "for the thumbnail make it more interesting with the hook.
u can change the patern and collours."

So: the three-line hook stays (setup / shock / kicker), centred at y 812-1274, but the
flat navy bar and black scrim are gone. Each reel picks its own PALETTE and its own
background PATTERN, and the hook sits on an angled plate with an accent edge instead of
a rectangle. The RED CAP EXPLAINS badge and the cap itself stay, so the channel is still
recognisable at a glance.

Usage from a reel's cover.py:

    import sys; sys.path.insert(0, "/home/claude/kb")
    from coverkit import *          # after scenes.py has been exec'd into globals
    pattern_strands(c, ACCENT)
    cover_badge(c, BAR, ACCENT)
    cover_hook(c, "99% OF THE INTERNET", "IS IN THE MUD", "NOT IN THE CLOUD.",
               ACCENT, CHIP)
"""
import math


# ---------------------------------------------------------------- background patterns
def pattern_strands(c, col, a=0.085, n=26, w=3, tilt=0.42):
    """diagonal hairlines — reads as fibre strands / data lines."""
    for k in range(n):
        x0 = -400 + k * (2200 / n)
        line(c, [(x0, -60), (x0 + 1920 * tilt, 1980)], w, col, a)


def pattern_grid(c, col, a=0.07, step=108, w=2):
    """blueprint grid — reads as plans, structure, decay surveys."""
    x = 0
    while x <= W:
        line(c, [(x, 0), (x, H)], w, col, a); x += step
    y = 0
    while y <= H:
        line(c, [(0, y), (W, y)], w, col, a); y += step


def pattern_hex(c, col, a=0.075, r=74, w=2.4):
    """honeycomb — reads as insects, swarms, cells."""
    dy = r * 1.5
    dx = r * math.sqrt(3)
    row = 0
    y = -r
    while y < H + r:
        x = -r + (dx / 2 if row % 2 else 0)
        while x < W + r:
            pts = [(x + r * math.cos(math.pi / 6 + k * math.pi / 3),
                    y + r * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
            line(c, pts + [pts[0]], w, col, a)
            x += dx
        y += dy; row += 1


def pattern_vignette(c, a=0.55):
    """darken the edges so the hook plate pops."""
    g = cairo.RadialGradient(540, 1000, 300, 540, 1000, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, a)
    c.new_path(); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()


# ---------------------------------------------------------------- the badge
def cover_badge(c, pill=(0.07, 0.08, 0.13), accent=(0.90, 0.22, 0.20), y=250):
    """RED CAP EXPLAINS as a pill, not a full-width bar."""
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(58)
    w1 = c.text_extents("RED CAP ").x_advance
    w2 = c.text_extents("EXPLAINS").x_advance
    inner = w1 + w2
    pw = inner + 240
    x0 = 540 - pw / 2
    rr(c, x0, y - 62, pw, 124, 62, pill, 0.95)
    c.new_path()
    c.arc(x0 + 62, y, 62, math.pi / 2, math.pi * 1.5)
    c.arc(x0 + pw - 62, y, 62, math.pi * 1.5, math.pi / 2)
    c.close_path()
    c.set_source_rgba(*accent, 1.0); c.set_line_width(7); c.stroke()
    # the cap, left end
    cx, cy = x0 + 78, y
    ell(c, cx, cy + 36, 31, 36, (0.16, 0.36, 0.55))
    ell(c, cx, cy - 2, 29, 31, SKIN)
    ell(c, cx - 10, cy - 5, 4.0, 5.2, INK); ell(c, cx + 10, cy - 5, 4.0, 5.2, INK)
    line(c, [(cx - 10, cy + 13), (cx, cy + 18), (cx + 10, cy + 13)], 3.4, INK)
    c.new_path(); c.arc(cx, cy - 16, 31, math.pi, 2 * math.pi); c.close_path()
    c.set_source_rgb(*CAP); c.fill()
    rr(c, cx + 11, cy - 21, 36, 12, 6, CAP2)
    ell(c, cx, cy - 46, 5.5, 5.5, CAP2)
    tx = x0 + 150
    txt(c, "RED CAP ", tx + w1 / 2, y + 20, 58, (0.95, 0.26, 0.24))
    txt(c, "EXPLAINS", tx + w1 + w2 / 2, y + 20, 58, WHITE)


# ---------------------------------------------------------------- the hook block
def _fit(c, s, size, maxw):
    """shrink a line until it fits inside maxw"""
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    while size > 40:
        c.set_font_size(size)
        if c.text_extents(s).x_advance <= maxw: break
        size -= 4
    return size


def cover_hook(c, l1, l2, l3, accent, chip=(0.80, 0.16, 0.14), plate=(0.05, 0.06, 0.10),
               tilt=-0.028):
    """setup / shock / kicker, on an angled plate with an accent edge.
       Sits inside y 812-1274 so no platform UI covers it."""
    # the angled plate
    c.save()
    c.translate(540, 1040); c.rotate(tilt); c.translate(-540, -1040)
    rr(c, 24, 836, 1032, 408, 30, plate, 0.90)
    rect(c, 24, 836, 1032, 11, accent)
    rect(c, 24, 1233, 1032, 11, accent)
    c.restore()

    s1 = _fit(c, l1, 82, 900)
    txt(c, l1, 540, 936, s1, WHITE, stroke=12)
    s2 = _fit(c, l2, 136, 950)
    txt(c, l2, 540, 1074, s2, accent, stroke=16)
    # kicker chip
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    s3 = _fit(c, l3, 46, 820)
    c.set_font_size(s3)
    cw = c.text_extents(l3).x_advance + 90
    shadow_rr(c, 540 - cw / 2, 1124, cw, 92, 32, chip)
    txt(c, l3, 540, 1184, s3, WHITE)
