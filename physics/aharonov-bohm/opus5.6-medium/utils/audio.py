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
A,B_,C1,D1,E1,F1,F2,G1,G2,G3,G4,H1,H2,H3=[q(k)for k in('a1','b1','c1','d1','e1','f1')]+[q('f5',2),q('g1'),q('g2'),q('g3'),q('g4'),q('h1'),q('h2'),q('h3')]
# D dorian, open fifths; the "going round" motif D-A-E-B
pad(.1,q('a2')+1,[38,50,57,64,69],.055,1300,1.8);sub(.1,q('a2')+3,38,.09);boom(1.1,.30,80,34);arp(1.6,q('a2'),[74,81,76,83],.62,.022,1.5)
hum(q('a1',1)+.2,q('a3')-q('a1',1),.035)
pad(q('a2'),q('a3',0,1)-q('a2')+1.6,[41,53,57,60,64],.045,1100)
hum(q('a4')+.5,B_-q('a4')-.3,.05);whoosh(q('a4',0,1)-1.1,3.6,300,1700,.10,.55,.5,-.5);boom(q('a4')+.55,.38,70,36,2.4);pad(q('a4')-.4,6.8,[43,50,55,59,64],.05,2000,1.2);pad(q('a5'),B_-q('a5')+.6,[45,52,57,59,64],.045,1000,.8)
pad(B_-.4,9.4,[38,50,57,60,65],.042,1200);arp(B_,B_+9,[69,72,76,81],.75,.013);pad(q('b2')-.3,q('b2',2)-q('b2')+.8,[43,50,58,62],.045,1500);riser(q('b2',1),q('b2',2,1)-q('b2',1)+.3,50,62,.035);pad(q('b2',2),C1-q('b2',2)+.4,[45,52,57,64,71],.045,1700);sub(B_,24,38,.05)
pad(C1-.4,q('c2',1)-C1+.6,[41,53,60,64],.042,1100)
t0=q('c2')-.2
while t0<q('c2',1)-.2: tick(t0,.05,r.uniform(-.6,.6));t0+=1/4.5
for z in q('c2',1)-.2+np.log(np.arange(1,1200)/1.+9)/2.35-np.log(10)/2.35:
    if z<q('c3')-.3: tick(z,.030*min(1,40/(40+(np.exp((z-q('c2',1))*2.35)*3))),r.uniform(-.8,.8))
