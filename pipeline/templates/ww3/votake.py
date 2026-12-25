"""votake.py t1 : transcribe one take and print every difference from its script lines"""
import sys, json, re, difflib, subprocess
B="/home/claude/kb/ww3/"; k=sys.argv[1]
subprocess.run(["ffmpeg","-v","error","-y","-i",B+k+".wav","-ac","1","-ar","16000",f"/tmp/{k}_16.wav"],check=True)
subprocess.run(["python3","/home/claude/kb/ww3/asr2.py",f"/tmp/{k}_16.wav",B+k+"_asr.json"],check=True,stdout=subprocess.DEVNULL)
L=json.load(open(B+"take_lines.json"))[k]; A=json.load(open(B+k+"_asr.json")); n=lambda w: re.sub(r"[^a-z0-9']","",w.lower()); S=[n(w) for l in L for w in l.split()]; H=[n(x[0]) for x in A]
print(k,len(S),"script words",len(H),"heard, ends",round(A[-1][1],2))
for o,i,j,a,b in difflib.SequenceMatcher(None,S,H,autojunk=False).get_opcodes():
    if o!="equal": print("  ",o,S[max(0,i-2):j+2],"->",H[a:b],"at",round(A[min(a,len(A)-1)][1],2))
