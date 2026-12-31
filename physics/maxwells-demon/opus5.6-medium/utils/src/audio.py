import numpy as np,soundfile as sf,json,sys
from scipy.signal import fftconvolve,butter,sosfilt
L=json.load(open('web/timeline.json'));DUR=L['dur'];L=L['lines'];T0=lambda i:L[i]['t0'];T1=lambda i:L[i]['t1']
def w(i,s):x=L[i]['text'];return T0(i)+x.index(s)/len(x)*(T1(i)-T0(i))
SR=48000;N=int(DUR*SR)+SR;rng=np.random.default_rng(4);mus=np.zeros((N,2));fx=np.zeros((N,2));f=lambda m:440*2**((m-69)/12)
def filt(x,fc,k='low',o=2):return sosfilt(butter(o,np.array(fc)/(SR/2),k,output='sos'),x,axis=0)
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR));x=x[:max(0,len(b)-i)]
    if not len(x):return
    if x.ndim==1:x=np.stack([x*np.sqrt(.5*(1-pan)),x*np.sqrt(.5*(1+pan))],1)
    b[i:i+len(x)]+=x*g
def env(n,a,r):
    e=np.ones(n);A=max(1,min(n//2,int(a*SR)));R=max(1,min(n//2,int(r*SR)));e[:A]=.5-.5*np.cos(np.pi*np.arange(A)/A);e[-R:]*=.5+.5*np.cos(np.pi*np.arange(R)/R);return e
def pad(m,d):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for c in(0,1):
        for dt in(-.05,.06):
            q=f(m+dt*(1 if c else -1));ph=rng.random()*6.28
            for h in range(1,6):o[:,c]+=np.sin(2*np.pi*q*h*t+ph*h+.3*np.sin(2*np.pi*.13*t+c))/h**2/2
    return o*env(n,1.8,2.2)[:,None]
def mar(m,v=1):n=int(1.0*SR);t=np.arange(n)/SR;q=f(m);return v*(np.sin(2*np.pi*q*t)*np.exp(-t*5.5)+.35*np.sin(2*np.pi*3.93*q*t)*np.exp(-t*16)+.12*np.sin(2*np.pi*9.4*q*t)*np.exp(-t*40))*np.minimum(1,t/.002)
def pizz(m,v=1):n=int(.9*SR);t=np.arange(n)/SR;q=f(m);return v*sum(np.sin(2*np.pi*q*h*t+h)*np.exp(-t*(4.5+2.2*h))/h**1.1 for h in range(1,8))*np.minimum(1,t/.002)
def cel(m,v=1):n=int(2.6*SR);t=np.arange(n)/SR;q=f(m);return v*(np.sin(2*np.pi*q*t)*np.exp(-t*1.8)+.28*np.sin(2*np.pi*4*q*t)*np.exp(-t*5))*np.minimum(1,t/.002)
A=[[38,53,57,62],[43,55,58,62],[36,52,55,60],[41,53,57,60]];B=[[38,57,62,65],[34,53,58,65],[43,55,58,62],[33,52,57,61]];S=[[34,53,57,62],[43,58,62,65],[41,57,60,64],[33,52,57,64]];E=[[41,57,60,65],[36,55,60,64],[34,53,58,62],[36,52,58,60],[41,57,60,65]]
sec=[(0,T1(2)-.2,A,.6,.45,.6),(T1(2)-.2,T0(3)-.3,B,1,.1,.9),(T0(3)-.3,T0(5)-.3,A,.6,.5,.35),(T0(5)-.3,T0(7)-.3,A,.55,.8,.5),(T0(7)-.3,T0(9)-.3,S,.85,.4,.5),(T0(9)-.3,T0(11)-.3,B,.6,.75,.3),(T0(11)-.3,T0(13)-.3,S,.9,.1,.7),(T0(13)-.3,T0(17)-.3,A,.6,.5,.5),(T0(17)-.3,T0(18)-.4,E[:4],.6,1,.8),(T0(18)-.4,T0(20)-.4,S,1,0,.4),(T0(20)-.4,T0(23)-.3,B,.8,.35,.4),(T0(23)-.3,T0(25)-.4,S,.9,.55,.5),(T0(25)-.4,T0(27)-.45,A,.5,.8,.3),(T0(27)-.45,T0(29)-.35,E[:4],.8,.5,.7),(T0(29)-.35,T0(30)-.4,A,.5,.7,.5),(T0(30)-.4,DUR,E,1,.45,.9)]
for a,b,ch,pg,mg,cg in sec:
    n=max(1,round((b-a)/2.0));d=(b-a)/n;be=d/4
    for i in range(n):
        c=ch[(i//2)%4];tt=a+i*d
        if b==DUR and i>=n-2:c=E[4]
        if i%2==0:
            for m in c[1:]:add(mus,pad(m,min(2*d,b-tt+.6)+1.8),tt-.25,.085*pg)
            z=np.arange(int((2*d+1)*SR))/SR;add(mus,(np.sin(2*np.pi*f(c[0])*z)+.35*np.sin(4*np.pi*f(c[0])*z))*env(len(z),.7,1.2),tt,.12*pg)
        if tt>DUR-3:continue
        if mg>0:
            add(mus,pizz(c[0]+12),tt,.26*mg,-.15);add(mus,pizz(c[0]+(19 if i%2 else 12)),tt+2.5*be,.14*mg,-.1)
            for k,j in enumerate((1,3,2,3)):add(mus,mar(c[j]+12,rng.uniform(.7,1)),tt+k*be+(be/2 if k==3 else 0),.15*mg,.25)
        if cg>0:
            q=[c[1]+24,c[3]+12,c[2]+24,c[3]+24]
            for k in range(3):
                if rng.random()<.5:add(mus,cel(q[(i*3+k*2)%4],rng.uniform(.5,1)),tt+k*be,.075*cg,rng.uniform(-.5,.5))
mus=filt(mus,6500)
nz=lambda d:rng.standard_normal((int(d*SR),2))
def whoosh(d,lo=200,hi=1800,pk=.6):x=nz(d);t=np.linspace(0,1,len(x));e=np.where(t<pk,(t/pk)**2.2,((1-t)/(1-pk))**1.5)[:,None];return filt(x,[lo,hi],'band')*e
def boom(d=3):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(38*t+28*(1-np.exp(-t*5))/5))*np.exp(-t*1.6)*np.minimum(1,t/.01)
def ping(m,d=1.6):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f(m)*t)*np.exp(-t*4)+.3*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*9))*np.minimum(1,t/.003)
def tock(g=1):t=np.arange(int(.08*SR))/SR;return g*(np.sin(2*np.pi*1500*t)*np.exp(-t*90)+.5*np.sin(2*np.pi*3100*t)*np.exp(-t*160))*np.minimum(1,t/.001)
def engine(d,f0=26,f1=62,idle=0):
    t=np.arange(int(d*SR))/SR;u=np.clip((t-idle)/max(.1,d-idle),0,1);q=f0+(f1-f0)*u**.7;ph=2*np.pi*np.cumsum(q)/SR;s=sum(np.sin(ph*h+h*h)/h**.9 for h in range(1,12))*(1+.25*np.sin(ph/2));s=filt(s,520)+.25*filt(rng.standard_normal(len(t)),[80,700],'band');return s*(.35+.65*np.clip(u*3,0,1))*env(len(t),.25,.5)
