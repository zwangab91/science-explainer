# The 617-digit number behind the padlock: the product of two 1,024-bit (probable) primes, drawn with seed 5.
import random
def pr(n):
    r=random.Random(5)
    while 1:
        p=r.getrandbits(n)|1|(3<<(n-2))
        if all(pow(a,p-1,p)==1 for a in(2,3,5,7)):yield p
g=pr(1024);p=next(g);q=next(g);N=p*q;print(N.bit_length(),len(str(N)));open('web/n2048.txt','w').write(str(N))
