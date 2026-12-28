# sheet.py out per half k1,k2,...  frac1,frac2,... : frames of scenes at fractions of their length, with words
import sys; from film import *
boot(360, 640, 2); ks = sys.argv[2].split(","); fr = [float(x) for x in sys.argv[3].split(",")]; per = int(sys.argv[4]); R = []
for k in ks:
    a = sc1.SC0[k]; L_ = slen(k)
    for u in fr: t = a + L_ * u; im, fx, _ = raw(t); im = post(im, fx, t).copy(); capt(im, t, 1 / 3); brand(im, 1 / 3); cv2.putText(im, f"{k} {t - a:.2f}/{L_:.2f}", (6, 16), 0, .45, (0, 0, 0), 3); cv2.putText(im, f"{k} {t - a:.2f}/{L_:.2f}", (6, 16), 0, .45, (255, 255, 0), 1); R.append(im)
while len(R) % per: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(R[i:i + per]) for i in range(0, len(R), per)])[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
