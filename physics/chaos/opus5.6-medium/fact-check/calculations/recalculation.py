# Own checks: ordinary pendulum, sizes, Lorenz 1963 printout, twin weather runs, crowd. Run: python3 recalculation.py PATH (PATH = the film's unpacked source folder)
import numpy as np,sys
P=sys.argv[1].rstrip('/')
# 1. ordinary 60 cm pendulum, uniform rod 120 g + 250 g bob, 26 degrees, started 0.07 mm further: gap after ten swings (RK4, small steps)
L=.6;w2=(.12/2+.25)*9.81*L/(.12*L*L/3+.25*L*L)
def swing(a,n=400000,T=16.):
    h=T/n;y=np.array([a,0.]);o=np.empty(n)
    F=lambda y:np.array([y[1],-w2*np.sin(y[0])])
    for i in range(n): o[i]=y[0];k1=F(y);k2=F(y+h/2*k1);k3=F(y+h/2*k2);k4=F(y+h*k3);y=y+h/6*(k1+2*k2+2*k3+k4)
    return o
n=60000;A=swing(.45,n);B=swing(.45+7e-5/L,n);z=np.where((A[:-1]<0)&(A[1:]>=0))[0];per=np.diff(z).mean()*16/n;m=int(10*per/16*n)
print('ordinary pendulum: %.1f deg, period %.3f s, largest gap in ten swings %.3f mm'%(np.degrees(.45),per,1e3*L*abs(A-B)[:m].max()))
print('sizes: hair/virus %.0f, hair/atom %.0f, hair/proton %.2e'%(7e-5/7e-8,7e-5/1e-10,7e-5/(2*.8409e-15)))
# 2. Lorenz 1963 equations from x=.506127, y=1, z=20 and from .506; the printed table shows x every 0.28 time units
def lor(x0,n=60000,h=.0005):
    F=lambda s:np.array([10*(s[1]-s[0]),s[0]*(28-s[2])-s[1],s[0]*s[1]-8/3*s[2]]);s=np.array([x0,1.,20.]);o=np.empty(n)
    for i in range(n): o[i]=s[0];k1=F(s);k2=F(s+h/2*k1);k3=F(s+h/2*k2);k4=F(s+h*k3);s=s+h/6*(k1+2*k2+2*k3+k4)
    return o
a,b=lor(.506127),lor(.506);d=abs(a-b);print('Lorenz curves part (difference 5) at t =',np.argmax(d>5)*.0005,'of 18.6 drawn')
for i in range(21):
    v=a[i*560];s='%.3f'%v;f=s.replace('0.','.',1) if i else '.506';ok=abs(float(f)-v)<.01;print('  row %2d value %8s printed %8s %s'%(2*i,s,f,'' if ok or not i else '<-- WRONG'))
# 3. twin weather runs (film data): how different, and New York
a=np.load(P+'/src/wx/a.npy',mmap_mode='r');b=np.load(P+'/src/wx/b.npy',mmap_mode='r');p=np.load(P+'/src/wx/pert.npy');la=np.degrees(np.arcsin(np.polynomial.legendre.leggauss(64)[0]));w=np.cos(np.radians(la));nh=(la>30)&(la<70)
print('nudge: typical %.2f C, largest %.2f C'%(np.sqrt((p**2*w).mean()/w.mean()),abs(p).max()))
r=lambda x:float(np.sqrt((x[:,nh]**2*w[nh]).mean()/w[nh].mean()))
sat=np.mean([r(a[i,4]-a[j,4]) for i,j in((0,120),(16,160),(40,180),(80,199),(30,150),(10,90))])
c=lambda x,y:float(np.corrcoef(x[:,nh].ravel(),y[:,nh].ravel())[0,1])
for D in(0,1,3,5,7,10,12,14,17,19,19.5):
    i=int(D*8);print('day %4.1f  500 hPa height differs %5.1f m (%2.0f%% of unrelated days)  850 hPa temperature %.2f C  cloud match %.2f'%(D,r(a[i,4]-b[i,4]),100*r(a[i,4]-b[i,4])/sat,r(a[i,2]-b[i,2]),c(np.asarray(a[i,1]),np.asarray(b[i,1]))))
lo=np.arange(128)*360/128
def at(x,la0=40.7,lo0=286.): i=np.searchsorted(la,la0)-1;j=int(lo0//2.8125);u=(la0-la[i])/(la[i+1]-la[i]);v=lo0/2.8125-j;return float((x[j,i]*(1-v)+x[j+1,i]*v)*(1-u)+(x[j,i+1]*(1-v)+x[j+1,i+1]*v)*u)
for D in(0,5,12,18.5,19,19.25,19.5,20):
    i=int(D*8);print('New York day %5.2f: 850 hPa %+.1f and %+.1f C; near sea level (1000 hPa) %+.1f and %+.1f C'%(D,at(a[i,2])-273.15,at(b[i,2])-273.15,at(a[i,3])-273.15,at(b[i,3])-273.15))
