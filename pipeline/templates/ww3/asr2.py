"""asr2.py in.wav out.json : word times. Cuts at the quietest point, no overlap, so no doubled words at window edges."""
import sherpa_onnx, librosa, numpy as np, json, sys
M="/home/claude/models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/"
rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M+"encoder.int8.onnx",decoder=M+"decoder.int8.onnx",joiner=M+"joiner.int8.onnx",tokens=M+"tokens.txt",model_type="nemo_transducer",num_threads=2)
def words(y,t0=0):
    st=rec.create_stream(); st.accept_waveform(16000,y); rec.decode_stream(st); r=st.result; out=[]; w=None
    for tok,t in zip(r.tokens,r.timestamps):
        if tok.startswith(" ") or w is None:
            if w: out.append(w)
            w=[tok.strip(),round(t+t0,3)]
        else: w[0]+=tok
    if w: out.append(w)
    return out
def run(path):
    y,_=librosa.load(path,sr=16000); e=np.sqrt(np.convolve(y*y,np.ones(4800)/4800,"same")); out=[]; a=0
    while a<len(y):
        b=min(len(y),a+26*16000)
        if b<len(y): lo=a+15*16000; b=lo+int(np.argmin(e[lo:b]))
        out+=words(y[a:b],a/16000); a=b
    return out
if __name__=="__main__": json.dump(run(sys.argv[1]),open(sys.argv[2],"w"))
