import json, re, difflib, cv2, numpy as np, sys
F="/mnt/user-data/outputs/RedCapExplains_What_If_The_Asteroid_Missed.mp4"
L=json.load(open('/home/claude/kb/dino/nar_lines.json')); a=json.load(open('/tmp/fin.json'))
s=" ".join(L)
for x,y in [("thirteen percent","13%"),("Seven hundred thousand","700,000"),("a hundred times","100 times"),("nineteen eighty two","1982"),("eleven thousand","11,000")]: s=s.replace(x,y)
n=lambda w: re.sub(r"[^a-z0-9%]","",w.lower()); A=[n(w) for w in s.split() if n(w)]; H=[(n(w),t) for w,t in a if n(w)]; D=[]
i=0
while i<len(H):
    w,t=H[i]
    if D and D[-1][0]==w and t-D[-1][1]<0.5: i+=1; continue
    if len(D)>=2 and i+1<len(H) and D[-2][0]==w and D[-1][0]==H[i+1][0] and t-D[-2][1]<0.6: i+=2; continue
    D.append((w,t)); i+=1
B=[w for w,_ in D]; sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
print("audio: script",len(A),"heard",len(B),"similarity",round(sm.ratio(),4),[ (o,A[i1:i2],B[j1:j2]) for o,i1,i2,j1,j2 in sm.get_opcodes() if o!='equal'],
      "repeats",[len(g)-len(set(g)) for g in ([tuple(B[i:i+k]) for i in range(len(B)-k+1)] for k in (4,6,8))])
sys.argv=["x","none"]; exec(open("scenes.py").read().split('if __name__ == "__main__":')[0])
cap=cv2.VideoCapture(F); fps=cap.get(5); N=int(cap.get(7)); dur=N/fps
def fr(t): cap.set(cv2.CAP_PROP_POS_FRAMES,min(N-1,int(t*fps))); return cap.read()[1]
def ink(im): a=im[380:1700]; m=((cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)>70)|(cv2.cvtColor(a,cv2.COLOR_BGR2HSV)[:,:,1]>90)).astype(np.uint8); return cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)).mean()*100
v=[ink(fr(t)) for t in np.arange(0.2,dur,2.0)]; print("frame fill mean %.1f worst %.1f"%(np.mean(v),min(v)))
ims=[]
for t in [0.1,1.4,2.7,3.3,6.0,8.6,9.2,13.0,14.4,18.0,22.0,24.0,28.8,33.6,38.9,41.2,44.0,46.6,49.6,50.4,51.0,51.6,53.6,55.6,58.0,59.5]:
    x=cv2.resize(fr(min(t,dur-0.05)),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(x,f"{t:.1f}",(5,526),0,0.5,(0,0,0),3); cv2.putText(x,f"{t:.1f}",(5,526),0,0.5,(255,255,255),1); ims.append(x)
cv2.imwrite("/tmp/final.jpg",np.vstack([np.hstack(ims[i:i+9]+[np.zeros_like(ims[0])]*(9-len(ims[i:i+9]))) for i in (0,9,18)]),[1,87])
