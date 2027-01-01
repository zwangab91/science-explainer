"""Every number shown in the film, worked out from the ballots."""
from itertools import permutations, product, combinations
from fractions import Fraction
import random
def maj(prof,x,y):
    a=sum(n for r,n in prof if (x in r) and (y not in r or r.index(x)<r.index(y)))
    b=sum(n for r,n in prof if (y in r) and (x not in r or r.index(y)<r.index(x)))
    return a,b
print("== three friends"); F=[("PST",1),("STP",1),("TPS",1)]
for x,y in ("PS","ST","TP"): print(x,y,maj(F,x,y))
for a,b,c in ("PST","STP","TPS"):
    w=a if maj(F,a,b)[0]>maj(F,a,b)[1] else b; z=w if maj(F,w,c)[0]>maj(F,w,c)[1] else c
    print(f"agenda {a} v {b}, then {c}: first {w}, dinner {z}")
print("== 55 ballots, 5 rules  A pizza B burger C sushi D taco E noodles")
B=[("ADECB",18),("BEDCA",12),("CBEDA",10),("DCEBA",9),("EBDCA",4),("ECDBA",2)]
def tops(prof,alive):
    t=dict.fromkeys(alive,0)
    for r,n in prof: t[next(c for c in r if c in alive)]+=n
    return t
t=tops(B,"ABCDE"); print("plurality",t)
two=sorted(t,key=t.get)[-2:]; print("runoff",tops(B,two))
al=list("ABCDE")
while len(al)>1:
    t=tops(B,al); print("knock-out round",t); al.remove(min(t,key=t.get))
print("knock-out winner",al)
print("points 5-4-3-2-1",{c:sum(n*(5-r.index(c)) for r,n in B) for c in "ABCDE"})
print("duels of E",{c:maj(B,"E",c) for c in "ABCD"})
print("== Minneapolis Ward 2, 2021 (McCune & McCune, arXiv 2111.09846, table 2)")
M=[("GA",801),("GW",1177),("G",822),("AG",908),("AW",756),("A",1572),("WG",1299),("WA",1088),("W",492)]
print("ballots",sum(n for _,n in M))
for x,y in ("WA","AG","GW"): a,b=maj(M,x,y); print(x,y,a,b,"margin",a-b)
print("final certified result after the recount of these two finalists (City of Minneapolis): W 4055, A 4042, margin",4055-4042)
print("== Oakland School Director District 4, 2022 (McCune, arXiv 2303.05985), head to head")
O=[("Hutchinson","Resnick",12421,12165),("Resnick","Manigo",12352,11753),("Manigo","Hutchinson",11370,11322)]
for x,y,a,b in O: print(x,"over",y,a,b,"margin",a-b)
print("loop:",all(a>b for *_,a,b in O))
print("== how often do 3 random voters loop?")
P=list(permutations("PST")); k=0
def loop(p): 
    s=[maj(p,*d)[0]>maj(p,*d)[1] for d in ("PS","ST","TP")]; return all(s) or not any(s)
print(Fraction(sum(loop([(q,1) for q in c]) for c in product(P,repeat=3)),216))
print("== Arrow: drop one demand, keep the other three (3 voters, 3 dishes, all 216 ballot sets)")
A="PST"; prs=[(x,y) for x in A for y in A if x!=y]
def pref(r,x,y): return r.index(x)<r.index(y)
def test(f):
    res={}
    prof=list(product(P,repeat=3)); R={p:f(p) for p in prof}   # R[p][(x,y)] = 1 if group puts x above y
    res["no loops"]=all(not(all(R[p][d] for d in (("P","S"),("S","T"),("T","P"))) or all(R[p][d] for d in (("S","P"),("T","S"),("P","T")))) for p in prof)
    res["all agree"]=all(R[p][(x,y)] for p in prof for x,y in prs if all(pref(r,x,y) for r in p))
    d={}; ok=True
    for p in prof:
        for x,y in prs:
            k=(x,y,tuple(pref(r,x,y) for r in p)); ok&=d.setdefault(k,(R[p][(x,y)],R[p][(y,x)]))==(R[p][(x,y)],R[p][(y,x)])
    res["just the two"]=ok
    res["no dictator"]=not any(all(R[p][(x,y)] for p in prof for x,y in prs if pref(p[i],x,y)) for i in range(3))
    return res
mj=lambda p:{(x,y):sum(pref(r,x,y) for r in p)>=2 for x,y in prs}
bd=lambda p:{(x,y):sum(r.index(x) for r in p)<sum(r.index(y) for r in p) for x,y in prs}
dc=lambda p:{(x,y):pref(p[0],x,y) for x,y in prs}
fx=lambda p:{(x,y):A.index(x)<A.index(y) for x,y in prs}
for n,f in (("head to head",mj),("points",bd),("one person decides",dc),("fixed answer",fx)): print(n,test(f))
