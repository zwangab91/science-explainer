import numpy as np
LN2=np.log(2);T=5700.;Y=365.25*86400
print('1/yr chance',T/LN2,1/(1-np.exp(-LN2/T)),'range',5670/LN2,5730/LN2)
RG=np.random.default_rng(15);DY=RG.exponential(T/LN2,1024)
for y in(1248,4098,5700,6286,9136,11400,11986,14836,17100):
    n=(DY>y).sum();ex=1024*2**(-y/T);print(y,n,round(ex,1),'sigma',round((n-ex)/np.sqrt(ex*(1-ex/1024)),2))
print('survive 20000 y',2**(-20000/T),'10000 y',2**(-10000/T))
print('35000:',2**(35000/T),35000/T)
A=6.02214076e23
print('C14/g from 226 Bq/kg:',.226*T/LN2*Y,' from 1.176e-12 ratio',1.176e-12*A/12.011)
N=6e10;print('spread',1/np.sqrt(N))
for n in(71,7200,4.9e6,6e10):print(n,100/np.sqrt(n))
NU=A/238.0508;lam=LN2/(4.468e9*Y);print('U',NU,NU*lam,'cube mm',10*(1/19.05)**(1/3))
print('T from 2.5e21/12000, /12400',2.5e21*LN2/12000/Y/1e9,2.53e21*LN2/12400/Y/1e9)
for y in(1.9,4.54):print(y,2**(-y/4.468))
# tree
import json
print('yr/s crowd',T/6)
A0=10.65*2**(1372/5720)
print('A0',A0)
for ag,v,er,nm in[(1372,10.99,.15,'fir'),(2149,9.5,.45,'ptol'),(2624,9.18,.18,'tay'),(2928,8.68,.17,'red'),(3792,7.97,.30,'ses'),(4600,7.04,.20,'zos')]:
    p=A0*2**(-ag/5720);print(nm,round(p,2),'dev/sig',round((v-p)/er,2))
