import numpy as np,soundfile as sf,json,sys
from scipy.signal import fftconvolve,butter,sosfilt
L=json.load(open('web/timeline.json'));DUR=L['dur'];L=L['lines'];T0=lambda i:L[i]['t0'];T1=lambda i:L[i]['t1']
def w(i,s):x=L[i]['text'];return T0(i)+x.index(s)/len(x)*(T1(i)-T0(i))
SR=48000;N=int(DUR*SR)+SR;rng=np.random.default_rng(4);mus=np.zeros((N,2));fx=np.zeros((N,2));f=lambda m:440*2**((m-69)/12)
def filt(x,fc,k='low',o=2):return sosfilt(butter(o,np.array(fc)/(SR/2),k,output='sos'),x,axis=0)
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR));x=x[:max(0,len(b)-i)]
    if not len(x):return
    if x.ndim==1:x=np.stack([x*np.sqrt(.5*(1-pan)),x*np.sqrt(.5*(1+pan))],1)
    b[i:i+len(x)]+=x*g
def env(n,a,r):
    e=np.ones(n);A=max(1,min(n//2,int(a*SR)));R=max(1,min(n//2,int(r*SR)));e[:A]=.5-.5*np.cos(np.pi*np.arange(A)/A);e[-R:]*=.5+.5*np.cos(np.pi*np.arange(R)/R);return e
def pad(m,d):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for c in(0,1):
        for dt in(-.05,.06):
            q=f(m+dt*(1 if c else -1));ph=rng.random()*6.28
            for h in range(1,6):o[:,c]+=np.sin(2*np.pi*q*h*t+ph*h+.3*np.sin(2*np.pi*.13*t+c))/h**2/2
    return o*env(n,1.8,2.2)[:,None]
def mar(m,v=1):n=int(1.0*SR);t=np.arange(n)/SR;q=f(m);return v*(np.sin(2*np.pi*q*t)*np.exp(-t*5.5)+.35*np.sin(2*np.pi*3.93*q*t)*np.exp(-t*16)+.12*np.sin(2*np.pi*9.4*q*t)*np.exp(-t*40))*np.minimum(1,t/.002)
def pizz(m,v=1):n=int(.9*SR);t=np.arange(n)/SR;q=f(m);return v*sum(np.sin(2*np.pi*q*h*t+h)*np.exp(-t*(4.5+2.2*h))/h**1.1 for h in range(1,8))*np.minimum(1,t/.002)
def cel(m,v=1):n=int(2.6*SR);t=np.arange(n)/SR;q=f(m);return v*(np.sin(2*np.pi*q*t)*np.exp(-t*1.8)+.28*np.sin(2*np.pi*4*q*t)*np.exp(-t*5))*np.minimum(1,t/.002)
# G major; light marimba for the car and simulator, open pads and celesta for falling and space
A=[[43,55,59,62],[40,52,55,59],[36,52,55,60],[38,54,57,62]];B=[[40,52,55,59],[36,55,59,64],[43,55,59,62],[38,54,57,62]];S=[[36,55,59,66],[43,55,62,66],[40,55,59,64],[38,54,57,64]];E=[[36,55,60,64],[38,57,62,66],[43,59,62,67],[43,59,62,67]]
sec=[(0,T1(3)+.2,A,.45,.8,.2),(T1(3)+.2,T0(4)-.3,E,1,.9,.9),(T0(4)-.3,T0(8)-.1,A,.4,.75,.25),(T0(8)-.1,T0(10)-.4,B,.7,.35,.6),(T0(10)-.4,T0(12)-.4,A,.6,.9,.4),(T0(12)-.4,T1(13)+.1,B,.6,.55,.3),(T1(13)+.6,T0(16)-.4,S,.95,0,.95),(T0(16)-.4,T0(18)-.4,S,1,.0,.7),(T0(18)-.4,T0(21)-.4,B,.6,.6,.45),(T0(21)-.4,T0(24)-.4,S,.9,.3,.6),(T0(24)-.4,T0(26)-.4,B,.7,.5,.5),(T0(26)-.4,T0(28)-.4,S,1,0,.6),(T0(28)-.4,T0(29)-.4,A,.6,.7,.5),(T0(29)-.4,DUR,E,.9,.9,.9)]
for a,b,ch,pg,mg,cg in sec:
    n=max(1,round((b-a)/2.0));d=(b-a)/n;be=d/4
    for i in range(n):
        c=ch[(i//2)%4];tt=a+i*d
        if b==DUR and i>=n-2:c=E[3]
        if i%2==0:
            for m in c[1:]:add(mus,pad(m,min(2*d,b-tt+.6)+1.8),tt-.25,.085*pg)
            z=np.arange(int((2*d+1)*SR))/SR;add(mus,(np.sin(2*np.pi*f(c[0])*z)+.35*np.sin(4*np.pi*f(c[0])*z))*env(len(z),.7,1.2),tt,.12*pg)
        if tt>DUR-3:continue
        if mg>0:
            add(mus,pizz(c[0]+12),tt,.26*mg,-.15);add(mus,pizz(c[0]+(19 if i%2 else 12)),tt+2.5*be,.14*mg,-.1)
            for k,j in enumerate((1,3,2,3)):add(mus,mar(c[j]+12,rng.uniform(.7,1)),tt+k*be+(be/2 if k==3 else 0),.15*mg,.25)
        if cg>0:
            q=[c[1]+24,c[3]+12,c[2]+24,c[3]+24]
            for k in range(3):
                if rng.random()<.5:add(mus,cel(q[(i*3+k*2)%4],rng.uniform(.5,1)),tt+k*be,.075*cg,rng.uniform(-.5,.5))
mus=filt(mus,6500)
nz=lambda d:rng.standard_normal((int(d*SR),2))
def whoosh(d,lo=200,hi=1800,pk=.6):x=nz(d);t=np.linspace(0,1,len(x));e=np.where(t<pk,(t/pk)**2.2,((1-t)/(1-pk))**1.5)[:,None];return filt(x,[lo,hi],'band')*e
def boom(d=3):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(38*t+28*(1-np.exp(-t*5))/5))*np.exp(-t*1.6)*np.minimum(1,t/.01)
def ping(m,d=1.6):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f(m)*t)*np.exp(-t*4)+.3*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*9))*np.minimum(1,t/.003)
def tock(g=1):t=np.arange(int(.08*SR))/SR;return g*(np.sin(2*np.pi*1500*t)*np.exp(-t*90)+.5*np.sin(2*np.pi*3100*t)*np.exp(-t*160))*np.minimum(1,t/.001)
def engine(d,f0=26,f1=62,idle=0):
    t=np.arange(int(d*SR))/SR;u=np.clip((t-idle)/max(.1,d-idle),0,1);q=f0+(f1-f0)*u**.7;ph=2*np.pi*np.cumsum(q)/SR;s=sum(np.sin(ph*h+h*h)/h**.9 for h in range(1,12))*(1+.25*np.sin(ph/2));s=filt(s,520)+.25*filt(rng.standard_normal(len(t)),[80,700],'band');return s*(.35+.65*np.clip(u*3,0,1))*env(len(t),.25,.5)
