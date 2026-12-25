"""Invented leaders (nobody real), soldiers, Red Cap's family."""
import maps; globals().update({k: v for k, v in vars(maps).items() if not k.startswith("__")})
# skin, hair colour, hair style, jaw (width, square 0..1), brow thickness, beard, glasses, outfit, main colour, shirt, tie, extra
LEAD = {
 "US": dict(sk=(0.86, 0.62, 0.46), hc=(0.62, 0.22, 0.10), hs="curls", jaw=(104, 0.2), br=9, beard=None, gl=None, fit="suit", col=(0.12, 0.20, 0.44), sh=WHITE, tie=(0.82, 0.12, 0.18), ex="earstar", lips=1),
 "CN": dict(sk=(0.96, 0.78, 0.60), hc=(0.13, 0.11, 0.12), hs="bald", jaw=(120, 0.8), br=21, beard="full", gl=None, fit="mao", col=(0.80, 0.14, 0.12), sh=GOLD, tie=None, ex="pin"),
 "RU": dict(sk=(0.98, 0.80, 0.68), hc=(0.70, 0.34, 0.12), hs="brush", jaw=(126, 0.9), br=20, beard="full", gl=None, fit="uniform", col=(0.24, 0.36, 0.24), sh=(0.86, 0.80, 0.62), tie=(0.30, 0.22, 0.12), ex="medals"),
 "JP": dict(sk=(1.0, 0.84, 0.68), hc=(0.10, 0.10, 0.15), hs="topknot", jaw=(100, 0.3), br=8, beard=None, gl="round", fit="suit", col=(0.90, 0.92, 0.96), sh=(0.20, 0.22, 0.30), tie=(0.82, 0.10, 0.20), ex=None),
 "KR": dict(sk=(1.0, 0.85, 0.70), hc=(0.26, 0.15, 0.10), hs="long", jaw=(98, 0.1), br=7, beard=None, gl=None, fit="suit", col=(0.36, 0.62, 0.90), sh=WHITE, tie=None, ex="earring", lips=1),
 "KP": dict(sk=(0.96, 0.80, 0.62), hc=(0.72, 0.72, 0.74), hs="short", jaw=(88, 0.5), br=12, beard="stache", gl=None, fit="uniform", col=(0.56, 0.50, 0.30), sh=(0.80, 0.74, 0.52), tie=(0.36, 0.30, 0.16), ex="manymedals", hat="peak"),
 "TW": dict(sk=(0.98, 0.82, 0.64), hc=(0.14, 0.12, 0.13), hs="wavy", jaw=(102, 0.4), br=10, beard="goatee", gl=None, fit="bomber", col=(0.20, 0.56, 0.40), sh=WHITE, tie=None, ex=None),
 "GB": dict(sk=(0.99, 0.83, 0.74), hc=(0.46, 0.17, 0.44), hs="bun", jaw=(100, 0.2), br=9, beard=None, gl=None, fit="suit", col=(0.14, 0.28, 0.66), sh=WHITE, tie=None, ex="pearls", lips=1),
 "FR": dict(sk=(0.98, 0.80, 0.68), hc=(0.34, 0.24, 0.20), hs="mane", jaw=(100, 0.5), br=11, beard="stubble", gl=None, fit="suit", col=(0.18, 0.22, 0.36), sh=WHITE, tie=None, ex="sash"),
 "DE": dict(sk=(1.0, 0.80, 0.68), hc=(0.93, 0.74, 0.32), hs="spiky", jaw=(114, 0.7), br=11, beard="handle", gl=None, fit="suit", col=(0.42, 0.45, 0.50), sh=WHITE, tie=(0.99, 0.78, 0.10), ex=None),
 "FI": dict(sk=(1.0, 0.82, 0.72), hc=(0.94, 0.94, 0.96), hs="short", jaw=(116, 0.6), br=15, beard="fullwhite", gl=None, fit="knit", col=(0.92, 0.95, 0.99), sh=(0.05, 0.25, 0.55), tie=None, ex=None, hat="beanie"),
 "TR": dict(sk=(0.92, 0.72, 0.54), hc=(0.18, 0.10, 0.08), hs="curls", jaw=(100, 0.2), br=11, beard=None, gl=None, fit="suit", col=(0.86, 0.14, 0.16), sh=WHITE, tie=None, ex="earring", lips=1),
 "IN": dict(sk=(0.72, 0.48, 0.32), hc=(0.09, 0.08, 0.10), hs="wavy", jaw=(102, 0.5), br=13, beard=None, gl=None, fit="vest", col=(0.98, 0.56, 0.16), sh=WHITE, tie=None, ex=None),
 "BR": dict(sk=(0.56, 0.36, 0.24), hc=(0.14, 0.08, 0.06), hs="afro", jaw=(100, 0.2), br=9, beard=None, gl=None, fit="suit", col=(0.10, 0.60, 0.32), sh=(1.0, 0.86, 0.10), tie=None, ex="hoops", lips=1),
 "AF": dict(sk=(0.34, 0.21, 0.15), hc=(0.12, 0.09, 0.09), hs="flattop", jaw=(102, 0.6), br=12, beard=None, gl=None, fit="pattern", col=(0.94, 0.62, 0.12), sh=(0.12, 0.44, 0.30), tie=None, ex=None),
 "X":  dict(sk=(0.92, 0.76, 0.64), hc=(0.40, 0.40, 0.44), hs="messy", jaw=(104, 0.5), br=12, beard="stubble", gl=None, fit="suit", col=(0.28, 0.29, 0.34), sh=(0.86, 0.87, 0.90), tie=(0.46, 0.47, 0.52), ex=None),
 "OF": dict(sk=(1.0, 0.82, 0.68), hc=(0.30, 0.18, 0.12), hs="short", jaw=(94, 0.2), br=8, beard=None, gl=None, fit="uniform", col=(0.13, 0.20, 0.38), sh=WHITE, tie=(0.08, 0.10, 0.18), ex=None, hat="navy"),
 "Y":  dict(sk=(0.90, 0.72, 0.58), hc=(0.20, 0.16, 0.18), hs="bun", jaw=(100, 0.3), br=9, beard=None, gl=None, fit="suit", col=(0.40, 0.36, 0.40), sh=(0.86, 0.87, 0.90), tie=None, ex=None, lips=1),
 "PJ": dict(sk=(0.86, 0.62, 0.46), hc=(0.62, 0.22, 0.10), hs="curls", jaw=(104, 0.2), br=9, beard=None, gl=None, fit="pyjama", col=(0.40, 0.56, 0.88), sh=WHITE, tie=None, ex=None, lips=1),
}
def _head(c, w, q, col, h=132):
    """head outline: jaw width w, squareness q"""
    j = lerp(0.52, 0.86, q); spath(c, [(0, -h), (w * 0.72, -h * 0.80), (w, -h * 0.10), (w * 0.95, h * 0.36), (w * j, h * 0.82), (w * 0.26, h * 1.02), (-w * 0.26, h * 1.02), (-w * j, h * 0.82), (-w * 0.95, h * 0.36), (-w, -h * 0.10), (-w * 0.72, -h * 0.80)])
    if col: c.set_source_rgb(*col); c.fill()
