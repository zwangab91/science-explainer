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
secs=[(0,T(4)-.3,dark,.6,.4),(T(4)-.3,T(5)-1,lift,.9,.8),(T(5)-1,T(8)-.5,prog,.6,.6),(T(8)-.5,T(13)-.45,prog,.55,.85),(T(13)-.45,T(16)-.5,lift,.75,.75),(T(16)-.5,T(20)-.35,prog,.6,.65),(T(20)-.35,T(21)-.5,dark,.6,.5),(T(21)-.5,T(24)-.4,prog,.5,.95),(T(24)-.4,T(26)-.4,lift,.8,.8),(T(26)-.4,T(27)-.4,prog,.6,.8),(T(27)-.4,T(28)-.45,dark,.7,.5),(T(28)-.45,DUR,lift,.9,.9)]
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
# lab: switch, lamp hum, electrons as ticks
r1=T(0)+2.6;clunk(r1);hum(r1,T(1)+.2,.02);hum(T(1)+.1,T(2)-.1,.06);add(fx,whoosh(2.2,150,1200,.9),T(1)+.1,.25);clunk(T(2)+.0);clunk(T(2)+1.7,.35);rain(T(2)+1.75,T(4)+5.5,16,16,.035)
add(fx,boom(4),T(4)-.1,.45);add(fx,whoosh(1.6,300,2600,.6),T(4)-1.0,.18)
# sea
slosh(T(5)-1,T(6)+2.6,.10);slosh(T(6)+1.6,T(8)-.5,.42,60,1100);slosh(T(6)+2.6,T(8)-.5,.3,60,700)
for i in range(6):add(fx,thud(.6,140),T(6)+4.2+i*.33,.25)
# controls
rain(T(8)-.2,T(8)+3.6,12,12,.03);rain(T(8)+3.6,T(9)+2.2,12,55,.03);rain(T(9)+2.2,T(10),55,55,.026);rain(T(10),Z(10),35,60,.026);rain(T(11)+.3,T(11)+4.9,55,3,.028);clunk(T(11)+5.4,.25);rain(T(12)+.8,T(12)+4,6,25,.028);rain(T(12)+4,T(13)-.6,25,55,.028)
# packets
hum(T(13)-.4,T(13)+7,.03,110)
t=T(13)+7.3
while t<T(14)-.2:add(fx,ping(93+rng.integers(-3,4),.6),t,.035,rng.uniform(-.5,.5));t+=rng.exponential(.22)
for i in range(8):add(fx,ping(76,.8),T(14)+.8+i*.85,.03,-.5);add(fx,ping(88,.8),T(14)+.8+i*.85,.04,.5)
t=T(15)+.2
while t<T(16)-.6:add(fx,ping(88+rng.integers(-2,3),.5),t,.03,rng.uniform(-.6,.6));t+=rng.exponential(1/(2+14*min(1,(t-T(15))/3)))
# pit
tr=lambda h:np.sqrt(2*h/3.4)
h1=T(17)+1.0;add(fx,ping(76),h1,.13);add(fx,thud(.8,110),h1+2*tr(1.77),.4)
h2=T(18)+.75;add(fx,ping(88),h2,.13);add(fx,ping(95),h2+tr(2.76)+tr(.4),.09);add(fx,whoosh(2.2,300,1500,.4),h2+tr(2.76)+.2,.12)
for i in range(9):add(fx,ping(88,.5),T(19)+.2+i*.42,.05);add(fx,thud(.4,100),T(19)+.2+i*.42,.15)
h3=T(20)+3.0;add(fx,ping(76),h3,.13);add(fx,thud(.8,110),h3+2*tr(1.77),.4);add(fx,whoosh(2.0,150,900,.15),h3+2*tr(1.77),.2);add(fx,ping(76),Z(20)+.1,.1)
# vending
hum(T(21)-.4,T(24)-.5,.012,120);add(fx,ping(84,.3),T(21)+3.2,.08);coin(T(21)+6.9);add(fx,ping(58,.35),T(21)+7.3,.14);coin(T(21)+9.4);coin(T(21)+10.0,.09)
t=T(22)+.4
while t<T(22)+4.2:coin(t,rng.uniform(.015,.05),rng.uniform(-.4,.7));t+=rng.exponential(.022)
coin(T(22)+5.7);add(fx,ping(84,.4),T(22)+5.9,.09);add(fx,ping(88,.5),T(22)+6.05,.09);clunk(T(22)+7.45,.55);coin(T(22)+7.95,.13)
# graph, nobel
for i,m in enumerate((74,78,81,86,90)):add(fx,ping(m),T(24)+3.7+i*.55,.08)
add(fx,whoosh(2.4,300,2600,.85),T(24)+6.5,.2);add(fx,boom(3.5),T(25)-.2,.35)
# camera, sunburn
rain(T(26)-.3,Z(26),14,50,.02);add(fx,thud(.7,70),T(26)+7.0,.2)
hum(T(27)-.4,T(27)+4.7,.045,60);
for i in range(9):add(fx,ping(70+i%3,.6),T(27)+4.9+i*.33,.035,rng.uniform(-.5,.5))
U=T(27)+9.9;add(fx,whoosh(1.6,300,3000,.95),U-1.5,.25);add(fx,ping(98),U,.10);add(fx,boom(3),U,.4)
# ending
clunk(T(28)-.3,.3);hum(T(28)-.3,T(28)+1.7,.05);clunk(T(28)+1.9,.3);rain(T(28)+2,T(28)+4.3,16,16,.03)
t=T(28)+4.7
while t<Z(28)+.2:add(fx,ping(rng.choice([76,88]),.5),t,.03,rng.uniform(-.6,.6));t+=rng.exponential(.16)
rain(Z(28)+.3,DUR-1.5,16,14,.028);add(fx,boom(5),Z(29)-.4,.35)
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
