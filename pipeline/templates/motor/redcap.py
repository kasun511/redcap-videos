# redcap.py : Red Cap in 3D. height about 4.2. +Z is forward
from g3 import *
def ik(a, b, L1, L2, hint):
    a = np.asarray(a, float); b = np.asarray(b, float); d = b - a; D = np.linalg.norm(d); u = d / (D + 1e-9); Dm = min(max(D, abs(L1 - L2) + 1e-3), (L1 + L2) * .999); c = (L1 * L1 + Dm * Dm - L2 * L2) / (2 * L1 * Dm); h = np.asarray(hint, float); h = h - u * np.dot(h, u); h = unit(h if np.linalg.norm(h) > 1e-4 else np.cross(u, (0, 0, 1))); s = math.sqrt(max(0, 1 - c * c))
    if D > (L1 + L2) * .999: return a + d * L1 / (L1 + L2)
    return a + u * L1 * c + h * L1 * s
def resamp(P, n):
    P = np.asarray(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.linspace(0, d[-1], n); return np.c_[[np.interp(q, d, P[:, k]) for k in range(3)]].T
class RedCap:
    def __init__(s, key=0):
        U = up; s.k = 5000 + key * 200; s.d = [Dyn(60) for _ in range(4)]
        P = [(0, -.12), (.36, -.12), (.44, -.08)]; ys = [-.06, .22, .50, .78, 1.04, 1.26]; R = [.55, .60, .60, .56, .46]   # puffer jacket: five soft rolls
        for i in range(5): y0, y1 = ys[i], ys[i + 1]; P += [(R[i] - .055 + .075 * math.sin(math.pi * q) ** .6, y0 + (y1 - y0) * q) for q in (.04, .18, .35, .5, .65, .82, .96)]
        P += [(.32, 1.30), (0, 1.33)]; s.torso = U(lathe(P, 36).sc(1, 1, .86).mt("suit") + sweep([(0, 1.24, .42), (0, 1.0, .515), (0, .5, .56), (0, .0, .51)], .024, 6).mt("suit2") + box(.07, .13, .05, .02, 1).t(0, 1.08, .52).mt("badge"), 42)
        s.scarf = U(torus(.33, .13, 30, 10).sc(1, .9, .95).mt("scarf") + hull([(-.10, 0, 0), (.10, 0, 0), (-.16, -.42, .10), (.12, -.46, .12), (0, 0, .10), (0, -.4, .2)]).t(.10, -.02, .36).mt("scarf"), 50)
        s.head = U(ball(.66, 64, 36, .98).mt("skin"), 50); s.ear = U(ball(.15, 14, 9).sc(.6, 1, .9).mt("skin"), 60); s.nose = U(ball(.082, 16, 10).mt("skin"), 60)
        s.hair0 = U(lathe([(.60, -.16), (.685, -.10), (.70, .06), (.62, .10)], 36, math.radians(62), math.radians(298), loop=True).mt("hair"), 50)
        sp = dome(.69, 34, 9).t(0, .02, 0).mt("hair")
        for i in range(9): an = i * 2.4; q = .16 + .05 * i; sp = sp + lathe([(0, 0), (.17, 0), (.0, .52)], 9).x(T(q * math.sin(an), .60 - q * .25, q * math.cos(an)) @ RX(.9 * q * math.cos(an)) @ RZ(-.9 * q * math.sin(an))).mt("hair")
        s.hair1 = U(sp, 40)
        cap = lathe([(0, .06), (.70, .06), (.725, .09), (.725, .16), (.70, .30), (.60, .50), (.42, .65), (.20, .735), (0, .75)], 72).mt("cap")
        for i in range(6): a = i * TAU / 6 + .52; cap = cap + sweep([(math.sin(a) * r_, y_, math.cos(a) * r_) for r_, y_ in [(.725, .14), (.705, .30), (.605, .505), (.425, .655), (.05, .755)]], .012, 5).mt("cap2")
        br = [(x_, z_) for x_, z_ in [(-.60, .30), (-.585, .58), (-.47, .84), (-.26, .985), (0, 1.03), (.26, .985), (.47, .84), (.585, .58), (.60, .30)]]; brim = extrude(br, .07, .02).x(RX(math.pi / 2)); v = brim.v.copy(); v[:, 1] = v[:, 1] + .13 - .22 * (v[:, 0] / .62) ** 2 * .55 - .05 * (v[:, 2] - .3); s.cap = U(cap + G(v, brim.f).mt("cap") + ball(.07, 12, 7, .7).t(0, .76, 0).mt("cap2"), 45)
        gg = None
        for sx in (-1, 1): gg = (torus(.175, .045, 26, 8).mt("strap") + cyl(.165, .05, .015, 26).mt("lens")).x(T(sx * .215, .40, .655) @ RY(sx * .30) @ RX(math.pi / 2 - .52)) + gg
        gg = gg + sweep([(.733 * math.sin(q), .245 + .04 * math.cos(q), .733 * math.cos(q)) for q in np.linspace(.62, TAU - .62, 40)], .045, 6).mt("strap"); s.gog = U(gg, 45)
        def decal(d, R, seed, rad=.672, nr=4, ns=26):
            import random; q = random.Random(seed); d = unit(d); a = unit(np.cross(d, (0, 1, .1))); b = np.cross(d, a); ph = [q.uniform(0, 6.28) for _ in range(3)]; V = [d]; F = []
            for i in range(1, nr + 1):
                for j in range(ns): z = TAU * j / ns; k = R * (1 + .22 * math.sin(3 * z + ph[0]) + .14 * math.sin(5 * z + ph[1]) + .08 * math.sin(9 * z + ph[2])) * i / nr; V.append(unit(d + a * k * math.cos(z) + b * k * math.sin(z)))
            for j in range(ns): F.append((0, 1 + j, 1 + (j + 1) % ns))
            for i in range(nr - 1):
                for j in range(ns): p, o_ = 1 + i * ns, 1 + (i + 1) * ns; k = (j + 1) % ns; F += [(p + j, o_ + j, o_ + k), (p + j, o_ + k, p + k)]
            return G(np.array(V) * (rad, rad * .98, rad), F).mt("soot")
        s.smud = U(sum([decal(d, R, i) for i, (d, R) in enumerate([((.52, .20, .78), .20), ((-.62, -.18, .72), .27), ((.12, -.72, .62), .20), ((-.20, .52, .82), .24), ((.78, -.32, .45), .20), ((-.92, .22, .20), .24), ((.02, -.10, 1.0), .085)])], 0), 60, False)
        s.eye = U(ball(1, 16, 10).mt("eye"), 60); s.shine = U(ball(1, 10, 6).mt("tooth"), 60); s.cheek = U(ball(1, 18, 8).mt("cheek"), 60); s.brow = U(sweep([(-.10, -.02, 0), (0, .015, .01), (.10, -.02, 0)], .028, 7).mt("eye"), 60)
        ar = lambda r, a0, a1, w=.026: sweep([(r * math.cos(q), r * math.sin(q), .02 * math.cos(q * 0)) for q in np.linspace(a0, a1, 13)], w, 7).mt("eye")
        s.smile = U(ar(.17, math.pi * 1.12, math.pi * 1.88).t(0, .13, 0), 60); s.sad = U(ar(.115, math.pi * .20, math.pi * .80, .024).t(0, -.10, 0), 60); s.flat = U(sweep([(-.11, 0, 0), (.11, 0, 0)], .026, 7).mt("eye"), 60)
        s.mo = U(ball(1, 22, 12).mt("mouth"), 60); s.tong = U(ball(1, 16, 9).mt("tongue"), 60); s.teeth = U(box(.36, .15, .05, .03, 2).mt("tooth") + box(.36, .014, .056).mt("eye") + sum([box(.012, .15, .056).t(x, 0, 0).mt("eye") for x in (-.09, 0, .09)], 0), 40); s.half = U(lathe([(0, 0), (1, 0), (.92, -.40), (.62, -.80), (.0, -1.0)], 24).mt("mouth"), 60)
        s.hand = U(ball(.185, 18, 11, 1.08).mt("glove") + ball(.085, 10, 7, 1.4).t(.14, .06, .07).mt("glove"), 60); s.cuff = U(torus(.135, .055, 20, 8).mt("glove"), 60)
        s.boot = U((ball(.23, 18, 10, .8).sc(1, 1, 1).t(0, .17, .20) + ball(.22, 18, 10, .9).t(0, .19, -.04)).mt("boot") + box(.44, .10, .74, .04, 2).t(0, .04, .10).mt("rubber"), 60); s.drop = U(lathe([(.0, -.10), (.06, -.085), (.095, -.03), (.09, .03), (.05, .10), (.0, .20)], 12).mt("sweat"), 60)
    def draw(s, S, pos=(0, 0, 0), yaw=0.0, lean=0.0, roll=0.0, crouch=0.0, hands=None, feet=None, look=(0, 0), tilt=0.0, mood="calm", mouth=0.0, t=0.0, soot=0.0, capoff=None, hair=False, twist=0.0, M=None, breath=1.0, blink=None, sweat=0.0, sq=1.0, tail=0.0, sit=False, tint=(1, 1, 1), flags=0):
        """hands / feet: [(x,y,z) or None] in his own space (x = his left), feet on y=0"""
        B = (T(*pos) @ RY(yaw)) if M is None else M; o = s.k; st = 1 - .26 * soot; tn = (st * tint[0], st * .97 * tint[1], st * tint[2]); sf = 1 - .10 * soot; tf = (sf * tint[0], sf * tint[1], sf * 1.03 * tint[2]); ad = lambda m, MM, k, **q: S.add(m, MM, obj=o + k, flags=flags, **q)
        br = math.sin(t * 2.6) * .018 * breath; hip = np.array([0, 1.52 - crouch, 0]); C = B @ T(*hip) @ RX(lean) @ RZ(roll) @ g3S(1 / math.sqrt(sq), sq, 1 / math.sqrt(sq)); Tt = C @ RY(twist) @ g3S(1 + br * .5, 1 + br, 1 + br); ad(s.torso, Tt, 0, tint=tn); ad(s.scarf, Tt @ T(0, 1.28, .02), 1, tint=tn)
        Bi = np.linalg.inv(B)
        # legs
        for i, sx in enumerate((1, -1)):
            f = (feet[i] if feet and feet[i] is not None else (sx * .30, 0, .02)); hp = pt(Bi @ C, (sx * .26, .06, 0)); an = np.array([f[0], f[1] + .26, f[2]]); k = ik(hp, an, .72, .66, (sx * .22, .0, 1)); P = round_path([hp, k, an], .22, 5); s.d[i].set(sweep(P, np.linspace(.235, .175, len(P)), 14, ends=2).mt("pants")); ad(s.d[i].id, B, 2 + i, tint=tn); toe = f[3] if len(f) > 3 else 0; ty = f[4] if len(f) > 4 else sx * .22; ad(s.boot, B @ T(f[0], f[1], f[2]) @ RY(ty) @ RX(toe), 4 + i, tint=tn)
        # arms
        s.hp = []
        for i, sx in enumerate((1, -1)):
            sh = pt(Bi @ Tt, (sx * .47, 1.08, 0)); h = hands[i] if hands and hands[i] is not None else (sx * .74, 1.62 - crouch + br, .16); h = np.asarray(h[:3], float); e = ik(sh, h, .66, .62, (sx * .9, -.55, -.5)); wr = h - unit(h - e) * .15; P = round_path([sh, e, wr], .20, 5); P = resamp(P, 21); q_ = np.linspace(0, 1, 21); s.d[2 + i].set(sweep(P, np.linspace(.20, .155, 21) * (.86 + .20 * np.abs(np.sin(q_ * math.pi * 5)) ** .6), 13).mt("suit")); ad(s.d[2 + i].id, B, 6 + i, tint=tn); Q = B @ frame_to(e, h, (0, 0, 1)); L = np.linalg.norm(h - e); ad(s.cuff, Q @ T(0, L - .15, 0), 8 + i, tint=tn); ad(s.hand, Q @ T(0, L, 0) @ g3S(-sx, 1, 1), 10 + i, tint=tn); s.hp.append(pt(B, h))
        # head
        H_ = C @ T(0, 1.34 + .56 + br, .03) @ RY(look[0]) @ RX(look[1]) @ RZ(tilt); s.H = H_; ad(s.head, H_, 12, tint=tf); soot > .5 and S.add(s.smud, H_, obj=o + 12, flags=1)
        for sx in (1, -1): ad(s.ear, H_ @ T(sx * .66, -.04, 0), 13, tint=tf)
        ad(s.nose, H_ @ T(0, -.085, .66), 14, tint=(tf[0], tf[1] * .93, tf[2] * .92)); ad(s.hair0, H_, 15)
        if hair: ad(s.hair1, H_, 16)
        if capoff is None: ct = tn if soot < .5 else (.74, .70, .72); ad(s.cap, H_ @ T(0, .06, 0) @ RX(-.13), 17, tint=ct); ad(s.gog, H_ @ T(0, .06, 0) @ RX(-.13), 18, tint=ct)
        elif capoff is not False: S.add(s.cap, capoff, obj=o + 17); S.add(s.gog, capoff, obj=o + 18)
        bl = ((t + s.k) % 3.4 < .13) if blink is None else blink; big = {"scared": 1.22, "wow": 1.22, "happy": 1.0, "angry": .95}.get(mood, 1.0)
        for sx in (1, -1):
            if mood == "laugh" or (mood == "joy"): S.add(s.brow, H_ @ T(sx * .23, .06, .635) @ RY(sx * .35) @ g3S(1.0, 1.7, 1.2), obj=o + 20); continue
            ey = .10 if bl else 1.0; E = H_ @ T(sx * .23, .02, .605) @ RY(sx * .36); S.add(s.eye, E @ g3S(.082 * big, .125 * big * ey, .055), obj=o + 20)
            if not bl: S.add(s.shine, E @ T(.025, .05 * big, .047) @ g3S(.024, .032, .014), obj=o + 21, flags=1)
            q = {"scared": (.255, -.32), "worried": (.245, -.38), "angry": (.20, .42), "wow": (.27, 0), "smug": (.24, .12), "tired": (.20, -.25)}.get(mood, (.245, -.06)); S.add(s.brow, H_ @ T(sx * .23, q[0], .60) @ RY(sx * .36) @ RZ(sx * q[1]), obj=o + 22)
            if soot < .5 or sx < 0 and False: S.add(s.cheek, H_ @ T(sx * .405, -.17, .490) @ RY(sx * .69) @ g3S(.105, .072, .040), obj=o + 12, flags=1)
            elif not bl: pass
        m = H_ @ T(0, -.31, .585) @ RX(.30)
        if mouth > .06: S.add(s.mo, m @ g3S(.13 + .03 * mouth, .05 + .13 * mouth, .05), obj=o + 24); S.add(s.tong, m @ T(0, -.05 - .06 * mouth, .02) @ g3S(.085, .03 + .04 * mouth, .035), obj=o + 25)
        elif mood in ("joy", "laugh", "happy"): S.add(s.half, m @ T(0, .06, -.01) @ g3S(.20, .19, .075), obj=o + 24); S.add(s.tong, m @ T(0, -.075, .02) @ g3S(.11, .045, .045), obj=o + 25)
        elif mood in ("angry", "grit"): S.add(s.teeth, m @ T(0, 0, .02), obj=o + 24)
        elif mood in ("scared",): S.add(s.mo, m @ g3S(.10, .13, .05), obj=o + 24)
        elif mood == "wow": S.add(s.mo, m @ g3S(.07, .09, .05), obj=o + 24)
        elif mood == "worried": S.add(s.sad, m @ T(0, .04, .03), obj=o + 24)
        elif mood in ("tired", "flat"): S.add(s.flat, m @ T(0, 0, .03), obj=o + 24)
        else: S.add(s.smile, m @ T(0, .0, .035), obj=o + 24)
        if sweat > 0:
            for i in range(3): f = (t * 1.6 + i * .37) % 1; an = (i - 1) * 1.1 + .5; S.add(s.drop, H_ @ T((.62 + .5 * f) * math.sin(an) * 1.1, .55 + .55 * f - 1.1 * f * f, .25 + .2 * f) @ g3S(sweat * (1 - f * .5) * .9), obj=o + 30)
        return s
def g3S(*a): return np.diag([*(a if len(a) == 3 else (a[0],) * 3), 1.0])
