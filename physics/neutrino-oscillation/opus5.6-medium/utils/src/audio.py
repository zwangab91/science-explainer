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
B2=lambda i:T(i)-.35
secs=[(0,B2(2),D,.8,.45),(B2(2),B2(3),U,.9,.7),(B2(3),B2(4),B,.7,.8),(B2(4),B2(6),D,.75,.4),(B2(6),B2(7),A,.55,.6),(B2(7),B2(8),B,.7,.6),(B2(8),B2(9),D,.7,.4),(B2(9),B2(10),A,.75,.75),(B2(10),B2(11),U,.95,.8),(B2(11),B2(12)+.4,A,.45,.35),(B2(12)+.4,B2(14),U,.8,.9),(B2(14),B2(15),B,.9,.85),(B2(15),B2(17),A,.8,.8),(B2(17),B2(18),U,.85,.8),(B2(18),B2(19),D,.85,.45),(B2(19),B2(20),B,.6,.45),(B2(20),B2(21),U,1.15,.95),(B2(21),B2(23),A,.8,.8),(B2(23),B2(25),B,.8,.7),(B2(25),DUR,U,1.0,.75)]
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

# mine: lift hum, rattle, cavern air, drips
x=filt(nz(6.4),[45,240],'band');add(fx,x*env(len(x),1.2,.7)[:,None],.3,.35)
for i in range(26):add(fx,thud(rng.uniform(90,130)),2.4+i*.155,.05,rng.uniform(-.3,.3))
add(fx,boom(3,36),6.6,.6);wind(6.4,T(2)-.3,90,420,.05)
for i in range(5):add(fx,ping(rng.uniform(88,97),.7,9),7.2+i*1.7+rng.random(),.035,rng.uniform(-.7,.7))
shim(F(1,.1),T(2)-.4,7,.05);h=E(1)+.35;add(fx,whoosh(1.8,100,1200,.9),h-1.6,.3);add(fx,boom(4,33),h,.7);[add(fx,ping(m,4,1.1),h+.1+i*.12,.10) for i,m in enumerate((57,64,69,76))]
wind(T(2)-.3,T(3)-.4,150,700,.035);shim(F(2,.15),T(3)-.5,9,.05)
h=F(3,.27);add(fx,whoosh(1.6,300,3000,.97),h-1.5,.32);add(fx,boom(2,55),h,.6);add(fx,ping(81,2.4,2.2),h,.13)
q=F(3,.6)
for i in range(46):
    t=np.arange(int(.12*SR))/SR;add(fx,np.sin(2*np.pi*(rng.uniform(350,900)*t+1800*t*t))*np.exp(-t*30),q-.4+rng.random()*4,.05,rng.uniform(-.7,.7))
for i in range(3):add(fx,ping(76+i*3,1.4,4),F(4,.16)+i*.3,.13)
add(fx,ping(76,1.8,3),F(4,.83),.15);add(fx,boom(3,34),F(4,.97),.45)
for i in range(15):add(fx,click(),F(5,.45)+i*(E(5)-F(5,.45))/15,.05)
add(fx,whoosh(.45,900,5000,.4),F(6,.93),.16);add(fx,whoosh(.45,900,5000,.4),F(7,.92),.16)
# the Sun ringing: slow bell made of the same three beats as the picture (5.2, 6.6, 4.3 rad/s), pitched up to be audible
g0=F(7,.33)-.1;t=np.arange(int(5.2*SR))/SR
for k_,(a_,w_) in enumerate(((110,5.2),(147,6.6),(98,4.3))):add(fx,np.sin(2*np.pi*a_*t)*(.55+.45*np.cos(w_*t))*np.exp(-t*.45)*np.minimum(1,t/.02),g0,.10,(-.4,0,.4)[k_])
add(fx,ping(57,5,.8),g0,.12)
add(fx,ping(69,3,1.6),T(8)-.2,.10)
for i,m in enumerate((69,72,76)):add(fx,ping(m,2.2,2.4),F(9,.05)+i*.55+.3,.11,(-.4,0,.4)[i])
shim(F(9,.45),T(11)-.8,6,.04)
for i in range(6):add(fx,ping((79,84)[i%2],1.2,5),F(10,.42)+i*.42,.05,rng.uniform(-.5,.5))
# pendulums: soft tick per swing, loudness following the calculated share
v=np.abs(np.array(json.load(open('app/osc.json'))['v2']));De=2*np.pi/7.2;TR=F(12,.14);ts=TR
while ts<T(14)-.6:
    s_=ts-TR;P=[abs((1 if i==0 else 0)+v[i]*v[0]*(np.exp(-1j*De*s_)-1))**2 for i in range(3)]
    for i in range(3):add(fx,ping((57,64,69)[i],.9,6),ts+i*.012,.13*np.sqrt(P[i]),(-.5,0,.5)[i])
    ts+=1.05/2
add(fx,whoosh(3,200,1500,.5),T(14)-.6,.15)
wind(T(14),T(15)-.5,120,600,.03)
s1=F(15,.48);add(fx,whoosh(1.2,300,3000,.9),s1-1.05,.25);add(fx,boom(2.5,42),s1,.5);shim(s1,F(16,.3),12,.05);add(fx,boom(2,46),F(16,.3),.4);add(fx,ping(81,2.4,2),F(16,.3),.11);add(fx,whoosh(3.4,300,2600,.6),F(17,.1),.2);add(fx,ping(76,2.4,2),E(17)-.3,.11)
wind(T(18)-.4,T(19)-.5,60,260,.10)
for k_,f_ in enumerate((.62,.73,.84)):
    e=F(18,f_);add(fx,whoosh(.9,500,3200,.97),e-.85,.22);add(fx,ping((72,76,79)[k_],2.2,2.2),e,.12);add(fx,boom(1.4,50),e,.3)
def bead(t0,t1,n,k):
    for i in range(n):
        t=np.arange(int(.09*SR))/SR;fr=rng.uniform(2600,4600);add(fx,(np.sin(2*np.pi*fr*t)+.4*np.sin(2*np.pi*fr*1.6*t))*np.exp(-t*70),t0+(t1-t0)*i/n+.6,k*rng.uniform(.5,1),rng.uniform(-.3,.5))
bead(F(19,.22),F(19,.5),18,.07);bead(F(20,.04),F(20,.62),51,.06);add(fx,boom(3.5,33),F(20,.66),.5);[add(fx,ping(m,4,1.1),F(20,.66)+i*.1,.09) for i,m in enumerate((57,64,69,73,76))]
wind(T(21)-.4,T(23)-.4,60,240,.08);h=T(22)+.15;add(fx,ping(81,2.2,2),h,.09);add(fx,whoosh(4,120,1200,.6),h,.2);add(fx,ping(76,3,1.5),F(22,.52),.10);shim(F(22,.5),T(23)-.8,7,.04)
add(fx,whoosh(4.2,70,800,.7),F(24,.02)-.6,.35);add(fx,boom(4,31),F(24,.6),.5)
wind(T(25)-.4,DUR,90,420,.045,1,2);shim(F(25,.8),DUR-2,8,.05);h=F(26,.6);add(fx,ping(69,4,1),h,.08);add(fx,ping(76,4,1),h+.2,.07);add(fx,boom(4),h,.35)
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