def leader(c, k, x, y, s, t, mood="calm", look=(0.0, 0.0), talk=0.0, arm=None, arm2=None, tilt=0.0, face=1, ph=0.0, hold=None, body=True, blinkr=3.7):
    """bust; y = bottom of the chest. arm = (angle, elbow) of the front arm, angle from straight down, + outwards"""
    L = LEAD[k]; sk, hc = L["sk"], L["hc"]; skd = mix(sk, (0.50, 0.20, 0.16), 0.28); w, q = L["jaw"]; dk = mix(L["col"], INK, 0.28); lt_ = mix(L["col"], WHITE, 0.18); hd = mix(hc, INK, 0.25); hl = mix(hc, WHITE, 0.22)
    c.save(); at(c, x, y, s); c.scale(face, 1); br = 4 * wig(t, 2.0, ph)
    def armf(A, front):
        an, el = A; sx = 178; sy = -196 + br; ex, ey = sx + math.sin(an) * 150, sy + math.cos(an) * 150; hx, hy = ex + math.sin(an + el) * 140, ey + math.cos(an + el) * 140; cc = L["col"] if front else dk
        line(c, [(sx, sy), (ex, ey)], 92, mix(cc, INK, 0.10)); line(c, [(ex, ey), (hx, hy)], 74, mix(cc, INK, 0.10)); line(c, [(sx, sy), (ex, ey)], 80, cc); line(c, [(ex, ey), (hx, hy)], 62, cc); ux, uy = math.sin(an + el), math.cos(an + el); line(c, [(hx - ux * 8, hy - uy * 8), (hx + ux * 6, hy + uy * 6)], 58, L["sh"], cap=cairo.LINE_CAP_BUTT)
        c.save(); c.translate(hx + ux * 26, hy + uy * 26); c.rotate(math.atan2(uy, ux)); ell(c, 8, 0, 38, 32, sk)
        if hold: hold(c)
        else: line(c, [(26, -14), (84, -16)], 22, sk); [line(c, [(26, -2 + 13 * j), (40, 0 + 13 * j)], 18, skd) for j in range(2)]; line(c, [(4, -24), (24, -40)], 18, sk)
        c.restore()
    # hair behind the head
    Hy = -372 + br
    c.save(); c.translate(0, Hy); c.rotate(tilt)
    if L["hs"] == "curls": R = rnd(7); [ell(c, 128 * math.cos(a) * 1.02, -22 + 122 * math.sin(a), 52, 52, mix(hc, INK, 0.12 * (i % 2))) for i, a in enumerate([math.radians(v) for v in range(-200, 25, 22)])]; [ell(c, sx * 126, 76, 46, 50, hd) for sx in (-1, 1)]
    elif L["hs"] == "long": blob(c, [(-124, -60), (-60, -150), (60, -150), (124, -60), (140, 120), (150, 270), (70, 250), (-70, 250), (-150, 270), (-140, 120)], hd)
    elif L["hs"] == "bob": blob(c, [(-130, -50), (-70, -156), (70, -156), (130, -50), (146, 80), (110, 122), (-110, 122), (-146, 80)], hc)
    elif L["hs"] == "mane": blob(c, [(-124, -70), (-50, -164), (60, -160), (126, -60), (138, 60), (166, 150), (100, 180), (-100, 180), (-166, 150), (-138, 60)], mix(hc, INK, 0.12))
    elif L["hs"] == "afro": [ell(c, 142 * math.cos(a), -54 + 132 * math.sin(a), 66, 66, mix(hc, WHITE, 0.03 * (i % 3))) for i, a in enumerate([math.radians(v) for v in range(-210, 35, 24)])]; ell(c, 0, -70, 150, 130, hc)
    elif L["hs"] == "topknot": ell(c, 0, -166, 42, 40, hc); rr(c, -22, -142, 44, 18, 8, (0.82, 0.10, 0.20))
    elif L["hs"] == "bun": ell(c, 0, -164, 62, 56, hc); [scurve(c, [(-40 + 20 * i, -204), (-36 + 18 * i, -160), (-24 + 12 * i, -128)], 5, hl) for i in range(5)]
    c.restore()
    if body:
        if arm2: c.save(); c.scale(-1, 1); armf(arm2, False); c.restore()
        W2 = 236 + (26 if q > 0.8 else 0); spath(c, [(-W2, 30), (-W2 + 4, -110), (-170, -204 + br), (-74, -236 + br), (74, -236 + br), (170, -204 + br), (W2 - 4, -110), (W2, 30)]); g = cairo.LinearGradient(-W2, 0, W2, 0); g.add_color_stop_rgb(0, *lt_); g.add_color_stop_rgb(0.45, *L["col"]); g.add_color_stop_rgb(1, *dk); c.set_source(g); c.fill()
        c.save(); spath(c, [(-W2, 30), (-W2 + 4, -110), (-170, -204 + br), (-74, -236 + br), (74, -236 + br), (170, -204 + br), (W2 - 4, -110), (W2, 30)]); c.clip()
        if L["fit"] == "pattern": R = rnd(4); [poly(c, [(X, Y - 26), (X + 26, Y), (X, Y + 26), (X - 26, Y)], [(0.12, 0.44, 0.30), (0.78, 0.14, 0.16), (0.10, 0.20, 0.44)][(i + j) % 3]) for i, X in enumerate(range(-240, 260, 62)) for j, Y in enumerate(range(-220, 40, 62))]
        if L["fit"] == "knit": [scurve(c, [(-260 + 40 * i + (10 if j % 2 else 0), Y), (-240 + 40 * i, Y - 14), (-220 + 40 * i, Y)], 8, (0.05, 0.25, 0.55) if j == 2 else mix(L["col"], INK, 0.12)) for i in range(14) for j, Y in enumerate(range(-190, 40, 36))]
        if L["fit"] == "pyjama": [line(c, [(X, -240), (X, 40)], 12, WHITE, 0.55) for X in range(-230, 250, 44)]
        c.restore()
        f = L["fit"]
        if f in ("suit", "uniform", "vest", "bomber"):
            poly(c, [(-62, -236 + br), (0, -60 + br), (62, -236 + br)], L["sh"])
            if L["tie"]: poly(c, [(-18, -226 + br), (18, -226 + br), (12, -196 + br), (26, -96 + br), (0, -64 + br), (-26, -96 + br), (-12, -196 + br)], L["tie"])
            [poly(c, [(sx * 60, -240 + br), (sx * 118, -220 + br), (sx * 96, -140 + br), (sx * 116, -128 + br), (0, -44 + br)], mix(dk, INK, 0.10) if sx > 0 else dk) for sx in (-1, 1)]; line(c, [(0, -44 + br), (0, 30)], 5, mix(dk, INK, 0.4)); [ell(c, 14, Y, 8, 8, GOLD if f == "uniform" else mix(dk, INK, 0.5)) for Y in (-26, 14)]
        if f == "mao": rr(c, -76, -256 + br, 152, 46, 20, dk); line(c, [(0, -214 + br), (0, 30)], 5, mix(dk, INK, 0.4)); [ell(c, 0, Y + br, 9, 9, GOLD) for Y in (-190, -130, -70, -10)]; [rr(c, sx * 118 - 44, -96, 88, 60, 10, dk) for sx in (-1, 1)]
        if f == "pyjama": [poly(c, [(sx * 40, -244 + br), (sx * 116, -214 + br), (sx * 60, -150 + br), (0, -180 + br)], WHITE) for sx in (-1, 1)]; [ell(c, 0, Y, 9, 9, WHITE) for Y in (-120, -60, 0)]
        if f in ("knit", "pattern"): rr(c, -84, -256 + br, 168, 44, 22, dk)
        if f == "uniform": [rr(c, sx * 176 - 50, -216 + br, 100, 26, 12, GOLD) for sx in (-1, 1)]; [line(c, [(sx * 176 - 40 + 13 * i, -190 + br), (sx * 176 - 40 + 13 * i, -170 + br)], 6, (0.86, 0.62, 0.16)) for sx in (-1, 1) for i in range(7)]
        ex = L["ex"]
        if ex == "medals": [rr(c, 84 + 34 * i, -112, 28, 22, 3, [(0.82, 0.12, 0.16), (0.16, 0.34, 0.70), (0.98, 0.76, 0.16)][i]) or star5(c, 98 + 34 * i, -72, 18, GOLD) for i in range(3)]
        if ex == "manymedals": [rr(c, sx * 130 - 44 + 30 * i, -150 + 46 * j, 24, 16, 3, [(0.82, 0.12, 0.16), (0.16, 0.34, 0.70), (0.98, 0.76, 0.16)][(i + j) % 3]) or ell(c, sx * 130 - 32 + 30 * i, -122 + 46 * j, 11, 11, GOLD) for sx in (-1, 1) for i in range(3) for j in range(4)]
        if ex == "sash": poly(c, [(-190, -206 + br), (-130, -226 + br), (190, 0), (190, 40), (120, 40)], (0.0, 0.14, 0.58)); poly(c, [(-172, -212 + br), (-148, -220 + br), (190, 14), (190, 34), (172, 40)], WHITE); poly(c, [(-150, -220 + br), (-130, -226 + br), (190, 0), (190, 16)], (0.90, 0.16, 0.22))
        if ex == "pin": star5(c, 120, -130, 16, GOLD)
        if ex == "pearls": [ell(c, 74 * math.sin(a), -222 + br + 26 * math.cos(a), 11, 11, WHITE) for a in [-1.3 + i * 0.37 for i in range(8)]]
        c.save(); c.translate(0, br); rr(c, -52, -300, 104, 78, 28, skd); c.restore()
    c.save(); c.translate(0, Hy); c.rotate(tilt)
    [ell(c, sx * (w + 2), 8, 22, 32, sk) or ell(c, sx * (w + 4), 8, 11, 18, skd) for sx in (-1, 1)]
    if L["ex"] in ("earring", "hoops", "earstar"): [(ell(c, sx * (w + 8), 50, 11, 11, GOLD) if L["ex"] == "earring" else star5(c, sx * (w + 8), 56, 18, GOLD) if L["ex"] == "earstar" else [c.new_path(), c.arc(sx * (w + 10), 66, 26, 0, TAU), c.set_line_width(7), c.set_source_rgb(*GOLD), c.stroke()]) for sx in (-1, 1)]
    _head(c, w, q, sk); c.save(); _head(c, w, q, None); c.clip(); ell(c, w * 0.92, 30, w * 0.62, 190, skd, 0.38); ell(c, -w * 0.40, -70, 60, 34, WHITE, 0.14)
    if L["beard"] in ("full", "fullwhite"): blob(c, [(-w - 20, 4), (-w * 0.72, 30), (-44, 34), (0, 44), (44, 34), (w * 0.72, 30), (w + 20, 4), (w + 30, 190), (-w - 30, 190)], hc)
    if L["beard"] == "stubble": ell(c, 0, 96, w * 0.80, 62, (0.30, 0.28, 0.30), 0.28)
    c.restore(); ang = {"angry": 1.0, "shout": 1.0, "smug": 0.35, "calm": 0.12, "worried": -0.9, "tired": -0.4, "shock": -0.5}[mood]; ey = -8; lk = (look[0] * 9, look[1] * 7)
    bl = 0.08 if (t + ph) % blinkr < 0.11 else 1.0; lid = {"tired": 0.52, "smug": 0.30, "angry": 0.24, "shout": 0.16}.get(mood, 0.06)
    for sx in (-1, 1):
        X = sx * 44; big_ = 1.18 if mood == "shock" else 1.0; ell(c, X, ey, 27 * big_, 25 * bl * big_, WHITE)
        if bl > 0.5:
            c.save(); c.new_path(); c.save(); c.translate(X, ey); c.scale(27 * big_, 25 * big_); c.arc(0, 0, 1, 0, TAU); c.restore(); c.clip(); ell(c, X + lk[0], ey + 2 + lk[1], 14, 15, (0.26, 0.17, 0.12)); ell(c, X + lk[0], ey + 2 + lk[1], 8, 9, INK); ell(c, X + lk[0] - 5, ey - 4 + lk[1], 4.5, 4.5, WHITE); rect(c, X - 40, ey - 40, 80, 15 + 50 * lid, skd); c.restore()
        line(c, [(X - 27, ey - 6 + 8 * lid), (X, ey - 25 * bl + 30 * lid), (X + 27, ey - 6 + 8 * lid)], 6, INK if L.get("lips") else mix(skd, INK, 0.5))
        line(c, [(X - sx * 30, ey - 40 + 17 * ang), (X + sx * 32, ey - 50 - 9 * ang)], L["br"], hd if L["hs"] != "bald" else (0.12, 0.10, 0.10))
    if mood in ("tired", "worried", "X"): [scurve(c, [(sx * 44 - 20, 24), (sx * 44, 31), (sx * 44 + 20, 24)], 4, skd) for sx in (-1, 1)]
    spath(c, [(-4, -4), (12, 20), (24, 44), (0, 54), (-22, 46), (-10, 22)]); c.set_source_rgb(*mix(sk, skd, 0.55)); c.fill(); ell(c, 2, 40, 18, 13, mix(sk, WHITE, 0.10))
    my = 82; op = max(talk * (0.35 + 0.65 * abs(wig(t, 13, ph))), 1.0 if mood == "shout" else 0.55 if mood == "shock" else 0)
    if op > 0.08: ell(c, 0, my, 38, 9 + 26 * op, (0.42, 0.08, 0.10)); c.save(); c.new_path(); c.rectangle(-40, my - 40, 80, 40 - 4 * op); c.clip(); ell(c, 0, my, 32, 5 + 24 * op, WHITE); c.restore(); (ell(c, 0, my + 14 * op, 20, 10 * op, (0.90, 0.40, 0.42)))
    else:
        cv = {"smug": 14, "calm": 5, "angry": -13, "worried": -11, "tired": -8}.get(mood, 0); scurve(c, [(-36, my - cv * 0.5), (0, my + cv * 0.6), (38, my - cv * (1.1 if mood == "smug" else 0.5))], 13 if L.get("lips") else 8, (0.74, 0.18, 0.24) if L.get("lips") else mix(skd, INK, 0.45))
    b_ = L["beard"]
    if b_ in ("full", "fullwhite"): blob(c, [(-58, 60), (0, 52), (58, 60), (66, 80), (0, 70), (-66, 80)], hl)
    if b_ == "stache": blob(c, [(-52, 62), (0, 54), (52, 62), (48, 78), (0, 70), (-48, 78)], hc)
    if b_ == "handle": blob(c, [(0, 56), (46, 62), (84, 46), (100, 20), (108, 44), (78, 80), (30, 82), (0, 72), (-30, 82), (-78, 80), (-108, 44), (-100, 20), (-84, 46), (-46, 62)], hd)
    if b_ == "goatee": blob(c, [(-34, 106), (0, 100), (34, 106), (26, 146), (0, 162), (-26, 146)], hc if L["hs"] != "bald" else (0.60, 0.60, 0.62))
    h = L["hs"]                                                                       # hair in front
    if h == "curls": [ell(c, X, Y, r, r, mix(hc, WHITE if i % 2 else INK, 0.10)) for i, (X, Y, r) in enumerate(((-86, -96, 42), (-44, -120, 46), (6, -128, 46), (54, -118, 46), (92, -90, 40), (-104, -56, 30), (106, -50, 28)))]
    elif h == "bob": blob(c, [(-118, 20), (-122, -80), (-60, -150), (60, -150), (122, -80), (118, 20), (100, -40), (80, -62), (0, -66), (-80, -62), (-100, -40)], hc); scurve(c, [(-70, -118), (-20, -134), (40, -128)], 10, (0.72, 0.72, 0.76)); [line(c, [(X, -120), (X + 3, -66)], 4, hl, 0.5) for X in (-50, -10, 34, 66)]
    elif h == "brush": blob(c, [(-w - 4, -30), (-w - 2, -120), (-70, -172), (0, -160), (70, -176), (w + 2, -120), (w + 4, -30), (w - 14, -72), (50, -98), (-50, -98), (-w + 14, -72)], hc); [line(c, [(X, -100), (X * 1.08, -158)], 6, hl, 0.7) for X in (-70, -35, 0, 35, 70)]
    elif h == "topknot": blob(c, [(-104, -10), (-108, -90), (-50, -146), (50, -146), (108, -90), (104, -10), (92, -64), (40, -96), (-40, -96), (-92, -64)], hc)
    elif h == "long": blob(c, [(-112, 40), (-122, -70), (-40, -150), (60, -148), (120, -70), (112, 40), (98, -36), (50, -90), (10, -106), (-40, -74), (-96, -30)], hc); scurve(c, [(-30, -132), (-80, -90), (-106, -20)], 7, hl, 0.7)
    elif h == "short": blob(c, [(-w - 2, 0), (-w, -86), (-50, -142), (50, -142), (w, -86), (w + 2, 0), (w - 14, -56), (40, -94), (-40, -94), (-w + 14, -56)], hc)
    elif h == "wavy": blob(c, [(-w - 6, -10), (-w - 14, -90), (-70, -160), (-10, -152), (50, -170), (w + 12, -104), (w + 6, -14), (w - 10, -60), (60, -84), (20, -108), (-30, -82), (-70, -96), (-w + 8, -52)], hc); scurve(c, [(-60, -136), (-10, -124), (50, -146)], 7, hl, 0.7)
    elif h == "bun": blob(c, [(-102, -10), (-108, -90), (-50, -144), (50, -144), (108, -90), (102, -10), (88, -66), (0, -98), (-88, -66)], hc); [scurve(c, [(X * 1.0, -80 - 20 * (1 - abs(X) / 90)), (X * 0.6, -128)], 5, hl, 0.8) for X in (-80, -48, -16, 16, 48, 80)]
    elif h == "mane": blob(c, [(-110, 30), (-122, -80), (-60, -158), (30, -160), (118, -90), (112, 30), (96, -40), (70, -96), (0, -74), (-60, -100), (-96, -40)], hc); [scurve(c, [(20 * i, -146), (50 * i, -110), (58 * i, -60)], 6, WHITE, 0.6) for i in (-1.6, 1.6)]
    elif h == "spiky": blob(c, [(-w + 2, -20), (-w - 10, -110), (-96, -120), (-84, -172), (-48, -138), (-30, -192), (4, -146), (34, -192), (52, -138), (92, -168), (96, -116), (w + 10, -106), (w - 2, -20), (w - 14, -66), (40, -92), (-40, -92), (-w + 14, -66)], hc)
    elif h == "braid": blob(c, [(-102, -6), (-108, -80), (-50, -136), (50, -136), (108, -80), (102, -6), (84, -58), (10, -98), (-84, -58)], hc); [ell(c, 118 * math.cos(a), -58 + 92 * math.sin(a), 27, 21, mix(hc, WHITE if i % 2 else (0.7, 0.5, 0.2), 0.20)) for i, a in enumerate([math.radians(v) for v in range(-168, -10, 17)])]
    elif h == "flattop": blob(c, [(-w - 2, -14), (-w - 10, -120), (-w - 4, -226), (-60, -240), (60, -240), (w + 4, -226), (w + 10, -120), (w + 2, -14), (w - 16, -70), (0, -92), (-w + 16, -70)], hc); [line(c, [(X, -120), (X * 1.04, -222)], 4, hl, 0.6) for X in (-70, -35, 0, 35, 70)]
    elif h == "afro": blob(c, [(-104, -30), (-90, -110), (0, -140), (90, -110), (104, -30), (70, -74), (0, -92), (-70, -74)], hc)
    elif h == "messy": blob(c, [(-w - 2, -4), (-w - 16, -96), (-90, -150), (-54, -136), (-30, -176), (4, -146), (44, -172), (62, -138), (100, -140), (w + 10, -84), (w, 0), (w - 12, -60), (60, -78), (36, -104), (0, -76), (-40, -100), (-w + 12, -56)], hc)
    if L["gl"]:
        for sx in (-1, 1):
            if L["gl"] == "round": c.new_path(); c.arc(sx * 46, ey, 37, 0, TAU)
            else: c.new_path(); c.rectangle(sx * 47 - 39, ey - 30, 78, 60)
            c.set_source_rgba(0.75, 0.90, 1.0, 0.16); c.fill_preserve(); c.set_line_width(8); c.set_source_rgb(*((0.14, 0.14, 0.18) if L["gl"] == "square" else (0.86, 0.68, 0.24))); c.stroke()
        line(c, [(-10, ey - 6), (10, ey - 6)], 8, (0.14, 0.14, 0.18) if L["gl"] == "square" else (0.86, 0.68, 0.24))
    if L.get("hat") == "peak": blob(c, [(-150, -112), (-164, -176), (-90, -214), (0, -224), (90, -214), (164, -176), (150, -112)], L["col"]); rr(c, -114, -126, 228, 40, 10, (0.72, 0.12, 0.12)); blob(c, [(-112, -92), (0, -98), (112, -92), (84, -62), (0, -54), (-84, -62)], (0.12, 0.12, 0.14)); star5(c, 0, -152, 28, GOLD)
    if L.get("hat") == "navy": blob(c, [(-130, -104), (-146, -158), (-80, -190), (0, -198), (80, -190), (146, -158), (130, -104)], WHITE); rr(c, -106, -120, 212, 36, 10, (0.10, 0.14, 0.28)); blob(c, [(-104, -90), (0, -96), (104, -90), (78, -62), (0, -54), (-78, -62)], (0.10, 0.10, 0.14)); star5(c, 0, -146, 20, GOLD)
    if L.get("hat") == "beanie": blob(c, [(-118, -72), (-112, -140), (-50, -190), (50, -190), (112, -140), (118, -72)], (0.05, 0.25, 0.55)); rr(c, -124, -98, 248, 46, 20, WHITE); ell(c, 0, -204, 32, 30, WHITE); [line(c, [(X, -170), (X, -104)], 7, (0.12, 0.36, 0.70)) for X in (-60, -20, 20, 60)]
    if L["fit"] == "pyjama": c.save(); c.rotate(0.10); blob(c, [(-112, -84), (-80, -160), (10, -200), (120, -210), (210, -120), (196, -96), (120, -140), (112, -84)], L["col"]); rr(c, -120, -104, 240, 38, 18, WHITE); ell(c, 206, -98, 26, 26, WHITE); c.restore()
    c.restore()
    if arm and body: armf(arm, True)
    c.restore()
