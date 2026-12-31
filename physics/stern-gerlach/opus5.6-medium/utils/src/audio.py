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
T=lambda i:L[i]['t0'];E=lambda i:L[i]['t1'];MK=L[11]['tm']
A=[[45,57,60,64,71],[41,57,60,64,69],[48,55,60,64,67],[43,55,59,62,69]]   # Am9 F C G
B=[[38,57,62,65,69],[46,58,62,65,69],[41,57,60,65,67],[45,57,61,64,69]]
D=[[33,52,57,60,64],[33,53,57,60,65],[33,52,56,59,64],[33,52,57,60,64]]
U=[[41,57,60,64,69],[43,59,62,67,71],[45,60,64,69,72],[48,60,64,67,74]]
secs=[(0,T(1)-.2,A,.7,.45),(T(1)-.2,T(2)-.2,D,.5,.0),(T(2)-.2,T(3)-.4,A,1.0,.6),(T(3)-.4,T(5)-.3,B,.6,.65),(T(5)-.3,T(8)-.3,A,.5,.55),(T(8)-.3,T(10)-.4,B,.55,.75),(T(10)-.4,MK-.3,D,.6,.2),(MK-.3,T(13)-.3,U,.8,.55),(T(13)-.3,T(14)-.3,A,.65,.7),(T(14)-.3,T(16)-.3,B,.55,.75),(T(16)-.3,T(17)-.1,D,.6,.5),(T(17)+.2,T(19)-.4,A,.75,.5),(T(19)-.4,T(20)-.3,B,.6,.6),(T(20)-.3,T(21)-.2,U,.6,.8),(T(21)-.2,T(22)-.3,D,.65,.8),(T(22)-.3,T(23)-.3,A,.55,.6),(T(23)-.3,T(24)-.2,B,.55,.5),(T(24)-.2,T(26)-.3,U,.9,.6),(T(26)-.3,T(27)-.3,A,.65,.75),(T(27)-.3,DUR,U,1.0,.7)]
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
hash_=lambda i:(i*7919%13)%2

def hit(t,m=69,g=1):add(fx,ping(m,1.8,3),t,.09*g);add(fx,ping(m+7,1.8,3.5),t,.05*g)
def hum(a,b,g=.05,fr=60):
    n=int((b-a)*SR);t=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*fr*t)+.5*np.sin(4*np.pi*fr*t+1)+.25*np.sin(6*np.pi*fr*t))*env(n,.8,.8),a,g)
def air(a,b,lo,hi,g,at=.8,r=.8):x=filt(nz(b-a),[lo,hi],'band');add(fx,x*env(len(x),at,r)[:,None],a,g)
UP,DN,LF,RT=76,64,71,79
air(1,T(1)+1,300,1600,.05,2,1.6);add(fx,boom(4),T(1)+.9,.4)
air(T(2),T(3)-.5,900,4500,.03);hum(T(2)-.2,T(3)-.6,.05);add(fx,whoosh(1.6,200,2400,.8),T(2)+.6,.25);hit(T(2)+2.2,UP);hit(T(2)+2.35,DN);add(fx,boom(4),E(2)+.35,.6)
air(T(3)+2.5,T(4)-.2,90,500,.10,2);air(T(3)+5.4,T(5)-.5,900,4500,.03);hum(T(4)-.2,T(5),.05)
add(fx,whoosh(2.5,90,700,.5),T(5)-.3,.22);hum(T(5)+4,T(8)-.4,.045)
for i in range(8):add(fx,ping(81+i%3*3,.8,7),T(5)+4.3+i*.12,.03,-.5+i*.14)
hit(T(6)+4.2,69,.6);hit(T(6)+5.6,69,.6);hit(T(7)+.5,72,.8)
for k,m in((2.95,UP),(5.15,DN),(7.35,72)):add(fx,whoosh(1.9,300,2600,.45),T(7)+k,.22);hit(T(7)+k+1.5,m,.8)
for i in range(110):
    t0=T(9)+.3+3.0*(i/110)**.7;add(fx,click(),t0,.05,rng.uniform(-.3,.6))
