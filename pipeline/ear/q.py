import sys, csv, numpy as np
D = "/home/claude/kb/ear/"; NM = [r["display_name"] for r in csv.DictReader(open(D + "yamnet_class_map.csv"))]; z = np.load(D + "lib.npz"); N, S, L = z["N"], z["S"].astype("f4"), z["D"]
BAD = [NM.index(q) for q in ("Beep, bleep", "Telephone", "Ringtone", "Alarm", "Synthesizer", "Sine wave", "Video game music" if "Video game music" in NM else "Beep, bleep", "Electronic music", "Music", "Chirp tone", "Musical instrument")]
def q(c, n=10):
    i = NM.index(c); o = np.argsort(-S[:, i])[:n]; print(f"== {c}: " + " | ".join(f"{N[j]} {S[j, i]:.2f} ({L[j]:.1f}s{', TONE %.1f' % S[j, BAD].max() if S[j, BAD].max() > .3 else ''})" for j in o))
if __name__ == "__main__":
    for c in sys.argv[1:]: q(c)
