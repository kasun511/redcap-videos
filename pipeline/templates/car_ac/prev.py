import glob, cv2, numpy as np, sys, re; import lab
F={}
for d in ('t_a2','t_b2','t_c1'):
    for f in glob.glob(d+'/*.jpg'): F[f.split('/')[-1][:-4]]=f
ks=sorted(F,key=lambda k:int(k[-5:])); R=[]
for k in ks:
    im=cv2.cvtColor(cv2.resize(cv2.imread(F[k]),(1080,1920)),cv2.COLOR_BGR2RGB); im=lab.dress(im,int(k[-5:])/60); R.append(cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA))
n=9; 
for p in range(0,len(R),27):
    Q=R[p:p+27]; Q+=[np.zeros_like(R[0])]*((-len(Q))%n); cv2.imwrite(f'/tmp/pv{p//27}.jpg',cv2.cvtColor(np.vstack([np.hstack(Q[i:i+n]) for i in range(0,len(Q),n)]),cv2.COLOR_RGB2BGR))
print(len(R))
