import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;_C=json.load(open("cues.json"));T=_C["dur"];N=int(T*SR);r=np.random.default_rng(8)
TONES=[];mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);send=np.zeros((N,2),np.float32)
def flt(x,f,k='low',o=2): return sosfilt(butter(o,np.asarray(f)/(SR/2),k,output='sos'),x,axis=0)
def add(b,t,x,g=1.,pan=0.,rv=0.):
    i=int(t*SR); x=np.asarray(x,np.float32)
    if x.ndim==1: x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    n=min(len(x),N-i)
    if n<=0:return
    b[i:i+n]+=x[:n]*g
    if rv: send[i:i+n]+=x[:n]*g*rv
def tt(d): return np.arange(int(d*SR))/SR
def env(d,a,rl):
    t=tt(d); return np.clip(t/a,0,1)**.7*np.clip((d-t)/rl,0,1)**1.3
def hz(m): return 440*2**((m-69)/12)
def pad(t,d,notes,g=.05,bright=900,a=2.2,rl=2.6):
    x=tt(d);L=np.zeros(len(x));R=np.zeros(len(x))
    for n in notes:
        for k in range(4):
            f=hz(n)*(1+r.uniform(-.0035,.0035));p=r.uniform(0,6.28);v=0
            for h in range(1,9): v=v+np.sin(2*np.pi*f*h*x+p*h)/h**1.35*(1 if h*f<9000 else 0)
            w=r.uniform(.15,.85); L+=v*w;R+=v*(1-w)
    s=np.stack([L,R],1)/len(notes)**.6; lo=flt(s,bright*.45);hi=flt(s,bright*1.6)
    m=(.5+.5*np.sin(2*np.pi*x/d*1.-1.4))[:,None]; add(mus,t,(lo*(1-m)+hi*m)*env(d,a,rl)[:,None],g,rv=.5)
def bell(t,n,g=.06,pan=0,dec=1.6,b=mus,ratio=3.,idx=1.4):
    x=tt(dec*3);f=hz(n);v=np.sin(2*np.pi*f*x+idx*np.exp(-x*6)*np.sin(2*np.pi*f*ratio*x))*np.exp(-x/dec*1.6)*np.clip(x/.004,0,1); add(b,t,v,g,pan,.7)
def pluck(t,f,g=.2,dec=2.2,pan=0,b=fx):
    x=tt(dec);v=sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.6+h*.9))/h for h in range(1,8)); add(b,t,v*np.clip(x/.003,0,1)*np.clip((dec-x)/.2,0,1),g,pan,.5)
def sub(t,d,n,g=.12,a=1.5,rl=2): x=tt(d);f=hz(n);add(mus,t,(np.sin(2*np.pi*f*x)+.25*np.sin(4*np.pi*f*x))*env(d,a,rl),g)
def boom(t,g=.6,f0=95,f1=32,d=3.):
    x=tt(d);f=f1+(f0-f1)*np.exp(-x*9);v=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*1.9)*np.clip(x/.002,0,1);add(fx,t,np.tanh(v*1.6),g,rv=.25)
    n=r.standard_normal((int(.5*SR),2))*np.exp(-tt(.5)*18)[:,None];add(fx,t,flt(n,2600),g*.28,rv=.6)
def whoosh(t,d,f0,f1,g=.2,peak=.7,pan0=0,pan1=0):
    n=r.standard_normal(int(d*SR));x=np.linspace(0,1,len(n));out=np.zeros(len(n));B=48;L=len(n)//B;w=np.hanning(2*L)
    for k in range(B-1):
        c=f0*(f1/f0)**((k+1)/B);s=n[k*L:(k+2)*L]*w[:len(n[k*L:(k+2)*L])];out[k*L:k*L+len(s)]+=flt(s,[c*.7,min(c*1.4,22000)],'band')
    e=np.where(x<peak,(x/peak)**2,((1-x)/(1-peak))**1.5);p=(pan0+(pan1-pan0)*x+1)*np.pi/4;v=out*e*2
    add(fx,t,np.stack([v*np.cos(p),v*np.sin(p)],1),g,rv=.3)
def riser(t,d,n0,n1,g=.08):
    x=tt(d);u=x/d;f=hz(n0+(n1-n0)*u**2);v=sum(np.sin(2*np.pi*np.cumsum(f*(1+.004*k))/SR*h)/h for k in(-1,0,1) for h in(1,2,3));add(fx,t,v*u**2*np.clip((d-x)/.05,0,1),g,rv=.4)


C_={(c['id'],c['i']):(c['t0'],c['t1']) for c in _C['cues']};q=lambda id,i=0,e=0:C_[(id,i)][e];SIL=[]
def arp(a,b,notes,st=.5,g=.018,dec=1.1):
    for i,z in enumerate(np.arange(a,b,st)): bell(z,notes[(i*5)%len(notes)],g,np.sin(i*1.7)*.7,dec)
