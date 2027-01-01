import cv2,glob,numpy as np,collections
from multiprocessing import Pool
def one(f):
    v=cv2.VideoCapture(f);n=int(f[-9:-4]);R=[]
    while 1:
        ok,im=v.read()
        if not ok:break
        im=cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA).astype(int);b,g,r=im[...,0],im[...,1],im[...,2]
        m=((b>195)&(g>165)&(r>140)&(b-r>25)&(b-r<80)).astype('u1');m=cv2.erode(m,np.ones((5,5)))
        k,l,s,c=cv2.connectedComponentsWithStats(m)
        for i in range(1,k):
            x,y,w,h,a=s[i]
            if a>420 and a>.6*w*h: R.append((n,int(max(w,h)*2)))
        n+=1
    return f.split('/')[1].split('_')[0],R
D=collections.defaultdict(dict)
for nm,R in Pool().map(one,sorted(glob.glob('v2/*.mp4'))):
    for n,w in R: D[nm][n]=max(w,D[nm].get(n,0))
for k,d in D.items(): print(k,len(d),min(d),max(d),sorted(d.items(),key=lambda q:-q[1])[:8])
