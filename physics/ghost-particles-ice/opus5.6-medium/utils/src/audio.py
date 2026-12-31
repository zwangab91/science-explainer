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
secs=[(0,B2(1),D,.8,.35),(B2(1),B2(3),D,.7,.4),(B2(3),B2(4),U,.8,.6),(B2(4),B2(5),B,.85,.7),(B2(5),B2(7),D,.7,.55),(B2(7),B2(8),U,.95,.8),(B2(8),B2(10),A,.7,.7),(B2(10),B2(11),U,.75,.6),(B2(11),B2(12),D,.7,.45),(B2(12),B2(13),A,.8,.85),(B2(13),B2(14),U,1.05,.9),(B2(14),B2(15),D,.7,.35),(B2(15),B2(16),B,.9,.85),(B2(16),B2(17),A,.75,.75),(B2(17),B2(18),U,.85,.7),(B2(18),B2(19),B,.75,.8),(B2(19),B2(21),A,.8,.8),(B2(21),B2(22),D,.85,.45),(B2(22),B2(23),B,.75,.75),(B2(23),B2(24),D,.8,.6),(B2(24),B2(26),B,.85,.65),(B2(26),B2(27),U,.95,.8),(B2(27),DUR,U,1.0,.75)]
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

# the Pole: wind; title; then down through the snow
wind(0,T(1)+.6,140,700,.10,1.5,1.2);wind(0,T(1)+.6,700,2400,.022,1.5,1.2)
h=E(0)+.15;add(fx,whoosh(1.8,100,1200,.9),h-1.6,.25);add(fx,boom(4,33),h,.6);[add(fx,ping(m,4,1.1),h+.1+i*.12,.10) for i,m in enumerate((57,64,69,76))]
wind(T(1)-.4,T(2)-.3,35,170,.30,1,1.5);h=F(1,.88);add(fx,ping(81,3,1.4),h,.12);add(fx,ping(88,3,1.8),h+.12,.07);add(fx,boom(3,38),h,.35)
wind(T(2)-.3,T(4)-.3,40,130,.10);shim(F(2,.1),T(4)-.6,5,.045)
# cosmic rays
wind(T(4)-.4,T(8)-.3,50,220,.09);t_=T(4)
while t_<E(5)-1.5:add(fx,whoosh(rng.uniform(.5,1.1),300,4200,.6),t_,.12*rng.uniform(.5,1),rng.uniform(-.8,.8));t_+=rng.uniform(.6,1.4)
shim(F(5,.1),F(5,.8),4,.04);add(fx,ping(74,2.5,2),F(6,.12),.10);add(fx,filt(whoosh(1.5,80,700,.35),600),F(6,.55),.35)
h=F(7,.5);add(fx,boom(3,40),h,.45);add(fx,ping(81,3,1.5),h+.1,.12);shim(h+.2,E(7),7,.05)
# chances
shim(T(8)-.3,F(9,.95),7,.035);[add(fx,whoosh(.9,150,1200,.7),F(9,q)-.4,.18) for q in (.12,.32,.5)]
for i,q in enumerate((.40,.60,.74,.86,.965)):add(fx,boom(1.6,58),F(9,q),.35);add(fx,ping((76,79,74,81,76)[i],2,2.6),F(9,q),.13,rng.uniform(-.4,.4))
# ice: wind above, hush and creaks below
wind(T(10)-.4,F(10,.75),200,1200,.06,.4,1.2);wind(F(10,.6),T(12)-.3,35,150,.22,1.5,1)
for i in range(9):add(fx,ping(rng.uniform(40,52),.8,7),F(11,.05)+i*1.5+rng.random()*.8,.05,rng.uniform(-.7,.7))
add(fx,whoosh(2.4,500,5000,.5),F(11,.72)-.6,.10);[add(fx,ping(m,3.5,1.2),F(11,.77)+i*.15,.08) for i,m in enumerate((76,81,88))]
# drilling: steam hiss, then sensors going down
wind(T(12)-.3,F(12,.45),1500,7000,.055,.5,.8);wind(T(12)-.3,F(12,.5),50,200,.18,.5,.8)
n_=26
for i in range(n_):add(fx,click(),F(12,.46)+i*(F(12,.80)-F(12,.46))/n_,.055,rng.uniform(-.3,.3))
wind(F(12,.76),T(13)-.2,900,4500,.03,.6,.6)
h=T(13)-.1;add(fx,boom(4,32),h,.6);add(fx,whoosh(2.5,80,900,.6),h-.6,.25);add(fx,boom(2.2,45),F(13,.72),.3)
# sensors as the light reaches them: pitch follows the order they fire, loudness the light they catch
HM=json.load(open('app/tex/muon.json'))['hits'];PENT=[45,48,50,52,55,57,60,62,64,67,69,72,74,76,79,81]
def pings(hits,tof,g,mx,lo=0,hi=5300,dens=14):
    last=-9
    for h_ in sorted(hits,key=lambda x:x[1]):
        t=tof(h_[1])
        if t is None or t-last<1/dens or t>mx:continue
        last=t;m=PENT[int(clamp((h_[1]-lo)/(hi-lo))*(len(PENT)-1))];add(fx,ping(m+12,1.1,4.5),t,g*(.5+.5*min(1,h_[2]/30)),rng.uniform(-.5,.5))