def rumble(d,hi=180):x=filt(nz(d),hi);return x*env(len(x),.8,.8)[:,None]
def wind(d):x=filt(nz(d),[250,1400],'band');t=np.arange(len(x))/SR;return x*(env(len(x),.9,.7)*(.7+.3*np.sin(2*np.pi*.4*t)))[:,None]
go=T0(1)+.35;c1=w(1,'The charm')-.15;c2=w(1,'Your head')-.15;c3=T0(2)-.2
add(fx,engine(3.0,24,25),0,.05);add(fx,ping(84,.5),go-.45,.05);add(fx,engine(c1-go+.3+.4),go-.4,.17)
for a,b in((c1,c2),(c2,c3),(w(2,'goes')-.3,T0(3)-.3)):add(fx,engine(b-a+.3),a,.13)
add(fx,whoosh(1.0,300,1700,.5),w(2,'goes')-.2,.16);add(fx,ping(79),w(2,'goes')+.35,.08);add(fx,ping(86),w(2,'goes')+.5,.06)
add(fx,engine(T1(3)-T0(3)+.8,50,56),T0(3)-.3,.05);add(fx,boom(),T1(3)+.35,.45);add(fx,whoosh(2.4,200,1500,.4),T1(3)+.3,.22);add(fx,ping(91,2),T1(3)+.6,.06)
for q in('Gravity pulls','and squeezes'):add(fx,whoosh(1.2,200,1200),w(4,q)-.4,.10)
add(fx,ping(81),w(5,'arrow'),.06);add(fx,ping(74),w(5,'opposite'),.06)
ta=w(6,'speeds up');add(fx,engine(4.5,26,58),ta-.1,.12)
for q,m in(('that feels',74),('a second',78)):add(fx,ping(m),w(6,q),.05)
add(fx,ping(81),w(7,'down has'),.07);add(fx,ping(86),w(7,'The balloon'),.07)
add(fx,whoosh(T1(8)-w(8,'tilt')+1.0,120,900,.6),w(8,'tilt')-.1,.30);add(fx,ping(79,2),T1(8)+.8,.07);add(fx,ping(83,2),T1(8)+.95,.06)
add(fx,whoosh(1.3,500,2600,.7),w(9,'Cover')-.1,.13)
add(fx,whoosh(2.7,90,480,.5),w(10,'tip')-.3,.38);t=np.arange(int(2.7*SR))/SR;add(fx,filt(np.sign(np.sin(2*np.pi*(70+16*t)*t)),420)*env(len(t),.3,.6),w(10,'tip')-.3,.05)
add(fx,boom(),w(11,'Speeding')-.05,.25)
cut=T1(13)+.12
def snap():t=np.arange(int(1.2*SR))/SR;return (rng.standard_normal(len(t))*np.exp(-t*70)+.7*sum(np.sin(2*np.pi*q*t*(1+.02*np.exp(-t*8)))*np.exp(-t*(5+i*2)) for i,q in enumerate((310,523,847,1290))))*np.minimum(1,t/.002)
add(fx,snap(),cut,.22);add(fx,whoosh(1.4,100,900,.35),cut,.40);add(fx,wind(T0(16)-.6-cut-.3),cut+.3,.16)
gs=w(14,'shrinks')-.75;add(fx,whoosh(1.0,300,1200,.3),gs,.10);add(fx,ping(88,2),gs+.9,.05);add(fx,ping(72),w(15,'But the gravity'),.06)
add(fx,rumble(T0(18)-T0(16),90),T0(16)-.4,.22);add(fx,ping(78),w(16,'gravity is')+1.1,.06)
for k in range(4):add(fx,ping(83-k,1.2),T0(17)-.3+2.4*k+2.0,.04)
add(fx,wind(T0(19)-T0(18)),T0(18)-.4,.10);tq=w(18,'If the apple')+.5+np.sqrt((1.02-.075)/.075);t=np.arange(int(.25*SR))/SR;add(fx,np.sin(2*np.pi*120*t)*np.exp(-t*24)*np.minimum(1,t/.003),tq,.22)
add(fx,whoosh(1.8,200,1600,.6),w(19,'It let two')-.5,.14);add(fx,ping(76),w(19,'titanium'),.06,-.3);add(fx,ping(83),w(19,'platinum'),.06,.3)
rc=T0(20)-.3;rs=w(20,'they would')+.15;add(fx,whoosh(rs-rc+.3,120,2200,.92),rc,.22);add(fx,boom(),rs,.35);add(fx,ping(91,2),rs+1.3,.07)
add(fx,rumble(T1(22)-T0(21)+.6,170),T0(21)-.4,.38)
l0=w(22,'While')-.35;l1=w(22,'So the light')+.45;t=np.arange(int((l1-l0)*SR))/SR;add(fx,np.sin(2*np.pi*(520+30*t)*t)*env(len(t),.4,.3),l0,.022);add(fx,ping(81),l1,.09)
for a in(w(22,'From the inside')-.25+1.7,T0(23)-.3+2.2):add(fx,ping(81),a,.06)
add(fx,whoosh(2.8,300,1800,.55),w(23,'But starlight'),.14);add(fx,ping(88,2),w(23,'But starlight')+2.8,.06)
tk=w(24,'flashing')-.1;n=0
add(fx,rumble(w(25,'So on')-T0(24),150),T0(24)-.4,.22)
while tk+n<w(25,'When you')-.3:
    add(fx,ping(93,.35),tk+n,.045,.0);b=tk+n+1.5
    if b<w(25,'When you')-.3:add(fx,ping(81,.45),b,.05,.0)
    n+=1
