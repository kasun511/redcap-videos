import sys, json, subprocess; sys.path.insert(0,"/home/claude/kb/ww3"); import asr2, re
k=sys.argv[1]; src=open("/home/claude/kb/ww3/assemble.py").read(); SPEED=1.06; FX=eval(re.search(r"FX = (f\".*\")",src).group(1))
subprocess.run(["ffmpeg","-v","error","-y","-i",f"/home/claude/kb/ww3/{k}.wav","-af",FX,"-ac","1",f"/tmp/{k}_c.wav"],check=True)
A=asr2.run(f"/tmp/{k}_c.wav"); print([(w,round(t,2)) for w,t in A]); json.dump(A,open(f"/tmp/{k}_c.json","w"))
