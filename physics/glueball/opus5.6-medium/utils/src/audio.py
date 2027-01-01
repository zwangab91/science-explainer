# music, effects and voice, all made here from sine waves and noise
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C=json.load(open('cues.json'));T=C['dur'];Q={(c['id'],c['i']):(c['t0'],c['t1']) for c in C['cues']};q=lambda a,i=0,e=0:Q[(a,i)][e];N=int(T*SR);r=np.random.default_rng(8)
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


def arp(t0,t1,st,ns,g,dec=1.):
    for i,z in enumerate(np.arange(t0,t1,st)): bell(z,ns[i%len(ns)],g,np.sin(i*1.7)*.7,dec)
def warm(t,d,k,g=.05,b=1400,**kw): pad(t,d,CH[k],g,b,**kw)
CH=dict(Dm=[38,50,57,62,65,69],Bb=[34,46,53,58,62,65],F=[41,48,53,57,60,65],C=[36,48,55,60,64,67],Gm=[43,50,55,58,62],Am=[45,52,57,60,64],D=[38,50,57,62,66,69],E=[40,52,55,59,62])
def seq(t0,t1,ks,g=.045,b=1300,bass=.06):
    n=len(ks);d=(t1-t0)/n
    for i,k in enumerate(ks): warm(t0+i*d-.3,d+1.6,k,g,b);sub(t0+i*d,d+.4,CH[k][0]-(12 if CH[k][0]>40 else 0),bass)
# A magnets
sub(0,20,26,.09,2.5,3);seq(.4,q('a4'),['Dm','Bb'],.042,900,.02)
for a in(1.5,2.9,4.5): whoosh(q('a1')+a-.7,.9,110,320,.10,.8);boom(q('a1')+a-.05,.10,70,48,.8)
whoosh(q('a2')+.4,2.4,1500,300,.08,.6);whoosh(q('a3')-1.,2.6,300,1500,.09,.8);bu=q('a4')+.75;whoosh(bu,1.6,5000,300,.24,.06);boom(bu,.3,100,38,2)
ti=q('a4',1,1)+.25;riser(ti-1.8,2.2,38,62,.06);boom(ti+.6,.5,95,33,3);warm(ti-.1,6.4,'D',.055,2200,a=.6,rl=2.4);arp(ti+.6,ti+4.6,.42,[62,69,74,78,81,78],.024,1.3);sub(ti,5.6,26,.11,.4)
# B light and glue
b=q('b1')-.4;seq(b,q('b2')-.4,['Bb','F'],.045,1700);arp(b+1.4,q('b1',4)+.6,.31,[74,77,82,86,82,77],.012,.8);whoosh(q('b1')+.5,1.2,800,5000,.07,.5)
seq(q('b2')-.4,q('b3')-.4,['Gm','Dm','Bb'],.043,1100);riser(q('b2'),q('b2',1)-q('b2')+.6,30,54,.05);whoosh(q('b2'),4,150,1600,.08,.9);bell(q('b2',1)+.6,69,.05,0,2,fx);w=q('b2',4);whoosh(w-.2,1.5,300,1200,.10,.9);boom(w+1.2,.22,90,44,1.5)
g1=q('b3',1);seq(q('b3')-.4,q('b3',3),['Dm','Gm'],.045,1200);boom(g1,.35,100,40,2);riser(q('b3',2),q('b3',3,1)-q('b3',2),38,62,.055)
z=q('b3',3,1);warm(z-.3,q('c1')-z,'D',.052,2100,a=.6);boom(z-.05,.35,90,33,3);arp(z+.3,q('b4',0,1)+.6,.36,[62,69,74,78,81,86],.016,1.);sub(z,6,26,.09,.3)
def tk(t,g=.03,f=2300): x=tt(.03);add(fx,t,np.sin(2*np.pi*f*x)*np.exp(-x*160),g,np.sin(t*7)*.5,.3)
# C weight
seq(q('c1')-.4,q('c3')-.4,['Bb','F','Gm','Dm'],.042,1200);boom(q('c2',1)+2.2,.22,90,45,1.6);bell(q('c2',2)+.3,74,.05,.2,1.6,fx);bell(q('c2',2)+.45,81,.04,-.2,1.6,fx)
seq(q('c3')-.4,q('c5')-.4,['Am','F','Dm','Gm'],.038,1500)
for i,a in enumerate(np.arange(q('c3')+1.6,q('c3')+3.3,.07)): tk(a,.016,1500+40*i)
whoosh(q('c3')+3.5,3.,200,2200,.09,.7)
for p,n in((q('c4')+1.,50),(q('c4',1)-.15,57)): boom(p,.25,110,45,2);pluck(p,440*2**((n-69)/12),.12,2.2 if n==57 else 1.1)
seq(q('c5')-.4,q('d1')-.4,['Bb','C'],.043,1300);t3=q('c5')+3.3;whoosh(t3-.6,.65,900,250,.08,.9);boom(t3,.25,95,45,1.5)
# D Beijing
a=q('d1',1);hit=a+3.9;seq(q('d1')-.4,hit,['Dm','Am'],.040,1100);riser(hit-3.6,3.55,38,69,.09);whoosh(hit-3,3.05,150,5000,.2,.96)
for k in np.arange(hit%(np.pi/2/3.2),hit,np.pi/2/3.2):
    if k>q('d1'): tk(k,.02,900)
