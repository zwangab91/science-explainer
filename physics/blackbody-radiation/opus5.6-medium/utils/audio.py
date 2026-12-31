import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
SR=48000;TL=json.load(open('web/timeline.json'));L=TL['lines'];DUR=TL['dur'];N=int(DUR*SR)+SR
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
# sections: (start,end,chords,intensity of pad, pluck, sub)
T=lambda i:L[i]['t0']
prog=[[38,57,62,66,69],[35,54,62,66,71],[43,55,59,62,69],[33,52,57,61,64]]
dark=[[35,54,59,62,66],[31,50,55,59,66],[40,52,55,59,62],[33,52,57,59,64]]
lift=[[43,55,59,62,66],[45,57,61,64,69],[38,57,62,66,69],[47-12,54,59,62,66]]
secs=[(0,T(0)+5.3,prog,.6,.55),(T(0)+5.3,T(2)-.35,dark,.95,.4),(T(2)-.35,T(4)-.4,lift,.85,.7),(T(4)-.4,T(7)-.5,prog,.6,.8),(T(7)-.5,T(9)-.3,dark,.65,.6),(T(9)-.3,T(12)-.5,lift,.8,.65),(T(12)-.5,T(14)-.35,prog,.6,.85),(T(14)-.35,T(16)-.45,dark,.85,.55),(T(16)-.45,T(19)-.45,prog,.6,.7),(T(19)-.45,T(24)-.4,prog,.5,.95),(T(24)-.4,T(25)-.45,lift,.95,.95),(T(25)-.45,T(27)-.35,dark,.55,.5),(T(27)-.35,T(29)-.5,lift,.9,.6),(T(29)-.5,DUR,lift,.8,.85)]
beat=60/72
for a,b,ch,pg,pl in secs:
    t=a;i=0;n=max(1,round((b-a)/(beat*8)));d=(b-a)/n
    for i in range(n):
        c=ch[i%4] if not(b==DUR and i==n-1) else prog[0]
        for m in c[1:]:add(mus,pad(m,d+2.4),max(0,a+i*d-.3 if a+i*d>.3 else 0),.10*pg)
        s=np.arange(int((d+1.5)*SR))/SR;add(mus,(np.sin(2*np.pi*f(c[0])*s)+.35*np.sin(4*np.pi*f(c[0])*s))*env(len(s),1,1.4),a+i*d,.22*pg)
        pat=[1,3,2,4,3,2,4,3];st=d/16
        for k in range(16):
            if rng.random()<.18 and k%4:continue
            m=c[pat[k%8]]+12*(1 if k%8 in(3,6) else 0)+(12 if k>=8 and rng.random()<.25 else 0)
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
def ping(m,d=1.5):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f(m)*t)*np.exp(-t*4)+.3*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*9)*(f(m)*2.76<18000)

Z=lambda i:L[i]['t1']
def hum(a,b,g,fr=100):
    n=int((b-a)*SR);t=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*fr*t)+.4*np.sin(4*np.pi*fr*t)+.15*np.sin(6*np.pi*fr*t))*env(n,.3,.3),a,g)
def tick(t,g,pan=0,m=100):add(fx,ping(m+rng.integers(-5,8),.22)*np.exp(-np.arange(int(.22*SR))/SR*18),t,g,pan)
def rain(a,b,r0,r1,g):
    t=a
    while t<b:
        r=r0+(r1-r0)*(t-a)/(b-a);t+=rng.exponential(1/r);tick(t,g*rng.uniform(.4,1),rng.uniform(-.6,.7))
def clunk(t,g=.4):add(fx,thud(.8,130),t,g);add(fx,ping(70,.4),t,g*.12)
def coin(t,g=.12,p=0):
    for m,d in((103,0),(108,.012),(111,.02)):add(fx,ping(m,.5),t+d,g*.6,p)
def slosh(a,b,g,lo=120,hi=900):
    x=filt(nz(b-a),[lo,hi],'band');t=np.arange(len(x))/SR;x*=(.55+.45*np.sin(2*np.pi*t/2.1+rng.random()*6))[:,None]*env(len(x),.8,.8)[:,None];add(fx,x,a,g)

def crackle(a,b,g,r=9):
    t=a
    while t<b:
        add(fx,filt(rng.standard_normal(int(.03*SR)),[900,7000],'band')*np.exp(-np.arange(int(.03*SR))/SR*rng.uniform(120,400)),t,g*rng.uniform(.2,1),rng.uniform(-.5,.5));t+=rng.exponential(1/r)
