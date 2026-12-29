# covers.py : covers with different hooks
import sys; import film; from film import *; import sc1, sc2; from sc1 import *; from sc2 import *
src = open("/home/claude/kb/tbm/covers.py").read(); exec(src[src.index("def words("):src.index("def eyes(")])
def A(t=.5):  # both point at themselves
    S = Scene(); desert(S, 0); giza(S, 0, -165, 1.12, more=False); al(S, -1.72, 1.0, t, .26, 1.42, mood="joy", hands=[(.06, 1.42, .74), (-1.0, 2.5, .4)], look=(0, .0), blink=False); fk(S, Wd.E[0], 1.72, .9, -.26, 1.22, t=t, mood="joy", blink=False, hands=[(1.25, 3.5, .3), (-.06, 2.45, .74)], look=(0, .0)); ufo(S, T(3.1, 8.75, -10) @ RZ(-.14) @ RX(.16) @ g3S(.40), t)
    return draw(S, (0, 4.4, 16.0), (0, 5.95, 0), fov=46, **{**DAY, "sh": 20, "sc": (0, 3, 0), "fog": (260, 900)})
def Bc(t=.9):
    S = Scene(); cut(S, 0, void=1.0); p = Wd.PT["void"]; S.add(L["q"], T(p[0] - 1, p[1] + 13, 4) @ g3S(5.6), obj=640); return draw(S, (0, 26, 118), (-2, 20, 0), fov=46, **CUTB)
CV = ((A, "cover_A", ("WHO BUILT", "THE PYRAMIDS?", "ME!  NO, US!"), dict(s1=150, s2=170, s3=92, y0=300, rot=-1.3)), (Bc, "cover_B", ("A HIDDEN SPACE", "30 METRES LONG", "INSIDE THE PYRAMID"), dict(s2=150, y0=905)))
if __name__ == "__main__":
    k = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0; boot(int(1080 * k), int(1920 * k), 2); r = []
    for f, n, l, q in CV:
        im = f().copy(); im = words(im, *l, **q); brand(im, k, True, True)
        if k == 1: cv2.imwrite(n + ".jpg", im[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
        r.append(cv2.resize(im, (720, 1280), interpolation=cv2.INTER_AREA))
    cv2.imwrite("st/cov.jpg", np.hstack(r)[:, :, ::-1])