boom(hit,.75,140,32,3.4);seq(hit,q('d2')-.4,['Bb','Gm'],.043,1500);die=q('d1',2)+2.25;bell(die,93,.07,0,2.2,fx);whoosh(die,1.4,2500,9000,.12,.1,0,.9);boom(die,.35,110,40,2)
seq(q('d2')-.4,q('d3')-.4,['F','Dm','Gm'],.038,1200)
for a in np.arange(q('d2')-.1,q('d2',1)+.4,.62): boom(a,.12,160,60,.6);tk(a+.12,.03)
x1=q('d2',1)+2.6;bell(x1,86,.05,0,1.2,fx);boom(x1,.3,120,42,1.8)
for j in range(8): bell(q('d2',4)+.75+j*.24,[62,65,69,74,77,81,86,89][j],.035,-.4+j*.1,.8,fx)
h=q('d3')-.4;seq(h,q('d3',2),['Bb','F'],.043,1400);r_=np.random.default_rng(3)
for a in r_.uniform(h+.6,q('d3',0,1)+.6,120): tk(a,.007,r_.uniform(1500,3500))
s=q('d3',2);boom(s,.4,100,36,3);seq(s,q('e1')-.4,['Dm','Gm'],.046,1500);bell(q('d3',3)+.4,81,.06,0,2.,fx)
# E clues
seq(q('e1')-.4,q('e2')-.3,['Am','E'],.036,800);seq(q('e2')-.3,q('e3')-.4,['Dm','Bb','Gm'],.037,1000)
def ftimes(t0,rate,seed): r_=np.random.default_rng(seed);return t0+.15+np.cumsum(np.clip(r_.exponential(1/rate,60),.10,.9)/1.0)
s2=q('e2',4)-.35
for a in ftimes(q('e2',1)+1.2,2.6,4):
    if a<s2-.2: bell(a,86,.022,-.4,.5,fx)
for rt,sd,n,pn in((3.57,5,86,-.6),(3.37,6,81,0)):
    for a in ftimes(q('e2',4)+.1,rt*.75,sd):
        if a<q('e3')-.6: bell(a,n,.026 if a<q('e2',5) else .013,pn,.5,fx)
seq(q('e3')-.4,q('e4')-.4,['F','Dm','Gm','Am'],.038,1100)
for t0,te in((q('e3',1)+.8,q('e3',2)-.5),(q('e3',2)+.5,q('e3',3)-.6)):
    for a in np.arange(t0+.75,te,.16): tk(a,.013,1200)
boom(q('e3',5),.3,80,36,2.4);seq(q('e4')-.4,q('f1')-.5,['Bb','D'],.052,1900,.08);boom(q('e4',1)+.3,.5,95,33,3);arp(q('e4')+1,q('f1')-1.,.36,[62,69,74,78,81],.012)
# F doubts
boom(q('f1',1),.35,75,34,2.6);seq(q('f1')-.3,q('f2')-.4,['Gm'],.034,700);seq(q('f2')-.4,q('g1')-.5,['Dm','Am','Bb','Gm'],.037,900)
for i,k in enumerate(((0,.3),(2,-.1),(3,-.1))): bell(q('f1',k[0])+k[1]+.2,[69,65,62][i],.035,0,1.2,fx)
# G
seq(q('g1')-.5,q('g2')-.4,['Bb','F','C'],.046,1700);boom(q('g1',2)+.6,.25,100,40,2);warm(q('g2')-.4,4.2,'Gm',.047,1500);seq(q('g3')-.4,q('g3',1)-.2,['Bb'],.045,1500)
e=q('g3',1)-.1;boom(e+.6,.5,95,33,4);warm(e,T-e-.6,'D',.06,2300,a=.8,rl=3.5);sub(e,T-e-.8,26,.10,.4,3);arp(e+.8,T-2.6,.45,[62,69,74,78,81,86],.02,1.8)
SIL=[]
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('../audio/vo.wav');v=resample_poly(v,SR,s0) if s0!=SR else v;v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
for p,q_ in SIL: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('../audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