# ------------------------------------------------------------------ soldiers and family
CAMO = {"US": (0.66, 0.60, 0.44), "CN": (0.36, 0.48, 0.40), "RU": (0.38, 0.44, 0.28), "TW": (0.30, 0.46, 0.30), "JP": (0.40, 0.50, 0.32), "KR": (0.46, 0.50, 0.36), "KP": (0.58, 0.52, 0.32), "GB": (0.46, 0.46, 0.28), "CA": (0.32, 0.48, 0.28), "DE": (0.36, 0.42, 0.32), "FR": (0.48, 0.50, 0.34), "FI": (0.90, 0.93, 0.96), "KW": (0.78, 0.70, 0.52), "UA": (0.44, 0.50, 0.32), "IN": (0.44, 0.52, 0.30), "BK": (0.14, 0.16, 0.20), "PL": (0.42, 0.46, 0.30), "EE": (0.40, 0.44, 0.32), "NATO": (0.40, 0.46, 0.34)}
def rifle(c, x, y, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -70, -12, 118, 22, 6, (0.16, 0.17, 0.20)); rect(c, 46, -7, 84, 10, (0.20, 0.21, 0.24)); poly(c, [(-70, -10), (-112, -6), (-112, 26), (-66, 12)], (0.22, 0.20, 0.18)); poly(c, [(-8, 8), (14, 8), (4, 48), (-16, 44)], (0.16, 0.17, 0.20)); c.restore()
def soldier(c, k, x, y, s, t, face=1, gun=None, helmet=True, fl=True, **kw):
    """nation k; gun = angle of a rifle across the chest"""
    J = CAMO.get(k, CAMO["US"]); kw.setdefault("phase", (x * 0.013) % 6)
    hf = (lambda q, hx, hy: rifle(q, hx - 6, hy - 6, gun)) if gun is not None else kw.pop("holdF", None)
    guy(c, x, y, s, t, face=face, cap=False, scarf=False, jacket=J, hair=(0.24, 0.18, 0.14), pants=mix(J, INK, 0.25), holdF=hf, **kw)
    lean = kw.get("lean", 0.0); hx, hy = headxy(x, y, s, face)
    if lean: ph_ = y - 150 * s; dx, dy = 6 * s, -270 * s; hx, hy = x + face * (dx * math.cos(lean) - dy * math.sin(lean)), ph_ + dx * math.sin(lean) + dy * math.cos(lean)
    hy += 80 * s * kw.get("sit", 0.0) - abs(math.sin(t * 6.5 + kw["phase"])) * 10 * kw.get("walk", 0) * s + math.sin(t * 2.2 + kw["phase"]) * 3 * s
    c.save(); at(c, hx, hy, s, lean * face); c.scale(face, 1); hc = mix(J, INK, 0.12)
    if helmet: c.new_path(); c.arc(0, -8, 84, math.pi * 0.98, TAU * 1.01); c.close_path(); c.set_source_rgb(*hc); c.fill(); rr(c, -92, -26, 186, 24, 12, mix(hc, INK, 0.25)); ell(c, -26, -58, 26, 14, mix(hc, WHITE, 0.25), 0.8); [ell(c, X, Y, 15, 10, mix(hc, INK, 0.3), 0.6) for X, Y in ((20, -66), (50, -40), (-56, -40))]; line(c, [(-62, -8), (-46, 58), (-10, 72)], 6, mix(hc, INK, 0.4))
    c.restore()
    if fl and k in ("US", "CN", "RU", "TW", "JP", "KR", "KP", "GB", "CA", "DE", "FR", "FI", "KW", "UA", "IN"): flag(c, k, x - 12 * s * face, y - 260 * s, 50 * s, t, 0)
