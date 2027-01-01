# the computer asks three things before it says yes: fan on, pressure right, not icy
from ac import *
from tl import S, E_
A, B = E_("b3"); A = max(0, A); EXP = .15; PTS = dict(c=(0, 0, 0))
def build(a, b):
    reset(); mta(); F0[0], F1[0] = a, b; world((.010, .008, .008))
    ecu((0, 4, -17), S(13) - 9, 1.3); G = []; Z = (11.2, 0, -11.2); T_ = (S(14.5), S(16.5), S(18.5))
    for i, z in enumerate(Z):
        m = lit(f"rim{i}", (1., .45, .10), 1.); t = T_[i]; keyv(E(m), [(A, .25), (t - S(1.5), .25), (t - S(1.5) + .05, 2.4), (t, 2.4), (t + .01, .3), (B, .3)]); g = lit(f"ok{i}", (.08, 1., .30), 0.); keyv(E(g), [(A, 0), (t, 0), (t + .05, 9.), (t + .35, 2.6), (S(20), 2.6), (S(20) + .05, 10.), (S(20) + .4, 3.), (B, 3.)]); e = tile((0, 0, z), 9.4, None, m); sheet("te2", [rr(9.95, 9.95, 1.7), rr(9.70, 9.70, 1.6)], .3, g, .04, (0, 0, .25), e); k = empty("ic"); k.parent = e; k.location = (-1.3, 0, .7); G.append(k)
        ck = wire("chk", [(2.2, .1, .8), (2.9, -.75, .8), (4.0, 1.05, .8)], .26, g, e, False, False)
        for f in frames(A, B): u = eo((f / FPS - t) / .18); key(ck, f, sc=max(.001, u), hide=u <= 0)
    f1 = empty("fx"); f1.parent = G[0]; f1.rotation_euler = (-math.pi / 2, 0, 0); fa = fan(2.5, 7, T.alu, f1); turn(fa, 1, lambda t: spun(t, [(A, .1), (S(13), .1), (S(14.5), 1.6)]), a, b); q = empty("rg"); q.parent = G[0]; ring(2.75, 3.1, .5, T.steel, q)
    ring(0, 3.0, .3, T.gls, G[1]); ring(2.75, 3.15, .6, T.brass, G[1], (0, 0, .1)); [wire("tk", [(2.1 * math.cos(w), 2.1 * math.sin(w), .22), (2.5 * math.cos(w), 2.5 * math.sin(w), .22)], .05, T.ui2, G[1], False, False) for w in np.linspace(-.7, math.pi + .7, 11)]; go = lit("gok", (.1, 1., .35), 1.6); wire("ga", [(2.3 * math.cos(w), 2.3 * math.sin(w), .2) for w in np.linspace(1.1, 2.1, 12)], .12, go, G[1], False, False); nd = empty("nd"); nd.parent = G[1]; bx("n", (-.07, .07, -.4, 2.1, .32, .42), T.ui, .03, nd); rod("nh", (0, 0, .25), (0, 0, .55), .28, T.steel, nd, 24, .04)
    for f in frames(A, B): t = f / FPS; u = t - S(15.3); key(nd, f, rot=(0, 0, 1.9 - 1.9 * ease(u / .5) + .22 * math.sin(max(0, u - .4) * 20) * math.exp(-max(0, u - .4) * 6) * (u > .4)))
    ice = lit("ice", (.45, .80, 1.), 1.6); sn = snow(2.6, ice, G[2], .13, .1); keyv(E(ice), [(A, 1.6), (S(17.6), 1.6), (S(18.5), .15), (B, .1)]); turn(sn, 2, lambda t: .3 * t, a, b); bar_ = wire("no", [(-2.3, 2.3, .3), (2.3, -2.3, .3)], .22, T.red, G[2], False, False)
    for f in frames(A, B): u = eo((f / FPS - S(18)) / .2); key(bar_, f, sc=max(.001, u), hide=u <= 0)
    key3((0, 0, 0), 44, .95); bokeh(0, 60, 0, 30, 50, 50, (.8, 2.6), 9, 2.6); alight((-14, -22, 8), (0, 0, 0), 10, 3., (1., .84, .66), 4)
    cuts([(A, [(A, (-13, -29, 17), (0, 0, 9.5), 40), (S(15), (-7, -28, 9), (0, 0, 6), 40), (S(17), (6, -28, 1), (0, 0, -4), 40), (S(19), (8, -32, -5), (0, 0, -6), 40), (S(20), (3, -58, 2), (0, 0, 0), 42), (B, (1, -60, 2), (0, 0, 0), 42)])], a, b); focus([(A, (0, -.6, 11)), (S(15), (0, -.6, 9)), (S(17), (0, -.6, 0)), (S(19), (0, -.6, -11)), (S(20), (0, 0, 0)), (B, (0, 0, 0))], 2.4); linear()
