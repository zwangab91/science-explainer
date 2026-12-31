import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
SR=48000;TL=json.load(open('app/timeline.json'));L=TL['lines'];DUR=TL['dur'];N=int(DUR*SR)+SR
rng=np.random.default_rng(1);mus=np.zeros((N,2));fx=np.zeros((N,2))
f=lambda m:440*2**((m-69)/12)
def filt(x,fc,k='low',o=2):return sosfilt(butter(o,np.array(fc)/(SR/2),k,output='sos'),x,axis=0)
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR));x=x[:max(0,len(b)-i)]
    if x.ndim==1:x=np.stack([x*np.sqrt(.5*(1-pan)),x*np.sqrt(.5*(1+pan))],1)
    b[i:i+len(x)]+=x*g
def env(n,a,r):
    e=np.ones(n);A=min(n,int(a*SR));R=min(n,int(r*SR));e[:A]=.5-.5*np.cos(np.pi*np.arange(A)/A);e[-R:]*=.5+.5*np.cos(np.pi*np.arange(R)/R);return e
def pad(m,d):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for c in(0,1):
        for dt in(-.05,0,.06):
            w=f(m+dt*(1 if c else -1));ph=rng.random()*6.28
            for h in range(1,6):o[:,c]+=np.sin(2*np.pi*w*h*t+ph*h+.4*np.sin(2*np.pi*.11*t+c))/h**2/3
    return o*env(n,2,2.4)[:,None]
def pluck(m):
    n=int(3*SR);t=np.arange(n)/SR;w=f(m);o=sum(np.sin(2*np.pi*w*h*np.sqrt(1+.0005*h*h)*t)*np.exp(-t*(1.2+.8*h))/h**1.4 for h in range(1,8));return o*np.minimum(1,t/.004)
T=lambda i:L[i]['t0'];E=lambda i:L[i]['t1']
A=[[45,57,60,64,71],[41,57,60,64,69],[48,55,60,64,67],[43,55,59,62,69]]   # Am9 F C G
B=[[38,57,62,65,69],[46,58,62,65,69],[41,57,60,65,67],[45,57,61,64,69]]
D=[[33,52,57,60,64],[33,53,57,60,65],[33,52,56,59,64],[33,52,57,60,64]]
U=[[41,57,60,64,69],[43,59,62,67,71],[45,60,64,69,72],[48,60,64,67,74]]
imp=E(8)+1.25
secs=[(0,T(3)-.3,A,.7,.6),(T(3)-.3,T(4)-.3,U,1.05,.7),(T(4)-.3,T(5)-.3,B,.75,.7),(T(5)-.3,T(6)-.3,D,.6,.6),(T(6)-.3,T(7)-.4,U,.8,.8),(T(7)-.4,T(8)-.3,A,.9,.8),(T(8)-.3,imp-.35,D,1.0,.3),
(imp+2.6,T(10)-.4,D,.5,.35),(T(10)-.4,T(11)-.4,B,.55,.75),(T(11)-.4,T(12)-.2,A,.6,.7),(T(12)-.2,T(13)-.4,D,.6,.4),(T(13)-.4,T(15)-.4,B,.6,.5),(T(15)-.4,T(16)-.4,U,.85,.8),(T(16)-.4,T(17)-.4,A,.75,.7),(T(17)-.4,T(18)-.4,D,.85,.5),
(T(18)-.4,T(20)-.4,A,.5,.35),(T(20)-.4,T(21)-.4,B,.85,.55),(T(21)-.4,T(22)-.4,D,.6,.6),(T(22)-.4,T(23)-.2,B,.7,.8),(T(23)-.2,T(24)-.5,U,1.1,.8),(T(24)-.5,T(25)-.4,A,.85,.6),(T(25)-.4,T(26)-.3,B,.7,.65),(T(26)-.3,DUR,U,1.0,.75)]
for a,b,ch,pg,pl in secs:
    n=max(1,round((b-a)/5.6));d=(b-a)/n
    for i in range(n):
        c=ch[i%4] if not(b==DUR and i==n-1) else [33,57,64,69,71]
        for m in c[1:]:add(mus,pad(m,d+2),a+i*d-.3,.10*pg)
        s=np.arange(int((d+1)*SR))/SR;add(mus,(np.sin(2*np.pi*f(c[0])*s)+.4*np.sin(4*np.pi*f(c[0])*s))*env(len(s),.8,1.2),a+i*d,.17*pg)
        pat=[1,3,2,4,3,1,4,2];st=d/16
        for k in range(16):
            if rng.random()<.2 and k%4:continue
            tt=a+i*d+k*st
            if tt<DUR-3.5:add(mus,pluck(c[pat[k%8]]+12+(12 if k%8==6 else 0)),tt,.06*pl*rng.uniform(.6,1),rng.uniform(-.6,.6))
