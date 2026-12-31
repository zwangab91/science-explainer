import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
SR=48000;TL=json.load(open('timeline.json'));L=TL['lines'];DUR=TL['dur'];N=int(DUR*SR)+SR
rng=np.random.default_rng(1);mus=np.zeros((N,2));fx=np.zeros((N,2))
def f(m):return 440*2**((m-69)/12)
def filt(x,fc,k='low',o=2):return sosfilt(butter(o,np.array(fc)/(SR/2),k,output='sos'),x,axis=0)
def add(b,x,t,g=1,pan=0):
    i=int(t*SR);x=x[:max(0,len(b)-i)]
    if x.ndim==1:x=np.stack([x*np.sqrt(.5*(1-pan)),x*np.sqrt(.5*(1+pan))],1)
    b[i:i+len(x)]+=x*g
def env(n,a,r):
    e=np.ones(n);A=int(a*SR);R=int(r*SR);e[:A]=.5-.5*np.cos(np.pi*np.arange(A)/A);e[-R:]*=.5+.5*np.cos(np.pi*np.arange(R)/R);return e
def pad(m,d):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for c in(0,1):
        for dt in(-.06,.0,.07):
            w=f(m+dt*(1 if c else -1));ph=rng.random()*6.28
            for h in range(1,7):o[:,c]+=np.sin(2*np.pi*w*h*t+ph*h+.3*np.sin(2*np.pi*.13*t+c))/h**1.9/3
    return o*env(n,2.2,2.6)[:,None]
def pluck(m,v=1):
    n=int(3.2*SR);t=np.arange(n)/SR;w=f(m);o=np.zeros(n)
    for h in range(1,9):o+=np.sin(2*np.pi*w*h*np.sqrt(1+.0004*h*h)*t)*np.exp(-t*(1.1+.75*h))/h**1.35
    k=rng.standard_normal(n)*np.exp(-t*220)*.12;return (o+k)*v*np.minimum(1,t/.004)
# sections
T=lambda i:L[i]['t0'];E=lambda i:L[i]['t1']
prog=[[38,57,62,65,69],[34,53,58,62,65],[41,53,57,60,65],[36,55,60,64,67]]
sly=[[38,50,57,62,65],[43,55,58,62,65],[38,50,57,62,65],[45,57,61,64,69]]
dark=[[38,53,57,62,64],[37,53,57,61,64],[36,52,57,60,64],[35,53,56,59,62]]
lift=[[34,58,62,65,69],[36,60,64,67,72],[41,57,60,65,69],[38,57,62,65,69]]
warm=[[41,57,60,65,67],[36,55,60,64,67],[38,57,62,65,69],[34,58,62,65,69]]
clr=T(17)+1.0
secs=[(0,T(2)-.4,dark,.55,.25),(T(2)-.4,T(4)-.4,prog,.5,.7),(T(4)-.4,T(7)-.6,sly,.35,1.0),(T(7)-.6,T(9)-.5,prog,.7,.5),(T(9)-.5,T(11),lift,.7,.8),(T(11),T(13)+3,dark,1.0,.35),(T(13)+3,T(16)-.3,dark,.7,.55),(T(16)-.3,clr,prog,.6,.7),(clr,T(18)-.4,lift,1.25,.9),(T(18)-.4,T(20)-.4,dark,.55,.6),(T(20)-.4,T(23)-.5,prog,.65,.9),(T(23)-.5,T(25)-.4,warm,.6,.8),(T(25)-.4,T(26)-.5,prog,.5,.7),(T(26)-.5,T(27)-1,warm,.7,.55),(T(27)-1,T(28)-.3,lift,1.1,.9),(T(28)-.3,T(29)-.5,warm,.6,.6),(T(29)-.5,T(30)-.5,prog,.7,.8),(T(30)-.5,T(31)-1.0,lift,1.05,.9),(T(31)+.2,DUR,warm[:1],.75,.9)]
beat=60/72
for a,b,ch,pg,pl in secs:
    n=max(1,round((b-a)/(beat*6)));d=(b-a)/n
    for i in range(n):
        c=ch[i%len(ch)]
        for m in c[1:]:add(mus,pad(m,d+2.4),max(0,a+i*d-.3),.10*pg)
        s=np.arange(int((d+1.5)*SR))/SR;add(mus,(np.sin(2*np.pi*f(c[0])*s)+.35*np.sin(4*np.pi*f(c[0])*s))*env(len(s),1,1.4),a+i*d,.22*pg)
        pat=[1,3,2,4,3,2,4,3];K=12;st=d/K
        for k in range(K):
            if rng.random()<.2 and k%4:continue
            m=c[pat[k%8]]+12*(1 if k%8 in(3,6) else 0)
            tt=a+i*d+k*st
            if tt<DUR-3:add(mus,pluck(m+12,(.7+.3*(k%4==0))*rng.uniform(.8,1)),tt,.075*pl,rng.uniform(-.5,.5))
