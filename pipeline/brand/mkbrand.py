"""Rebuild the two brand overlays lost with the container (8 Dec 2026).
Matched against frames pulled from the published k_gps.mp4 / k_pool.mp4."""
import cairo, sys, math
sys.path.insert(0, "/home/claude/sf")
from flat import *

BRAND = "/home/claude/cruise/brand/"
PILL = (0.07, 0.08, 0.13)
BORD = (0.86, 0.16, 0.16)

# ---------------------------------------------------------------- RED CAP EXPLAINS badge
BW, BH = 880, 210
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, BW, BH)
c = cairo.Context(surf)
rr(c, 14, 26, BW - 28, BH - 58, (BH - 58) / 2, PILL, 0.97)
# red outline
c.new_path()
r = (BH - 58) / 2
x0, y0, w0, h0 = 14, 26, BW - 28, BH - 58
c.arc(x0 + r, y0 + r, r, math.pi / 2, math.pi * 1.5)
c.arc(x0 + w0 - r, y0 + r, r, math.pi * 1.5, math.pi / 2)
c.close_path()
c.set_source_rgba(*BORD, 1.0)
c.set_line_width(9)
c.stroke()

# the little red-cap head, left end of the pill
cx, cy = 118, 118
ell(c, cx, cy + 46, 40, 46, (0.16, 0.36, 0.55))          # shoulders
ell(c, cx, cy - 2, 37, 40, SKIN)                          # face
ell(c, cx - 13, cy - 6, 5.0, 6.5, INK)                    # eyes
ell(c, cx + 13, cy - 6, 5.0, 6.5, INK)
line(c, [(cx - 13, cy + 16), (cx, cy + 22), (cx + 13, cy + 16)], 4, INK)
c.new_path()                                              # cap crown
c.arc(cx, cy - 20, 40, math.pi, 2 * math.pi)
c.close_path(); c.set_source_rgb(*CAP); c.fill()
rr(c, cx + 14, cy - 26, 46, 15, 7, CAP2)                  # peak
ell(c, cx, cy - 58, 7, 7, CAP2)                           # button

# lay "RED CAP EXPLAINS" out left-to-right, centred in the space right of the head
c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
c.set_font_size(74)
w1 = c.text_extents("RED CAP ").x_advance
w2 = c.text_extents("EXPLAINS").x_advance
span_l, span_r = 214, BW - 46
x = span_l + (span_r - span_l - (w1 + w2)) / 2
txt(c, "RED CAP ", x + w1 / 2, 130, 74, (0.93, 0.22, 0.2))
txt(c, "EXPLAINS", x + w1 + w2 / 2, 130, 74, WHITE)
surf.write_to_png(BRAND + "badge_explains.png")

# ---------------------------------------------------------------- @redcapsurvive watermark
WW, WH_ = 620, 100
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW, WH_)
c = cairo.Context(surf)
txt(c, "@redcapsurvive", WW / 2, 70, 54, (0.78, 0.79, 0.83), bold=True)
surf.write_to_png(BRAND + "wm.png")
print("brand ok")
