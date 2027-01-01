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
SIL=[]
FL=q('a3',1,1)+1.75;E0=q('g2',2,1)+.5;Z=Q
CH=[[45,52,57,60,64],[41,53,57,60,64],[43,50,55,59,62],[40,52,55,59,64],[38,50,57,60,65],[41,48,57,60,64]]
def bed_(t0,t1,seq,g=.045,br=1200,st=8.):
    n=max(1,round((t1-t0)/st));d=(t1-t0)/n
    for k in range(n): pad(t0+k*d-.5,d+2.,CH[seq[k%len(seq)]],g,br)
# hook
sub(.2,FL-.5,33,.08,2.5,1.5);pad(.2,8.5,CH[0],.045,900,1.6);pad(7.8,FL-8.2,CH[1],.045,1100);z=q('a2')+1.5;whoosh(z,1.6,2200,300,.10,.5)
riser(FL-3.0,2.95,45,64,.05);whoosh(FL-1.5,2.6,250,4200,.30,.57,-.8,.8)
x=tt(.12);add(fx,FL-.01,r.standard_normal(len(x))*np.exp(-x*60),.22,0,.5);boom(FL,.35,110,36,2.6);bell(FL+.05,88,.04,.2,2,fx)
pad(FL-.1,q('a6')-FL,CH[2],.045,1500,.8);bell(q('a5',1)+.1,81,.045,0,2,fx);bell(q('a5',2)+.9,84,.04,-.3,1.6,fx)
tt0=q('a6',1,1)+.4;boom(tt0,.42,95,33);pad(q('a6')-.3,tt0-q('a6')+1,CH[3],.045,1000);pad(tt0-.1,6.2,[45,52,57,60,64,69],.056,2200,.4,2.);arp(tt0+.2,tt0+4.4,.42,[69,76,81,84,88,84],.022,1.3);sub(tt0,6,33,.10,.3)
# what a photo is: lamps and arrivals
b=q('b1')-.5;bed_(b,q('b3')-.3,[4,2],.042,1100)
for T1 in(q('b1',2,1)-.5,q('b2',0,1)+.1):
    for (x_,y_),n,p in zip([(1160,350),(760,560),(360,760)],[84,79,72],[.5,0,-.6]): bell(T1-np.hypot(1610-x_,555-y_)/215,n,.05,p,1.2,fx)
    for n in(72,79,84): bell(T1,n,.045,0,1.8,fx)
