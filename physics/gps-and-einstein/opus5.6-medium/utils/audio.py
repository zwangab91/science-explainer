import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
SR=48000;TL=json.load(open('web/timeline.json'));L=TL['lines'];DUR=TL['dur'];N=int(DUR*SR)+SR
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
I={l['scene']:l['i'] for l in L};t_=lambda k:T(I[k]);e_=lambda k:E(I[k])
secs=[(0,t_('car2')-.3,A,.7,.45),(t_('car2')-.3,e_('car2')+.5,D,.6,.4),(e_('car2')+.5,e_('car3')+.4,B,.6,.4),(e_('car3')+.4,t_('sats')-.4,U,1.1,.8),(t_('sats')-.4,t_('rings2')-.4,A,.65,.75),(t_('rings2')-.4,t_('speed')-.4,D,.55,.45),(t_('speed')-.4,t_('lab')-.4,B,.65,.7),(t_('lab')-.4,t_('lab4')-.5,D,.6,.55),(t_('lab4')+.2,t_('claim')-.4,U,.9,.5),(t_('claim')-.4,t_('solve')-.4,B,.55,.6),(t_('solve')-.4,t_('time')-.4,A,.65,.75),(t_('time')-.4,t_('ecc')-.4,D,.65,.5),(t_('ecc')-.4,t_('street')-.4,B,.6,.7),(t_('street')-.4,t_('clean')-.4,A,.6,.6),(t_('clean')-.4,t_('light')-.4,U,.65,.7),(t_('light')-.4,t_('end')-.4,U,.75,.85),(t_('end')-.4,t_('end2')-.4,A,.7,.6),(t_('end2')-.4,DUR,U,1.0,.8)]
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

def amb(a,b,lo,hi,g):
    x=filt(nz(b-a),[lo,hi],'band');add(fx,x*env(len(x),.8,.8)[:,None],a,g)
def tick(t,g=.1,p=0,hi=0):n=int(.05*SR);q=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*(2400 if hi else 1750)*q)+.4*rng.standard_normal(n))*np.exp(-q*130),t,g,p)
def pulse(t,m=81,g=.08,p=0):add(fx,ping(m,1.4,4),t,g,p)
amb(0,3.5,60,300,.5);amb(t_('car2')-.35,e_('car3')+.4,60,300,.45)
add(fx,boom(4),3.55,.25);[pulse(4.4+i*1.0,88,.05,.3) for i in range(3)]
z=t_('car2')-.35;add(fx,whoosh(2.4,150,1500,.6),z+1.5,.25);add(fx,whoosh(2.2,300,2500,.8),z+3.7,.25);add(fx,thud(60),z+5.9,.35)
z=t_('car3')-.35;add(fx,whoosh(1.3,300,2500,.4),z+1.5,.22);pulse(z+2.7,76,.08)
z=e_('car3')+.45;add(fx,whoosh(1.4,100,1200,.9),z-.9,.3);add(fx,boom(4),z+.4,.55);pulse(z+.5,69,.08);pulse(z+.55,76,.07);pulse(z+.6,81,.05)
z=t_('sats')-.45
for i in range(16):pulse(z+4.7+i*.22,rng.choice([81,83,86,88,93]),.028,rng.uniform(-.7,.7))
z=t_('pulse')-.45;pulse(z+1.1,84,.12);add(fx,whoosh(3.1,300,2600,.9),z+1.1,.14);pulse(z+4.1,88,.10,.2);pulse(z+4.8,83,.10,-.4)
z=t_('rings')-.4
for o,m in((.5,69),(3.3,73),(5.6,76)):add(fx,whoosh(1.5,200,1600,.5),z+o,.16);pulse(z+o+1.3,m,.09)
pulse(z+7.0,88,.1);add(fx,boom(2),z+6.9,.25)
z=t_('rings2')-.4;amb(z,z+8.7,70,400,.3);add(fx,whoosh(1.9,150,1300,.7),z+4.3,.3);add(fx,thud(58),z+6.1,.35)
z=t_('speed')-.4
k=z+.2
while k<z+12.6:tick(k,.07,.4);k+=.5+.13*np.clip((k-z-4.5)/3.5,0,1)
add(fx,whoosh(3.2,150,900,.5),z+6.2,.25);pulse(z+11.6,64,.08)
z=t_('height')-.4;pulse(z+5,76,.09);add(fx,whoosh(1.5,200,1800,.8),z+3.5,.16)
for q,pp,r0 in((0,-.6,.62),(1,0,.52),(2,.6,.43)):
    k=z+.1*q
    while k<z+11.5:tick(k,.035,pp,q);k+=r0