pad(q('c2',1),4,[43,55,59,62,67],.05,2100,1.4);pad(q('c3')-.3,q('c4')-q('c3')+.8,[45,52,57,60,64],.05,1600);arp(q('c3'),D1,[69,76,72,81,79,84],.42,.016);pad(q('c4')-.2,D1-q('c4')+.6,[38,50,57,62,65],.045,1500)
pad(D1-.3,q('d2')-D1+.4,[41,53,57,60],.045,900);sub(D1,20,38,.07);whoosh(q('d1',1),2.,1500,220,.08,.8);boom(q('d1',1)+1.95,.42,85,36,2)
hum(q('d3'),E1-q('d3')+.2,.045);boom(q('d3')+.05,.36,75,36,2);whoosh(q('d3',1)-.4,2.8,300,1700,.09,.55,.5,-.5);pad(q('d2')-.2,3,[45,52,57],.04,900,.8);pad(q('d3')-.1,7,[43,50,55,59,64],.052,2100,1);pad(q('d4',1),q('d5')-q('d4',1)+.6,[41,53,57,64],.042,1200);whoosh(q('d4',3),2.4,300,1500,.05,.6,.4,-.4)
pad(q('d5')-.2,7.5,[38,50,57,62,65],.05,1700);riser(q('d5')+.6,5.1,50,62,.04);bell(q('d5',0,1)-.5,86,.06,0,2.,fx);pad(q('d5',0,1)-.6,E1-q('d5',0,1)+.8,[45,52,57,61,64],.05,1700,.8)
pad(E1-.3,8,[41,53,57,60],.040,850);pad(q('e1',3)-.3,q('e2')-q('e1',3)+.6,[43,50,57,62,66],.052,2200);arp(q('e1',3)+.3,q('e2',1),[74,81,76,83,78,86],.4,.018,1.4);pad(q('e2')-.2,q('e3')-q('e2')+.4,[45,52,57,60],.04,1000)
pad(q('e3')-.3,q('e4')-q('e3')+.6,[38,50,57,64],.036,1000)
for i,z in enumerate(np.arange(q('e3',1),q('e3',3,1),.52)): tick(z,.035,-.6)
pad(q('e4')-.2,q('e5')-q('e4')+.5,[41,53,57,60,64],.044,1500);bell(q('e4',0,1)-.5,81,.05,0,1.6,fx);bell(q('e4',0,1)-.49,69,.04,0,1.6,fx)
hum(q('e5')+.1,F1-q('e5')-.3,.04);boom(q('e5')+.1,.32,75,36,2);pad(q('e5')-.1,q('e6')-q('e5')+.4,[43,50,56,59,64],.046,1500);bell(q('e5',3)-.1,81,.05,-.3,1.6,fx);bell(q('e5',3)-.09,75,.05,.3,1.6,fx);pad(q('e6')-.2,F1-q('e6')+.4,[45,52,56,59,64],.048,1700);whoosh(q('e6')-.2,2.8,300,1600,.07,.55,.5,-.5)
# paper: lighter, plucked
for i,z in enumerate(np.arange(F1,F2,.58)): pluck(z,hz([50,57,62,65,69,64,60,57][i%8]+12*(i%3==2)),.05,1.8,np.sin(i*1.3)*.5,mus)
n=r.standard_normal(int(.75*SR));add(fx,q('f2')+.05,flt(n,[2500,8500],'band')*np.interp(np.arange(len(n))/SR,[0,.05,.6,.75],[0,1,.6,0])*(.6+.4*np.sin(np.arange(len(n))/SR*70)),.045,.2,.15)
n=r.standard_normal(int(1.6*SR));add(fx,q('f2')+1.5,flt(n,[900,5000],'band')*env(1.6,.6,.7),.028,0,.15)
for i,z in enumerate(np.arange(q('f3')+.8,q('f4')+.1,.105)): add(fx,z,flt(r.standard_normal(int(.02*SR)),[3000,9000],'band')*np.hanning(int(.02*SR)),.05,-.5 if i%2 else .5,.2)
pad(F1-.3,q('f3')-F1+.5,[41,53,60,65],.030,900);pad(q('f3')-.2,q('f4')-q('f3')+.4,[43,55,59,62],.034,1100);pad(q('f4')-.1,q('f5')-q('f4')+.6,[45,52,57,61,64],.046,1700);bell(q('f4',0,1)-.6,81,.05,-.3,1.8,fx);bell(q('f4',0,1)-.59,85,.05,.3,1.8,fx);pad(q('f5')-.2,F2-q('f5')+.4,[41,53,57,60],.04,1100)
pad(F2-.3,G1-F2+.5,[38,50,57,64,69],.055,2200,1.2);arp(F2,G1,[74,81,76,83],.38,.022,1.5);sub(F2,5,38,.08,.8)
pad(G1-.2,q('g1',1)-G1+.6,[41,53,57,60],.038,850);pad(q('g1',1)-.2,G2-q('g1',1)+.5,[43,50,55,58],.038,850);pad(G2-.2,G3-G2+.5,[45,52,56,59],.042,1100);sub(G1,G3-G1,38,.05)
pad(G3-.3,q('g3',1)-G3+.6,[38,50,57,62,65],.044,1200,1.5);boom(q('g3',1)+1.,.35,90,36,2);boom(q('g3',2)+1.,.35,100,38,2);pad(q('g3',1)-.2,q('g3',2)-q('g3',1)+.5,[41,53,57,60,64],.046,1400);pad(q('g3',2)-.2,G4-q('g3',2)+.5,[43,50,55,59,62],.048,1600);sub(G3,G4-G3,38,.07)
whoosh(G4,5,250,2200,.09,.8);pad(G4-.2,q('g4',3)-G4+.5,[45,52,57,60],.044,1400);pad(q('g4',3)-.2,q('g5')-q('g4',3)+.1,[40,52,56,59],.044,1000,1.,.4);boom(q('g5')-.05,.6,110,34,3);pad(q('g5')-.05,H1-q('g5')+.5,[41,53,57,60,64,69],.058,2300,.3);arp(q('g5',1),H1,[77,81,84,88],.42,.02)
pad(H1-.2,q('h1',3)-H1+.4,[43,50,57,62],.038,1000);arp(H1+1,H2,[74,81,76,83],.62,.016,1.4);pad(q('h1',3)-.2,H2-q('h1',3)+.4,[41,53,57,64],.038,1000)
pad(H2-.2,H3-H2+.5,[45,52,57,60,64],.046,1500);sub(H2,H3-H2,33,.07)
pad(H3-.1,T-H3-.1,[38,50,57,62,66,69],.062,2300,1.4,4.5);sub(H3,T-H3-.3,38,.10,1.5,4);arp(q('h3',1),T-2.5,[74,81,78,86,83],.46,.024,1.8)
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
