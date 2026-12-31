import numpy as np,soundfile as sf,json
from scipy.signal import fftconvolve,butter,sosfilt
from cues import *
SR=48000;DUR=json.load(open('web/timeline.json'))['dur'];N=int(DUR*SR)+SR;rng=np.random.default_rng(4);mus=np.zeros((N,2));fx=np.zeros((N,2))
f=lambda m:440*2**((m-69)/12)
def filt(x,fc,k='low',o=2):return sosfilt(butter(o,np.array(fc)/(SR/2),k,output='sos'),x,axis=0)
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR));x=x[:max(0,len(b)-i)]
    if x.ndim==1:x=np.stack([x*np.sqrt(.5*(1-pan)),x*np.sqrt(.5*(1+pan))],1)
    b[i:i+len(x)]+=x*g
def env(n,a,r):
    e=np.ones(n);A=min(n//2,int(a*SR));R=min(n//2,int(r*SR));e[:A]=.5-.5*np.cos(np.pi*np.arange(A)/A);e[-R:]*=.5+.5*np.cos(np.pi*np.arange(R)/R);return e
def pad(m,d):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for c in(0,1):
        for dt in(-.06,.07):
            q=f(m+dt*(1 if c else -1));ph=rng.random()*6.28
            for h in range(1,6):o[:,c]+=np.sin(2*np.pi*q*h*t+ph*h+.3*np.sin(2*np.pi*.13*t+c))/h**2/2
    return o*env(n,2,2.4)[:,None]
def pizz(m,v=1):
    n=int(1.1*SR);t=np.arange(n)/SR;q=f(m);o=sum(np.sin(2*np.pi*q*h*np.sqrt(1+.0006*h*h)*t+h)*np.exp(-t*(4+2.2*h))/h**1.1 for h in range(1,9));return (o+rng.standard_normal(n)*np.exp(-t*260)*.15)*v*np.minimum(1,t/.002)
def cel(m,v=1):
    n=int(2.6*SR);t=np.arange(n)/SR;q=f(m);return v*(np.sin(2*np.pi*q*t)*np.exp(-t*1.9)+.28*np.sin(2*np.pi*4*q*t)*np.exp(-t*5)+.1*np.sin(2*np.pi*10*q*t)*np.exp(-t*14))*np.minimum(1,t/.002)
# D minor, sly 3/4 waltz with pizzicato bass (cat) and celesta
A=[[38,53,57,62],[34,53,58,62],[43,55,58,62],[33,52,55,61]];B=[[38,53,57,64],[36,52,55,60],[34,50,53,57],[33,52,57,61]];M=[[34,53,57,62],[41,53,57,60],[36,52,55,60],[38,54,57,62]]
s=[(0,T0(2)-.5,A,.7,.5,.5),(T0(2)-.5,T0(6)-.45,A,.45,1,.8),(T0(6)-.45,T0(8)-.4,B,.8,.25,.8),(T0(8)-.4,T0(10)-.45,A,.7,.7,.35),(T0(10)-.45,T0(15)-.4,A,.45,.95,.9),(T0(15)-.4,T0(19)-.4,B,.75,.45,.7),(T0(19)-.4,T0(22)-.4,A,.8,.8,.55),(T0(22)-.4,T0(25)-.4,B,.8,.3,.7),(T0(25)-.4,T0(26)-.35,M,.75,.6,.9),(T0(26)-.35,DUR,M,.8,.9,1)]
mel=[(0,74),(1,77),(2,81),(3,79),(4,77),(5,74),(6,73),(8,76)]
for a,b,ch,pg,pz,ce in s:
    bar=1.9;n=max(1,round((b-a)/bar));d=(b-a)/n;be=d/3
    for i in range(n):
        c=ch[(i//2)%4];tt=a+i*d
        if b==DUR and i>=n-2:c=M[3]
        if i%2==0:
            for m in c[1:]:add(mus,pad(m,min(2*d,b-tt+.8)+2),tt-.25,.085*pg)
            z=np.arange(int((2*d+1)*SR))/SR;add(mus,(np.sin(2*np.pi*f(c[0])*z)+.4*np.sin(4*np.pi*f(c[0])*z))*env(len(z),.8,1.2),tt,.13*pg)
        if tt<DUR-2.5:
            add(mus,pizz(c[0]+12,1),tt,.30*pz,-.15)
            for k in(1,2):
                for m in c[2:]:add(mus,pizz(m,.8),tt+k*be,.11*pz,.2)
            q=[c[1]+24,c[3]+12,c[2]+24,c[3]+24,c[2]+12]
            for k in range(3):
                if rng.random()<.55:add(mus,cel(q[(i*3+k*2)%5],rng.uniform(.6,1)),tt+k*be+(be/2 if rng.random()<.25 else 0),.075*ce,rng.uniform(-.5,.5))
mus=filt(mus,6500)
nz=lambda d:rng.standard_normal((int(d*SR),2))
def whoosh(d,lo=200,hi=1800,pk=.6):
    x=nz(d);t=np.linspace(0,1,len(x));e=np.where(t<pk,(t/pk)**2.2,((1-t)/(1-pk))**1.5)[:,None];return filt(x,[lo,hi],'band')*e
def boom(d=3):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(36*t+28*(1-np.exp(-t*5))/5))*np.exp(-t*1.6)*np.minimum(1,t/.01)
def click(g=1):t=np.arange(int(.03*SR))/SR;return (rng.standard_normal(len(t))*np.exp(-t*420)+np.sin(2*np.pi*2100*t)*np.exp(-t*260))*g
def ping(m,d=1.6):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f(m)*t)*np.exp(-t*4)+.3*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*9)
def metal(g=1,b=190):
    t=np.arange(int(1.8*SR))/SR;return g*sum(np.sin(2*np.pi*b*r*t+r)*np.exp(-t*(3+1.5*r))/(1+.4*r) for r in(1,1.71,2.43,3.17,4.6,6.1))+.5*filt(rng.standard_normal(len(t)),700)*np.exp(-t*30)