air(T(10)-.5,E(10)+.3,1500,6000,.018);air(T(10)+5,E(10)+1,150,700,.05,1.5,1.5);add(fx,whoosh(3.6,80,900,.8),E(10)-3.2,.25)
add(fx,boom(4),MK-.3,.5);hit(MK+.1,69);hit(MK+.3,76)
for i in range(14):hit(T(12)+i*.36,UP if hash_(i) else DN,.35)
hum(T(12)-.3,T(14)-.4,.04)
for a,b in((2.0,4.0),(7.0,8.0),(8.5,9.6)):air(T(13)+a,T(13)+b,120,700,.12,.3,.3);add(fx,thud(65),T(13)+b-.05,.35);hit(T(13)+b+.15,72,.7)
hum(T(14)-.3,T(19)-.4,.035)
for i in range(6):hit(T(14)+4.4+i*.4,UP,.45)
air(T(15)+.2,T(15)+1.9,120,700,.12,.3,.3);add(fx,thud(65),T(15)+1.85,.35);hit(T(15)+2.0,LF);hit(T(15)+2.8,RT)
hit(T(16)+4.3,UP,.8);h=T(17)+.35;add(fx,boom(4),h,.75);add(fx,thud(55),h,.5);hit(h,DN,1.4)
add(fx,whoosh(3,90,800,.5),T(18)+.4,.2)
air(T(19)+3.3,T(19)+7,300,1300,.03)
for i in range(23):add(fx,ping(84-i%7,.7,8),T(19)+9.4+1.5*rng.random(),.035,rng.uniform(-.6,.6))
add(fx,boom(3),T(19)+11.7,.35);hit(T(19)+12,UP)
n=int((T(22)-T(20)-.6)*SR);t=np.arange(n)/SR;q=np.clip((t-(T(21)-T(20))-1.0)/4.4,0,1);w=50+18*np.clip((t-5)/4.5,0,1)+240*q**2;ph=2*np.pi*np.cumsum(w)/SR;add(fx,(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*env(n,1.5,.6)*(.4+.6*q),T(20),.075)
add(fx,whoosh(1.2,300,4000,.6),T(21)+1.0,.3);add(fx,thud(60),T(21)+5.6,.6);add(fx,boom(3),T(21)+5.6,.5)
air(T(22)+.6,T(22)+2.3,200,1400,.06,.4,.3)
f0=E(23)-.55;add(fx,whoosh(.9,200,3000,.7),f0-.5,.35);add(fx,thud(80),f0+.1,.5)
for i in range(12):add(fx,ping(88-i,.6,9),f0-.1+i*.035,.03,-.6+i*.1)
add(fx,boom(4),T(24)+.1,.4);air(T(24),T(25)+4,180,600,.03,1,1.5)
hit(T(25)+5,UP,.8);hit(T(25)+5.9,DN,.8)
add(fx,thud(150)[:int(.2*SR)],T(26)-.1,.35);hit(T(26)+2.4,79,.6)
for i in range(26):add(fx,thud(110)[:int(.12*SR)],T(26)+6.6+i*.21,.16*min(1,(i+1)/5))
hit(T(27)+3.1,76,.8);air(T(27),E(27),300,1600,.035)
k=[1,-1,-1,1,-1,1,1]
for i in range(26):
    s0=T(28)-1.6+i*.42*(.55 if i>5 else 1)+(.95 if i>5 else 0)+8.36/3.4;sg=k[i%7]*(-1 if (i>6 and i%3==0) else 1)
    if T(28)-.3<s0<E(28)+1:hit(s0,UP if sg>0 else DN,.75 if i<7 else .4)
add(fx,boom(5),E(28)+.2,.5)
n=int(3*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4200)*np.exp(-t*2.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(mus[:,c]+.7*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N]
V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V=V/np.maximum(1,(lvl/.09)**.45);V/=np.abs(V).max();V*=.8
w=np.hanning(int(.7*SR));en=np.clip(fftconvolve((np.abs(V)>.02).astype(float),w/w.sum(),'same')*3,0,1)
Bm=mus+.5*wet;Bm/=np.percentile(np.abs(Bm),99.9);Fx=fx/np.percentile(np.abs(fx),99.95)*.5
mix=np.stack([V,V],1)*.9+Bm*.36*(1-.83*en)[:,None]+Fx*(1-.62*en)[:,None]
k=int(2.8*SR);e=int(DUR*SR);fo=np.ones(N);fo[e-k:e]=np.linspace(1,0,k)**1.4;fo[e:]=0
mix=np.tanh(mix*fo[:,None]);sf.write('out/mix.wav',mix[:e],SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice',r(V[en>.6]),'music under voice',r((Bm*.36*(1-.83*en)[:,None])[en>.6]),'fx under',r((Fx*.38)[en>.6]))
