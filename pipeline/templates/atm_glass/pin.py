# the keypad: metal keys above, the locking computer below
from fx import *
KX = lambda c: (c - 1.5) * 3.0
KY = lambda r: (1.5 - r) * 3.0
LAB = [["1", "2", "3", "X"], ["4", "5", "6", "<"], ["7", "8", "9", "O"], ["", "0", "", ""]]
def pad(lid=None):
    """returns the keys. everything of the front plate hangs on lid, so that it can be torn off"""
    lid = lid or empty("lid"); K = {}; hol = [rr(2.5, 2.5, .3, 5, KX(c), KY(r)) for r in range(4) for c in range(4)]; sheet("plate", [rr(14, 14, .9)] + hol, .5, T.dark, .08, (0, 0, 0), lid); wm = lit("kl", (1., .50, .12), 1.1); sheet("glow", [rr(13.0, 13.0, .7), rr(12.8, 12.8, .62)], .06, wm, .01, (0, 0, .27), lid)
    for r in range(4):
        for c in range(4):
            e = empty("key"); e.parent = lid; e.location = (KX(c), KY(r), .25); K[(r, c)] = e; m = T.steel if c < 3 else (T.kred, T.kyel, T.kgrn, T.steel)[r]; sheet("cap", [rr(2.34, 2.34, .28, 5)], .7, m, .10, (0, 0, .1), e); glyph(LAB[r][c], 1.35, T.black if c < 3 else T.white, .02, (0, 0, .46), (0, 0, 0), e, FB) if LAB[r][c] else None; rod("stem", (0, 0, -1.0), (0, 0, -.2), .5, T.rub, e, 24, .05)
    return lid, K
def low(z=-5.4):
    """the board under the keys with the locking computer in the middle"""
    bx("pcb", (-7, 7, -7, 7, z - .3, z), T.pcb, .06); g = empty("d"); g.location = (0, 0, z + .32); bx("pk", (-2.0, 2.0, -2.0, 2.0, -.32, -.10), T.black, .06, g); d, E = die(g, .06, 7); d.scale = (6.6, 6.6, 5); d.rotation_euler = (math.pi, 0, 0)
    [bx("leg", (s * 2.0 - .25 if a_ else x - .1, s * 2.0 + .25 if a_ else x + .1, x - .1 if a_ else s * 2.0 - .25, x + .1 if a_ else s * 2.0 + .25, z, z + .14), T.gold, .02) for s in (-1, 1) for a_ in (0, 1) for x in np.linspace(-1.7, 1.7, 8)]
    R = random.Random(12)
    for i in range(34):
        s = R.choice((-1, 1)); x = R.uniform(-1.6, 1.6); u, v = R.uniform(3, 6.6), R.uniform(-6, 6); P = [(x, s * 2.2, z + .02), (x, s * u * .7, z + .02), (v, s * (u * .7 + abs(v - x) * .3), z + .02), (v, s * 6.8, z + .02)]
        if R.random() < .5: P = [(q[1], q[0], q[2]) for q in P]
        wire("tr", P, .04, T.copper, None, False, False)
    for i in range(14): x, y = R.uniform(-6.4, 6.4), R.choice((-1, 1)) * R.uniform(3.6, 6.4); bx("c", (x - .35, x + .35, y - .2, y + .2, z, z + .35), R.choice((T.black, T.gold, T.steel, T.or_)), .04)
    return g, E
def mt2(): T.kred = plast("kred", (.55, .02, .015), .35, .5); T.kyel = plast("kyel", (.75, .38, .02), .35, .5); T.kgrn = plast("kgrn", (.02, .34, .10), .35, .5)
