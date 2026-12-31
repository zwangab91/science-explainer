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
# A minor / F lydian colours; staircase motif A-C-E-A rises one note per step
M=[57,60,64,69]
pad(.1,S('a2')+.6,[45,52,57,60,67],.055,1300,1.8);sub(.1,S('a2')+1,33,.09);boom(.9,.30,80,34);arp(1.4,S('a2'),[69,76,72,79],.62,.022,1.5)
pad(S('a2')-.3,S('a3')-S('a2')+.6,[41,53,57,60,64],.046,1000);boom(S('a2')+4.5,.38,70,34,2.6);hum(S('a2')+4.6,S('a3')-S('a2')-4.4,.05);riser(S('a2')+5.5,S('a3')-S('a2')-5.4,45,57,.035)
pad(S('a3')-.2,S('a4')-S('a3')+.5,[45,52,57,64],.048,1700)
for i in range(4): bell(S('a3')+1.5+i*.55,M[i]+12,.055,(i-1.5)*.3,1.6,fx)
pad(S('a4')-.2,S('a5')-S('a4')+.5,[43,50,55,59,64],.044,1300);[bell(S('a4',1)+.2+i*.5,76,.045,(i-1)*.6,1.6,fx) for i in range(3)]
pad(S('a5')-.2,S('b1')-S('a5')+.4,[41,53,57,60,64],.05,1800);sub(S('a5'),4,29,.08)
pad(S('b1')-.4,S('b2')-S('b1')+.7,[45,52,57,60],.038,1000);arp(S('b1'),S('b1',1)+1.6,[69,72,76,81],.5,.013);hum(S('b1',1)+1.6,S('b2')-S('b1',1)-1.6,.04);boom(S('b1',1)+1.7,.34,72,36,2.2);whoosh(S('b1',1)+1.6,2.8,350,1500,.08,.4,.2,-.2)
pad(S('b2')-.2,S('b3')-S('b2')+.4,[43,50,57,60],.036,950);riser(S('b2',2)+.2,S('b2',2,1)-S('b2',2)-.2,57,69,.05)
pad(S('b3')-.2,S('b3',5)-S('b3')+.2,[45,52,57],.045,1000,1.);sub(S('b3'),9,33,.07)
for i in range(4): z=S('b3',i+1);bell(z,M[i]+12,.085,0,2.2,fx);bell(z,M[i],.06,0,2.2,fx);boom(z,.26,85,40,1.4)
pad(S('b3',5)-.2,S('c1')-S('b3',5)+.6,[45,52,57,60,64,69],.055,2200,.6);arp(S('b3',5),S('c1'),[81,84,88,93],.3,.018)
pad(S('c1')-.3,S('c2')-S('c1')+.6,[41,53,57,60],.040,1000);[tick(z,.022,np.sin(z*3)) for z in np.arange(S('c1',1),S('c2'),.21)]
pad(S('c2')-.2,S('c3')-S('c2')+.5,[43,50,55,62],.042,1300);[tick(z,.040,((z*.25)%1)*1.6-.8) for z in np.arange(S('c2',1),S('c3')-.4,.24)];whoosh(S('c2',3)-.1,1.6,400,1700,.08,.5,-.7,.7);whoosh(S('c2',3)+1.3,1.6,400,1700,.08,.5,.7,-.7)
pad(S('c3')-.2,S('c4')-S('c3')+.5,[45,52,57,60,64],.048,1700);z=S('c3',2);[bell(x,M[i]+12,.075,0,2.,fx) for i,x in enumerate((S('c3',1)+1.9,z+.6,z+1.2))]
pad(S('c4')-.2,S('c5')-S('c4')+.5,[41,53,57,60],.040,1100)
for x in np.arange(S('c4',3)-1.2,S('c5')-.2,1/5.25): tick(x,.045,0.)
pad(S('c5')-.2,S('d1')-S('c5')+.4,[45,52,57,60,64],.05,1900);[bell(x,M[i]+12,.075,0,2.,fx) for i,x in enumerate((S('c5')+1.6,S('c5',1),S('c5',2)))]
pad(S('d1')-.3,S('d2')-S('d1')+.5,[40,52,55,59],.042,800);sub(S('d1'),6,28,.09);boom(S('d1',1)+1.7,.40,85,38,2.);whoosh(S('d1',1)-.6,3.,900,300,.08,.7)
pad(S('d2')-.2,S('d2',2)-S('d2')+.4,[41,53,57,60],.042,1200);hum(S('d2')-.2,S('d3')-S('d2'),.035);pad(S('d2',2)-.2,S('d3')-S('d2',2)+.5,[45,52,57,64,69],.055,2200,1.);whoosh(S('d2',2)-1.5,3.,300,1500,.09,.5,-.5,.3);whoosh(S('d2',2)+1.6,3.2,350,1700,.09,.5,-.2,.6);arp(S('d2',2)+1,S('d3'),[76,81,84,88],.36,.018)
pad(S('d3')-.2,S('d3',2)-S('d3')+.4,[43,50,55,59,62],.045,1400);arp(S('d3',1),S('d3',2),[67,71,74,79],.44,.014);pad(S('d3',2)-.2,S('e1')-S('d3',2)+.4,[45,52,57,60,64],.046,1500);bell(S('d3',3,1)-.4,69,.06,0,2.,fx)
# doughnut: plucked and playful
for i,z in enumerate(np.arange(S('e1',1),S('e2')-.4,.42)): pluck(z,hz([57,64,60,69,65,60,64,72][i%8]),.055,1.6,np.sin(i*1.3)*.5,mus)
pad(S('e1')-.2,S('e2')-S('e1')+.4,[41,53,57,60],.030,1000);whoosh(S('e1',3)-.1,.7,900,300,.07,.5);whoosh(S('e1',4)-.05,.8,400,1200,.07,.5);whoosh(S('e1',5),2.2,300,1600,.09,.6,-.3,.3);bell(S('e1',5,1)+.2,81,.06,0,2,fx)
pad(S('e2')-.2,S('e2',1)-S('e2')+.4,[43,50,55,59],.040,1000);pad(S('e2',1)-.2,S('e3')-S('e2',1)+.5,[45,52,57,60,67],.050,2000);sub(S('e2',1),5,33,.07);arp(S('e2',2),S('e3'),[76,79,84,88],.4,.018)
pad(S('e3')-.2,S('e3',2)-S('e3')+.3,[41,53,57,60],.038,1100);whoosh(S('e3',1)-1.,2.4,300,1300,.07,.6);boom(S('e3',1)+1.1,.20,120,60,.8);bell(S('e3',2)+1.0,69,.09,0,2.4,fx);bell(S('e3',2)+1.01,81,.05,0,2.4,fx);boom(S('e3',2)+1.0,.3,80,38,1.6)
pad(S('e3',2)+.2,S('e4')-S('e3',2),[45,52,57,64],.045,1700,.8);pad(S('e4')-.2,S('e5')-S('e4')+.4,[43,50,57,60],.044,1200)
for i in range(7): n=r.standard_normal(int(.3*SR));add(fx,S('e4')+.2+i*.42,flt(n,[900,4200],'band')*env(.3,.08,.18),.035,np.sin(i*2.)*.5,.2)
bell(S('e4',2),69,.06,0,2.,fx);cu=S('e5',0,1)-.25;n=r.standard_normal(int(.14*SR));add(fx,cu,flt(n,[2500,9500],'band')*np.exp(-tt(.14)*28),.16,0,.3);boom(cu,.36,95,40,1.6);whoosh(cu+.2,1.3,350,1500,.09,.6,-.4,.4);[bell(cu+1.6,x,.08,0,2.4,fx) for x in(69,72,84)];boom(cu+1.6,.3,80,38,1.6)
pad(S('e5')-.2,S('e5',1)-S('e5')+.3,[40,52,56,59],.040,1000);pad(S('e5',1)-.2,S('e5',2)-S('e5',1)+.4,[41,53,57,60],.040,1100);riser(S('e5',2)-.2,S('e5',3)-S('e5',2)+.1,52,69,.06);pad(S('e5',3)-.3,S('f1')-S('e5',3)+.6,[45,52,57,60,64,69],.055,2200,.5);bell(S('e5',3)+.1,72,.08,0,2.4,fx);bell(S('e5',3)+.1,84,.05,0,2.4,fx);boom(S('e5',3)+.1,.36,85,38,2.)
pad(S('f1')-.2,S('f2')-S('f1')+.5,[43,50,55,59,62],.042,1300);boom(S('f1',1)+.65,.42,70,32,2.);pad(S('f2')-.2,S('f3')-S('f2')+.5,[41,53,57,60],.036,900);[bell(S('f2')+1.6+i*.5,(73,75,78)[i],.04,0,2.,fx) for i in range(3)]
pad(S('f3')-.2,S('f4')-S('f3')+.5,[45,52,57,60],.044,1400);[bell(S('f3',2)+[-.5,.1,.7][i],M[i]+12,.085,0,2.4,fx) for i in range(3)]
pad(S('f4')-.1,T-S('f4')-.1,[41,53,57,60,64,69],.055,2000,1.2,4.5);pad(S('f4',1),T-S('f4',1)-.1,[45,52,57,64,72],.050,2300,1.2,4.5);sub(S('f4'),T-S('f4')-.3,33,.10,1.5,4);arp(S('f4',1,1),T-2.2,[69,76,72,81,84],.46,.024,1.8)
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
