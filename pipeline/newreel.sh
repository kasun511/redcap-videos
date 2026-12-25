#!/bin/bash
# newreel.sh <id> : start a reel folder from the oil template, all paths renamed
set -e; r=$1; mkdir -p $r; cd $r
for f in assemble.py guy.py mkhead.py tail.py rp.sh mk.sh strip.py qa.py sfxcheck.py post.py dinoprops.py oilprops.py; do sed "s#/kb/oil#/kb/$r#g" ../oil/$f > $f; done
sed -i "s#pathlib.Path('oilprops.py').read_text()#pathlib.Path('oilprops.py').read_text() + \"\\\\n\\\\n\" + pathlib.Path('newprops.py').read_text()#" mkhead.py; touch newprops.py
cat > asm.sh <<'EOT'
cat b[0-9]*.py > body.py; echo 'FN = {n: globals()["s_" + n] for n, _ in SC if "s_" + n in globals()}; FLASH = set()' >> body.py; cat tail.py >> body.py; bash mk.sh
EOT
grep -n "kb/" *.py *.sh | cut -c1-120 | sort -u -t: -k1,1
