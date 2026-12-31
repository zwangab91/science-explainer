"All folders are found from where this file lies, so the package works in any place."
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def p(*a): return os.path.join(ROOT,*a)
for d in ('plates','models','work/vo','work/seg'): os.makedirs(p(d),exist_ok=True)