mus=filt(mus,4800)
nz=lambda d:rng.standard_normal((int(d*SR),2))
def whoosh(d,lo=200,hi=1800,pk=.7):
    x=nz(d);t=np.linspace(0,1,len(x));e=np.where(t<pk,(t/pk)**2.2,((1-t)/(1-pk))**1.5)[:,None];return filt(filt(x,[lo,hi],'band'),hi)*e
def boom(d=3.,b=36):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(b*t+30*(1-np.exp(-t*6))/6))*np.exp(-t*1.6)*np.minimum(1,t/.008)
def thud(fr=70):t=np.arange(int(.6*SR))/SR;return np.sin(2*np.pi*(fr*t+1.4*(1-np.exp(-t*30))))*np.exp(-t*12)+filt(rng.standard_normal(len(t)),900)*np.exp(-t*45)*.6
def ping(m,d=1.2,k=5):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f(m)*t)+.3*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*8))*np.exp(-t*k)*np.minimum(1,t/.002)
def zip_(g=1):return whoosh(.5,700,4200,.4)*g
def click():t=np.arange(int(.06*SR))/SR;return (np.sin(2*np.pi*rng.uniform(1800,2800)*t)+.5*rng.standard_normal(len(t)))*np.exp(-t*110)
F=lambda i,q:T(i)+(E(i)-T(i))*q
def shim(a,b,r,g):
    t=a
    while t<b:add(fx,whoosh(rng.uniform(.25,.5),1800,6500,.45),t,g*rng.uniform(.4,1),rng.uniform(-.8,.8));t+=rng.exponential(1/r)
def wind(a,b,lo,hi,g,at=.8,re=.8):x=filt(nz(b-a),[lo,hi],'band');add(fx,x*env(len(x),at,re)[:,None],a,g)
wind(0,T(3),150,700,.035);shim(F(1,.05),T(3)-.3,7,.05);shim(F(1,.45),T(2)-.3,9,.05)
add(fx,whoosh(2.2,100,1200,.9),T(3)-1.5,.3);add(fx,boom(4,33),E(3)+.0,.6);[add(fx,ping(m,4,1.1),E(3)+.1+i*.12,.09) for i,m in enumerate((57,64,69,76))]
wind(T(4)-.4,T(5)-.3,60,320,.16);tc=F(4,.62);add(fx,whoosh(2.4,150,1500,.97),tc-2.35,.4);add(fx,boom(3,40),tc,.9);add(fx,thud(60),tc,.7);add(fx,ping(62,2,2.5),F(4,.80),.10);v=F(4,.93);add(fx,whoosh(1.6,600,4200,.35),v-.1,.35);add(fx,ping(81,2.5,2),v,.10)
wind(T(5)-.3,T(7)-.6,50,220,.12)
for i in range(110):add(fx,click(),T(5)+1.3+9.2*rng.random(),.035,rng.uniform(-.6,.6))
g=T(6)+.35;add(fx,whoosh(2.6,500,3800,.8),g-.1,.32);add(fx,ping(81,2.4,2),g,.09);add(fx,ping(88,3,1.6),g+2.32,.11);add(fx,boom(2.5,45),g+2.32,.3)
wind(T(7)-.5,T(8)-.3,300,1500,.05,1,1);shim(T(7),T(8)-.3,5,.05);add(fx,ping(76,2,2),F(7,.6),.06);add(fx,ping(83,2,2),F(7,.66),.06)
a=F(8,.5);x=filt(nz(imp-a),[90,1600],'band');x=x*(np.linspace(0,1,len(x))**2.2)[:,None]*env(len(x),.02,.012)[:,None];add(fx,x,a,1.1);t_=np.arange(int((imp-a)*SR))/SR;add(fx,np.sin(2*np.pi*(38*t_+3.2*t_**2))*(t_/t_[-1])**2*env(len(t_),.02,.012),a,.35)
add(fx,ping(88,3.5,1.2),imp+.9,.04)
for i in range(8):add(fx,zip_(),T(10)+.5+i*1.1+.3,.11,.4)
for i in range(9):add(fx,zip_(),F(10,.5)+i*.42,.10,-.4);add(fx,thud(110),F(10,.5)+i*.42+.42,.28,-.4)
for i in range(16):add(fx,thud(rng.uniform(75,120)),T(11)+.7+i*.62,.13,rng.uniform(-.3,.3))
add(fx,whoosh(3,500,3000,.5),T(12)-.1,.12);add(fx,whoosh(3,500,3000,.5),T(12)+3.2,.12);add(fx,ping(93,1.6,3),F(12,.28),.05);add(fx,boom(4,32),F(12,.85),.4)
wind(T(13)-.4,T(14),60,260,.10);add(fx,ping(88,2.5,2.2),F(13,.6),.09);shim(T(14)-.2,T(15)-.4,12,.08)
p0=T(15)+.9;add(fx,whoosh(8,120,900,.5),p0-.2,.25)
for q,m in((.17,57),(.31,53),(.50,45),(.70,69)):add(fx,ping(m,2.4,2.2),F(15,q),.10);add(fx,boom(1.6,40 if m!=45 else 32),F(15,q),.18)
shim(T(16),T(17)-.5,9,.05)
for i in range(3):add(fx,ping(81+i*3,2,2.6),F(16,.62)+i*.42,.12);add(fx,thud(90),F(16,.62)+i*.42,.25)
add(fx,whoosh(5.5,70,700,.7),F(17,.2),.4);add(fx,boom(4,31),F(17,.82),.45);add(fx,ping(69,3,1.5),F(17,.82),.08);shim(T(17),F(17,.5),6,.05)
wind(T(18)-.5,T(20)-.4,200,600,.012)
for i in range(18):
    q=T(18)+i*1.0
    if q<T(20)-1:add(fx,click(),q,.022,-.5)