def tick(t,g=.03,p=0.): f=r.choice([1318,1568,1760,2093,2637]);add(fx,t,np.sin(2*np.pi*f*tt(.09))*np.exp(-tt(.09)*70),g,p,.6)
def hum(t,d,g=.05):
    x=tt(d);add(fx,t,(np.sin(2*np.pi*55*x)+.5*np.sin(2*np.pi*110.3*x)+.25*np.sin(2*np.pi*220.5*x))*env(d,.5,.7),g,rv=.2)

S=lambda k,i=0,e=0:q(k,i,e)
# D minor / B flat colours. Orbit figure D-A-F-A turning; the halo is one low warm chord that enters under it.
def P_(a,b,notes,g=.046,br=1200,at=1.6,ov=.5): pad(a-.2,b-a+ov+.2,notes,g,br,at)
Dm=[50,57,62,65,69];Bb=[46,58,62,65];F_=[41,53,60,65,69];Cm=[48,55,60,64];Gm=[43,55,58,62];A7=[45,57,61,64];HALO=[38,45,50,57,62,65,69]
pad(.1,S('a2')+.5,Dm,.055,1300,1.8);sub(.1,S('a2')+.6,38,.09);boom(1.1,.30,80,36);arp(1.6,S('a2'),[74,81,77,81],.5,.024,1.4)
P_(S('a2'),S('a3'),Bb,.046,1100);arp(S('a2'),S('a3'),[74,81,77,81],.34,.018,1.)
P_(S('a3'),S('a4'),Gm,.044,900);riser(S('a3',0,1)-2.2,2.2,50,62,.05);boom(S('a3',0,1)+.1,.5,72,30,3.4);whoosh(S('a3',0,1),3.6,900,180,.16,.25,-.5,.5);sub(S('a3',0,1),3.4,31,.10,.2,2)
P_(S('a4'),S('b1'),HALO,.058,1900,.5);boom(S('a4',1)-.1,.42,80,37,3);sub(S('a4'),5.5,38,.11);[bell(S('a4',1)+.3+i*.4,n,.055,(i-1)*.4,2,fx) for i,n in enumerate((74,77,81))]
P_(S('b1'),S('b2'),Dm,.036,1000);P_(S('b2'),S('b2',2),F_,.038,1100);arp(S('b1'),S('b2',2),[69,77,74,77],.6,.015)
P_(S('b2',2),S('b3'),A7,.044,1100,.8);riser(S('b2',2)-.1,S('b2',2,1)-S('b2',2)-.4,57,69,.05);whoosh(S('b2',2,1)-.9,3.0,300,1500,.13,.35,-.2,.7);boom(S('b2',2,1)-.6,.3,90,40,1.6)
P_(S('b3'),S('b4'),Bb,.038,1000);P_(S('b4'),S('c1'),F_,.046,1700)
for i,n in enumerate((81,77,74,69)): bell(S('b3')+.5+i*1.1,n,.06,.2*i,1.8,fx)
bell(S('b4',0,1)+.1,77,.06,0,2.2,fx);bell(S('b4',0,1)+.1,65,.05,0,2.2,fx)
P_(S('c1'),S('c2'),Dm,.040,1100);arp(S('c1'),S('c2'),[69,74,77,74],.7,.014)
P_(S('c2'),S('c2',1),Bb,.040,1200);P_(S('c2',1),S('c3'),Gm,.040,1200);bell(S('c2',1)+.4,81,.055,-.7,2,fx);bell(S('c2',2)+.4,70,.055,.7,2,fx)
P_(S('c3'),S('c4'),Dm,.036,950);[tick(z,.020,.5*np.sin(z)) for z in np.arange(S('c3',1),S('c4')-.3,.25)]
P_(S('c4'),S('c5'),A7,.048,1500,.7);z0=S('c4',0,1)-.4
for i in range(12): bell(z0+i*.24,(62,65,69,74,76,77,77,77,77,77,77,77)[i],.045,-.6+i*.1,1.2,fx)
P_(S('c5'),S('d1'),Bb,.046,1400);boom(S('c5',1),.34,75,34,2.4);sub(S('c5'),8,34,.08)
P_(S('d1'),S('d2'),HALO,.060,1700,2.);sub(S('d1'),8,38,.11);whoosh(S('d1',1)-.4,4.2,180,900,.11,.6,-.5,.5);bell(S('d1',1)+.3,74,.06,0,2.4,fx)
P_(S('d2'),S('d2',3,1)+.3,Gm,.038,1000);t=S('d2',3,1);P_(t,S('d3'),HALO,.060,2000,.8);boom(t+.1,.44,72,32,3);whoosh(t,3.6,900,200,.12,.25,-.9,-.5);arp(t+.4,S('d3'),[74,81,77,86],.3,.020)
P_(S('d3'),S('d3',2),F_,.046,1600);P_(S('d3',2),S('d4'),Bb,.044,1700);bell(S('d3',1,1)-.2,77,.06,0,2.4,fx);bell(S('d3',1,1)-.2,65,.06,0,2.4,fx);arp(S('d3',4),S('d4'),[81,86,89,93],.33,.013)
P_(S('d4'),S('e1'),HALO,.058,2100,1.);whoosh(S('d4',2)-1.4,3.4,200,1400,.12,.5);boom(S('d4',2)+.2,.42,70,30,3.4);sub(S('d4'),7,38,.11)
P_(S('e1'),S('e2'),Gm,.038,900);[pluck(x,hz(n),.05,1.8,p,mus) for x,n,p in((S('e1',1)+.1,62,-.5),(S('e1',1)+1.2,65,0),(S('e1',1)+2.2,58,.5))]
P_(S('e2'),S('e3'),A7,.040,1200);riser(S('e2',1)+1.5,3.6,64,76,.03);bell(S('e2',1)+5.,81,.07,0,2.6,fx)
P_(S('e3'),S('e4'),Dm,.040,1300)
for z in np.arange(S('e3',1)+.4,S('e4')-.5,.09): bell(z,r.choice([74,77,81,86,89]),.016,r.uniform(-.9,.9),.7,fx)
P_(S('e4'),S('f1'),Bb,.036,1000);[bell(S('e4')+.1+i*.16,(74,81,77,86)[i%4],.018,np.sin(i*2)*.7,1,fx) for i in range(13)]
P_(S('f1'),S('f2'),Gm,.044,1000);sub(S('f1'),7,31,.10)
tc=S('f2',2)+.5
P_(S('f2'),tc,Dm,.044,1100);riser(S('f2',1),tc-S('f2',1),38,57,.07);boom(tc,.62,85,28,4.2);whoosh(tc-.6,4.8,250,1200,.20,.25,-.4,.4);sub(tc,5,26,.12,.1,3);P_(tc,S('f3'),Bb,.050,1300,.4)
P_(S('f3'),S('f4'),Gm,.042,1000);P_(S('f4'),S('f4',1),A7,.040,1200);P_(S('f4',1),S('f5'),Dm,.046,1500);bell(S('f4',2)+.2,74,.07,.5,2.4,fx);bell(S('f4',2)+.5,69,.07,-.4,2.4,fx);boom(S('f4',2)+.2,.3,75,36,2.2)
P_(S('f5'),S('g1'),HALO,.058,1900,.8);whoosh(S('f5')+.5,3.4,300,1500,.11,.5,-.7,.8);sub(S('f5'),5,38,.10)
P_(S('g1'),S('g2'),F_,.044,1500);[bell(S('g1',0)+1.+i*.32,(65,69,72,77,81,84)[i],.055,-.6+i*.22,1.8,fx) for i in range(6)]
P_(S('g2'),S('g2',2),Bb,.038,1100);whoosh(S('g2')-.1,5.5,500,1300,.05,.5,-.8,.8);P_(S('g2',2),S('g3'),F_,.044,1500);bell(S('g2',2,1)-.6,77,.07,0,2.2,fx);n=r.standard_normal((int(.5*SR)));add(fx,S('g2',2)+2.6,flt(n,[2500,9000],'band')*env(.5,.12,.35),.05,0,.2)
P_(S('g3'),S('h1'),Dm,.050,1700);arp(S('g3',2),S('h1'),[74,81,77,86],.4,.017);sub(S('g3',2),6,38,.09)
P_(S('h1'),S('h2'),Gm,.040,800);hum(S('h1'),S('h2')-S('h1'),.035);sub(S('h1'),10,31,.09);[bell(z,86,.012,np.sin(z)*.6,2,fx) for z in np.arange(S('h1',1),S('h2'),1.7)]
P_(S('h2'),S('i1'),A7,.040,900,.8);FLT=json.load(open('flash.json'))['t'] if __import__('os').path.exists('flash.json') else S('h2')+1.6
bell(FLT,93,.10,0,3.2,fx);bell(FLT+.02,81,.06,0,3.2,fx);boom(FLT,.25,110,50,1.4)
P_(S('i1'),S('i2'),Bb,.046,1300);P_(S('i2'),S('i3'),Gm,.040,1000);off=S('i2',0,1)+.1;whoosh(off,2.0,2200,160,.16,.2);boom(off+.2,.3,70,34,2.6)
pad(S('i3')-.6,T-S('i3')+.5,HALO,.072,2100,1.4,4.5);sub(S('i3')-.4,T-S('i3')+.2,38,.13,1.2,4);[bell(S('i3',0,1)+.3+i*.62,(74,81,77,86,89)[i],.05,(i-2)*.3,3,fx) for i in range(5)]
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
for p,q_ in SIL: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
