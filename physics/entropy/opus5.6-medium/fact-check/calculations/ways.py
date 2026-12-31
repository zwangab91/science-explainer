# REWRITTEN: number of ways to have k of 100 atoms on the left, the numbers printed beside the box
from math import comb
for k in (43,48,50,52,55,58,62,90,99,100): print(k,f'{comb(100,k):,}')
