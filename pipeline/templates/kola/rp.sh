for k in "$@"; do a=$((k*12)); b=$((a+12)); [ $k = 7 ] && b=94.4; python3 scenes.py render $a $b part$k.mp4; done
