# labels + captions on finished pictures: python3 lv.py out.jpg t1 t2 ...
import sys, glob, cv2, numpy as np; from lab import *
R=[]
for q in sys.argv[2:]:
    t=float(q); f=round(t*60); m=next(k for k,a,b in SH if a<=t<b); F=[p for n in (m,m+"2") for p in sorted(glob.glob(f"v2/{n}_*.mp4")) if int(p[-9:-4])<=f]; F=[p for p in F if f-int(p[-9:-4])<60]
    v=cv2.VideoCapture(F[-1]); v.set(1,f-int(F[-1][-9:-4])); ok,im=v.read(); assert ok,(q,m)
    im=cv2.cvtColor(cv2.resize(im,(1080,1920),interpolation=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB).copy(); r=cv2.resize(dress(im,f/60),(330,587),interpolation=cv2.INTER_AREA).copy(); cv2.putText(r,f"{m} {q}",(4,580),0,.5,(255,255,0),1); R.append(r)
while len(R)%6: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],cv2.cvtColor(np.vstack([np.hstack(R[i:i+6]) for i in range(0,len(R),6)]),cv2.COLOR_RGB2BGR))
