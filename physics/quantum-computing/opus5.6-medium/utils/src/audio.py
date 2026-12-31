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
# D minor, slowly opening to D major at the end
A=[[38,53,57,62],[34,53,58,62],[41,53,57,60],[36,52,55,60]];B=[[38,57,62,65],[43,55,58,62],[34,53,58,65],[33,52,57,61]];S=[[34,53,57,62],[41,57,60,64],[43,58,62,65],[36,55,60,64]];E=[[38,57,62,66],[43,55,59,62],[35,54,59,62],[33,52,57,61],[38,57,62,66]]
sec=[(0,T1(2)-.3,A,.6,.35,.7),(T1(2)-.3,T0(5)-.3,B,1,.0,.8),(T0(5)-.3,T0(7),A,.5,.6,.3),(T0(7),T0(9)-.4,B,.8,.15,.4),(T0(9)-.4,T0(12)-.4,A,.5,.75,.3),(T0(12)-.4,T0(15)-.4,S,.9,.2,.7),(T0(15)-.4,T0(19)-.2,B,.75,.35,.5),(T0(19)-.2,T0(21)-.4,S,.9,1,.6),(T0(21)-.4,T0(23)-.4,B,.9,.2,.4),(T0(23)-.4,T0(24)-.4,S,1,.7,.7),(T0(24)-.4,T0(27)-.4,A,.6,.6,.5),(T0(27)-.4,T0(28)-.4,B,.8,.4,.3),(T0(28)-.4,T0(29)-.4,S,1,0,.8),(T0(29)-.4,T0(32)-.4,A,.6,.55,.4),(T0(32)-.4,DUR,E,1,.45,.9)]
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
add(fx,rumble(6,120),0,.25)
s0=T0(1)-.2;D=T0(2)-.15-s0
for k in range(32):add(fx,clack(r3.uniform(.7,1)),s0+.25+(D-1.15)*(k/31)**.72,.16,r3.uniform(-.6,.6))
q0=T0(2)-.15
for k in range(6):add(fx,ping(62+[0,3,7,10,12,15][k],1.2),q0+.25+.36*k,.12);add(fx,whoosh(.5,300,2200,.3),q0+.1+.36*k,.10)
add(fx,clack(),q0+2.55,.3);add(fx,ping(86,2.4),q0+2.8,.08);add(fx,ping(93,2.4),q0+2.95,.05)
ti=q0+4.05;add(fx,boom(3.4),ti+.35,.6);add(fx,whoosh(2.4,150,1500,.4),ti-.6,.25)
add(fx,rumble(T0(5)-ti,100),ti,.25)
t=T0(5)-.35
while t<T0(6)-.4:add(fx,tock(),t,.10);t+=.95
add(fx,tone(147,220,3),T0(6),.05);add(fx,whoosh(2.2,300,2600,.6),T0(6)-.2,.14)
for x in(w(7,'you get'),w(8,'no better')+.3,w(8,'no better')+1.5,w(8,'If this')+1):add(fx,tock(2),x,.12);add(fx,clack(),x+.35,.2)
f1=w(9,'Flip some')-.1;f2=w(9,'Flip them all')-.1;g1=w(10,'flip some')-.1;g2=w(10,'Just flip')+.35
for f0,n in((f1,24),(f2,24),(g2,24)):
    for k in range(n):add(fx,clink(r3.uniform(.4,1)),f0+r3.uniform(.95,1.4),.035,r3.uniform(-.7,.7))
    add(fx,whoosh(.8,500,3000,.3),f0,.10)
