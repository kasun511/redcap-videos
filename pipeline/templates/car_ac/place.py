import json,numpy as np,soundfile as sf
x,sr=sf.read('n1.wav'); A=json.load(open('n1.json')); DUR=106.364; h=int(.005*sr); e=20*np.log10(np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)])+1e-7); pk=np.percentile(e,95)
# start in the recording -> time in the film
P=[(.08,.12),(2.32,3.6),(5.28,6.75),(6.48,7.78),(7.28,8.58),(8.16,9.5),(9.04,10.88),(9.68,11.62),(12.0,13.9),(13.28,15.2),(15.5,17.45),(16.22,18.2),(17.98,20.3),(21.42,23.82),(24.86,27.5),(27.02,30.45),(30.14,35.0),(33.34,38.36),(35.34,40.42),(37.42,42.5),(40.94,46.5),(46.22,51.95),(52.14,57.95),(54.22,60.6),(55.82,62.28),(57.18,63.6),(58.30,64.85),(59.6,66.0),(61.52,67.76),(65.04,71.55),(66.16,72.9),(68.56,75.45),(70.56,78.0),(74.0,83.0),(76.87,86.35),(79.03,91.6),(81.43,94.5),(83.35,96.65),(85.43,98.72),(86.39,99.8),(87.11,100.75),(88.23,101.85),(89.59,102.97)]
def onset(t):   # the real start of the sound near a word time, and the middle of the pause before it
    i=int((t+.12)/.005); j=i
    lo=max(0,int((t-.35)/.005)); w=e[lo:i+10]; m=lo+int(np.argmin(np.convolve(w,np.ones(5)/5,'same'))); k=m
    while k<len(e) and e[k]<pk-26: k+=1
    return m*.005,k*.005
O=[onset(a) for a,_ in P]; y=np.zeros(int(DUR*sr)); W=[]; last=0
for n,((a,t),(c,o)) in enumerate(zip(P,O)):
    end=O[n+1][0] if n+1<len(P) else len(x)/sr; s=x[int(c*sr):int(end*sr)].copy(); f=int(.008*sr); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); st=t-(o-c); i=int(st*sr); 
    if i<0: s=s[-i:]; i=0
    v=np.where(np.abs(s)>10**((pk-30)/20))[0]; stop=i/sr+v[-1]/sr; gap=i/sr+(o-c)-last; print(f"{t:6.2f}-{stop:6.2f} gap {gap:5.2f}",' '.join(w for w,q in A if a-.01<=q<(P[n+1][0]-.01 if n+1<len(P) else 999)),'  <<<< OVERLAP' if gap<.06 else ''); last=stop
    s=s[:max(0,len(y)-i)]; y[i:i+len(s)]+=s; W+=[(w,round(q-c+i/sr,2)) for w,q in A if a-.01<=q<(P[n+1][0]-.01 if n+1<len(P) else 999)]
sf.write('vo.wav',y,sr); json.dump(W,open('vo_words.json','w'))
