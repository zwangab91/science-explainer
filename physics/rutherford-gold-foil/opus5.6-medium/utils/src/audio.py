import os;os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # run from the package folder
import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
SR=48000;TL=json.load(open('src/timeline.json'));L=TL['lines'];DUR=TL['dur'];N=int(DUR*SR)+SR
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
secs=[(0,T(3)-.2,D,.6,.25),(T(4)-.2,T(5)-.4,A,.9,.6),(T(5)-.4,T(8)-.3,A,.55,.65),(T(8)-.3,T(12)-.3,B,.55,.6),(T(12)-.3,T(13)-.2,D,.55,.35),(T(14)-.2,T(16)-.3,A,.7,.5),(T(16)-.3,T(18)-.3,B,.55,.75),(T(19)-.3,T(21)-.1,D,.7,.6),(T(21)+1.7,T(23)-.3,U,.95,.6),(T(23)-.3,T(25)-.3,A,.75,.65),(T(25)-.3,T(28)-.3,B,.55,.75),(T(28)-.3,T(29)-.3,U,.75,.85),(T(29)-.3,T(31)-.3,A,.9,.55),(T(31)-.3,T(32)-.3,B,.65,.7),(T(32)-.3,DUR,U,1.0,.75)]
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
# shots at the cloud
s0=T(1)+.75
for i in range(6):add(fx,zip_(),s0+i*.42+.5,.22,0)
for i in range(38):add(fx,zip_(),s0+2.9+i*.085,.10)
def back(t,g=1):add(fx,boom(),t,.5*g);add(fx,ping(57,2,2.5),t,.10*g);add(fx,ping(64,2,2.5),t,.08*g)
back(T(3)+.75);add(fx,whoosh(1.3,120,900,.96),T(3)+1.3,.4)
add(fx,boom(4),T(4)-.1,.45);q=E(4)+.5;add(fx,zip_(),q-.3,.15);back(q,.5)
for i in range(60):add(fx,click(),T(5)+4.6+i*.27+rng.uniform(0,.2),.03,rng.uniform(-.3,.3))
def ticks(a,b,r0,r1,g=.10):
    t=a
    while t<b:
        add(fx,ping(rng.choice([88,91,93,95]),.5,12),t,g*.45,rng.uniform(-.5,.5));add(fx,click(),t,g*.5);t+=rng.exponential(1/(r0+(r1-r0)*(t-a)/(b-a)))
ticks(T(7)+3.,T(8)-.5,2,7);ticks(T(11),T(12)-.4,12,14,.07)
for i in range(14):
    if T(9)+.7+i*.42<T(10)-.4:add(fx,zip_(),T(9)+.7+i*.42,.09,rng.uniform(-.4,.4))
add(fx,whoosh(5,90,600,.5),T(10)-.1,.22)
x=filt(nz(3),[200,900],'band');add(fx,x*env(len(x),.8,.8)[:,None],T(12)+3.3,.05)
for q in(.45,1.35,2.05):add(fx,ping(93,1.6,3.5),E(13)+q,.13);add(fx,ping(81,1.6,3.5),E(13)+q,.09);add(fx,boom(1.6,45),E(13)+q,.22)
add(fx,whoosh(2.8,150,1400,.3),T(14)+.1,.18)
h=T(15)+4.75;add(fx,whoosh(h-T(15)-.9,70,520,.55),T(15)+.9,.5);add(fx,thud(55),h,.7);add(fx,boom(2),h+.05,.4);x=filt(nz(.8),[1500,6000],'band');add(fx,x*env(len(x),.01,.7)[:,None],h,.10);add(fx,whoosh(1.75,80,1100,.97),h+.36,.75);add(fx,boom(3,30),h+2.08,.7)
b0=T(16)-.3+1.3;x=filt(nz(8.6),130)*3;add(fx,x*env(len(x),.5,1.2)[:,None],b0-.9,.16)
def pock():t=np.arange(int(.09*SR))/SR;fr=rng.uniform(900,1500);return np.sin(2*np.pi*fr*t)*np.exp(-t*70)
for i in range(120):add(fx,pock(),b0+1.0+5.6*rng.random()**.9,.10*rng.uniform(.3,1),rng.uniform(-.7,.7))
for i in range(70):add(fx,click(),T(17)+.1+i*.075,.03,rng.uniform(-.5,.5))
for i in range(90):add(fx,click(),T(17)+6.4+i*.036,.05,-.6+1.2*(i%15)/15)
h=T(18)+1.72;add(fx,whoosh(1.4,200,2000,.97),h-1.36,.4);back(h,1.3);add(fx,thud(60),h,.7)
e=T(20)
for t0,m in((T(19)+2.2,50),(e-.3,57),(e+.95,62),(e+1.95,65),(T(21)+.1,69)):
    n=int(1.6*SR);t=np.arange(n)/SR;add(fx,np.sin(2*np.pi*f(m)*t*(1+.05*t))*env(n,.5,1),t0,.05);add(fx,whoosh(1.4,200,1500,.6),t0,.14)
