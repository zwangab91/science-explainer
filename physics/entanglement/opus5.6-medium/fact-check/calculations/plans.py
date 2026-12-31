# All 16 fixed plans of the game: how many of the four lamp combinations does each win?
from itertools import product
from collections import Counter
print(Counter(sum((a[s]^b[t])==(s&t) for s in(0,1) for t in(0,1)) for a in product((0,1),repeat=2) for b in product((0,1),repeat=2)))
