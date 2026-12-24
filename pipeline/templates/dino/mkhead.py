"""Rebuild head.py = generic helpers + dinoprops.py + bignum. mk.sh runs this FIRST.
   head.py is GENERATED: editing it directly is lost on the next build."""
import pathlib
ref = pathlib.Path('/home/claude/kb/bugs/head.py').read_text()
generic = ref[:ref.index('\n# ================================================================== A WORLD WITH NO BUGS')]
generic = generic.replace('B = "/home/claude/kb/bugs/"', 'B = "/home/claude/kb/dino/"')
generic = generic.replace('"""EVERYONE JUMPS AT ONCE - knowledge reel.', '"""WHAT IF THE ROCK HAD MISSED - knowledge reel.')
assert "/kb/dino/" in generic
bignum = ref[ref.index('def bignum('):]
props = pathlib.Path('dinoprops.py').read_text()
pathlib.Path('head.py').write_text(generic + "\n" + props + "\n\n" + bignum)
print("head.py rebuilt from dinoprops.py")
