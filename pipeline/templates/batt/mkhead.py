"""Rebuild head.py = generic helpers + battprops.py + bignum. Run before mk.sh."""
import pathlib
ref = pathlib.Path('/home/claude/kb/bugs/head.py').read_text()
generic = ref[:ref.index('\n# ================================================================== A WORLD WITH NO BUGS')]
generic = generic.replace('B = "/home/claude/kb/bugs/"', 'B = "/home/claude/kb/batt/"')
generic = generic.replace('"""EVERYONE JUMPS AT ONCE - knowledge reel.',
                          '"""YOUR PHONE BATTERY IS EATING ITSELF - knowledge reel.')
bignum = ref[ref.index('def bignum('):]
props = pathlib.Path('battprops.py').read_text()
pathlib.Path('head.py').write_text(generic + "\n" + props + "\n\n" + bignum)
print("head.py rebuilt")