for k in range(5):add(fx,tock(),w(25,'When you')+k*.9,.04)
add(fx,rumble(T0(28)-T0(26),85),T0(26)-.4,.22);add(fx,whoosh(4.5,90,500,.7),w(26,'In a falling'),.18);add(fx,whoosh(3,120,900,.5),T0(27)-.3,.2)
for q,m in(('Speeding up',74),('Falling',78),('And from',81)):add(fx,whoosh(.8,300,1800),w(28,q)-.7,.12);add(fx,ping(m),w(28,q)-.1,.06)
ge=w(29,'pulls away')-.1;add(fx,engine(T0(30)-ge+.4,25,58),ge-.35,.13);add(fx,ping(86,2),w(30,'up')+.1,.07);add(fx,engine(DUR-T1(30)-.6,54,40),T1(30)+.6,.07)
n=int(2.4*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4600)*np.exp(-t*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(mus[:,c]+.5*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');v=np.interp(np.arange(len(v)*2)/2,np.arange(len(v)),v);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V/=np.maximum(1,(lvl/.09)**.45);V/=np.abs(V).max();V*=.78
H=np.hanning(int(.7*SR));en=np.clip(fftconvolve((np.abs(V)>.02).astype(float),H/H.sum(),'same')*3,0,1);B=mus+.5*wet;B/=np.abs(B).max();F=fx/np.abs(fx).max()*.7
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
mix=np.stack([V,V],1)*.9+B*.60*(1-.70*en)[:,None]+F*(1-.35*en)[:,None];e=int(DUR*SR);k=int(1.8*SR);fo=np.ones(N);fo[e-k:e]=np.linspace(1,0,k)**1.4;fo[e:]=0;mix=np.tanh(mix*1.1*fo[:,None])/1.06
sf.write('out/mix.wav',mix[:e],SR);print('vo',rms(V[np.abs(V)>.02]),'music under',rms((B*.6*(1-.7*en)[:,None])[en>.5]),'music alone',rms((B*.6)[en<.1]),'fx',rms(F),'peak',np.abs(mix).max())
