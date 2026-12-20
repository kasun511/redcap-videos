"""Rebuild head.py = generic helpers + ndeprops.py + bignum. mk.sh runs this FIRST.
   head.py is GENERATED: editing it directly is lost on the next build."""
import pathlib
ref = pathlib.Path('/home/claude/kb/bugs/head.py').read_text()
generic = ref[:ref.index('\n# ================================================================== A WORLD WITH NO BUGS')]
generic = generic.replace('B = "/home/claude/kb/bugs/"', 'B = "/home/claude/kb/nde/"')
generic = generic.replace('"""EVERYONE JUMPS AT ONCE - knowledge reel.',
                          '"""THEY TESTED THE AFTERLIFE - knowledge reel.')
bignum = ref[ref.index('def bignum('):]
props = pathlib.Path('ndeprops.py').read_text()
pathlib.Path('head.py').write_text(generic + "\n" + props + "\n\n" + bignum)
print("head.py rebuilt from ndeprops.py")
