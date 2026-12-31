import math
def run(a0,q0,q1,nf,n=20000):
    b0=(33-2*nf)/(12*math.pi);b1=(153-19*nf)/(24*math.pi**2);b2=(2857-5033*nf/9+325*nf*nf/27)/(128*math.pi**3)
    L=math.log(q1*q1/(q0*q0))/n;a=a0
    f=lambda a:-(b0*a*a+b1*a**3+b2*a**4)
    for _ in range(n):
        k1=f(a);k2=f(a+L*k1/2);a+=L*k2
    return a
for aZ in(.1166,.118):print(aZ,'7.4 GeV',round(run(aZ,91.19,7.4,5),4),'1600 GeV',round(run(aZ,91.19,1600.5,5),4))
for s in(.445,.467,.482):print('sqrt sigma',s,'GeV/fm',s*s/.1973,'tonnes',s*s/.1973*1.602e-10/1e-15/9.80665/1000)
