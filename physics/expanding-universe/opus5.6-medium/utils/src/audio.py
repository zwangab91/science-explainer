import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=json.load(open('cues.json'))['dur']+.03;N=int(T*SR);r=np.random.default_rng(8)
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


_c={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open('cues.json'))['cues']}
Q=lambda i,n=0,e=0:_c[(i,n)][e]
boomt=lambda t,g:boom(t,g,95,34,3)
def tick(t,g=.03,p=0,f=2400): add(fx,t,np.sin(2*np.pi*f*tt(.05))*np.exp(-tt(.05)*130),g,p,.4)
def hiss(t,d,f0,f1,g,a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,[f0,f1],'band')*env(d,a,rl)[:,None],g,rv=.2)
def arp(a,b,st,notes,g,dec=1.): [bell(z,notes[i%len(notes)],g,np.sin(i*1.7)*.65,dec) for i,z in enumerate(np.arange(a,b,st))]
D=json.load(open('cues.json'))['dur']
# opening
pad(.1,9,[38,50,57,64,69],.05,1100,1.5);sub(.1,29,26+12,.08);pad(8.2,8,[41,53,57,60,67],.048,1200);pad(15,8,[43,50,58,62,65],.05,1400);arp(2,15,1.15,[81,76,88,83,79],.014,1.8)
for z,p in((Q('a2',0)-.05,-.7),(Q('a2',2)-.1,.6)): whoosh(z,1.4,300,2600,.13,.6,-p,p)
whoosh(Q('a3',0)-.5,5,180,1800,.10,.85);boomt(Q('a3',1)+.9,.5);pad(Q('a4',0)-.3,7.6,[38,50,57,62,66,69],.06,1900,1.,3);boomt(Q('a4',1,1)+.55,.45);arp(Q('a4',1,1)+.8,Q('b1',0)-.6,.42,[74,78,81,86,90,93],.02,1.8)
# spectra
pad(Q('b1',0)-.3,7.5,[45,52,57,61],.038,1000);pad(Q('b1',2)-.4,6,[43,50,59,62],.04,1100)
for i,n in enumerate([74,76,79,83]): bell([Q('b1',0)+.3,Q('b1',2),Q('b1',2)+.45,Q('b1',2)+.9][i],n,.035,-.5+.3*i,1.6,fx)
x=tt(5.);f=330*np.exp(-np.log(1.62)*np.clip((x-.3)/3.9,0,1));add(fx,Q('b2',0),np.sin(2*np.pi*np.cumsum(f)/SR)*env(5.,.6,1.)*.6,.05,rv=.5);pad(Q('b2',0)-.3,7,[40,52,55,59],.04,1000)
pad(Q('b3',0)-.3,8.2,[45,52,57,61,64],.046,1400)
for z in np.sort(Q('b3',0)+.3+4.3*r.random(150)): tick(z,.012,r.uniform(-.7,.7),r.choice([1175,1397,1760,2093]))
bell(Q('b3',2),76,.05,-.2,1.6,fx);bell(Q('b3',2)+.85,88,.05,.2,1.8,fx)
# two maps
pad(Q('c1',0)-.3,7,[50,57,62],.034,900);pad(Q('c1',2)-.2,7,[48,55,60,64],.036,1000);whoosh(Q('c1',2)+.1,1.,400,2200,.07,.5);riser(Q('c1',2)+1.2,1.5,57,64,.02);whoosh(Q('c2',0)+.4,2.4,1800,300,.07,.7)
boomt(Q('c2',0)+2.75,.4);pad(Q('c2',1)-.7,8,[43,50,55,59,62,66],.05,1900,.6);[bell(Q('c2',1)-.1+.07*i,n,.035,0,2,fx) for i,n in enumerate([74,79,83,86,90])]
sub(Q('c1',0),38,38,.07)
for z0,z1,ns in((Q('c3',0)+.9,Q('c3',0,1)-.1,[45,52,57,61,64,69]),(Q('c5',0)-.05,Q('c5',0)+.95,[47,54,59,62,66]),(Q('c5',1)-.05,Q('c5',1)+.95,[43,50,55,59,62,67]),(Q('c5',3)-.3,Q('c5',3,1)+.2,[38,50,57,62,66,69])):
    whoosh(z0,z1-z0+.3,250,1500,.08,.75,-.5,.5);bell(z1,ns[-1]+12,.05,0,2.2,fx);bell(z1+.06,ns[-2]+12,.03,.3,2.2,fx);pad(z1-.5,4.6,ns,.046,1700,.6,1.8);boom(z1,.18,110,50,1.6)
