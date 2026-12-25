import json, numpy as np, soundfile as sf
B="/home/claude/kb/diamond/"; v,sr=sf.read(B+"vo_nar.wav"); v=v if v.ndim==1 else v.mean(1); s,s2=sf.read(B+"sfx.wav"); s=s.mean(1); assert sr==s2 or True
if sr!=s2:
    import numpy as _n; v=np.interp(np.arange(int(len(v)*s2/sr))/s2, np.arange(len(v))/sr, v); sr=s2
TL=json.load(open(B+"timeline.json"))["lines"]; db=lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9); bad=0
for i,e in enumerate(TL):
    a,b=int(e["t0"]*sr),int(e["t1"]*sr); V=db(v[a:b]*1.5); S=db(s[a:b]*1.15); w=int(.4*sr); pk=max(db(s[k:k+w]*1.15) for k in range(a,b-w,w//2)); t=(a+w*0)/sr
    kk=max(range(a,b-w,w//2),key=lambda k: db(s[k:k+w])); bad+= V-S<12; print(i,"voice %.1f sfx %.1f gap %.1f | loudest 0.4s gap %.1f at %.2f"%(V,S,V-S,V-pk,kk/sr),"<<" if V-S<12 else "")
print("lines under 12 dB:",bad)
