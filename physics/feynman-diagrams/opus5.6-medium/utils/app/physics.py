import numpy as np
pi=np.pi
A={1:.5,2:-0.328478965579193,3:1.181241456587,4:-1.9122457649,5:5.891}   # Schwinger; Petermann/Sommerfield; Laporta-Remiddi; Laporta; Volkov 2024
A5b=6.675
small=dict(mu4=5.19738676e-7,tau4=1.83790e-9,mu6=-7.37394164e-6,tau6=-6.5830e-8,mu8=9.161970703e-4,tau8=7.42924e-6)
had=1.693e-12;weak=0.03053e-12
for nm,ai in(('Rb20',137.035999206),('Cs18',137.035999046)):
    x=1/ai/pi;s=1.;print(nm,'0 %.15f'%s)
    for n in range(1,6): t=A[n]*x**n;s+=t;print(n,'%.3e  sum %.15f'%(t,s))
    md=(small['mu4']+small['tau4'])*x**2+(small['mu6']+small['tau6'])*x**3+(small['mu8']+small['tau8'])*x**4
    print('heavier leptons %.3e'%md,'total %.15f'%(s+md+had+weak),'with A5=6.675: %.15f'%(s+md+had+weak+(A5b-A[5])*x**5))
print('measured      1.00115965218059(13)')
print('court: 12672 A5 sheets m2',12672*.148*.21,'FIBA',28*15,'NBA',28.65*15.24)