# loaf
def pz(t,f,p=0): pluck(t,f,.13,1.5,p,mus)
N0=[196,247,294,370,294,247]
for i,z in enumerate(np.arange(Q('d1',0)-.1,Q('d4',0)-.6,.52)):
    b=[1,1.1225,.8909,1][(i//12)%4];pz(z,N0[i%6]*b,.3*(-1)**i)
    if i%6==0: pz(z,98*b,0)
pad(Q('d1',0)-.2,16,[43,55,59,62],.026,900);pad(Q('d2',0),16,[45,57,61,64],.026,900);u0=Q('d1',2)+.55;riser(u0,Q('d1',2,1)+1.1-u0,48,60,.03);hiss(u0,3.6,200,900,.03,1.,1.)
for i in range(3): tick(Q('d1',1)+1.+.25*i,.05,-.3+.3*i,1500)
for z,n in((Q('d2',1),74),(Q('d2',2),79),(Q('d2',4),74),(Q('d2',5),86),(Q('d3',2),83)): bell(z,n,.035,0,1.2,fx)
# grid
boomt(Q('d4',0),.35);pad(Q('d4',0)-.3,8.2,[43,50,55,59,62,66],.055,1900,.8);sub(Q('d4',0),7,31,.09);pad(Q('e1',0)-.3,5.5,[45,52,57,60],.034,900)
whoosh(Q('e2',0)-.7,2.3,200,3000,.14,.75);pad(Q('e2',0)+.2,8,[41,53,57,60,64,69],.05,1800);pad(Q('e2',1)+3,8,[43,50,55,59,62,67],.05,1800);pad(Q('e2',3)-.5,8,[38,50,57,62,66],.048,1500);sub(Q('e2',0),18,38,.09);arp(Q('e2',1),Q('e2',4),.8,[74,81,78,86,83],.013,1.8);whoosh(Q('e2',1)+.5,6,200,900,.05,.5)
# rewind
def rew(a,b,g):
    d=b-a;whoosh(a,d,250,4200,g,.95);riser(a,d,40,64,.055);pad(a,d+.6,[38,50,53,57],.045,1500,1.5,.6);boom(b-.05,.6,120,32,3)
a1,b1=Q('f1',1)+.2,Q('f1',3)+.05;rew(a1,b1,.12);whoosh(Q('f2',0)-.35,1.6,3500,300,.09,.2);rew(Q('f2',0)+2.,Q('f2',1)+1.25,.12)
pad(Q('f3',0)-.4,5.5,[43,50,55,59,62,67],.055,1500,1.);pad(Q('f3',1)-.3,6.2,[38,50,57,62,66,69,74],.062,2600,.6,2.6);boomt(Q('f3',1),.4);sub(Q('f3',0)-.4,8.6,31,.10);arp(Q('f3',1)+.8,Q('g1',0)-.5,.36,[74,78,81,86,90,93],.018,1.6)
# held together
pad(Q('g1',0)-.2,7,[45,52,57,61],.036,1000);pad(Q('g1',3)-.4,7,[43,50,59,62],.038,1100);[bell(z,n,.03,p,1.4,fx) for z,n,p in((Q('g1',1)+.2,78,-.3),(Q('g1',3),81,0),(Q('g1',4),83,.2),(Q('g1',4)+1.9,86,-.2))]
pad(Q('g2',0)-.3,7,[47,54,59,62,66],.042,1300);whoosh(Q('g2',1)+.4,3.5,1600,250,.07,.4);pad(Q('g2',2)-.4,6.5,[43,50,55,59,62],.045,1300);sub(Q('g1',0),24,38,.06)
# clusters
pad(Q('h1',0)-.3,6,[40,52,55,59],.040,900);pad(Q('h1',2),6.5,[45,52,57,60,64],.042,1200);pad(Q('h1',4)-.3,8,[41,53,57,60],.040,1200);arp(Q('h1',4)+2.,Q('h2',0)-.3,.31,[81,84,88],.010,.8)
pad(Q('h2',0)-.2,4.9,[40,46,55,58],.045,1000,1.,1.2);boomt(Q('h2',1)+.3,.3);pad(Q('h2',1)-.1,7,[43,50,55,59,62,66],.052,1900,.8);sub(Q('h2',1),6.5,31,.08)
for z in np.sort(Q('h2',1)+.3+2.4*r.random(80)): tick(z,.012,r.uniform(-.8,.8),r.choice([1568,1976,2349,2960]))
# ending
pad(Q('i1',0)-.3,5,[45,52,57,61],.042,1300);pad(Q('i1',3)-.3,5,[47,54,59,62,66],.045,1500);whoosh(Q('i1',3,1)-.1,2.4,300,1500,.07,.6);bell(Q('i1',4)+1.,86,.045,0,2.2,fx)
z=Q('i2',0);pad(z-.5,7,[43,50,55,59,62,66],.055,1900,1.2,3);pad(z+4.8,D-z-5,[38,50,57,62,66,69,74],.062,2300,2.,4.5);sub(z,D-z-.5,38,.10,1.5,4);arp(z+1.5,D-3,.62,[74,78,81,86,83,90],.017,2.);arp(Q('i2',0,1)+.5,D-2,.44,[74,78,81,86,90,93],.02,2.)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.80
tm=np.arange(N)/SR
for p,q_ in []: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
