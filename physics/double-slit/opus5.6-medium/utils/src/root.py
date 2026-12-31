# Every script works from the unpacked folder, wherever it is.
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for d in ('cache','vo','seg'): os.makedirs(d,exist_ok=True)