pulse(t_('height2')+1.9,81,.08)
amb(t_('lab')-.4,t_('claim')-.5,50,130,1.1);x=np.arange(int((t_('claim')-t_('lab'))*SR))/SR;add(fx,np.sin(2*np.pi*120*x)*env(len(x),.8,.8),t_('lab')-.4,.02)
for i in range(20):tick(t_('lab2')+.9+(t_('lab3')+.6-t_('lab2'))*(i/19),.045,-.2,1)
pulse(t_('lab3')+1.2,81,.09)
z=t_('lab4')-.45;add(fx,thud(110),z+.72,.9);[tick(z+.68+j*.03,.35) for j in range(3)];pulse(z+.95,76,.1);pulse(z+1.1,81,.09);pulse(z+1.25,88,.07)
z=t_('claim')-.5;pulse(z+1,84,.09);add(fx,whoosh(3.7,120,1400,.85),z+1.,.3);add(fx,thud(55),z+4.65,.3);add(fx,whoosh(1.1,300,2500,.8),z+5.9,.18)
z=t_('xtal')-.45
k=z+2.2
while k<z+7.6:tick(k,.05+.02*rng.random(),0,1);k+=.25+rng.uniform(-.02,.05)
z=t_('solve')-.4
for i,m in enumerate((69,73,76,81)):q=z+.7+i*.35+(1.2 if i==3 else 0);add(fx,whoosh(.8,300,2400,.5),q,.13,-.5+i*.33);pulse(q+.5,m,.06,-.5+i*.33)
def meet(t):add(fx,boom(2.4),t,.4);[pulse(t+.03*i,m,.08) for i,m in enumerate((69,76,81,88))]
q=e_('solve')+.1;add(fx,whoosh(4.6,150,1500,.93),z+4.6,.2);meet(q)
z=t_('shift');add(fx,whoosh(2.6,120,900,.6),z+.6,.28);add(fx,whoosh(2.4,200,1700,.9),z+6.6,.22);meet(z+8.85)
pulse(t_('shift2')+2.7,81,.08)
z=t_('time')-.45;add(fx,whoosh(3,200,1500,.5),z+2.2,.18)
te=e_('time')
for i in range(24):tick(z+8.9+(te-1-z-8.9)*i/23,.04+.002*i,0,1)
add(fx,boom(3,40),te-1.75,.5);add(fx,thud(60),te-1.75,.35)
z=t_('ecc')-.4;add(fx,whoosh(2.6,120,900,.5),z+1.6,.16);add(fx,whoosh(3.2,90,900,.5),z+6.1,.34,.3);add(fx,whoosh(2.4,300,1700,.4),z+8.8,.12,-.3)
z=t_('ecc2')-.4
for i in range(18):pulse(z+.5+i*.36,rng.choice([69,72,74,76,81]),.022,rng.uniform(-.8,.8))
amb(t_('street')-.35,t_('clean')-.45,70,420,.35);z=t_('street')-.35
for i in range(5):add(fx,whoosh(.7,400,2400,.5),z+1.2+i*1.1,.07,rng.uniform(-.5,.5))
z=t_('street2')-.35;add(fx,whoosh(1.4,250,2200,.8),z+4.,.2);meet(z+5.3)
z=t_('clean')-.45;amb(z,z+6.8,200,900,.09);[tick(z+2.95+j*.045,.05,0,1) for j in range(14)]
z=t_('clean')+6.35;add(fx,whoosh(1.2,120,1200,.8),z-.8,.25);[tick(z+.3+j*.07,.05,0,1) for j in range(26)];pulse(z+2.2,81,.1);pulse(z+2.25,88,.08)
z=t_('light')-.4
for k in range(40):
    u=k*1.25-6
    if 0<u<11.8:pulse(z+u,76 if k%2 else 81,.06,-.4+.07*u)
z=t_('end')-.4;amb(z,DUR-1,70,420,.35);add(fx,whoosh(1.7,250,1900,.8),z+3.3,.2)
z=t_('end2')-.35;add(fx,whoosh(7,80,800,.5),z+.4,.35)
for i,m in enumerate((69,73,76,81)):pulse(z+1.8+i*.75,m,.08,-.5+i*.33)
add(fx,boom(4),z+4.7,.45);[pulse(e_('end2')+.3+i*.12,m,.06) for i,m in enumerate((69,76,81,88))]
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