def glass():
    o=np.zeros(int(1.4*SR))
    for _ in range(46):
        q=rng.uniform(2200,9000);t0=rng.exponential(.12);k=int(min(t0,1)*SR);t=np.arange(len(o)-k)/SR;o[k:]+=np.sin(2*np.pi*q*t)*np.exp(-t*rng.uniform(14,45))*rng.uniform(.1,.5)
    t=np.arange(len(o))/SR;return o+rng.standard_normal(len(o))*np.exp(-t*50)*1.2
def meow(d=.75,g=1):
    t=np.arange(int(d*SR))/SR;u=t/d;p=520+260*np.sin(np.pi*np.minimum(1,u*1.15))**1.2-120*u;ph=2*np.pi*np.cumsum(p*(1+.008*np.sin(2*np.pi*7*t)))/SR;s=sum(np.sin(ph*h)/h**.8 for h in range(1,13));F1=lambda c,w:filt(s,[c-w,c+w],'band')
    k=np.clip(u*3,0,1);o=F1(700,180)*(1-.5*k)+F1(1250,260)*k*1.2+.5*F1(2900,400);return g*o*np.sin(np.pi*u**.7)**.8
def purr(d):
    t=np.arange(int(d*SR))/SR;x=filt(rng.standard_normal(len(t)),[60,420],'band');return x*(.35+.65*np.clip(np.sin(2*np.pi*25*t),0,1)**2)*(.6+.4*np.sin(2*np.pi*.55*t))*env(len(t),.6,1.2)
add(fx,boom(),.1,.3);add(fx,filt(meow(.8),2200),T1(0)+.02,.10,-.2);tb=w(1,'alive and dead');add(fx,whoosh(2.2,300,2600,.6),tb-1.1,.22);add(fx,boom(),T1(1)+.5,.45);add(fx,ping(86),T1(1)+.6,.05)
add(fx,meow(.55),T1(2)+.02,.08,-.1)
sp=w(3,'and a tiny');add(fx,whoosh(1.6,150,1200),sp-.4,.18)
t=sp+1.2
while t<w(4,'decays'):add(fx,click(),t,.05,.2);t+=rng.exponential(.55)
td,tc,th,tf=w(4,'decays'),w(4,'a detector'),w(4,'a hammer'),w(4,'a flask');add(fx,ping(93,.8),td,.07)
for k in range(9):add(fx,click(1.5),tc+.02+k*.045+rng.random()*.02,.13)
add(fx,whoosh(.6,200,2000,.95),tf-.25,.3);add(fx,metal(.3,260),tf+.33,.25);add(fx,glass(),tf+.35,.12)
for k in range(5):add(fx,click(.8),T0(5)+.0+k*.4,.07)
add(fx,ping(81),w(5,'The odds')+.5,.08)
for k in range(5):add(fx,whoosh(2.6,120,700,.35),T0(6)+k*2.2,.10,(-1)**k*.4)
add(fx,ping(86),w(7,'superposition'),.06)
for i,q in enumerate(('If the atom','the detector','So the hammer')):add(fx,whoosh(1.3,250,1700),w(8,q)-.4,.15);add(fx,ping(74+3*i),w(8,q)+.1,.06)
add(fx,boom(),T0(9)-.1,.5)
add(fx,metal(.12,520),w(10,'like a coin')+.75,.12);t=np.arange(int(.9*SR))/SR;add(fx,ping(96,.9),T1(10)+.1,.07)
def hits(a,b,r0,r1,g=.022):
    t=a
    while t<b:u=(t-a)/(b-a);t+=rng.exponential(1/(r0+(r1-r0)*u));add(fx,ping(rng.choice([86,89,93,98]),.25),t,g*(1-.4*u),rng.uniform(-.6,.6))
