"""ear.py : an independent listener (YAMNet, 521 kinds of sound).  tags(x, sr) -> what it hears"""
import csv, numpy as np, os
from ai_edge_litert.interpreter import Interpreter
from scipy.signal import resample_poly
D = os.path.dirname(os.path.abspath(__file__)) + "/"; NM = [r["display_name"] for r in csv.DictReader(open(D + "yamnet_class_map.csv"))]
I = Interpreter(D + "yamnet.tflite", num_threads=1); I.allocate_tensors(); IN = I.get_input_details()[0]; OUT = I.get_output_details()
def scores(x, sr=48000, hop=.24):
    y = resample_poly(np.asarray(x, float), 16000, sr) if sr != 16000 else np.asarray(x, float); N = 15600
    if len(y) < N: y = np.pad(y, (0, N - len(y)))
    R = []
    for i in range(0, max(1, len(y) - N + 1), int(hop * 16000)): I.set_tensor(IN["index"], y[i:i + N].astype("f4").reshape(IN["shape"])); I.invoke(); R.append(I.get_tensor(OUT[0]["index"]).reshape(-1, 521).mean(0).copy())
    return np.array(R)
def tags(x, sr=48000, n=5, how="max"): s = scores(x, sr); s = s.max(0) if how == "max" else s.mean(0); return [(NM[i], round(float(s[i]), 2)) for i in np.argsort(-s)[:n]]