for i in range(4):
    x=filt(nz(1.7),[250,900],'band');add(fx,x*env(len(x),.8,.8)[:,None],T(18)+i*4.2,.030 if i%2==0 else .024)
shim(F(18,.45),T(20)-.6,8,.035);h=F(19,.62);add(fx,ping(84,2.2,2.4),h,.12);add(fx,thud(100),h,.12)
for i in range(7):
    t=np.arange(int(.35*SR))/SR;add(fx,np.sin(2*np.pi*(rng.uniform(700,1100)*t+500*t*t))*np.exp(-t*14),T(20)+.4+i*1.75+rng.uniform(0,.8),.05,rng.uniform(-.7,.7))
wind(T(20)-.4,T(22)-.5,70,260,.07,1,1);add(fx,boom(3.5,34),F(20,.62),.35)
e=F(21,.30);add(fx,whoosh(2.4,500,3200,.97),e-2.35,.3);add(fx,boom(2.5,48),e,.55);add(fx,ping(76,3,1.4),e,.12);add(fx,whoosh(1.8,900,5000,.6),e,.22)
for i in range(60):add(fx,ping(rng.choice([88,91,93,95,98]),.5,11),e+1.05+rng.exponential(.35),.03,rng.uniform(-.7,.7))
t0_=T(22)+1.0;t1_=E(22)+1.6
for i in range(150):
    q=(i/150)**.55;add(fx,ping(rng.choice([81,84,88,91,93]),.6,9),t0_+q*(t1_-t0_),.028*rng.uniform(.4,1),rng.uniform(-.8,.8))
add(fx,whoosh(4,90,900,.95),T(23)-4,.3);add(fx,boom(4,33),T(23)+.05,.7);[add(fx,ping(m,4,1.1),T(23)+.1+i*.1,.08) for i,m in enumerate((57,64,69,73,76))]
add(fx,whoosh(4,200,1800,.35),T(24)-.6,.22);shim(T(25),T(26)-.4,8,.05);add(fx,whoosh(4,90,800,.6),F(25,.35),.22)
wind(T(26)-.3,DUR,150,700,.035);shim(T(26)-.2,DUR-2,8,.05);add(fx,ping(69,4,1),E(26)+.25,.08);add(fx,ping(76,4,1),E(26)+.45,.07);add(fx,boom(4),E(26)+.2,.4)
n=int(3*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4200)*np.exp(-t*2.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(mus[:,c]+.7*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N]
V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V=V/np.maximum(1,(lvl/.09)**.45);V/=np.abs(V).max();V*=.8
w=np.hanning(int(.7*SR));en=np.clip(fftconvolve((np.abs(V)>.02).astype(float),w/w.sum(),'same')*3,0,1)
Bm=mus+.5*wet;Bm/=np.percentile(np.abs(Bm),99.9);Fx=fx/np.percentile(np.abs(fx),99.95)*.5
mix=np.stack([V,V],1)*.9+Bm*.36*(1-.83*en)[:,None]+Fx*(1-.62*en)[:,None]
k=int(2.8*SR);e=int(DUR*SR);fo=np.ones(N);fo[e-k:e]=np.linspace(1,0,k)**1.4;fo[e:]=0
i0=int((imp-.004)*SR);i1=int((imp+.12)*SR);i2=int((T(9)+2.2)*SR);gt=np.ones(N);gt[i0:i1]=np.linspace(1,0,i1-i0);gt[i1:i2-SR]=0;gt[i2-SR:i2]=np.linspace(0,1,SR);bed=mix-np.stack([V,V],1)*.9;mix=np.stack([V,V],1)*.9+bed*gt[:,None]
mix=np.tanh(mix*fo[:,None]);sf.write('out/mix.wav',mix[:e],SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice',r(V[en>.6]),'music under voice',r((Bm*.36*(1-.83*en)[:,None])[en>.6]),'fx under',r((Fx*.38)[en>.6]))