te=w(11,'Send')
for x in(te+1.6,te+2.7,T0(12)+1.05,T0(12)+1.65,T0(12)+2.15,T0(13)+1.2,T0(13)+1.85,T0(13)+2.4):add(fx,whoosh(.95,300,1500,.85),x-.95,.10);add(fx,ping(93,.5),x,.06)
hits(T0(12)+2.5,T0(13)-.5,4,14);hits(T0(13)+2.7,T0(14)+1,4,14)
for x in(w(14,'So')+.9,w(14,'It leaves')):add(fx,ping(81),x,.06)
hb=T0(16)+1;add(fx,whoosh(1.6,300,1600,.8),hb-1.3,.14);add(fx,ping(91,1.2),hb,.10);add(fx,ping(84,1.2),hb+.68,.09)
hits(T0(17)+.6,T1(18),2,9,.018);add(fx,boom(),w(18,'decoherence'),.3)
a=w(19,'Every billionth')
x=filt(nz(T1(19)-a+.4),[1800,7000],'band');add(fx,x*env(len(x),4,.4)[:,None]*(.5+.5*rng.random((len(x)//600+1,1)).repeat(600,0)[:len(x)]),a,.055);add(fx,boom(),a+.4,.3)
add(fx,whoosh(2.4,100,600,.5),w(20,'and the')-.8,.3);x=filt(nz(3.6),160);add(fx,x*env(len(x),.8,.8)[:,None],w(20,'and the'),.35)
add(fx,metal(.35,120),T1(21)+.35,.22)
add(fx,ping(79),w(23,'you find'),.06,-.5);add(fx,ping(75),w(23,'and not'),.06,.5);add(fx,whoosh(1.6,200,1400,.3),w(24,'simply')-.2,.15,.4);add(fx,whoosh(1.8,200,2000,.7),w(24,'Maybe both')-.2,.18)
add(fx,whoosh(3.2,120,900,.6),w(25,'reported it')-.4,.3);add(fx,boom(),w(25,'reported it')+2.2,.25)
add(fx,whoosh(1.9,250,1500,.6),T0(27)-.2,.12);add(fx,whoosh(1.9,250,1500,.6),T0(27)+1.8,.12)
lo=w(28,'everything')-.2;t=np.arange(int(1.3*SR))/SR;add(fx,filt(rng.standard_normal(len(t)),[180,900],'band')*env(len(t),.2,.5)*(.6+.4*np.sin(2*np.pi*(9+8*t)*t)),lo,.16);add(fx,metal(.22,150),lo+1.4,.10);add(fx,meow(.7),T1(28)+1.15,.13,-.1);add(fx,purr(4.2),T1(28)+1.6,.30,-.1)
n=int(2.8*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4600)*np.exp(-t*2.4)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(mus[:,c]+.6*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');v=np.interp(np.arange(len(v)*2)/2,np.arange(len(v)),v);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V/=np.maximum(1,(lvl/.09)**.45);V/=np.abs(V).max();V*=.78
H=np.hanning(int(.7*SR));en=np.clip(fftconvolve((np.abs(V)>.02).astype(float),H/H.sum(),'same')*3,0,1);B=mus+.5*wet;B/=np.abs(B).max();F=fx/np.abs(fx).max()*.75
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
mix=np.stack([V,V],1)*.9+B*.62*(1-.70*en)[:,None]+F*(1-.3*en)[:,None];e=int(DUR*SR);k=int(1.8*SR);fo=np.ones(N);fo[e-k:e]=np.linspace(1,0,k)**1.4;fo[e:]=0;mix=np.tanh(mix*1.1*fo[:,None])/1.02
sf.write('out/mix.wav',mix[:e],SR);print('vo',rms(V[np.abs(V)>.02]),'music under voice',rms((B*.62*(1-.7*en)[:,None])[en>.5]),'music alone',rms((B*.62)[en<.1]),'fx',rms(F),'peak',np.abs(mix).max())
