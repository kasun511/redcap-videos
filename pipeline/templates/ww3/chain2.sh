#!/bin/bash
cd /home/claude/kb/ww3
while pgrep -f "rend.py W 2$" > /dev/null; do sleep 1; done
python3 rend.py W 2 2 14 16 20 26 27 30 > /tmp/rW2.log 2>&1
