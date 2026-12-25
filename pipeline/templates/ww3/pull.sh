#!/bin/bash
# pull.sh t4 : newest browser result holding that tag -> ww3/t4.wav, then word check
k=$1; n=$(python3 - "$k" <<'PY'
import glob,os,re,sys
k=sys.argv[1]
for f in sorted(glob.glob("/tmp/claude-tool-results/**/*javascript_tool*.txt",recursive=True),key=os.path.getmtime,reverse=True):
    s=open(f).read(); m=re.search(r"OPUS:"+k+r":0\|([A-Za-z0-9+/=]+)\|END",s)
    if m: print(len(m.group(1))); break
PY
)
cd /home/claude/kb && python3 opus_pull.py ww3/$k.wav $n $k && python3 ww3/votake.py $k