clamp=lambda x:min(1,max(0,x))
tH=F(14,.93);tM=F(15,.10)
wind(T(14)-.4,tH,40,160,.16,.6,.3);shim(T(14),tH-1.5,3,.035);add(fx,whoosh(2.6,150,3200,.97),tH-2.5,.32);add(fx,boom(4.5,34),tH,.95);add(fx,thud(60),tH,.5);add(fx,ping(81,4,1.1),tH,.14);add(fx,ping(76,4,1.1),tH+.1,.10)
pings(HM,lambda q:tM+(q-90)/265 if q>90 else None,.10,T(16)-.6,0,2700)
wind(T(16)-.2,F(16,.6),70,400,.07);add(fx,whoosh(1.4,200,2600,.6),F(16,.1),.16);wind(F(16,.6),T(17)-.4,120,900,.09,.5,.6)
s0=T(17)-.4+.1;s1_=F(17,.66);pings(HM,lambda q:s0+(s1_-s0)*q/5900,.10,T(18)-.8)
add(fx,whoosh(1.8,300,2600,.3),F(17,.6),.16);add(fx,ping(81,3,1.5),F(17,.6)+1.2,.10)
# muon rain
t_=T(18)-.2
while t_<T(19)-.6:
    add(fx,ping(rng.uniform(62,80),.25,22),t_,.045*rng.uniform(.5,1),rng.uniform(-.9,.9));t_+=rng.exponential(1/(9+16*clamp((t_-T(18))/4)))
wind(T(18)-.3,T(19)-.5,500,3000,.03)
# the Earth as a filter
wind(T(19)-.4,T(21)-.5,45,170,.16);add(fx,whoosh(3,80,900,.6),F(19,.12),.22);h=F(19,.9);add(fx,boom(4,32),h,.5);shim(F(19,.55),F(20,.6),5,.035)
h=F(20,.62)+4.6*1.94/6.4+.6;add(fx,whoosh(1.5,400,4200,.95),h-1.0,.2);add(fx,ping(81,3,1.5),h+.35,.12)
# Bert and Ernie
for h,b_,ev_,sp_,mx in((F(21,.09),30,'bert',3.2,F(21,.32)),(F(21,.34),29,'ernie',4.5,T(22)-.8)):
    add(fx,whoosh(.9,200,2600,.97),h-.85,.25);add(fx,boom(5,b_),h,1.0);add(fx,thud(52),h,.6)
    pings(json.load(open(f'app/tex/{ev_}.json'))['hits'],lambda q:h+sp_*(max(0,q)/4200)**(1/1.15),.085,mx,0,3600,16)
[add(fx,ping(m,3,1.4),F(21,.93)+i*.5,.12) for i,m in enumerate((69,76))]
for i in range(28):
    t=(T(22)-.25) if i<2 else F(22,.12)+(i-2)*.055;add(fx,ping(PENT[4+i%10]+12,.7,8),t,.075,rng.uniform(-.6,.6))
for i in range(11):add(fx,ping(57-i%3*2,.6,9),F(22,.44)+i*.09,.06)
[add(fx,ping(m,3.5,1.2),F(22,.80)+i*.12,.10) for i,m in enumerate((69,76,81))];add(fx,boom(3,36),F(22,.8),.35)
# thirteen years of dots
t_=T(23)-.2;e_=F(23,.42)
while t_<e_:add(fx,ping(rng.choice(PENT[8:])+12,.3,16),t_,.03*rng.uniform(.4,1),rng.uniform(-.9,.9));t_+=rng.exponential(1/28)
h=F(23,.46);add(fx,whoosh(2.4,100,1400,.8),h-1.6,.22);add(fx,ping(69,4,1),h,.12);add(fx,boom(3,38),h,.4)
# black hole
wind(T(24)-.3,T(26)-.5,35,140,.26,1.5,1.5);h=F(24,.24);add(fx,whoosh(2,60,700,.85),h-1.7,.35);add(fx,boom(4.5,29),h,.6);h=F(24,.76);add(fx,whoosh(1.4,700,5000,.35),h,.17);shim(h,E(25),7,.035)
add(fx,ping(72,3,1.5),F(25,.32),.10)
# the prize, and the last line
wind(T(26)-.4,F(27,.15),140,700,.06,.8,.8);[add(fx,ping(m,4,1.1),F(26,.10)+i*.14,.09) for i,m in enumerate((60,64,67,72,79))]
wind(F(27,.15),F(27,.47),35,140,.20,.5,.5);shim(F(27,.335),F(27,.47),12,.05);a_=F(27,.655);add(fx,whoosh(3.2,300,3000,.72),a_-2.2,.20);add(fx,boom(2,44),a_,.3)
h=F(27,.865);wind(F(27,.755),DUR,40,150,.12,.4,2.5);add(fx,boom(5,33),h,.7);add(fx,ping(81,5,.8),h,.12)
pings(HM,lambda q:h+q/1500,.10,DUR-1,0,5300,18)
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
