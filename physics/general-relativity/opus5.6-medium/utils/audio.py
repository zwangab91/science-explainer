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
secs=[(0,T(5)-.5,prog,.55,.5),(T(5)-.5,T(9)-.6,dark,.6,.45),(T(9)-.6,T(15)-.5,prog,.65,.6),(T(15)-.5,T(18)-.5,dark,.75,.35),(T(18)-.5,T(22)-.5,prog,.6,.75),(T(22)-.5,T(26)-.3,dark,.6,.5),(T(26)-.3,T(28)-.5,lift,.95,1.0),(T(28)-.5,T(30)-.4,prog,.75,.7),(T(30)-.4,T(32)-.5,dark,.95,.6),(T(32)-.5,DUR,lift,.85,.85)]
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
# outdoor ambience (wind)
def amb(a,b,g):
    n=nz(b-a);x=filt(n,[150,700],'band');t=np.arange(len(x))/SR;x*=(.6+.4*np.sin(t*.7)*np.sin(t*.31+1))[:,None]*env(len(x),.7,.7)[:,None];add(fx,x,a,g)
amb(0,24.6,.10);amb(T(32)-.5,T(33),.08);amb(T(34)-.4,DUR-.2,.10)
add(fx,whoosh(1.0,250,1500,.95),2.35,.35);add(fx,thud(),3.35,.55);add(fx,whoosh(1.4,300,2600,.5)[::-1],4.2,.25)
e=L[2]['t1'];add(fx,whoosh(3.0,120,900,.95),e-2.95,.5);add(fx,thud(1.1,62),e,.6)
e=L[3]['t1'];add(fx,whoosh(4.5,120,900,.96),e-4.4,.4);add(fx,thud(1.1,62),e,.55);add(fx,boom(),T(4)+1.6,.42)
rel=T(7)+.9;hit=L[7]['t1']-.15;add(fx,whoosh(hit-rel,150,1200,.96),rel,.5);add(fx,filt(thud(1,50),400),hit,.8);add(fx,ping(81),rel+.05,.05);add(fx,ping(86),T(6)+2.5,.05)
add(fx,thud(.8,95),T(10)+.15+.95,.45)
def rumble(a,b,g):
    x=filt(nz(b-a),110)*4+filt(nz(b-a),[110,600],'band')*.6;add(fx,x*env(len(x),.8,.35)[:,None],a,g)
cut=T(13)+3.55;off=T(13)+1.0
rumble(T(11)+.5,T(12)-.35,.20);rumble(T(12)-.4,off+.4,.09);add(fx,thud(.9,80),L[11]['t1']-.15,.5);add(fx,thud(.8,95),T(12)+.7+.95,.4)
x=ping(95,.6)+ping(88,.6);add(fx,x,cut,.10);add(fx,thud(.7,120),cut,.4);add(fx,whoosh(4.5,100,700,.35),cut,.35)
add(fx,whoosh(2.4,100,900,.6),T(15)+1.2,.22);add(fx,whoosh(3,80,500,.8),T(16)+.3,.35)
add(fx,whoosh(2.4,80,700,.5),T(17)+2,.25)
add(fx,ping(86),L[19]['t1']+.05,.08);add(fx,ping(93),L[19]['t1']+.05,.05)
for t0,p,g,pn in((T(22),.571,.10,.3),(T(22),.73,.10,-.3)):
    t=t0;n=0
    while t<L[22]['t1']+.3:
        k=int(.05*SR);q=np.arange(k)/SR;c=(np.sin(2*np.pi*(2400 if pn>0 else 1500)*q)+.6*rng.standard_normal(k))*np.exp(-q*160);add(fx,c,t,g,pn);t+=p
add(fx,whoosh(3.2,90,900,.6),T(24)+1.6,.3);add(fx,ping(81),T(26)+.1,.08);add(fx,thud(1,62),L[26]['t1']-.1,.6);add(fx,boom(),L[26]['t1']-.1,.25)
add(fx,boom(4),T(28)-.4,.35);add(fx,whoosh(2.2,300,2400,.55),T(28)+8.7,.15)
add(fx,ping(88),T(29)+5,.05);add(fx,boom(6),T(31)-.2,.5);x=filt(nz(6.5),70)*7;add(fx,x*env(len(x),2,2)[:,None],T(31)-.4,.25)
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
