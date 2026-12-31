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
secs=[(0,T(2)-.5,dark,.75,.25),(T(2)-.5,T(3)-.6,lift,1.0,.8),(T(3)-.6,T(6)-.5,prog,.6,.7),(T(6)-.5,T(8)-.5,dark,.8,.5),(T(8)-.5,T(11)-.6,prog,.6,.7),(T(11)-.6,T(14)-.5,lift,.75,.7),(T(14)-.5,T(16)-.5,prog,.6,.7),(T(16)-.5,T(18)-.4,lift,.85,.85),(T(18)-.4,T(19)-.4,dark,.95,.3),(T(19)-.4,T(21)-.5,prog,.65,.65),(T(21)-.5,L[22]['t1'],dark,.65,.75),(L[22]['t1'],T(24)-.5,lift,1.1,1.0),(T(24)-.5,T(26)-.3,dark,.65,.5),(T(26)-.3,T(29)-.5,prog,.8,.85),(T(29)-.5,T(30)-.4,lift,.95,.7),(T(30)-.4,DUR,lift,.9,.9)]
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
amb(0,8.5,.09);add(fx,whoosh(4.2,70,420,.9),.6,.35);add(fx,boom(5),4.3,.5)
add(fx,ping(86),10.8,.06);add(fx,ping(93),11.0,.04);add(fx,boom(5),19.4,.55);add(fx,ping(81),19.6,.05)
amb(T(3)-.4,T(4)-.3,.08);bt=T(3)+1.55;add(fx,whoosh(1.5,250,1500,.4),bt,.3);add(fx,thud(.8),bt+2.1,.35);add(fx,filt(thud(.6,120),900),T(3)+4.5,.4);add(fx,ping(88),T(3)+4.6,.05)
for q,d in((T(4)+2.6,3.4),(T(5)+1.8,4.2),(T(6)+1.7,3)):add(fx,whoosh(d,300,2400,.6),q,.16)
add(fx,boom(5),T(6)+1.9,.45);add(fx,whoosh(3,60,300,.6),T(6)+1.6,.4)
for i,m in enumerate((74,79,86)):add(fx,ping(m),T(7)+.05+i*.75,.09)
amb(T(8)-.3,T(9)-.3,.07);add(fx,ping(93),T(8)+.1,.08);add(fx,whoosh(4.6,120,1500,.8),T(8)+1.6,.35)
t1=L[10]['t1'];add(fx,boom(4),t1,.5);add(fx,whoosh(1.6,80,600,.9),t1-1.4,.35)
add(fx,thud(.5,140),T(11)-.3,.3);add(fx,whoosh(3.6,80,700,.7),T(12)-.1,.3);add(fx,whoosh(1.6,300,2500,.5),T(13)+.1,.12)
add(fx,whoosh(2.8,300,2400,.7),T(14)+.2,.15);add(fx,ping(86),T(15)+1.3,.09)
add(fx,whoosh(3.2,70,500,.8),T(16)+1.8,.3);add(fx,ping(81),T(16)+5.6,.06)
add(fx,whoosh(2,300,1800,.7),T(17)+1.3,.14);add(fx,ping(81),T(17)+3.2,.09);add(fx,whoosh(2.8,300,1800,.7),T(17)+4.6,.14);add(fx,ping(86),T(17)+7.4,.09)
r=filt(nz(8),[900,6000],'band')*.6+filt(nz(8),[120,500],'band')*.5;add(fx,r[:int(3.7*SR)]*env(int(3.7*SR),.5,.8)[:,None],T(18)-.4,.08)
r=boom(5)[:,None]*0+filt(nz(5)[:len(boom(5))],90)*np.exp(-np.arange(len(boom(5)))/SR*1.1)[:,None]*5;add(fx,r,T(18)+.5,.4)
def click(m=1):
    n=int(.12*SR);t=np.arange(n)/SR;return (filt(rng.standard_normal(n),[1200,5200],'band')*np.exp(-t*90)+.4*np.sin(2*np.pi*240*t)*np.exp(-t*60))*m
for i in range(16):add(fx,click(.8),T(18)+6.1+.1+i*.07,.16,(i%4-1.5)*.3)
add(fx,ping(81),T(18)+8.5,.08)
amb(T(19)-.3,T(19)+3.2,.07);amb(T(20)-.3,T(20)+3.2,.07)
add(fx,whoosh(2.6,100,600,.6),T(19)+4.0,.22)
for i in range(7):add(fx,ping([74,76,78,81,83,86,88][i],1.2),T(20)+3.0+1.6+i*.28,.055,(i-3)*.2)
add(fx,whoosh(2,150,900,.8),T(21)+1.9,.2);add(fx,click(1.2),T(21)+3.8,.3);add(fx,whoosh(1.8,200,1600,.8),T(21)+3.6,.22);add(fx,thud(.7,80),T(21)+4.55+2.5,.35)
add(fx,whoosh(1.3,400,2400,.6),T(22)+5.7,.12);add(fx,whoosh(1.3,400,2400,.6),T(22)+7.7,.14)
for i in range(7):add(fx,ping([74,78,81,83,86,90,93][i],1.6),L[22]['t1']+.5+i*.1,.075,(i-3)*.2)
add(fx,boom(4),L[22]['t1']+1.1,.45)
add(fx,thud(.5,90),T(24)+1.1,.3);add(fx,whoosh(2.3,200,1200,.6),T(25)+3.6,.2);add(fx,ping(86),T(25)+5.9,.07);add(fx,ping(93),T(26)+.8,.09)
add(fx,thud(1,60),T(27)-.1,.45);add(fx,whoosh(.9,500,3500,.6),T(27)-.5,.2)
add(fx,whoosh(2.2,300,1800,.6),T(28)+1.9,.13)
for i in range(12):add(fx,ping([74,78,81,86,88,90][i%6],.8),T(28)+5.0+i*.13,.04,(i%5-2)*.3)
add(fx,whoosh(6,60,500,.7),T(29)+1.6,.35);add(fx,boom(5),T(29)+6.6,.35)
add(fx,whoosh(2.2,300,2400,.7),T(31),.13);add(fx,ping(86),T(31)+3.0,.07)
add(fx,whoosh(5,70,420,.6),T(32)+.2,.28);amb(T(32)+4,DUR-.1,.09);add(fx,ping(81),T(32)+4.9,.06)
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
