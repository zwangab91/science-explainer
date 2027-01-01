"""Radial Dirac-LDA atoms (rule ON) and Dirac-Hartree 'bosonic electron' atoms (rule OFF). Hartree units."""
import numpy as np, sys, json
from numba import njit
C=137.035999
N=2400
@njit(cache=True)
def solve(r,h,V,kap,n,c,Z,e0):
    """log grid r=r0 e^{hi}; returns E,P,Q. RK4 on the grid with midpoint V interpolation."""
    N=len(r); l=kap if kap>0 else -kap-1; nodes=n-l-1
    P=np.zeros(N);Q=np.zeros(N)
    Vm=np.zeros(N)
    for i in range(N-1):
        a=max(i-1,0);b=min(i+2,N-1)
        Vm[i]=(9*(V[i]*r[i]+V[i+1]*r[i+1])-(V[a]*r[a]+V[b]*r[b]))/16/np.sqrt(r[i]*r[i+1])
    lo=-Z*Z*1.0-10*0; lo=-(Z*Z/(2.*n*n))*1.6-1; hi=-1e-5; E=min(max(e0,lo*.999),hi)
    def_f=0
    for it in range(200):
        # turning point
        m=N-1
        while m>50 and E-V[m]-l*(l+1)/(2*r[m]**2)<0: m-=1
        m=min(max(m,60),N-60)
        g=np.sqrt(kap*kap-(Z/c)**2)
        P[0]=r[0]**g; Q[0]=P[0]*c*(kap+g)/Z if kap<0 or c<1e3 else P[0]*c*(kap+g)/Z
        nn=0
        def rhs(rr,v,p,q): return rr*(-kap/rr*p+(E-v+2*c*c)/c*q), rr*(kap/rr*q-(E-v)/c*p)
        for i in range(m):
            rm=np.sqrt(r[i]*r[i+1])
            a1,b1=rhs(r[i],V[i],P[i],Q[i]);a2,b2=rhs(rm,Vm[i],P[i]+h/2*a1,Q[i]+h/2*b1)
            a3,b3=rhs(rm,Vm[i],P[i]+h/2*a2,Q[i]+h/2*b2);a4,b4=rhs(r[i+1],V[i+1],P[i]+h*a3,Q[i]+h*b3)
            P[i+1]=P[i]+h/6*(a1+2*a2+2*a3+a4);Q[i+1]=Q[i]+h/6*(b1+2*b2+2*b3+b4)
            if P[i+1]*P[i]<0: nn+=1
        if nn!=nodes:
            if nn>nodes: hi=E
            else: lo=E
            E=.5*(lo+hi); continue
        Pm,Qm=P[m],Q[m]
        # inward
        e=m
        kr=0.
        while e<N-1 and kr<36.:
            kr+=np.sqrt(max(2*(V[e]-E),0))*(r[e+1]-r[e]); e+=1
        P[e+1:]=0;Q[e+1:]=0
        lam=np.sqrt(max(-2*E,1e-8)*(1+E/(2*c*c)))
        P[e]=1e-15;Q[e]=-P[e]*c*lam/(E+2*c*c)
        for i in range(e,m,-1):
            rm=np.sqrt(r[i]*r[i-1]);H=-h
            a1,b1=rhs(r[i],V[i],P[i],Q[i]);a2,b2=rhs(rm,Vm[i-1],P[i]+H/2*a1,Q[i]+H/2*b1)
            a3,b3=rhs(rm,Vm[i-1],P[i]+H/2*a2,Q[i]+H/2*b2);a4,b4=rhs(r[i-1],V[i-1],P[i]+H*a3,Q[i]+H*b3)
            P[i-1]=P[i]+H/6*(a1+2*a2+2*a3+a4);Q[i-1]=Q[i]+H/6*(b1+2*b2+2*b3+b4)
        s=Pm/P[m]; Qi=Q[m]*s
        for i in range(m,e+1): P[i]*=s;Q[i]*=s
        P[m]=Pm
        nr=0.
        for i in range(N): nr+=(P[i]**2+Q[i]**2)*r[i]*h
        dE=c*Pm*(Qi-Qm)/nr*-1
        # sign: outward minus inward slope
        if dE>0: lo=E
        else: hi=E
        En=E+dE
        if not(lo<En<hi): En=.5*(lo+hi)
        if abs(En-E)<1e-11*max(1.,abs(E)): E=En;break
        E=En
    nr=np.sqrt(nr)
    return E,P/nr,Q/nr
@njit(cache=True)
def hartree(r,h,D):
    N=len(r);a=np.zeros(N);b=np.zeros(N)
    for i in range(1,N): a[i]=a[i-1]+h/2*(D[i]*r[i]+D[i-1]*r[i-1])
    for i in range(N-2,-1,-1): b[i]=b[i+1]+h/2*(D[i]+D[i+1])
    return a/r+b
