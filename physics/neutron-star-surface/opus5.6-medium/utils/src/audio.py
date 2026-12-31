import os;R0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import numpy as np,soundfile as sf
from tl import *
from scipy import signal as sg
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

Em=[40,52,59,64,67];C=[36,48,55,60,64];Gg=[43,50,55,59,62];D=[38,50,57,62,66];Am=[33,45,57,60,64];B5=[35,47,54,59];Bm=[35,47,54,59,62];E5=[28,40,47,52]
def ping(t,m,g=.3,pan=0):put(fx,t,pluck(m,2.6,.4),g,pan)
def rise(t,d,g=.1,lo=200,hi=2200,p=3):put(fx,t,noise(d,lo,hi)*(np.linspace(0,1,int(d*SR))**p)[:,None],g)
def gliss(t,d,m0,m1,g):
    n=int(d*SR);u=np.arange(n)/n;f=hz(m0+(m1-m0)*u*u*(3-2*u));ph=2*np.pi*np.cumsum(f)/SR;put(fx,t,(np.sin(ph)+.3*np.sin(2*ph)+.15*np.sin(3.01*ph))*np.sin(np.pi*u)**.7,g)
# 1 opening: open, wondrous
section(0,Tb+1.0,[Em,C,Gg,D,Em,C],1000,1.35,2.2,1.5);arp(4.5,Tb-.3,[Em,C,Gg,D,Em,C],.26)
for i,m in enumerate((64,67,71,76)):ping(.9+i*.2,m+12,.42,.4*(-1)**i)
put(fx,.6,boom(5,52,28),.5)
# 2 collapse, city
tc=S['b1']+dur['b1']*.415;section(Tb+.4,tc+.4,[Am],650,1.1,1,.3);rise(tc-2.2,2.4,.09);put(fx,tc+.32,boom(6,80,26),1.15);put(fx,tc+.3,noise(3.5,80,1500)*np.exp(-np.arange(int(3.5*SR))/SR*1.5)[:,None],.16)
section(Tcity-.6,Tc+.5,[Am,C,Gg],850,1.15,1.6,1.5);arp(Tcity+.5,Tc-.5,[Am,C,Gg],.24)
# 3 visit
section(Tc,Tcoin+.6,[Em,C],800,1.15);d=Tcoin-Tc;put(fx,Tc,noise(d,40,260)*env(int(d*SR),d*.7,.6)[:,None],.22)
t_rel=X['c2']+.35;FALL=2.35
section(Tcoin,t_rel+.2,[B5],500,.9,1,.4);ping(t_rel,95,.4);gliss(t_rel,FALL,96,60,.075);put(fx,t_rel+FALL,boom(6,95,24),1.5);put(fx,t_rel+FALL,noise(4,60,3200)*np.exp(-np.arange(int(4*SR))/SR*2.0)[:,None],.26)
section(S['c4']-.3,Td1+.8,[Em,D],850,1.05,1.2,1);sw=S['c5']-.1;put(fx,sw,noise(3.6,150,2600)*(np.sin(np.linspace(0,np.pi,int(3.6*SR)))**2)[:,None],.10);gliss(sw,3.4,52,64,.06)
# 4 why: plucked, clear
ch=[Gg,D,Em,C,Gg,D,Em,C];section(Td1,Te+.6,ch,950,1.05);arp(Td+.4,Te-1,ch,.30)
for i in range(5):ping(Td+.9+i*.12,74+[0,2,5,7,12][i],.22,-.6+.3*i)
ping(S['d2']+3.7,55,.4);gliss(S['d3']+.7,2.0,43,55,.06)
for i in range(6):ping(S['d3']+3.0+i*.1,71+[0,3,5,8,12,15][i],.2,.6-.25*i)
ping(S['d4']+1.6,79,.32,-.7);ping(S['d4']+5.0,76,.36);ping(S['d5']+4.4,88,.42,-.5)
# 5 bending on: the payoff
section(Te-.2,S['e2']+1.3,[Am],600,.95,1.2,.8);t0=S['e2']+.9
gliss(t0,S['e3']+2.6-t0,52,76,.07);gliss(t0,S['e3']+2.6-t0,45,69,.05);rise(t0,S['e3']+2.2-t0,.06,300,3500,2)
section(t0,Te4+1,[C,Gg,D],1500,1.5,3,1.5);arp(S['e3']+.8,Te4-.2,[C,Gg,D],.36)
section(Te4,S['e5'],[Em],700,1.0);gliss(S['e5']-.1,1.7,59,71,.07);section(S['e5']-.2,Tf+.6,[Gg],1500,1.4,.8,1.2)
for i in range(4):ping(S['e5']+1.5+i*.1,79+[0,4,7,12][i],.26,.5*(-1)**i)
# 6 outside
ch=[Em,C,Gg,D,Am,C];section(Tf,Tg+.6,ch,850,1.05);arp(Tf+1,Tg-1,ch,.26);gliss(S['f1']+3.9,2.1,52,64,.05);ping(S['f1']+5.9,83,.36,.4);ping(S['f1']+7.0,78,.36,.4)
k=0
while True:
    tt=Tf2+(1-.62+k)*5.2
    if tt>Tg-.5:break
    n=int(4.6*SR);put(fx,tt-2.3,np.sin(2*np.pi*110*np.arange(n)/SR)*np.sin(np.linspace(0,np.pi,n))**3,.06,-.4);k+=1
