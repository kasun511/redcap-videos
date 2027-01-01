# no money inside the card. only a really good secret
from fx import *
A, B = 55.90, 61.70; EXP = .15; PTS = dict(c=(0, 0, 0)); GL = 57.17
def build(a, b):
    reset(); mt(); F0[0], F1[0] = a, b; world((.010, .008, .008)); e1, L1, p1, E1 = card(); e2, L2, p2, E2 = card(None, True); kids = lambda e: [o for o in bpy.data.objects if anc(o, e)]
    def anc(o, e):
        while o: 
            if o == e: return True
            o = o.parent
        return False
    k1, k2 = kids(e1), kids(e2)
    for ks, v in ((k1, False), (k2, True)):
        for o in ks: o.hide_render = v; o.keyframe_insert("hide_render", frame=a); o.hide_render = not v; o.keyframe_insert("hide_render", frame=int(GL * FPS))
    for f in frames(A, B):
        t = f / FPS; u = ease((t - 58.1) / 1.3); r = -.55 + .85 * eo((t - 55.9) / 1.3) + .10 * math.sin((t - 57) * .9) * (1 - u)
        for e in (e1, e2): key(e, f, loc=(0, 0, .10 * math.sin(t * 1.4)), rot=(1.22 - .20 * u, .04 * math.sin(t), r * (1 - u) + (math.pi - .22 + .10 * (t - 59)) * u))
    for i, s in enumerate(E2): keyv(s, [(A, .02), (GL, .4), (GL + .06, 6.), (GL + .5, 1.6)] + [q for k in range(8) for q in ((57.83 + .5455 * k - .04, 1.4), (57.83 + .5455 * k + .02, 6. - i), (57.83 + .5455 * k + .3, 1.7))])
    key3((0, 0, 0), 24, .9); alight((7, -9, 2), (1.5, 0, 0), 5, 4., (1., .66, .34), 4); alight((-2, -10, -6), (1.5, 0, 0), 4, 3., (.4, .8, .9), 2); alight((-4, -12, 7), (0, 0, 0), 5, 5., (1., .8, .55), 1.5); alight((3, 9, 5), (0, 0, 0), 4, 8., (1., .5, .18), 9); bokeh(0, 44, 0, 20, 36, 24, (.5, 1.6), 41, 3.2)
    for q_ in (((4.2, -3.6, 2.2), 7.), ((.6, -3.4, -1.4), 4.)): l = alight(q_[0], (-CHX, .1, .2), 1.4, q_[1], (1., .78, .5), .8); w = l.data.energy; lkey(l, [(A, 0), (58.6, 0), (59.3, w), (B, w)])
    cuts([(A, [(55.90, (3.5, -25, 4.2), (0, 0, 0), 46), (57.2, (1.4, -23, 3.2), (0, 0, 0), 48), (58.2, (-.4, -20.5, 2.8), (0, 0, 0), 48), (59.4, (1.6, -9.6, -.5), (-CHX, .2, .15), 50), (60.4, (2.7, -5.0, -.1), (-CHX, .2, .2), 52), (61.70, (2.1, -3.9, .3), (-CHX, .15, .2), 52)])], a, b); focus([(A, (0, 0, 0)), (58.2, (0, 0, 0)), (59.4, (-CHX, .1, .2)), (B, (-CHX, .1, .2))], 3.2); linear()
