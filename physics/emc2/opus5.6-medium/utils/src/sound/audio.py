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
# sections: (start,end,chords,intensity of pad, pluck, sub)
T=lambda i:L[i]['t0']
prog=[[38,57,62,66,69],[35,54,62,66,71],[43,55,59,62,69],[33,52,57,61,64]]
dark=[[35,54,59,62,66],[31,50,55,59,66],[40,52,55,59,62],[33,52,57,59,64]]
lift=[[43,55,59,62,66],[45,57,61,64,69],[38,57,62,66,69],[47-12,54,59,62,66]]
EV=json.load(open('events.json'))
secs=[(0,T(2)-.6,prog,.5,.45),(T(2)-.6,T(4)-.4,lift,.95,.6),(T(4)-.4,T(6)-.5,prog,.5,.6),(T(6)-.5,T(11)-.3,dark,.65,.5),(T(11)-.3,T(13)-.4,lift,1.0,.95),(T(13)-.4,T(16)-.6,prog,.65,.7),(T(16)-.6,T(17)-.4,lift,.9,1.0),(T(17)-.4,T(18)-.4,dark,.6,.5),(T(18)-.4,T(21)-.5,lift,.95,.7),(T(21)-.5,T(23)-.5,prog,.6,.75),(T(23)-.5,T(25)-.3,dark,.9,.5),(T(25)-.3,T(26)-.5,lift,.95,.8),(T(26)-.5,DUR,prog,.8,.8)]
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
def ping(m,d=1.5):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f(m)*t)*np.exp(-t*4)+.3*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*9)

def glass(m,g,t,pan=0):add(fx,ping(m,1.3)+.35*ping(m+12.1,.9)[:int(1.3*SR)] if False else ping(m,1.3),t,g,pan)
# balance: small creak + brass chime when it tips
ts=T(1)+1.55
for t0 in(ts,T(28)-.0+.25):
    glass(79,.07,t0+.05,.3);glass(86,.05,t0+.35,.3);add(fx,filt(thud(1,55),300),t0+1.0,.35)
add(fx,whoosh(2.6,120,900,.92),L[2]['t1']-1.7,.35);add(fx,boom(5),L[2]['t1']+1.1,.5)
for e in EV['taps']:
    h=e['hard'];p=-.6 if e['dir']<0 else .6;m={1:84,1.6:77}.get(h,91);glass(m,.10*h,e['t'],p);add(fx,filt(thud(1,120 if h<1.2 else 75),900),e['t'],.22*h,p)
def rumble(a,b,g):
    x=filt(nz(b-a),110)*4+filt(nz(b-a),[110,600],'band')*.6;add(fx,x*env(len(x),1.2,.6)[:,None],a,g)
rumble(T(6)+.9,T(10)-.4,.05);rumble(T(10)+.6,T(11)-.3,.05)
add(fx,whoosh(1.4,300,2400,.6),T(12)+.2,.22);add(fx,boom(4),T(12)+1.5,.35)
x=filt(nz(T(14)-T(13)),[300,1400],'band');add(fx,x*env(len(x),1,.8)[:,None],T(13)-.2,.05)
for i in range(9):glass(72+[0,2,4,7,9,12,14,16,19][i],.05,L[14]['t1']-2.6+i*.16+.2,(i-4)/6)
add(fx,whoosh(4.2,300,2600,.7),T(16)+5.3,.16)
for i in range(46):glass(rng.choice([84,86,88,91,93,96]),.012,T(16)+5.5+4.0*(i/46)**.6,rng.uniform(-.8,.8))
add(fx,whoosh(2.7,150,1500,.95),T(17)-.1,.3)
f0=T(17)+5.55;x=filt(nz(T(18)-f0),[90,900],'band');ti=np.arange(len(x))/SR;x*=(.6+.4*filt(rng.standard_normal(len(x)),9)*30).clip(.1,1.6)[:,None]*env(len(x),.25,.4)[:,None];add(fx,x,f0,.10);add(fx,whoosh(.7,500,5000,.25),f0-.05,.22)
rumble(T(18)-.4,T(18)+2,.10);add(fx,whoosh(2.2,100,1500,.93),T(18)-.35,.3);add(fx,boom(4),T(18)+1.75+2.55,.6);add(fx,whoosh(2.2,300,4000,.08),T(18)+1.75+2.5,.3)
rumble(T(19)-.2,T(21)-.5,.06)
for i in range(6):add(fx,whoosh(1.0,150,900,.5),T(19)+i,.06)
add(fx,whoosh(2.8,200,1500,.95),T(21)+2.8,.15);add(fx,thud(1,70),T(21)-.45+6.0,.5);add(fx,whoosh(1.6,900,7000,.1),EV['tg'],.25);glass(98,.08,EV['tg'],.3)
glass(81,.06,T(22)+2.3);glass(88,.05,T(22)+2.45)
add(fx,whoosh(3,120,1400,.93),L[23]['t1']-3.6,.3);rumble(L[23]['t1']-1.1,T(25)-.3,.09)
add(fx,whoosh(3,200,2000,.6),T(25)+.4,.12)
add(fx,whoosh(4.5,300,1800,.4),T(27)+.3,.10);add(fx,boom(5),L[28]['t1']+.6,.35)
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
