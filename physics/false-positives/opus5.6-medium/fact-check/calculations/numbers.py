# Recalculate every number in "False Positives" with exact fractions, plus a seeded random crowd.
from fractions import Fraction as Fr
import math,random
def post(p,se,fpr):return p*se/(p*se+(1-p)*fpr)
f=lambda x:f'{float(x):.5f}'
p=Fr(1,1000);se=Fr(99,100);fa=Fr(1,100)
print('of 10,000: sick',10000*p,' found',float(10000*p*se),' false alarms',float(10000*(1-p)*fa),' all positives',float(10000*(p*se+(1-p)*fa)))
a=post(p,se,fa);print('chance after one positive',f(a),'= 1 in',round(float(1/a),2),'; film picture 10/110 =',f(Fr(10,110)),'; times higher',round(float(a/p),1))
n=p*(1-se)/(p*(1-se)+(1-p)*(1-fa));print('after a negative: 1 in',round(float(1/n)))
b=post(a,se,fa);print('after a second, independent positive',f(b),'; film picture 10/11 =',f(Fr(10,11)))
for r in (0,.1,.25,.5):print(f'   if {r:.0%} of the false alarms are repeated by the second test: {float(a)*.99/(float(a)*.99+(1-float(a))*(r+(1-r)*.01)):.3f}')
c=post(Fr(1,10),se,fa);print('1 in 10 sick:',f(c),' per 10,000: found',float(1000*se),'false alarms',float(9000*fa))
print('1978 puzzle, test never misses:',f(post(p,1,Fr(5,100))),'; test finds 95%:',f(post(p,Fr(95,100),Fr(5,100))),'; finds 50%:',f(post(p,Fr(1,2),Fr(5,100))))
o=lambda x:math.log10(x/(1-x));print('steps on the line (powers of ten in odds):',round(o(float(a))-o(.001),4),round(o(float(b))-o(float(a)),4),' log10(99) =',round(math.log10(99),4))
# mammograms: Lehman 2017, 1,682,504 screens
N=1682504;back=.116;cdr=5.1;fn=.8
print('mammograms per 1,000: called back',1000*back,' cancers found',cdr,' false alarms',round(1000*back-cdr,1),' share cancer %.1f%% = 1 in %.0f'%(cdr/back/10,1000*back/cdr))
print('   cancers in all per 1,000',round(cdr+fn,1),' found %.1f%%'%(100*cdr/(cdr+fn)),' cleared but cancer within a year: 1 in %.0f'%((1000-1000*back)/fn),'; before the test 1 in %.0f'%(1000/(cdr+fn)),'; a call back multiplies the chance by %.1f'%((cdr/back/1000)/((cdr+fn)/1000)))
random.seed(7);T=300;s=[]
for _ in range(T):
    k=sum(random.random()<.001 for _ in range(10000));t=sum(random.random()<.99 for _ in range(k));q=sum(random.random()<.01 for _ in range(10000-k));s.append((k,t,q))
m=[sum(x[i] for x in s)/T for i in range(3)];pos=sorted(x[1]+x[2] for x in s)
print('300 random crowds of 10,000: mean sick %.1f, found %.1f, false alarms %.1f; positives in 95%% of crowds %d to %d; share sick %.4f'%(*m,pos[7],pos[-8],sum(x[1] for x in s)/sum(pos)))