def rumble(d,hi=180):x=filt(nz(d),hi);return x*env(len(x),.8,.8)[:,None]
def wind(d):x=filt(nz(d),[250,1400],'band');t=np.arange(len(x))/SR;return x*(env(len(x),.9,.7)*(.7+.3*np.sin(2*np.pi*.4*t)))[:,None]

import json as J
r3=np.random.default_rng(8)
def clack(g=1):t=np.arange(int(.16*SR))/SR;return g*(rng.standard_normal(len(t))*np.exp(-t*120)*.5+np.sin(2*np.pi*190*t)*np.exp(-t*32)+.3*np.sin(2*np.pi*1240*t)*np.exp(-t*70))*np.minimum(1,t/.001)
def clink(g=1):
    t=np.arange(int(.9*SR))/SR;k=r3.uniform(.92,1.1);return g*sum(np.sin(2*np.pi*q*k*t)*np.exp(-t*d)*v for q,d,v in((3150,9,1),(5230,13,.6),(7410,18,.35),(1480,22,.3)))*np.minimum(1,t/.0008)
def tone(q0,q1,d,g=1):t=np.arange(int(d*SR))/SR;q=q0+(q1-q0)*t/d;ph=2*np.pi*np.cumsum(q)/SR;return g*(np.sin(ph)+.3*np.sin(2*ph))*env(len(t),min(.3,d/3),min(.4,d/3))