def xc(rho):
    rho=np.maximum(rho,1e-30); rs=(3/(4*np.pi*rho))**(1/3)
    ex=-.75*(3/np.pi)**(1/3)*rho**(1/3); vx=4/3*ex
    A,x0,b,c=.0310907,-.10498,3.72744,12.9352
    x=np.sqrt(rs);X=x*x+b*x+c;X0=x0*x0+b*x0+c;q=np.sqrt(4*c-b*b);at=np.arctan(q/(2*x+b))
    ec=A*(np.log(x*x/X)+2*b/q*at-b*x0/X0*(np.log((x-x0)**2/X)+2*(b+2*x0)/q*at))
    dec=A*(c*(x-x0)-b*x0*x)/((x-x0)*X)  # = -rs/3 dec/drs ... VWN form
    return ex+ec,vx+ec-dec/3*1.0
ORDER=[(1,0),(2,0),(2,1),(3,0),(3,1),(4,0),(3,2),(4,1),(5,0),(4,2),(5,1),(6,0),(4,3),(5,2),(6,1),(7,0)]
def config(Z):
    o={};k=Z
    for n,l in ORDER:
        f=min(k,2*(2*l+1))
        if f: o[(n,l)]=f
        k-=f
    ex={24:((4,0),(3,2)),29:((4,0),(3,2)),47:((5,0),(4,2)),79:((6,0),(5,2)),78:((6,0),(5,2)),42:((5,0),(4,2))}
    if Z in ex: a,b=ex[Z];o[a]-=1;o[b]+=1
    return o
def grid(Z): 
    r0=1e-6/Z;rm=60.;h=np.log(rm/r0)/(N-1);return r0*np.exp(h*np.arange(N)),h
def atom(Z,c=C):
    r,h=grid(Z);cfg=config(Z);V=-Z/r*1.;x=1.13*Z**(1/3)*r;V=-(1+(Z-1)/(1+x)**2)/r*1.
    es={};old=0
    for it in range(200):
        D=np.zeros(N);orb={};esum=0
        for (n,l),f in cfg.items():
            for kap,g in ([(-1,2)] if l==0 else [(l,2*l),(-l-1,2*l+2)]):
                occ=f*g/(2*(2*l+1));e,P,Q=solve(r,h,V,kap,n,c,Z,es.get((n,kap),-Z*Z/(2*n*n)*.6))
                es[(n,kap)]=e;d=(P*P+Q*Q)*occ;D+=d;esum+=occ*e;orb[(n,l)]=orb.get((n,l),0)+d
        rho=D/(4*np.pi*r*r);VH=hartree(r,h,D);exc,vxc=xc(rho)
        I=lambda f:np.sum(f*r)*h
        Vn=-Z/r+VH+vxc
        E=esum-I(D*V)+I(D*(-Z/r+VH/2+exc))
        if abs(E-old)<1e-8*Z*Z and it>8: break
        old=E;V=V+.35*(Vn-V)
    return dict(r=r,h=h,D=D,orb=orb,E=E,es=es)
def boson(Z,Ne=None,c=C):
    Ne=Ne or Z;r,h=grid(Z);z=Z-.3125*(Ne-1);V=-Z/r+(1-np.exp(-2*z*r)*(1+z*r))/r*(Ne-1);e=-z*z/2;old=0
    for it in range(200):
        e,P,Q=solve(r,h,V,-1,1,c,Z,e);d=P*P+Q*Q;VH=hartree(r,h,d)*(Ne-1)
        E=Ne*e-Ne*np.sum(d*V*r)*h+Ne*np.sum(d*(-Z/r+VH/2)*r)*h
        if abs(E-old)<1e-9*Z*Z and it>5:break
        old=E;V=V+.5*(-Z/r+VH-V)
    return dict(r=r,h=h,D=d*Ne,E=E,e=e)
def mean(r,h,d): return np.sum(d*r*r)*h/(np.sum(d*r)*h)
def rq(r,h,d,q):
    a=np.cumsum(d*r)*h;return np.interp(q*a[-1],a,r)
if __name__=='__main__':
    for Z,ref in((1,-.445671),(2,-2.834836),(10,-128.233481),(18,-525.946195)):
        a=atom(Z,1e4);print(Z,'NR-LDA',round(a['E'],5),'NIST',ref)
    print('He boson Hartree(=HF, -2.86168)',boson(2,c=1e4)['E'])
    for Z in(1,2,3,6,8,10,11,14,26,29,79):
        a=atom(Z);b=boson(Z);o=list(a['orb'])[-1] if Z not in(26,29,79) else {26:(4,0),29:(4,0),79:(6,0)}[Z]
        r,h=a['r'],a['h'];print(Z,o,'E on',round(a['E'],2),'E off',round(b['E'],2),'eV gain/atom',round((a['E']-b['E'])*27.2114),'<r>outer',round(mean(r,h,a['orb'][o]),3),'<r>off',round(mean(r,h,b['D']),4),'r99 on/off',round(rq(r,h,a['D'],1-.5/Z),3),round(rq(r,h,b['D'],1-.5/Z),4))
