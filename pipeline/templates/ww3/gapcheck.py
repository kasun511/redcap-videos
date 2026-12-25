import os; os.environ.setdefault("FMT","V")
import cues, mix, numpy as np, soundfile as sf, pyloudnorm as pl
from mix import *
vo=sf.read(B+"vo.wav")[0]; x=fxtrack(cues.Q); vo=np.pad(vo,(0,len(x)-len(vo))); M=pl.Meter(SR); vo=vo*10**((-16.0-M.integrated_loudness(vo))/20); x2,rep=level(x,vo); x2=np.tanh(x2/0.7)*0.7
db=lambda a:20*np.log10(np.sqrt(np.mean(a**2))+1e-9); m=sf.read(B+"music.wav")[0].mean(1); m=np.pad(m,(0,max(0,len(x)-len(m))))[:len(x)]
r=[]
for e in TL["lines"]:
    a,b=int(e["t0"]*SR),int(e["t1"]*SR); r.append((e["i"],round(db(vo[a:b])-db(x2[a:b]),1),round(db(vo[a:b])-db(m[a:b]),1)))
g=[q[1] for q in r if q[1]<60]; print("effects under voice: min",min(g),"median",np.median(g),"max",max(g)); print("closest lines",sorted(r,key=lambda q:q[1])[:6]); print("music under voice (before ducking): min",min(q[2] for q in r),"median",np.median([q[2] for q in r]))
# longest stretch without any effect and loudest gap moments
pk=[(round(i*0.25,2),round(float(np.abs(x2[int(i*0.25*SR):int((i+1)*0.25*SR)]).max()),2)) for i in range(int(len(x2)/SR/0.25))]; print("loudest effect moments",sorted(pk,key=lambda q:-q[1])[:12])