def rise(d,f0,f1):t=np.arange(int(d*SR))/SR;ph=2*np.pi*np.cumsum(f0*(f1/f0)**(t/d))/SR;return (np.sin(ph)+.4*np.sin(2*ph+.3))*(t/d)**2.2*np.minimum(1,(d-t)/.05)
def fire(a,b,g):n=filt(nz(b-a),[60,700],'band');add(fx,n*env(len(n),1.2,.8)[:,None],a,g);crackle(a,b,g*.5)
x0=T(0)+5.3
add(fx,rise(2.2,110,440),x0,.10);add(fx,whoosh(2.4,200,2600,.92),x0-.1,.45);add(fx,boom(4),x0+2.0,.5)
for d,g in((1.25,.25),(1.95,.35),(2.5,.45)):add(fx,whoosh(.9,300,3200,.35),T(1)+d-.25,g);add(fx,boom(2.5),T(1)+d,g)
add(fx,whoosh(1.2,150,1500,.1),T(2)-.4,.35);add(fx,ping(62,3),T(2)+.6,.10)
add(fx,whoosh(1.7,250,1600,.6),T(3)+1.6,.16);add(fx,ping(74),T(3)+3.2,.08);add(fx,ping(79),T(3)+4.4,.08)
fire(T(4)+.5,T(6)-.4,.10);add(fx,boom(3),T(4)+4.4,.25)
for i,m in enumerate((62,67,71,74,79,83)):add(fx,ping(m,2),T(6)+.6+i*.62,.06,-.4+i*.16)
fire(T(8)+.6,T(9)+1.0,.13);add(fx,thud(1,60),T(8)+.35,.5);add(fx,boom(4),T(9)-.1,.35)
for k,m in((T(10)-.2,58),(T(10)+2.1,70),(T(10)+4.4,65),(T(10)+7.1,77)):add(fx,ping(m,2.2),k,.10)
add(fx,ping(62,3),T(11)+1.1,.12);add(fx,ping(74,3),T(11)+1.1,.07)
hum(T(12)-.3,T(12)+5.5,.05,82)
t=T(12)+5.4;k=0
while t<Z(13)+.8:add(fx,ping(60+min(40,int(k*.32))+rng.integers(-2,3),.4),t,.028,rng.uniform(-.6,.6));k+=1;t+=max(.028,.42*np.exp(-(t-T(12)-5.4)/3.2))
add(fx,rise(4.0,110,520),Z(14)-3.9,.10);add(fx,whoosh(1.8,200,3000,.9),T(15)-1.7,.35);add(fx,boom(3.5),T(15)+.4,.5)
add(fx,whoosh(2.6,200,1800,.4),T(16)+1.8,.12)
for i in range(9):add(fx,ping(72+[0,2,4,7,9,12,14,16,19][i],.8),T(17)+1.2+i*.2,.06)
add(fx,whoosh(1.8,300,1600,.6),T(17)+3.2,.10);add(fx,ping(81,2),T(17)+8.4,.09);add(fx,boom(4),T(18)+4.0,.35)
for i in range(6):add(fx,thud(.6,90+18*i),T(19)+1.95+i*.17,.32)
# marbles: one click per real landing in the simulation
from json import load
for e in load(open('web/events.json')):
    v,i,p=e[1],e[2],e[3]
    if e[0]<T(25)-.5:tick(e[0],v,p,96-3*i)
def shake(a,b,g0,g1):n=int((b-a)*SR);t=np.arange(n)/SR;x=filt(rng.standard_normal((n,2)),130)*np.linspace(g0,g1,n)[:,None]*(.7+.3*np.sin(2*np.pi*7*t))[:,None]*env(n,.8,.6)[:,None];add(fx,x,a,1)
shake(T(20)+1.2,T(24)+.6,.10,.14);shake(T(24),T(25)-.4,.14,.42);fire(T(24)+.6,T(25)-.4,.07)
for d,m in((4.6,62),(5.5,67),(6.4,74)):add(fx,ping(m,2),T(24)+d,.09)
add(fx,ping(58,2.5),T(25)+1.9,.09);add(fx,ping(74,2),T(25)+4.8,.07);add(fx,ping(79,2),T(26)+3.6,.08)
add(fx,whoosh(1.8,150,1200,.6),T(27)+2.9,.16);add(fx,ping(62,3),T(27)+4.2,.09);add(fx,whoosh(1.7,150,1200,.6),T(27)+6.6,.16);add(fx,ping(86,3),T(27)+7.8,.07)
n=filt(nz(Z(28)-T(28)+1),[80,420],'band');add(fx,n*env(len(n),1.5,1)[:,None],T(28)-.3,.06)
for i in range(14):add(fx,ping(84+i%5,.4),T(28)+7.0+i*.13,.03,rng.uniform(-.4,.4))
fire(T(29)-.3,T(29)+6.3,.09);shake(T(29)+6.3,T(30)-.4,.12,.10)
add(fx,ping(98,.6),T(30)+3.9,.02)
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
F=F/np.abs(F).max()*.6
mix=np.stack([V,V],1)*.9+B*.46*duck[:,None]+F*(1-.35*np.clip(en*3,0,1))[:,None]
fo=np.ones(N);k=int(2.5*SR);e=int(DUR*SR);fo[e-k:e]=np.linspace(1,0,k)**1.5;fo[e:]=0
mix=np.tanh(mix*1.1*fo[:,None])/1.02
sf.write('out/mix.wav',mix[:e],SR);print('vo',rms(V[np.abs(V)>.02]),'mus ducked',rms((B*.46*duck[:,None])[en>.3]),'fx',rms(F))
