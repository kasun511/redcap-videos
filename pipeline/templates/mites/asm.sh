cat b[0-9]*.py > body.py; echo 'FN = {n: globals()["s_" + n] for n, _ in SC if "s_" + n in globals()}; FLASH = set()' >> body.py; cat tail.py >> body.py; bash mk.sh