mus=filt(mus,5200)
# sfx
def nz(d):return rng.standard_normal((int(d*SR),2))
def whoosh(d,lo=200,hi=1800,pk=.7):
    n=int(d*SR);x=nz(d);t=np.linspace(0,1,n);e=np.where(t<pk,(t/pk)**2.2,((1-t)/(1-pk))**1.5)[:,None];return filt(filt(x,[lo,hi],'band'),hi)*e
def thud(g=1,fr=70):
    t=np.arange(int(.7*SR))/SR;return (np.sin(2*np.pi*(fr*t+22*(1-np.exp(-t*30))/30*2))*np.exp(-t*11)+filt(rng.standard_normal(len(t)),900)*np.exp(-t*45)*.7)*g
def boom(d=3.5):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(34*t+30*(1-np.exp(-t*5))/5))*np.exp(-t*1.5)*np.minimum(1,t/.01)
def ping(m,d=1.5):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f(m)*t)*np.exp(-t*4)+.3*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*9)

# the hiss: random noise, the same steady level wherever the horn points
hs=np.zeros((N,2));nzz=filt(filt(rng.standard_normal((N,2)),6500),500,'high')
tt=np.arange(N)/SR;g=np.interp(tt,[0,1.5,T(1)-.6,T(1)+.6,E(1),E(1)+.8,T(2)+.3,E(3)+.3,T(4),T(5),E(5),T(6)+.2,E(6)+.7,T(7)+.5,E(8)+.3,T(9)+1.5,E(21),T(22)+1,E(22),T(23),E(24)-2.2,E(24)-1.4,E(24)+.3,T(25)+.4,T(30)-.8,T(30)+2,E(30),T(31)-.3,E(31)+.2,E(31)+2.6,DUR],[.0,.35,.35,.95,1.15,1.15,.55,.55,.22,.22,.22,.75,.95,.28,.22,0,0,.28,.28,0,0,.5,.5,0,0,.4,.6,.75,.75,0,0])
hs=nzz*g[:,None]*.040
def coo(p=1.):
    n=int(1.25*SR);t=np.arange(n)/SR;fr=(300+70*np.sin(np.pi*np.clip((t-.25)/.6,0,1)))*p;tr=1+.35*np.sin(2*np.pi*26*t)*(t>.25);am=np.interp(t,[0,.05,.18,.25,.35,.85,1.2],[0,.6,.3,.25,1,.8,0]);ph=np.cumsum(fr)/SR*2*np.pi;return (np.sin(ph)+.25*np.sin(2*ph)+.08*np.sin(3*ph))*am*tr
for t0,p,pn in((T(4)+2.3,1,.1),(T(4)+4.0,.9,-.3),(T(5)+.3,1.05,.2),(T(5)+1.5,.92,-.2),(T(6)-.5,1,.1),(E(6)+.1,.9,-.1),(T(31)-.8,.95,.2),(E(31)+.35,1.02,-.1),(E(31)+1.7,.9,.2)):add(fx,coo(p),t0,.10,pn)
add(fx,thud(.8,95),T(5)-.15,.45)
for i in range(7):add(fx,filt(nz(.17),[900,4200],'band')*env(int(.17*SR),.05,.08)[:,None],T(5)+2.75+i*.21,.16,.3*(-1)**i)
q0=T(5)+(E(5)-T(5))*.625
for i in range(16):add(fx,filt(nz(.10),[180,1500],'band')*env(int(.10*SR),.02,.06)[:,None],q0+.1+i/5.5,.20*np.exp(-((i-6)/6)**2))
# telephone, 1960s bell: two gongs struck by one clapper
r0=T(8)+(E(8)-T(8))*.44
for q in range(2):
    n=int(1.5*SR);t=np.arange(n)/SR;x=np.zeros(n)
    for j in range(int(1.05*25)):
        k=int(j/25*SR);u=t[:n-k];w=1450 if j%2 else 1190;x[k:]+=(np.sin(2*np.pi*w*u)+.5*np.sin(2*np.pi*w*2.76*u))*np.exp(-u*9)*.3
    add(fx,filt(x,3800),r0+q*1.75-1.5,.05,-.25)
# rewind
tb=T(10)+3.9;add(fx,whoosh(3.0,150,2200,.92),tb-2.4,.35);x=whoosh(9,90,900,.9);add(fx,x,tb,.35)
add(fx,boom(4),T(12)+.1,.3)
def rumble(a,b,g,at=2.,rl=1.):
    x=filt(nz(b-a),90)*5+filt(nz(b-a),[90,420],'band')*.6;add(fx,x*env(len(x),at,rl)[:,None],a,g)
rumble(T(12)+1.4,T(14)+.2,.30,6,1.2);rumble(T(14)-.2,clr+.4,.07,1.5,1.2)
add(fx,whoosh(2.2,100,700,.8),T(13)-.6,.3);add(fx,thud(1,55),T(13)+1.35,.5)
TI=T(14)+3.9
for t0,m,g0 in((TI,88,.10),(TI+3.6,86,.09)):add(fx,ping(m),t0,g0);add(fx,whoosh(1.2,500,4000,.9),t0-1.1,.08)
for i in range(70):
    t0=T(15)-.5+rng.random()*(E(16)-T(15)-1);add(fx,ping([74,77,81,84,86,89][rng.integers(6)],.5),t0,.010+.012*rng.random(),rng.uniform(-.8,.8))
