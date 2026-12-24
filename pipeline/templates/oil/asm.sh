cat b1.py b2.py b3.py > body.py; echo 'FN = {n: globals()["s_" + n] for n, _ in SC}; FLASH = {"tree"}' >> body.py; cat tail.py >> body.py; bash mk.sh
