# covers.py : three covers with different hooks
import sys; import film; from film import *; import sc1, sc2; from sc1 import *; from sc2 import *
src = open("/home/claude/kb/tbm/covers.py").read(); exec(src[src.index("def words("):src.index("def eyes(")])
def A(t=.5):
    S = Scene(); road(S, 0, 0, pal=lambda x, s: x < -14 or s < 0); car(S, T(0, 0, 0), 0, gl=0, driver=PH("scared", 0, (.35, -.12), ), goat=.7, bob=0); held(S, 1, RY(PI / 2 + .5), 1.0); M = T(-9.5, 0, 8.6) @ RY(PI - 1.25) @ g3S(1.62); e, m = tower(S, M, t, look=(.02, -.18), tilt=.16, iris="irisr", lid=.24, brow=.28); beam(S, tuple(m), (.9, 3.0, -.1), .14, 1.0, "irc2")
    return draw(S, (16.5, 7.8, .8), (-.5, 6.6, 2.9), fov=47, sh=20, sc=(0, 3, 2))
def Bc(t=.8):
    S = Scene(); room(S, 0); M = T(0, 9.2, -3.5); monitor(S, "banana", t, M, box_=(.55, .42, .85, 1.05, 1.0), bm="trkr"); k = 1.42; Wd.R.draw(S, M=T(.0, -.9, 2.0) @ RY(-.12) @ g3S(k), t=t, mood="wow", look=(-.15, -.05), hands=[(.85, 1.9, .4), (-.80, 2.75, .75)]); p = Wd.R.hp[1]; S.add(L["banana"], T(p[0], p[1] + .5, p[2] + .1) @ RZ(1.2) @ g3S(2.0), obj=6951)
    return draw(S, (0, 6.6, 19.5), (0, 6.2, 0), fov=39, **RM)
def Cc(t=.6):
    S = Scene(); road(S, 0, 0, pal=MIN); y = 10.4; M = T(-.2, y, 0) @ RZ(.07) @ RY(.15); car(S, M, 0, roll=0, gl=0, goat=.6, bob=0); hk = pt(M, (0, 7.0, 0)); [S.add(L["sling"], M @ T(x, .62, 0), obj=2800) for x in (-1.6, 1.6)]; [S.add(dyn("rp%d%d" % (x > 0, z > 0), sweep([tuple(pt(M, (x, .7, z * 2.0))), tuple(hk)], .07, 8).mt("orange")), obj=2801) for x in (-1.6, 1.6) for z in (-1, 1)]; S.add(L["hook"], T(hk[0] - .3, hk[1] + .9, hk[2]) @ g3S(1.1), obj=2802); rcs(S, .3, 0, 6.0, -.05, 1.3, t=t, mood="scared", look=(-.05, -.25), hands=[(1.0, 3.9, .3), (-1.0, 3.9, .3)], sweat=1)
    return draw(S, (1.6, 7.6, 28), (0, 8.7, 0), fov=40, sh=20, sc=(0, 4, 2))
CV = ((A, "cover_A", ("THIS DUBAI TOWER", "SEES YOUR PHONE", "THROUGH DARK GLASS"), dict(s2=150)), (Bc, "cover_B", ("CAN A BANANA", "FOOL IT?", "DUBAI ROAD CAMERAS"), dict(acc=(1.0, .86, .2), chip=(.10, .38, .80), s2=190)), (Cc, "cover_C", ("ONE RED LIGHT", "30 DAYS", "WITHOUT YOUR CAR"), dict(acc=(1.0, .35, .28), chip=(.12, .12, .16), s2=205)))
if __name__ == "__main__":
    k = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0; boot(int(1080 * k), int(1920 * k), 2); r = []
    for f, n, l, q in CV:
        im = shade_mid(f().copy()); im = words(im, *l, **q); brand(im, k, True, True)
        if k == 1: cv2.imwrite(n + ".jpg", im[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
        r.append(cv2.resize(im, (720, 1280), interpolation=cv2.INTER_AREA))
    cv2.imwrite("st/cov.jpg", np.hstack(r)[:, :, ::-1])