def step(k):return [62,65,69,72,74,77,81,84][k%8]
add(fx,rumble(5,120),0,.2)
def patter(a,b,rate,g):
    t=a
    while t<b:add(fx,tock(r3.uniform(.3,1)),t,g,r3.uniform(-.8,.8));t+=r3.exponential(1/rate)
patter(.3,T1(2),16,.045);patter(T0(3),T0(4)-.3,14,.06);patter(T0(5),T0(6),10,.04);patter(T0(6),T1(6),30,.035);patter(T0(7),T1(8),18,.03);patter(T0(9),T1(9),12,.035);patter(T0(10),T1(10),26,.04)
for k in range(7):add(fx,clack(.8),T0(1)+.3+k*.95,.10,.1)
add(fx,whoosh(2.4,150,1400,.5),T0(2)-.4,.16);ti=T1(2)+.4;add(fx,boom(3.4),ti,.5);add(fx,ping(74,3),ti+.1,.09);add(fx,ping(81,3),ti+.25,.07);add(fx,ping(86,3),ti+.4,.05)
add(fx,ping(86,1.4),w(3,'Some are fast'),.06);add(fx,ping(62,1.6),w(3,'and some are slow'),.07)
for x in(w(5,'it opens the door')+.4,w(5,'it opens it again')+.2):add(fx,clack(),x,.28,.1);add(fx,ping(79,1.2),x+.12,.05)
for k in range(12):add(fx,clack(.7),T0(6)+1.2+k*.72,.09,.1)
add(fx,clack(1.6),w(7,'Heat flows')-.1,.3);add(fx,whoosh(4,120,900,.4),w(7,'Heat flows'),.12)
add(fx,tone(110,165,4.2),T0(8)+.4,.045);add(fx,ping(84,2.5),T0(8)+1.9,.05)
add(fx,clack(1.4),w(9,'Just hang')-.2,.25)
for k in range(9):add(fx,clack(r3.uniform(.4,1)),T0(10)+.8+k*.95+r3.uniform(-.2,.2),.13,.05)
add(fx,ping(81,2),w(11,'Something'),.07);add(fx,whoosh(1.6,200,1500,.5),T0(12)-.6,.14)
add(fx,clack(1.4),w(13,'Slide a wall')+.8,.3);nq=w(13,'write it down')+.25;add(fx,ping(74,1.6),nq,.12);add(fx,tock(1.5),nq,.14)
pi=w(14,'So put a piston');add(fx,whoosh(1.2,200,1100,.8),pi+.1,.14);add(fx,clack(),pi+1.3,.25);add(fx,clack(.8),w(14,'take away')+.6,.22)
add(fx,tone(110,220,6.5),T0(15)-.3,.035)
add(fx,ping(69,2),w(16,'one note'),.09);add(fx,ping(76,2),w(16,'one note')+.12,.07)
f0=T0(17)-.15;dc=(T0(18)-.35-f0)/7
for k in range(7):
    s=f0+k*dc;add(fx,clack(.8),s+.1*dc,.16);add(fx,tock(1.2),s+.2*dc,.12);add(fx,clack(.6),s+.4*dc,.12);add(fx,ping(step(k),1.2),s+.6*dc,.10,-.5+k*.15);add(fx,tone(160+20*k,260+25*k,.5*dc),s+.45*dc,.04)