for i in range(24):add(fx,ping([62,65,69,74][i%4],.9),T(16)+4+i*.27,.014,rng.uniform(-.6,.6))
add(fx,whoosh(3.6,200,5200,.35),clr-1.2,.40);add(fx,boom(5),clr,.35);add(fx,ping(86,2.5),clr+.1,.05);add(fx,ping(93,2.5),clr+.15,.03)
b0=T(18)-.55+.9;add(fx,boom(),b0,.55);add(fx,whoosh(5.5,100,1100,.8),b0+.2,.22)
ev=T(19)+(E(19)-T(19))*.36;rumble(ev,T(20)+1.4,.14,.8,1.6);add(fx,whoosh(2.4,200,3000,.4),T(19)+(E(19)-T(19))*.72-.4,.25)
ts=T(20)+.8;tA=T(21)+6.0
for R,m in((15,74),(30,77),(45.25,81)):
    h=ts+R/45.25*(tA-ts);add(fx,ping(m,2.2),h,.12);add(fx,ping(m+12,2),h+.02,.05);add(fx,whoosh(2.2,300,1800,.95),h-2.1,.10)
for i in range(12):add(fx,ping([74,77,81,86][i%4],1.4),T(22)+.6+i*.42,.022,rng.uniform(-.5,.5))
# wave: a tone that drops as the wave stretches (heavily compressed)
a0=T(23)+3.0;a1=T(24)+3.5;n=int((a1-a0+3)*SR);t=np.arange(n)/SR;k=np.clip(t/(a1-a0),0,1);k=k**3*(k*(6*k-15)+10);fr=880*2**(-3.6*k);add(fx,filt(np.sin(np.cumsum(fr)/SR*2*np.pi)*env(n,.8,2)*(1+.6*k),2500),a0,.05)
add(fx,whoosh(3,80,700,.5),T(25)-.4,.2)
b=T(25)+(E(25)-T(25))*.78
for i in range(43):add(fx,ping(74+i%3*0+int(i*.35),.35),b+i*.045,.014,-.6+i/43*1.2)
add(fx,boom(4),T(26)-.3,.28);add(fx,whoosh(2.6,150,1500,.9),E(26)-1.6,.25);add(fx,whoosh(6,80,700,.6),T(27)+.3,.2)
for i in range(90):add(fx,ping([77,81,84,86,89,93][rng.integers(6)],.6),T(29)+2.4+rng.random()**.8*4.6,.008+.01*rng.random(),rng.uniform(-.8,.8))
rumble(T(30)+1.0,T(30)+9.5,.18,3,3.5)
def amb(a,b,g):
    n=nz(b-a);x=filt(n,[150,600],'band');t=np.arange(len(x))/SR;x*=(.6+.4*np.sin(t*.7)*np.sin(t*.31+1))[:,None]*env(len(x),.7,.7)[:,None];add(fx,x,a,g)
amb(0,T(4)-.2,.06);amb(q0,T(9)-.5,.06);amb(T(30)-.4,DUR-.2,.06)
# reverb
n=int(3.2*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4200)*np.exp(-t*2.1)[:,None];ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(mus[:,c]+.5*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');v=np.interp(np.arange(int(len(v)*2))/2,np.arange(len(v)),v);V=np.zeros(N);V[:min(N,len(v))]=v[:N]
V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V=V/np.maximum(1,(lvl/.09)**.45)  # gentle comp
V/=np.abs(V).max();V*=.78
en=np.convolve((np.abs(V)>.02).astype(float),np.ones(int(.45*SR))/int(.45*SR),'same') if False else fftconvolve((np.abs(V)>.02).astype(float),np.hanning(int(.7*SR))/np.hanning(int(.7*SR)).sum(),'same')
duck=1-.72*np.clip(en*3,0,1)
B=mus+.55*wet;B/=np.abs(B).max();F=fx/1.0
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
F=np.tanh(F*1.2)*.62
mix=np.stack([V,V],1)*.9+B*.46*duck[:,None]+F*(1-.35*np.clip(en*3,0,1))[:,None]+hs*(1-.45*np.clip(en*3,0,1))[:,None]
fo=np.ones(N);k=int(2.5*SR);e=int(DUR*SR);fo[e-k:e]=np.linspace(1,0,k)**1.5;fo[e:]=0
mix=np.tanh(mix*1.1*fo[:,None])/1.02
sf.write('out/mix.wav',mix[:e],SR);print('vo',rms(V[np.abs(V)>.02]),'mus ducked',rms((B*.46*duck[:,None])[en>.3]),'fx',rms(F),'hiss',rms(hs[:int(10*SR)]))
