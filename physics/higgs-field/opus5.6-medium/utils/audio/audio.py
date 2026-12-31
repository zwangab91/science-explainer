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
B=lambda i:L[i]['t1']
secs=[(0,T(2)-.4,prog,.5,.5),(T(2)-.4,T(4)-.4,dark,.7,.5),(T(4)-.4,T(5)-.3,lift,1.05,.9),(T(5)-.3,T(7)-.3,prog,.55,.7),(T(7)-.3,T(8)-.4,lift,.7,.7),(T(8)-.4,T(10)-.3,prog,.55,.75),(T(10)-.3,T(13)-.4,lift,.8,.8),(T(13)-.4,T(14)-.4,prog,.6,.8),(T(14)-.4,T(15)-.3,dark,.7,.4),(T(15)-.3,T(17)-.4,lift,.7,.8),(T(17)-.4,T(18)-.4,dark,.95,.6),(T(18)-.4,T(20)-.5,lift,.75,.9),(T(20)-.5,T(22)-.4,prog,.6,.65),(T(22)-.4,T(23)-.4,dark,.7,.6),(T(23)-.4,DUR,lift+prog,.95,.9)]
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
def swell(t,g=.35,d=2.4):add(fx,whoosh(d,120,1100,.93),t-d*.93,g)
def rumble(a,b,g):
    x=filt(nz(b-a),110)*4+filt(nz(b-a),[110,600],'band')*.6;add(fx,x*env(len(x),1.0,.8)[:,None],a,g)
glass(84,.05,T(0)-.3);glass(79,.06,T(1)+1.2,.4)
add(fx,whoosh(2.6,140,900,.6),T(2)-.1,.20);add(fx,whoosh(4.0,300,2600,.55),T(3)-.4,.26);rumble(T(3)-.3,B(3)+1,.05)
swell(B(4)-.2,.35);add(fx,boom(5),B(4)-.15,.6)
for i in range(16):glass([84,86,88,91,93][i%5],.018,T(5)+2.9+i*.13,(i%7-3)/4)
rumble(T(6)-.3,T(6)+3,.07);swell(T(6)+5.0,.2);glass(74,.06,T(6)+5.2,.4);add(fx,boom(3),T(6)+5.0,.25);add(fx,whoosh(4.5,200,1500,.4),T(6)+8,.12)
add(fx,whoosh(2.4,140,900,.5),T(7)+5.0,.2)
add(fx,whoosh(1.2,300,2200,.5),T(8)+4.2,.16);add(fx,boom(3),T(8)+5.0,.25)
def twang(t,m,g=.10,d=2.5):
    n=int(d*SR);q=np.arange(n)/SR;w=f(m);x=sum(np.sin(2*np.pi*w*h*q)*np.exp(-q*(1.2+.9*h))/h for h in range(1,8));add(fx,x*np.minimum(1,q/.003),t+.45,g)
def quiver(t,m,hz,d,g=.05):
    n=int(d*SR);q=np.arange(n)/SR;x=(np.sin(2*np.pi*f(m)*q)+.4*np.sin(4*np.pi*f(m)*q))*(.35+.65*np.cos(np.pi*hz*q)**2)*np.exp(-q/d*2.2)*np.minimum(1,q/.02);add(fx,x,t+.45,g)
for t in(T(9)+3.0,T(9)+7.9):twang(t,62,.10);add(fx,whoosh(2.6,300,2400,.25),t+.4,.12)
swell(T(10)+1.4,.18);
for i in range(24):glass(60+[0,2,4,7,9][i%5]+12*(i%3),.012,T(10)+1.9+i*.085,(i-12)/14)
for t in(T(11)-.1,T(12)+.1,T(12)+4.0):twang(t,50,.07);quiver(t,50,14/np.pi/1,4.5)
for t in(T(13)+2.9,T(13)+8.6):quiver(t,45,4/np.pi,3.0,.045)
for t in(T(13)+6.1,T(13)+11.6):quiver(t,62,14/np.pi,2.6,.04)
for t in(T(13)+9.6,T(13)+13.0):twang(t,74,.06);add(fx,whoosh(1.8,500,3200,.25),t+.4,.08)
add(fx,whoosh(1.0,120,700,.8),T(14)-.1,.25);add(fx,filt(thud(1,48),260),T(14)+1.0,.6);rumble(T(14)+.6,T(14)+4,.06)
quiver(T(15)-.6,50,9/np.pi,8.0,.035)
add(fx,whoosh(1.3,200,1300,.6),T(16)+3.9,.24);add(fx,boom(2),T(16)+3.95,.25)
swell(T(17)+3.4,.18,1.6);add(fx,boom(4),T(17)+3.4,.4);quiver(T(17)+3.0,57,6/np.pi,2.6,.05)
rumble(T(17)+5.2,T(17)+9.6,.10);swell(T(17)+9.6,.5,2.6);add(fx,boom(5),T(17)+9.6,.85);add(fx,whoosh(2.4,300,4200,.06),T(17)+9.55,.3);quiver(T(17)+9.2,69,6/np.pi,4.2,.10);quiver(T(17)+9.2,76,6/np.pi,4.2,.05)
add(fx,whoosh(.9,900,6000,.15),T(17)+13.2,.10)
for i in range(6):glass(74+[0,2,4,7,9,12][i],.06,T(18)+8.05+i*.42,(i-2.5)/4)
glass(86,.04,T(19)+.4,-.5)
add(fx,thud(1,75),T(20)-.2,.18);glass(81,.05,T(20)+1.45);glass(86,.06,T(20)+9.7,.4)
rumble(T(21)-.3,T(22)-.5,.06);glass(79,.05,T(21)+1.5,.4)
add(fx,whoosh(2.4,150,900,.5),T(22)+4.4,.14);add(fx,whoosh(2.0,150,900,.6),T(22)+6.8,.14)
add(fx,whoosh(4.6,250,1900,.7),T(23)+.4,.16);add(fx,boom(5),T(23)+5.3,.4)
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
