import sys;sys.path.insert(0,'/root/bh/src')
import numpy as np,soundfile as sf,os
os.environ['Q']='.1'
from tl import *
from scipy import signal as sg
import film
SR=48000;N=int((END+.5)*SR);rng=np.random.default_rng(5)
mu=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32)
hz=lambda m:440*2**((m-69)/12)
def put(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i>=N or i<0:return
    if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    n=min(len(x),N-i);b[i:i+n]+=g*x[:n]
def lp(x,f,o=2):return sg.sosfilt(sg.butter(o,f,fs=SR,output='sos'),x,axis=0)
def hp(x,f,o=2):return sg.sosfilt(sg.butter(o,f,'high',fs=SR,output='sos'),x,axis=0)
def env(n,a,r):
    e=np.ones(n);a=min(int(a*SR),n//2);r=min(int(r*SR),n//2);e[:a]=.5-.5*np.cos(np.pi*np.arange(a)/a);e[n-r:]=.5+.5*np.cos(np.pi*np.arange(r)/r);return e
def pad(ms,d,cut=900,a=2.5,r=3):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for m in ms:
        for c in(0,1):
            for dt in(-.06,.045):
                f=hz(m+dt*(1 if c else -1));ph=rng.random();k=np.zeros(n)
                for h in range(1,7):k+=np.sin(2*np.pi*(f*h*t+ph*h)+.6*np.sin(2*np.pi*.11*t+h+c))/h**1.7
                o[:,c]+=k
    return lp(o,cut)*env(n,a,r)[:,None]/len(ms)*.16
def pluck(m,d=1.8,b=1.):
    n=int(d*SR);t=np.arange(n)/SR;f=hz(m);e=np.exp(-t*3.2);return (np.sin(2*np.pi*f*t+1.4*b*np.exp(-t*9)*np.sin(2*np.pi*2*f*t))*e+.25*np.sin(2*np.pi*2.001*f*t)*np.exp(-t*5))*np.minimum(1,t/.004)*.2
def boom(d=5,f0=62,f1=30):
    n=int(d*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*5);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.1)*np.minimum(1,t/.01)*.8+lp(rng.normal(0,1,n),160)*np.exp(-t*3)*.8
def noise(d,lo,hi):
    x=rng.normal(0,1,(int(d*SR),2));return hp(lp(x,hi),lo)
def section(t0,t1,chords,cut,g,a=2.5,r=3):
    d=(t1-t0)/len(chords)
    for i,c in enumerate(chords):put(mu,t0+i*d-(1.0 if i else 0),pad(c,d+(2.2 if i<len(chords)-1 else 0)+(1.0 if i else 0),cut,a if i==0 else 2,r if i==len(chords)-1 else 2.4),g)
def arp(t0,t1,chords,g,bpm=84,step=.5):
    d=(t1-t0)/len(chords);q=60/bpm*step;k=0;t=t0
    while t<t1-.8:
        c=chords[min(int((t-t0)/d),len(chords)-1)];n=sorted(c)[-3:];p=[n[0]+12,n[1]+12,n[2]+12,n[1]+12,n[2]+12,n[0]+24,n[2]+12,n[1]+12][k%8]
        w=np.clip((t-t0)/3,0,1)*np.clip((t1-t)/2.5,0,1);put(mu,t,pluck(p),g*w*(.8+.4*(k%4==0)),.5*np.sin(k*1.3));k+=1;t+=q
Dm=[38,50,57,62,65];Bb=[34,46,53,62,65];F=[41,48,53,60,65];C_=[36,48,55,60,64];Gm=[31,43,55,58,62];D5=[26,38,45,50];Am=[33,45,57,60,64]
# 1 open: drone + rumble, deliberately unchanged at the crossing
section(0,T1,[D5],420,1.5,1.2,.05);put(mu,0,noise(T1,30,140)*env(int(T1*SR),2,.05)[:,None],.22)
section(TC1+5,T1,[[62,69,74]],900,.55,6,.05)
put(fx,T1+.45,boom(),.9);section(T1+.4,T2+3,[Dm],1300,1.5,.4,3)
for i,m in enumerate((62,69,74,77)):put(mu,T1+.6+i*.16,pluck(m+12,3),.5,.4*(-1)**i)
# 2-3
ch=[Dm,Bb,F,C_];section(T2+1,Tb3,[Dm,Bb],750,1.1);arp(T2+2,Tb3-.6,[Dm,Bb],.30)
put(fx,Tb3-3.2,noise(3.2,200,1800)*(np.linspace(0,1,int(3.2*SR))**3)[:,None],.10)
put(fx,Tb3+2.4,boom(6,50,24),.9)
section(Tb3,T3,[Gm,Bb],700,1.15);arp(Tb3+4,T3,[Gm,Bb],.26)
section(T3,T4,[F,C_,Dm,Bb],950,1.2);arp(T3+1,T4,[F,C_,Dm,Bb],.34)
# 4 friend: thin pad, blink pings whose pitch is the redshift
section(T4,Td8,[Dm,Gm],520,1.0);section(Td8,T5,[Am],700,1.0,.5,1)
for b in film.BL:
    g=film.fpos(b[1])[2];f=min(1,1/g);f=max(f,.12)**.62;m=86+12*np.log2(f);put(fx,b[0],pluck(m,2.6,.5),.75*(.35+.65*f))
    put(fx,b[0]+.21,pluck(m,2,.3),.16,.6);put(fx,b[0]+.42,pluck(m,2,.3),.08,-.6)
# 5 river
riv=noise(T6-T5,120,700);t=np.arange(len(riv))/SR;riv*=(1+.35*np.sin(2*np.pi*.13*t)+.2*np.sin(2*np.pi*.31*t))[:,None];put(fx,T5,riv*env(len(riv),2,1.2)[:,None],.10)
cs=[Bb,F,C_,Dm,Bb,F];section(T5,T6,cs,900,1.15);arp(T5+2,T6-1,cs,.30)
def lt(t,m):put(fx,t,pluck(m,2.4,.4),.35)
lt(S['e2']+.9,81);lt(S['e3'],77);lt(S['e4']+.4,74);lt(S['e6']+.35,69)
for i in range(6):lt(S['e8']+i*.12,86-i*3)
put(fx,S['e5'],boom(5,48,26),.6)
# 6 real time
d=T7-T6;section(T6,T7,[D5],480,1.5,1,.01);put(mu,T6,noise(d,30,150)*env(int(d*SR),2,.004)[:,None],.26)
t=np.arange(int((T7-TC2)*SR))/SR;u=t/t[-1]
b=TC2
while b<T7-1.2:
    put(fx,b,boom(1.0,70,40)*.8,.30);put(fx,b+.27,boom(.8,60,38)*.6,.20);b+=1.15-.35*(b-TC2)/HZ
sh=np.zeros(len(t))
for k in range(6):
    p=(k+u*1.6)%6;f=55*2**p;sh+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-((p-2.6)/1.3)**2)
