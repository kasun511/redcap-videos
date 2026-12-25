#!/bin/bash
# rp.sh <reel> <part length s> k k k : render numbered parts; the last one runs to the end of the timeline
cd /home/claude/kb/$1; L=$2; shift 2; T=$(python3 -c "import json;print(json.load(open('timeline.json'))['total']+0.4)")
for k in "$@"; do a=$((k*L)); b=$((a+L)); python3 - <<PY
import subprocess
T=$T; a,b=$a,min($b,T)
if a<T:
    if T-b<0.2: b=T
    subprocess.run(["python3","scenes.py","render",str(a),str(b),"part$k.mp4"],check=True)
PY
done
