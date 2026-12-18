"""Rebuild head.py = generic helpers + goldprops.py + bignum. mk.sh runs this FIRST.
   head.py is GENERATED: editing it directly is lost on the next build (10 Dec lesson)."""
import pathlib
ref = pathlib.Path('/home/claude/kb/bugs/head.py').read_text()
generic = ref[:ref.index('\n# ================================================================== A WORLD WITH NO BUGS')]
generic = generic.replace('B = "/home/claude/kb/bugs/"', 'B = "/home/claude/kb/gold/"')
generic = generic.replace('"""EVERYONE JUMPS AT ONCE - knowledge reel.',
                          '"""YOU CAN TURN LEAD INTO GOLD - knowledge reel.')
bignum = ref[ref.index('def bignum('):]
props = pathlib.Path('goldprops.py').read_text()
pathlib.Path('head.py').write_text(generic + "\n" + props + "\n\n" + bignum)
print("head.py rebuilt from goldprops.py")
