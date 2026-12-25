"""Rebuild head.py = generic helpers + dinoprops.py + oilprops.py + bignum. mk.sh runs this FIRST.
   head.py is GENERATED: editing it directly is lost on the next build."""
import pathlib
ref = pathlib.Path('/home/claude/kb/bugs/head.py').read_text()
generic = ref[:ref.index('\n# ================================================================== A WORLD WITH NO BUGS')]
generic = generic.replace('B = "/home/claude/kb/bugs/"', 'B = "/home/claude/kb/kola/"')
generic = generic.replace('"""EVERYONE JUMPS AT ONCE - knowledge reel.', '"""WHERE OIL AND GAS COME FROM - knowledge reel.')
assert "/kb/kola/" in generic
bignum = ref[ref.index('def bignum('):]
props = pathlib.Path('dinoprops.py').read_text() + "\n\n" + pathlib.Path('oilprops.py').read_text() + "\n\n" + pathlib.Path('/home/claude/kb/mites/newprops.py').read_text() + "\n\n" + pathlib.Path('/home/claude/kb/kitextra.py').read_text() + "\n\n" + pathlib.Path('/home/claude/kb/diamond/newprops.py').read_text() + "\n\n" + pathlib.Path('newprops.py').read_text()
pathlib.Path('head.py').write_text(generic + "\n" + props + "\n\n" + bignum)
print("head.py rebuilt from dinoprops.py")