add(fx,whoosh(.9,500,3000,.3),g1,.10)
add(fx,tone(330,334,g2-g1-.8),g1+.8,.025);add(fx,ping(81,2),T0(11)+.2,.08);add(fx,ping(86,2),T0(11)+.35,.07)
pc=w(12,'So the two');add(fx,tone(220,220,pc-T0(12)+1),T0(12),.03);add(fx,whoosh(1.2,150,900,.2),pc,.14)
pa=w(13,'So they')-.2;add(fx,tone(293,293,3.2),pa,.05);add(fx,ping(74,2),pa+.2,.09);add(fx,ping(81,2),pa+.35,.07)
gw=w(15,'Give each');add(fx,whoosh(2.6,120,1400,.5),gw-.3,.24)
fl=w(16,'the wave of')+.1;add(fx,tone(440,110,1.3),fl,.06);mx=w(18,'But now')+.7;add(fx,whoosh(3.6,140,1800,.7),mx,.3);add(fx,tone(147,294,3.4),mx,.05);add(fx,ping(74,2),mx+3.2,.08)
ra=T0(19)+.25;rb=T0(20)-.55;d=(rb-ra)/5
for k in range(5):add(fx,tone(300,140,.4*d),ra+k*d,.05);add(fx,whoosh(.6*d,300,2400,.75),ra+(k+.45)*d,.2);add(fx,ping([77,81,84,86,89][k],1.4),ra+(k+.95)*d,.09)
add(fx,boom(),rb+.05,.4)
o1=w(21,'It gets')-.4;o2=w(21,'After twelve')+.5;add(fx,tone(294,98,o2-o1),o1,.06);add(fx,boom(),o2,.25)
mb=T0(23)-.4;add(fx,whoosh(5.0,90,1500,.8),mb,.3);add(fx,ping(86,2.4),w(23,'This takes')+.6,.08);add(fx,ping(93,2),w(23,'This takes')+.75,.05)
add(fx,rumble(T0(25)-T0(24),100),T0(24)-.4,.22)
hi=w(25,'Hidden')
for i in range(44):add(fx,mar([62,65,69,74,77,72][i%6],.8),hi-.3+i*.055,.05,-.5+i/44)
t=hi+2.6;i=0
while t<T0(26)-.3:add(fx,mar([62,65,69,74,77,72][i%6],.9),t,.10,.1);t+=.17;i+=1
sp=w(26,'Waves that fit')-.3;add(fx,whoosh(3.2,200,2600,.85),sp-1.0,.24)
for k in range(6):add(fx,ping([62,69,74,77,81,86][k],2),sp+1.9+k*.09,.06,-.6+k*.24)
b=w(27,'could break')+.15;add(fx,clack(2),b,.4);add(fx,clink(),b+.03,.10);n=w(27,"That's why")-.1;add(fx,whoosh(1.2,200,1800),n,.18);add(fx,clack(2),n+1.25,.4)
add(fx,rumble(T0(29)-T0(28),90),T0(28)-.4,.3);add(fx,whoosh(6,80,600,.5),T0(28),.16)
def bzz(d=.35):t=np.arange(int(d*SR))/SR;return np.sign(np.sin(2*np.pi*92*t))*rng.uniform(.4,1,len(t))*np.exp(-t*9)*np.minimum(1,t/.004)
for k in range(int(T0(29)/1.5)+1,int(T0(30)/1.5)+1):add(fx,filt(bzz(),1500),k*1.5,.10,r3.uniform(-.6,.6))
g=w(30,'each time')-.1
for k in range(3):add(fx,ping([69,74,81][k],1.8),(T0(30)-.1,g,g+.8)[k],.08)
add(fx,whoosh(4.2,90,1000,.7),T0(31)-.2,.24)
e1=w(33,'makes the wrong')-.2;add(fx,tone(147,147,e1-T0(32)+2),T0(32)-.4,.03)
for k in range(6):add(fx,ping([62,66,69,74,78,81][k],1.6),e1+.6*k,.07)
add(fx,clack(),e1+3.8,.3);add(fx,ping(86,3),e1+4.3,.09);add(fx,ping(90,3),e1+4.45,.07);add(fx,ping(93,3),e1+4.6,.05)
n=int(2.4*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4600)*np.exp(-t*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(mus[:,c]+.5*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');v=np.interp(np.arange(len(v)*2)/2,np.arange(len(v)),v);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V/=np.maximum(1,(lvl/.09)**.45);V/=np.abs(V).max();V*=.78
H=np.hanning(int(.7*SR));en=np.clip(fftconvolve((np.abs(V)>.02).astype(float),H/H.sum(),'same')*3,0,1);B=mus+.5*wet;B/=np.abs(B).max();F=fx/np.abs(fx).max()*.7
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
mix=np.stack([V,V],1)*.9+B*.44*(1-.70*en)[:,None]+F*(1-.35*en)[:,None];e=int(DUR*SR);k=int(1.8*SR);fo=np.ones(N);fo[e-k:e]=np.linspace(1,0,k)**1.4;fo[e:]=0;mix=np.tanh(mix*1.1*fo[:,None])/1.06
sf.write('out/mix.wav',mix[:e],SR);print('vo',rms(V[np.abs(V)>.02]),'music under',rms((B*.6*(1-.7*en)[:,None])[en>.5]),'music alone',rms((B*.6)[en<.1]),'fx',rms(F),'peak',np.abs(mix).max())
