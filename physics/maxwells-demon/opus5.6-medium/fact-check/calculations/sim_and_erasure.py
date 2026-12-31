import numpy as np,sys
S=sys.argv[1].rstrip('/')+'/web/sim/';S0=3.2
def load(f):return np.fromfile(S+f+'.bin','<f4').reshape(-1,242)
def T(r):
    x=r[2::3];v=r[4::3];h=x>0;t=lambda m:293.15*(v[m]**2).mean()/(2*S0*S0)-273.15;return round(float(t(~h))),round(float(t(h))),int((~h).sum())
for f in('hook','sort','open','open2'):
    a=load(f);print(f,'secs',len(a)/60,[ (int(s),)+T(a[int(s*60)]) for s in np.linspace(0,len(a)/60-.1,9)]);E=(a[:,4::3]**2).sum(1);print('  energy drift',float(E.max()/E.min()-1))
# best sorted frame of 'sort'
a=load('sort')
for s in (54,58,60,62,64,66,68,69.9):
    if s*60<len(a):
        r=a[int(s*60)];x=r[2::3];v=r[4::3];md=np.median(v);print('sort',s,T(r),'fast half on right %.2f slow half on left %.2f'%((x[v>md]>0).mean(),(x[v<=md]<0).mean()))
# flap crossings
b=load('flap');x=b[:,2::3];side=x[0]>0;r=l=0;out=[]
for k in range(len(b)):
    A=(~side)&(x[k]>.5);B=side&(x[k]<-.5);r+=A.sum();l+=B.sum();side=(side|A)&~B
    if k%300==0:out.append((k//60,int(r),int(l)))
print(out)
# bead erasure, my own integrator (Heun, own schedule same as film's description) small sample
D=1.380649e-23*293.15/(6*np.pi*1.0e-3*1e-6)*1e12/.45**2;rng=np.random.default_rng(7);print('D',D)
def run(tau,n=600,B=8.,b0=1.2,F=5.,dt=1e-3):
    x=np.where(rng.random(n)<.5,-1.,1.)+rng.normal(0,.12,n);W=np.zeros(n);U=lambda x,b,f:b*(x*x-1)**2+f*x;g=lambda x,b,f:4*b*x*(x*x-1)+f;b=B;f=0.
    sch=lambda s:(B+(b0-B)*s/.25,0.) if s<.25 else (b0,F*(s-.25)/.35) if s<.6 else (b0+(B-b0)*(s-.6)/.3,F) if s<.9 else (B,F*(1-s)/.1)
    N=int(tau/dt)
    for i in range(N):
        nb,nf=sch((i+1)/N);W+=U(x,nb,nf)-U(x,b,f);b,f=nb,nf;w=np.sqrt(2*D*dt)*rng.normal(size=n);k=-D*g(x,b,f);y=x+k*dt+w;x=x+.5*(k-D*g(y,b,f))*dt+w
    return W.mean()/np.log(2),W.std()/n**.5/np.log(2),(x<0).mean()
for t in(5,25,100):print('tau',t,'x limit %.2f +- %.2f, success %.3f'%run(t))
