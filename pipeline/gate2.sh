#!/bin/bash
# gate2.sh <reel> <Output_Name> : every check of Gate 2 on the finished file
r=$1; F=/mnt/user-data/outputs/$2.mp4; cd /home/claude/kb/$r
ffmpeg -v error -y -i $F -ac 1 -ar 16000 /tmp/fin16.wav && python3 /home/claude/cruise/asr.py /tmp/fin16.wav /tmp/fin.json > /dev/null
python3 qa.py
python3 - <<PY
import re, json
t=open("cap.ass").read(); rows=[l.split(",",9)[9] for l in t.splitlines() if l.startswith("Dialogue")]
cards=[]
for x in rows:
    s=re.sub(r"\{[^}]*\}","",x).strip()
    if not cards or cards[-1]!=s: cards.append(s)
L=json.load(open("nar_lines.json")); n=lambda w: re.sub(r"[^a-z0-9%']","",w.lower()); import difflib
A=[n(w) for l in L for w in l.split()]; B=[n(w) for c in cards for w in c.split()]
print("captions:",len(cards),"cards;",[(o,A[i:j],B[k:l]) for o,i,j,k,l in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes() if o!="equal"])
print("same word on two cards in a row:",[ (a,b) for a,b in zip(cards,cards[1:]) if n(a.split()[-1])==n(b.split()[0])])
PY
ffmpeg -hide_banner -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:|LRA:"
ffmpeg -v error -i $F -f null - && echo "decodes clean"; ffprobe -v error -show_entries format=duration,size -of csv $F
