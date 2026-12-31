# test pictures on the graphics card: reads gt.txt lines "name frame,frame scale", writes t/<name>_<frame>.png, then waits for more
import subprocess, sys, os, time
D = os.path.dirname(os.path.abspath(__file__)); B = sys.argv[1]; os.makedirs(D + "/t", exist_ok=True); done = 0
W = D + "/gtw.py"
while True:
    L = [l.strip() for l in open(D + "/gt.txt") if l.strip()]
    if len(L) > done:
        l = L[done].split()
        if l[0] == "END": break
        r = subprocess.run([B, "-b", f"{D}/{l[0]}.blend", "-P", W, "--", l[1], l[2] if len(l) > 2 else "50", D + "/t/" + l[0]], stdout=open(D + "/gtl.log", "w"), stderr=subprocess.STDOUT, creationflags=0x08000000); done += 1; open(D + "/gtd.txt", "a").write(f"{done} {L[done-1]} {r.returncode}\n")
    else: time.sleep(2)