add(fx,boom(4),T(21)+1.3,.55);back(T(21)+1.75,.7)
add(fx,boom(4),T(22)-.3,.35);add(fx,ping(69,3,1.5),E(22)-.8,.06);add(fx,ping(76,3,1.5),E(22)-.8,.06)
for i in range(60):add(fx,zip_(),T(23)+i*.2,.035,rng.uniform(-.6,.6))
add(fx,whoosh(2.8,90,800,.6),T(24)-1.8,.3);back(E(24)-.75,.9)
for ts,n in((T(25)+2.7,90),(T(25)+4.6,90),(T(25)+6.15,90)):
    for i in range(0,n,2):add(fx,thud(rng.uniform(140,230))[:int(.15*SR)],ts+.27+i/n,.13*rng.uniform(.4,1),rng.uniform(-.7,.7))
for dt,m in((2,69),(4.6,72),(8.4,76)):add(fx,ping(m,2,3),T(26)+dt,.07)
add(fx,ping(64,3,2),T(27)+.6,.08);add(fx,boom(),T(27)+.6,.25)
for i in range(11):add(fx,ping(69+[0,3,5,7,10,12,15,17,19,22,24][i],1.4,4),T(28)+6.2+i*.4,.055,-.5+i*.1)
add(fx,whoosh(4.2,80,900,.55),T(29)+1.6,.3);x=filt(nz(3.2),[250,1100],'band');add(fx,x*env(len(x),.6,1.5)[:,None],T(29)-.3,.07)
x=filt(nz(6),[300,1500],'band');add(fx,x*env(len(x),1,1)[:,None],T(29)+4,.018)
add(fx,whoosh(3.6,80,900,.5),T(30)+3.5,.3);add(fx,ping(81,2.5,2),T(30)+6,.05);add(fx,ping(88,2.5,2),T(30)+6.2,.04)
for i in range(70):add(fx,zip_(),T(31)+.6+i*.13,.035,rng.uniform(-.6,.6))
add(fx,boom(3),E(31)-1.6,.35);[add(fx,ping(m,2.5,2),E(31)-1.2+k*.12,.06) for k,m in enumerate((69,73,76))]
for i in range(40):add(fx,zip_(),T(32)-.2+i*.17,.05,rng.uniform(-.5,.5))
back(E(32)-2.2,.8);add(fx,whoosh(3,100,900,.8),E(32)-2,.25);add(fx,ping(69,4,1),E(32)+.2,.07);add(fx,ping(76,4,1),E(32)+.4,.06)
n=int(3*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4200)*np.exp(-t*2.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(mus[:,c]+.7*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('work/vo.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N]
V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V=V/np.maximum(1,(lvl/.09)**.45);V/=np.abs(V).max();V*=.8
w=np.hanning(int(.7*SR));en=np.clip(fftconvolve((np.abs(V)>.02).astype(float),w/w.sum(),'same')*3,0,1)
Bm=mus+.5*wet;Bm/=np.percentile(np.abs(Bm),99.9);Fx=fx/np.percentile(np.abs(fx),99.95)*.5
mix=np.stack([V,V],1)*.9+Bm*.36*(1-.83*en)[:,None]+Fx*(1-.62*en)[:,None]
k=int(2.8*SR);e=int(DUR*SR);fo=np.ones(N);fo[e-k:e]=np.linspace(1,0,k)**1.4;fo[e:]=0
mix=np.tanh(mix*fo[:,None]);sf.write('work/mix.wav',mix[:e],SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice',r(V[en>.6]),'music under voice',r((Bm*.36*(1-.83*en)[:,None])[en>.6]),'fx under',r((Fx*.38)[en>.6]))
