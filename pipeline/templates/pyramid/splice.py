import json, numpy as np, soundfile as sf
sr=48000; R=lambda f:(lambda a:(a[0] if a[1]==sr else 1/0))(sf.read(f)); n=R('n1.wav'); al=R('py2.wav'); r=R('py3.wav'); d=R('py4.wav'); A=json.load(open('n1.json'))
rm=lambda x: np.sqrt(np.mean(x[np.abs(x)>.02]**2)); g=rm(n)
def cutp(x,a,b,k=1.0,f=.02):
    s=x[int(max(0,a)*sr):int(b*sr)].copy(); q=int(f*sr); s[:q]*=np.linspace(0,1,q); s[-q:]*=np.linspace(1,0,q); return s*g/rm(s)*k
def mixat(y,s,t): i=int(t*sr); y[i:i+len(s)]+=s
D=len(n)/sr; L=np.zeros(int((D+6)*sr)); h=cutp(n,0,1.05)/g*rm(n[:int(1.05*sr)]); mixat(L,n[:int(1.0*sr)],0)
B=[[w,t] for w,t in A[:4]]; t=1.10
me=cutp(al,0,.56,1.05); mixat(L,me,t); B.append(['Me!',t+.02]); t+=.60
for x,a,b,o,k in ((r,0,.62,0,.72),(d,0,.64,.025,.72),(d,1.31,1.95,.06,.42),(r,2.08,2.64,.05,.42)): mixat(L,cutp(x,a,b,k),t+o)
B.append(['Us!',t+.02]); t+=.86
i0=[i for i,(w,q) in enumerate(A) if w.lower()=='one'][0]; s0=2.27; sh=t-s0; m=n[int(s0*sr):].copy(); m[:480]*=np.linspace(0,1,480); mixat(L,m,t)
B+=[[w,q+sh] for w,q in A[i0:]]; end=277.36/2+sh; t=end+.55
mixat(L,cutp(al,5.17,5.92,1.0),t); B.append(['Hello?',t+.03]); t+=.95
mixat(L,cutp(al,6.42,7.85,1.0),t); T0=[6.46,6.60,6.74,6.88,7.02,7.36,7.60]; B+=[[w,t+q-6.42] for w,q in zip('Do you have a job for me?'.split(),T0)]; t+=1.5
sf.write('n2.wav',L[:int(t*sr)],sr,subtype='PCM_16'); json.dump(B,open('n2.json','w')); print(B[:8],B[-10:],t)