put(mu,TC2,sh*u**2.2,.13)
section(TC2+9,T7,[[50,57,62,64]],1200,1.1,8,.01)
ro=noise(HZ,60,2400)[:len(t)]*(u**7)[:,None];put(fx,TC2,ro,.42)
# 7 end
put(fx,T8+.2,pluck(62,4,.3),.3);section(T8,S['g2']-.2,[[38,50,57]],420,1.0,2,1.5)
e=[Bb,F,C_,[38,50,57,62,66]];section(S['g2']-.6,END,e,1050,1.35,1.5,3.5);arp(S['g2']+.5,END-2,e,.32);put(fx,S['g4']+dur['g4']+.3,boom(5),.6)
# reverb
ir=rng.normal(0,1,(int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,200),4200);ir/=np.sqrt((ir**2).sum(0))
cut=int(T7*SR);dry=mu+fx;wet=np.zeros_like(dry)
for a,b in((0,cut),(cut,N)):
    x=dry[a:b];wet[a:b]=np.stack([sg.fftconvolve(x[:,c],ir[:,c])[:b-a] for c in(0,1)],1)
bed=dry*.8+wet*.38
i=int(T1*SR);bed[i-int(.01*SR):i]*=np.linspace(1,0,int(.01*SR))[:,None]
bed[cut-200:cut]*=np.linspace(1,0,200)[:,None];bed[cut:int(T8*SR)]*=0
np.save('/root/bh/out/bed.npy',bed.astype(np.float32));np.save('/root/bh/out/ir.npy',ir)
