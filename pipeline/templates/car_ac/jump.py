import librosa,numpy as np,sys
# how hard does the sound change from one beat to the next (tone colour + level)
for f in sys.argv[1:]:
    y,sr=librosa.load(f,sr=22050,duration=106); B=np.arange(0,194)*60/110; C=librosa.power_to_db(librosa.feature.melspectrogram(y=y,sr=sr,hop_length=256,n_mels=40)+1e-6); h=sr/256
    V=np.array([C[:,int(b*h):max(int(b*h)+1,int((b+60/110)*h))].mean(1) for b in B]); W=np.array([V[i:i+2].mean(0) for i in range(len(V)-1)]); D=np.abs(W[2:]-W[:-2]).mean(1); print(f,'mean',D.mean().round(2),'p90',np.percentile(D,90).round(2),'worst beats',[(int(i+2),round(float(D[i]),1)) for i in np.argsort(-D)[:10]])