add(fx,boom(3),T0(19)-.2,.4);add(fx,whoosh(1.6,100,900,.6),T0(19)-.9,.18)
for i in range(8):add(fx,tock(1),w(20,'on the left')+i*.12,.10,-.6+i*.17)
eA=w(22,"That's our engine")-.2;q0=w(22,'Squeezing')-.1;q1=eA+1.8;add(fx,clack(.8),q0+.1,.2);add(fx,tone(220,120,(q1-q0)*.7),q0+.2*(q1-q0),.06);add(fx,whoosh((q1-q0)*.7,90,600,.7),q0+.25*(q1-q0),.14)
n1=T0(23)+.2;n2=T1(24)-1.1;d=(n2-n1)/7
for k in range(7):add(fx,clack(.7),n1+k*d+.05*d,.15);add(fx,tone(300-22*k,190-14*k,.6*d),n1+k*d+.25*d,.05);add(fx,ping([84,81,77,74,72,69,65][k],1.2),n1+(k+.9)*d,.09,.5-k*.15)
add(fx,boom(2.4),w(24,'Profit'),.35)
tk=w(25,'and only move')-.3
for i in range(8):add(fx,tock(1),tk+i*.32,.12,-.5+i*.14);add(fx,ping(step(i),.8),tk+i*.32,.04)
a=w(26,'and just keep');b=T1(26)-.2
for k in range(112):add(fx,tock(r3.uniform(.5,1)),a+(b-a)*(k/112)**.62,.06,-.7+(k%8)*.2)
add(fx,rumble(T0(29)-T0(27),100),T0(27)-.4,.2)
for x,k in((2.1,0),(6.6,1),(8.4,2),(10.3,3)):add(fx,ping(step(k*2),1.8),T0(27)-.45+x,.06)
add(fx,whoosh(2.6,100,900,.6),T0(28)+4.6,.16)
for i in range(3):add(fx,ping([77,72,69][i],1.6),w(28,'The slower')+i*.9,.07)
n=int(7.2*SR);t=np.arange(n)/SR;buz=sum(np.sin(2*np.pi*(470*h*t+h*3*np.sin(2*np.pi*.7*t)))/h**1.4 for h in range(1,7))*env(n,2.6,1.2);add(fx,np.stack([buz*(.5+.3*np.sin(1.1*t)),buz*(.5-.3*np.sin(1.1*t))],1),T0(29)+.6,.035)
add(fx,clack(.8),T0(30)+2.4,.12)
F=w(31,'you have to forget')
for i in range(8):add(fx,tock(1.2),F+i*.22,.12,-.6+i*.17);add(fx,ping([84,81,77,74,72,69,65,62][i],1.4),F+i*.22+.1,.06)
add(fx,ping(77,3),T1(32)+.3,.08);add(fx,ping(81,3),T1(32)+.45,.06);add(fx,ping(84,3),T1(32)+.6,.05)
n=int(2.4*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4600)*np.exp(-t*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(mus[:,c]+.5*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');v=np.interp(np.arange(len(v)*2)/2,np.arange(len(v)),v);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V/=np.maximum(1,(lvl/.09)**.45);V/=np.abs(V).max();V*=.78
H=np.hanning(int(.7*SR));en=np.clip(fftconvolve((np.abs(V)>.02).astype(float),H/H.sum(),'same')*3,0,1);B=mus+.5*wet;B/=np.abs(B).max();F=fx/np.abs(fx).max()*.7
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
mix=np.stack([V,V],1)*.9+B*.44*(1-.70*en)[:,None]+F*(1-.35*en)[:,None];e=int(DUR*SR);k=int(1.8*SR);fo=np.ones(N);fo[e-k:e]=np.linspace(1,0,k)**1.4;fo[e:]=0;mix=np.tanh(mix*1.1*fo[:,None])/1.06
sf.write('out/mix.wav',mix[:e],SR);print('vo',rms(V[np.abs(V)>.02]),'music under',rms((B*.6*(1-.7*en)[:,None])[en>.5]),'music alone',rms((B*.6)[en<.1]),'fx',rms(F),'peak',np.abs(mix).max())
