# rays from static observer at ro to a point (r,alpha); redshift for a rain faller. M=1
import numpy as np,math
def trace(b,ro,inward,alpha,n=4000):
    h=alpha/n;u=1/ro;q=1/b**2-u*u+2*u**3;v=math.sqrt(max(q,0))*(1 if inward else -1);U=[u]
    for i in range(n):
        um=u+.5*h*v;vm=v+.5*h*(-u+3*u*u);u+=h*vm;v+=h*(-um+3*um*um);U.append(u)
        if u<=0 or u>2:break
    return np.array(U),v
def connect(r,ro,alpha,n=2500):
    # direct image: bisection on b (rays initially inward); u(alpha) falls as b grows
    lo,hi=1e-3,ro/math.sqrt(1-2/ro)*(1-1e-9)
    for _ in range(60):
        b=.5*(lo+hi);U,v=trace(b,ro,True,alpha,n);u=U[-1] if len(U)==n+1 else (9 if U[-1]>1 else -9)
        if u>1/r:lo=b
        else:hi=b
    U,v=trace(b,ro,True,alpha,n);psi=math.asin(min(1,b/ro*math.sqrt(1-2/ro)));
    # light travels from source to obs; radial direction at source: outgoing if tracing inward there (v>0)
    pr=math.copysign(math.sqrt(max(0,1-b*b*(1-2/r)/r**2)),v);beta=math.sqrt(2/r);w=(1+beta*pr)/(1-beta**2)
    # light travel time (Gullstrand-Painleve), integrated along the ray
    U=U[:n+1];r_=1/U;b2=2*U;be=np.sqrt(b2);A=b*b*U*U;p=np.sqrt(np.clip(1-A*(1-b2),0,None));up=np.gradient(U)>0
    W=np.where(up,(1+be*p)/(1-b2),(1+b2*A)/(1+be*p));h=np.where(p>.35,1,0);dc=alpha/n
    s=0
    for i in range(n):
        s+=.5*(W[i]/p[i]+W[i+1]/p[i+1])*abs(r_[i+1]-r_[i]) if p[i]>.35 and p[i+1]>.35 else .5*(W[i]/(b*U[i]**2)+W[i+1]/(b*U[i+1]**2))*dc
    connect.dT=s
    return b,psi,w*math.sqrt(1-2/ro)   # = gap factor (1+z)
if __name__=='__main__':
    M=21.18
    for d in (600,300,200,100,60,30,15,10,5,2,1,.5):
        r=2*((28.239+d)/28.239)**(2/3);print(d,round(r,4),[round(x,4) for x in connect(r,30,1.15)],'radial',round(1/(1-math.sqrt(2/r)),2))
