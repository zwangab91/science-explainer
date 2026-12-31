import numpy as np
G=6.6743e-11;c=2.99792458e8;Ms=1.98841e30;GM=1.32712e20;hb=1.054572e-34;me=9.10938e-31;mn=1.674927e-27;u=1.660539e-27;Re=6.371e6
def F(x): return x*(2*x*x-3)*np.sqrt(1+x*x)+3*np.arcsinh(x)
def FP(x): return np.where(x<.03,8/5*x**5,F(x))
def E(x): return x*(2*x*x+1)*np.sqrt(1+x*x)-np.arcsinh(x)
def tov(Pc,eps,gr,h0,rmax):
    l0=np.log(Pc);e0=eps(Pc);k=2*np.pi*G*(e0+Pc/c**2*gr)*(e0/3+Pc/c**2*gr)
    y=np.log(1e-6);r=np.sqrt(Pc*1e-6/k);m=4/3*np.pi*r**3*e0;n=1500;h=(np.log(np.log(1e10))-y)/n
    def f(y,r,m):
        d=np.exp(y);P=np.exp(l0-d);e=eps(P);dP=-G*(e+gr*P/c**2)*(m+gr*4*np.pi*r**3*P/c**2)/(r*r*(1-gr*2*G*m/(r*c*c)))
        dr=-P/dP*d;return dr,4*np.pi*r*r*e*dr
    for i in range(n):
        a=f(y,r,m);b=f(y+h/2,r+h/2*a[0],m+h/2*a[1]);d=f(y+h/2,r+h/2*b[0],m+h/2*b[1]);g=f(y+h,r+h*d[0],m+h*d[1])
        r+=h/6*(a[0]+2*b[0]+2*d[0]+g[0]);m+=h/6*(a[1]+2*b[1]+2*d[1]+g[1]);y+=h
    return r,m/Ms
xs=np.logspace(-3.5,3,6000)
A=me**4*c**5/(24*np.pi**2*hb**3);B=2*u*(me*c/hb)**3/(3*np.pi**2)
lpw=np.log(A*FP(xs));lrw=np.log(B*xs**3);wd=lambda P:np.exp(np.interp(np.log(P),lpw,lrw))
print('WHITE DWARFS mu_e=2');T=[]
for x in np.logspace(-.4,2.2,22):
    R,M=tov(A*F(x),wd,0,0,0);T.append((M,R/1e3,x/np.hypot(1,x)))
T=np.array(T);print('newton max',T[:,0].max())
for M in(.54,.6,1.018,1.1,1.38,1.39,1.4): print(M,'R km %.0f'%np.interp(M,T[:,0],T[:,1]),'Earths %.2f'%(np.interp(M,T[:,0],T[:,1])/6371),'vF centre %.2f'%np.interp(M,T[:,0],T[:,2]))
print('GR max',max(tov(A*F(x),wd,1,0,0)[1] for x in np.logspace(.8,1.8,10)))
RS=5634e3;print('SirB g',GM*1.018/RS**2/9.80665,'escape',np.sqrt(2*GM*1.018/RS)/1e3,'diam',2*RS/1e3,'breakup',2*np.pi*np.sqrt(RS**3/GM/1.018))
RM=np.interp(1.38,T[:,0],T[:,1])*1e3;print('1.38 breakup',2*np.pi*np.sqrt(RM**3/GM/1.38))
An=mn**4*c**5/(24*np.pi**2*hb**3);x2=np.logspace(-2.5,1.5,5000);lpn=np.log(An*FP(x2));len_=np.log(3*An*np.where(x2<.03,8/3*x2**3,E(x2))/c**2);ne=lambda P:np.exp(np.interp(np.log(P),lpn,len_))
o=[tov(An*F(x),ne,1,0,0) for x in np.linspace(.6,1.3,8)];k=max(o,key=lambda q:q[1]);print('free neutrons',k[1],'R',k[0]/1e3)
# box
L=np.array([1,.5]);n=np.arange(1,9);p1=.0625
def push(L): p=n*p1/L;return (2*p*p/np.hypot(1,p)).sum()/L
print('box push half width',push(.5)/push(1),'top speed',8*p1/.5/np.hypot(1,8*p1/.5),'at .07',8*p1/.07/np.hypot(1,8*p1/.07))
print('716Hz surface at 12km /c',2*np.pi*716*12e3/c,'note semitone from A440',12*np.log2(716/440))
print('collapse: free fall time from 1500 km 1.4Msun',np.pi/2*np.sqrt((1.5e6)**3/(2*GM*1.4)),'speed .234c',70000/299792)

# ENG (Read et al. 2009) + SLy crust
def eng():
    lp1,g1,g2,g3=34.437,3.514,3.130,3.168;cc=2.99792458e10
    K0=[6.80110e-9,1.06186e-6,5.32697e1,3.99874e-8];g0=[1.58425,1.28733,.62223,1.35692];r0=[2.44034e7,3.78358e11,2.62780e12]
    p1=10**lp1;r1=10**14.7;r2=1e15;K1=p1/r1**g1/cc**2;rb=(K0[3]/K1)**(1/(g1-g0[3]));K=K0+[K1,K1*r1**(g1-g2)];K.append(K[-1]*r2**(g2-g3));g=g0+[g1,g2,g3];rs=r0+[rb,r1,r2]
    a=[0.]
    for j in range(1,7): a.append(a[-1]+K[j-1]/(g[j-1]-1)*rs[j-1]**(g[j-1]-1)-K[j]/(g[j]-1)*rs[j-1]**(g[j]-1))
    r=np.logspace(4,16,9000);i=np.searchsorted(rs,r);K=np.array(K)[i];g=np.array(g)[i];return r,K*r**g*cc**2/10,((1+np.array(a)[i])*r+K/(g-1)*r**g)*1e3
r,p,e=eng();fe=lambda P:np.exp(np.interp(np.log(P),np.log(p),np.log(e)));N=[]
for rc in np.logspace(14.7,15.4,24):
    Pc=float(np.exp(np.interp(np.log(rc),np.log(r),np.log(p))));R,M=tov(Pc,fe,1,0,0);N.append((M,R/1e3,Pc,fe(Pc)))
N=np.array(N);i=N[:,0].argmax();print('ENG max',N[i,0],'R',N[i,1])
for M in (1.4,1.44,2.0): print('NS',M,'diam',2*np.interp(M,N[:i+1,0],N[:i+1,1]))
Pc,ec=[np.interp(2.2,N[:i+1,0],N[:i+1,j]) for j in (2,3)];w=Pc/ec/c**2;print('2.2 Suns P/rho c2',w,'pressure factor (1+w)(1+3w)',(1+w)*(1+3*w))