# from above
bed_(q('b3')-.3,q('d1')-.3,[0,1,2,3,0,4,2],.042,1150,7.6);sub(q('b3'),q('d1')-q('b3'),33,.045)
for k in range(11): bell(q('b4')+.4+(q('b4',0,1)-.7-q('b4'))*k/10.7,[69,71,72,74,76,79,81,83,84,86,88][k],.022,-.5+.06*k,.8,fx)
for n in(76,81,84): bell(q('b5')+.35,n,.03,.3,1.6,fx)
whoosh(q('b5')+.4,q('b5',0,1)+.6-q('b5'),300,1600,.08,.85);bell(q('b6')-.1,81,.05,0,2.2,fx);boom(q('b6')-.1,.2,100,42,1.8)
whoosh(q('c1',2),2.6,400,2200,.07,.6,-.2,.7)
for k in range(8): bell(q('c2',1)-.4+k*.42,57-(k%3),.03,.4,.4,fx,1.41,2.5)
# two photographs, Pythagoras
bed_(q('d1')-.3,q('d4')-.4,[1,2,0],.045,1300,7.2);bell(q('d1',1)+.8,84,.035,.2,1.3,fx);bell(q('d1',2)+.2,81,.035,-.2,1.3,fx);whoosh(q('d2',3)-.2,2.6,300,1100,.08,.6)
z=q('d3',2)+.9;bell(z,88,.05,0,2.4,fx);bell(z+.02,93,.03,.2,2.4,fx);boom(z,.22,100,40,2)
bed_(q('d4')-.4,q('d5')-.3,[4,2,0],.042,1300,5.);arp(q('d4',1),q('d5')-.4,.36,[69,72,76,81,76,72],.011,.8)
riser(q('d5')-.2,5.2,45,69,.06);pad(q('d5')-.3,6,CH[1],.045,1500);pad(q('d6')-.4,9.6,CH[0],.05,1700,.6);boom(q('d6')-.2,.28,105,36,2.4);sub(q('d6')-.2,9,33,.08)
# ball
bed_(q('e1')-.3,q('e2')-.3,[2,4],.044,1300,5.);z=q('e1',1);whoosh(z,1.,2200,300,.10,.5);riser(z+1.1,1.5,57,72,.035);bell(z+2.7,88,.05,0,2.4,fx);whoosh(q('e1',2)+.4,1.8,200,700,.09,.5,-.4,.5)
bed_(q('e2')-.3,q('f1')-.3,[3,1],.042,1100,5.);bell(q('e2',1)+.1,76,.05,.2,2,fx)
# energy, then the lab
z=q('f1',1)+4.2;pad(q('f1')-.4,9.5,[38,45,50,57],.05,700,1.5);riser(z-2.2,2.15,38,62,.07);boom(z-.1,.6,110,28,4)
bed_(q('f2')-.4,q('f3',1)-.3,[0,1],.040,900,5.5);p0=q('f3',1)-.3
for k in range(3): whoosh(p0+k*2.4,2.2,500,3200,.12,.7,.6,-.5);bell(p0+k*2.4+.05,93,.03,.5,.9,fx)
bed_(p0,q('f6')-.3,[4,2,0,3,1],.040,1100,6.)
s0=q('f3',3)-.3;s1=q('f4',0,1)+.1
click=lambda t,g=.05,f=2100:add(fx,t,np.sin(2*np.pi*f*tt(.03))*np.exp(-tt(.03)*150),g,np.sin(t*9)*.5,.3)
for k in range(22): click(s0+.3+(s1-s0-.6)*k/22,.05,1700+30*k)
g0=q('f4',1)-.2;g1=q('f4',3)
for k in range(32): click(g0+(g1-g0)*k/32,.05,1500+22*(k%8))
for i,k in((1,q('f5',1)),(2,q('f5',2))):
    for n in range(4): bell(k+n*.28,[72,76,79,81][n]+(5 if i==2 else 0),.035,(.5-.25*n)*(1 if i==2 else -1),1.2,fx)
m=q('f6')-.3;pad(m,3.6,CH[2],.045,1300,.6);r1=q('f6',1)-.2;boom(r1+.1,.4,110,34,3);pad(r1,7.2,[45,52,57,60,64,69],.056,2100,.5);arp(r1+.4,q('f7',0,1),.4,[69,76,81,84,88,84],.018,1.2);sub(r1,7,33,.09,.3)
bed_(q('f8')-.3,q('g1')-.3,[3,4,2],.042,1200,5.);whoosh(q('f8',2),3.,200,900,.10,.5,-.7,.7)
# summary and end
bed_(q('g1')-.3,q('g2')-.3,[1,2],.046,1500,6.);sub(q('g1'),12,29,.06);whoosh(q('g1',2)+.2,2.,300,1500,.08,.7);z=q('g1',3)+1.1;whoosh(z-1,1.,2200,300,.08,.5);bell(z,88,.045,0,2,fx)
g=q('g2')-.3;pad(g,E0-g+1,CH[3],.046,1300);boom(E0+.4,.5,120,33,3.4);pad(E0+.2,T-E0-.4,[45,52,57,61,64,69],.06,2400,.4,3.4);sub(E0+.3,T-E0-.6,33,.10,.3,3);arp(E0+.8,T-2.2,.5,[69,73,76,81,85,88],.02,1.8)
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