def headat(x, y, s, t, face=1, lean=0.0, sit=0.0, walk=0.0, phase=0.0, **_):
    """middle of the head of a guy() in any pose"""
    hip = -150 + 80 * sit - abs(math.sin(t * 6.5 + phase)) * 10 * walk; by = 3 * math.sin(t * 2.2 + phase); q = -270 + by; return x + face * s * (6 * math.cos(lean) - q * math.sin(lean)), y + s * (hip + 6 * math.sin(lean) + q * math.cos(lean))
def hatat(c, kind, x, y, s, t, face=1, **kw): hx, hy = headat(x, y, s, t, face, **kw); c.save(); c.translate(hx, hy); c.scale(face, 1); c.rotate(kw.get("lean", 0.0)); hatfor(c, kind, 0, 0, s); c.restore()
def grandma(c, x, y, s, t, face=1, **kw): kw.setdefault("phase", 2.1); guy(c, x, y, s * 0.92, t, face=face, cap=False, scarf=False, jacket=(0.66, 0.36, 0.58), hair=(0.86, 0.87, 0.90), pants=(0.40, 0.30, 0.44), **kw); hatat(c, "bun", x, y, s * 0.92, t, face, **{k: kw[k] for k in ("lean", "sit", "walk", "phase") if k in kw})
def brother(c, x, y, s, t, face=1, **kw): kw.setdefault("phase", 4.0); guy(c, x, y, s * 0.98, t, face=face, cap=False, scarf=False, jacket=(0.24, 0.62, 0.46), hair=(0.30, 0.19, 0.13), pants=(0.24, 0.26, 0.36), **kw)
def kid(c, x, y, s, t, face=1, **kw): kw.setdefault("phase", 5.0); guy(c, x, y, s * 0.66, t, face=face, cap=False, scarf=False, jacket=(0.98, 0.74, 0.20), hair=(0.42, 0.24, 0.14), pants=(0.30, 0.42, 0.66), **kw); hatat(c, "bow", x, y, s * 0.66, t, face, **{k: kw[k] for k in ("lean", "sit", "walk", "phase") if k in kw})
_G = guy.__globals__
def skinned(col, fn, *a, **k):
    """run a figure with another skin colour"""
    old = _G["SKIN"]; _G["SKIN"] = col
    try: return fn(*a, **k)
    finally: _G["SKIN"] = old
def beard(c, x, y, s, t, face=1, L=70, col=(0.90, 0.91, 0.94), **kw):
    hx, hy = headat(x, y, s, t, face, **kw); c.save(); at(c, hx, hy, s); c.scale(face, 1); c.rotate(kw.get("lean", 0.0)); blob(c, [(-34, 34), (16, 46), (64, 32), (66, 56), (40, 60 + L), (6, 66 + L), (-28, 56 + L * 0.7)], col); scurve(c, [(0, 42), (20, 36), (42, 42)], 9, WHITE); c.restore()
def red(c, x, y, s, t, face=1, **kw): return guy(c, x, y, s, t, face=face, **kw)