# 7 time
section(Tg,Th+.5,[Em,Bm,C],800,1.05);q=Tg+1.2;i=0
while q<Th-.6:ping(q,[76,83,79,88,71,83][i%6],.17,.7*np.sin(i*2.1));u=(q-Tg)/(Th-Tg);q+=.42-.30*u;i+=1
# 8 squeeze: slow tightening, down to one point, silence
section(Th,Th3+.6,[Am,Em],700,1.1);n=S['h2']+2.1;gliss(n,2.6,69,81,.08);ping(n+2.6,81,.34)
d=S['h6']+.25-Th3;m=int(d*SR);u=np.arange(m)/m;sh=np.zeros(m)
for k in range(6):
    p=(k+u*2.2)%6;f=55*2**p;sh+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-((p-2.4)/1.3)**2)
put(mu,Th3,sh*(.15+.85*u**1.6)*np.minimum(1,(1-u)*d/.25),.12);section(Th3,S['h6']+.1,[[40,52,55,59],[40,51,54,58]],900,1.2,1.5,.25)
put(fx,Tbh-.1,boom(7,46,22),1.1)
# 9 home
e=[C,Gg,D,Em,C,Gg];section(Ti-.6,END,e,1200,1.4,1.4,4.5);arp(Ti+1.0,END-3,e,.32);put(fx,X['i2']+.5,boom(5,50,30),.4)
ir=rng.normal(0,1,(int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,200),4200);ir/=np.sqrt((ir**2).sum(0))
dry=mu+fx;wet=np.stack([sg.fftconvolve(dry[:,c],ir[:,c])[:N] for c in(0,1)],1);bed=dry*.8+wet*.38
rms=lambda x:np.sqrt((x**2).mean())
def envl(x,f):return np.sqrt(sg.sosfiltfilt(sg.butter(1,f,fs=SR,output='sos'),x**2).clip(1e-12))
vo=np.zeros(N)
for k,s in S.items():
    a,r=sf.read(VO+k+'.wav');a=sg.resample_poly(a,2,1);a=a/np.sqrt((a[np.abs(a)>.01]**2).mean())*.1;j=int(s*SR);vo[j:j+len(a)]+=a[:N-j]
vo=hp(vo,75);vo=vo+.18*lp(vo,190)+.10*hp(vo,5000);e=envl(vo,18);vo*=np.where(e>.06,(e/.06)**-.5,1);e=envl(vo,18);on=e>.012;vo*=.11/rms(vo[on]);vo=np.tanh(vo*1.6)/1.6
vr=np.stack([sg.fftconvolve(vo,ir[:,c]*np.exp(-np.arange(len(ir))/SR*3))[:N] for c in(0,1)],1)
act=sg.sosfiltfilt(sg.butter(1,1.2,fs=SR,output='sos'),on.astype(float)).clip(0,1);bed*=.050/rms(bed);bd=bed*(1-.5*act)[:,None]
print('voice',20*np.log10(rms(vo[on])),'bed under voice',20*np.log10(rms(bd[on])),'bed alone',20*np.log10(rms(bd[~on])))
mix=(bd+vo[:,None]+vr*.045)*1.6;a=np.abs(mix).max(1);w=int(.004*SR);from scipy.ndimage import maximum_filter1d,uniform_filter1d
g=np.minimum(1,.80/uniform_filter1d(maximum_filter1d(a,2*w+1),w).clip(1e-6));mix=np.clip(mix*g[:,None],-.84,.84)
fo=np.ones(N);n=int(2.5*SR);z=int(END*SR);fo[z-n:z]=np.linspace(1,0,n)**1.5;fo[z:]=0;mix*=fo[:,None]
sf.write(R0+'work/mix.wav',mix[:z],SR,subtype='PCM_24')
