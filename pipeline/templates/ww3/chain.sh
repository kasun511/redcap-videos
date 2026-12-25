#!/bin/bash
cd /home/claude/kb/ww3
while pgrep -f "rend.py V 2$" > /dev/null; do sleep 2; done
python3 rend.py V 2 5 6 13 >> /tmp/rV.log 2>&1
python3 rend.py W 2 > /tmp/rW.log 2>&1
