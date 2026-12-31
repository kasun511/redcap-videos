import sys,cv2,numpy as np
n=int(sys.argv[2]); R=[]
for f in sys.argv[3:]: im=cv2.resize(cv2.imread(f),(2000//n,2000//n*16//9),interpolation=cv2.INTER_AREA); cv2.putText(im,f.split('/')[-1][:-4],(5,18),0,.5,(0,255,255),1); R.append(im)
while len(R)%n: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]))
