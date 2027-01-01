"""Checks every number shown in the film. Run from src/: python3 ../verify.py"""
import numpy as np,json,scipy.stats as st
from math import comb
print('10 rows: ways to middle',comb(10,5),'edge',comb(10,10),'middle three',sum(comb(10,k) for k in(4,5,6)),'total',2**10)
def dist(F,n):
    p=np.bincount(F).astype(float)/len(F);r=np.ones(1)
    for _ in range(n):r=np.convolve(r,p)
    return r
S=[1,2,3,4,5,6];C=[1,1,1,2,6,6]
print('two dice: 7 in',round(dist(S,2)[7]*36),'ways, 12 in',round(dist(S,2)[12]*36));print('ten dice: 60 in',round(dist(S,10)[60]*6**10),'way, 35 in',round(dist(S,10)[35]*6**10))
for nm,F in(('fair',S),('crooked',C)):
    for n in(1,3,10,50,200):
        r=dist(F,n);x=np.arange(len(r));m=(x*r).sum();s=np.sqrt(((x-m)**2*r).sum());print(nm,n,'largest gap between exact and bell cumulative',round(float(abs(np.cumsum(r)-st.norm.cdf((x+.5-m)/s)).max()),4),'skew',round(float((((x-m)/s)**3*r).sum()),3))
p=sum(comb(100,k) for k in range(40,61))/2**100;print('100 tosses, 40..60 heads:',round(p,4));print('1e6 tosses, 49.9..50.1%:',round(float(st.binom.cdf(501000,10**6,.5)-st.binom.cdf(498999,10**6,.5)),4))
q=18/38;print('casino, 1e6 $1 bets on red, 38 pockets: takes',round(1e6*(1-2*q)),'sd',round(np.sqrt(1e6*4*q*(1-q))))
print('stack in km for $945bn, $905bn at 1 cm = $215,900:',945e9/215900/1e5,905e9/215900/1e5)
h=np.load('cache/women.npz');print('women 20+ measured',len(h['h']),'weighted mean',np.average(h['h'],weights=h['w']),'skew',st.skew(h['h']))
v=np.array([int(l.split(',')[3]) for l in open('../data/morley.csv').read().split('\n')[1:101]]);print('Michelson',len(v),v.mean()+299000,v.std(ddof=1),'Shapiro p',st.shapiro(v).pvalue)
print('chance that at least one of 12 doubles five times running',1-(1-1/32)**12)
for s in(11,12,13,14):
    a=np.memmap(f'cache/g{s}.bin','f4','r');k=len(a)//9000;x=np.array(a[(k-1)*9000:k*9000]).reshape(3000,3)[:,0];i=abs(x)<42;print('pour',s,'balls',len(x),'mean',x.mean().round(2),'sd',x.std().round(2),'mm; skew',st.skew(x).round(3),'excess kurtosis',st.kurtosis(x).round(3),'KS distance to bell',st.kstest(x.astype(float),st.norm(float(x.mean()),float(x.std())).cdf).statistic.round(4))
