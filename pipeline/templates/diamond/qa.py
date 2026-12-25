import json, re, difflib, cv2, numpy as np, sys
F="/mnt/user-data/outputs/RedCapExplains_Diamonds_Do_Not_Come_From_Coal.mp4"
L=json.load(open('/home/claude/kb/diamond/nar_lines.json')); a=json.load(open('/tmp/fin.json'))
s=" ".join(L)
for x,y in [('more than three billion', 'more than 3 billion'), ('a hundred and fifty', '150'), ('forty five', '45'), ('Twenty two million', '22 million')]: s=s.replace(x,y)
n=lambda w: {"kilometers":"kilometres","tons":"tonnes","ton":"tonne"}.get(re.sub(r"[^a-z0-9%]","",w.lower()),re.sub(r"[^a-z0-9%]","",w.lower())); A=[n(w) for w in s.split() if n(w)]; H=[(n(w),t) for w,t in a if n(w)]; D=[]
i=0
while i<len(H):
    w,t=H[i]
    if w not in ['very'] and D and D[-1][0]==w and t-D[-1][1]<0.5: i+=1; continue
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
CUTS=[s/1.08 for _,s in SC]+[dur]; TS=[]
for k in range(len(CUTS)-1):
    d_=CUTS[k+1]-CUTS[k]; n_=max(2,int(round(d_/1.0))); TS+=[CUTS[k]+0.10+(d_-0.20)*j/(n_-1) for j in range(n_)]
import math as _m
for pg in range(_m.ceil(len(TS)/24)):
    ims=[]
    for t in TS[pg*24:pg*24+24]:
        x=cv2.resize(fr(min(t,dur-0.05)),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(x,f"{t:.2f}",(5,526),0,0.5,(0,0,0),3); cv2.putText(x,f"{t:.2f}",(5,526),0,0.5,(255,255,255),1); ims.append(x)
    ims+=[np.zeros_like(ims[0])]*(-len(ims)%8); cv2.imwrite(f"/tmp/final{pg}.jpg",np.vstack([np.hstack(ims[i:i+8]) for i in range(0,len(ims),8)]),[1,87])
print("strip pages",_m.ceil(len(TS)/24),"frames",len(TS),"dur",round(dur,2))
