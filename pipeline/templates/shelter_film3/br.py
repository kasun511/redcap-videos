# br.py: the battery room as its own small set. doorway in the wall at y = 0, room behind it
from mod import *
def room(wall=True):
    X, Y = 1.45, 2.75; add(lambda b: [box(b, -X - .2, X + .2, -5, Y + .2, Z_FL - .1, Z_FL), box(b, -X - .2, X + .2, -5, Y + .2, Z_CEIL, Z_CEIL + .1), box(b, -X - .2, -X, -5, Y, Z_FL, Z_CEIL), box(b, X, X + .2, -5, Y, Z_FL, Z_CEIL), box(b, -X, X, Y, Y + .2, Z_FL, Z_CEIL)], "rm", M.con2, 0, smooth=False)
    if wall: add(lambda b: [box(b, -X, -.52, -.25, 0, Z_FL, Z_CEIL), box(b, .52, X, -.25, 0, Z_FL, Z_CEIL), box(b, -.52, .52, -.25, 0, Z_FL + 2.0, Z_CEIL)], "fw", M.con2, 0, smooth=False)
    bad = []
    for i, x in enumerate((-.66, .0, .66)):
        e, ms = cabinet((x, Y - .47, Z_FL), 0, 5, name=f"b{i}", w=.60, h=1.55, d=.44); bad.append((e, ms))
    add(lambda b: [tube(b, [(x, Y - .2, Z_FL + 1.55), (x, Y - .2, Z_FL + 1.72), (x * .6, Y - .12, Z_FL + 1.80), (1.38, Y - .10, Z_FL + 1.80)], .014) for x in (-.66, 0, .66)], "cbs", paint("cor", (.75, .22, .02), .45, 0, .1), 0); return bad
