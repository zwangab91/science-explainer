import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;TL=json.load(open('web/timeline.json'));D=TL['dur'];N=int(D*SR);rg=np.random.default_rng(138);L={l['i']:l for l in TL['lines']}
T=lambda i,k=0:L[i]['t1'] if k<0 else L[i]['s'][k]
vo,_=sf.read('out/vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
f=lambda m:440*2**((m-69)/12)
def flt(x,c,t,o=2):return sosfilt(butter(o,c,t,fs=SR,output='sos'),x,axis=0)
lp=lambda x,c,o=2:flt(x,c,'low',o);hp=lambda x,c,o=2:flt(x,c,'high',o)
dry=np.zeros((N,2));wet=np.zeros((N,2))
def put(x,t,g=1,pan=0,w=.4):
    i=int(t*SR)
    if i>=N or i<0:return
    x=x[:N-i];s=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)*g*1.41;dry[i:i+len(x)]+=s*(1-w*.5);wet[i:i+len(x)]+=s*w
def piano(m,d=4,b=1):
    t=np.arange(int(d*SR))/SR;y=0
    for k in range(1,9):
        fr=f(m)*k*np.sqrt(1+.0004*k*k)
        if fr<16000:y=y+np.sin(2*np.pi*fr*t+k)*(b*.55)**(k-1)/k**.6*np.exp(-t*(1.0+.55*k)*(f(m)/300)**.4)
    return y*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3)
def bell(m,d=2.5):
    t=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*q) for r,a,q in[(1,1,2.2),(2.76,.35,5),(5.4,.15,9),(2,.3,3)])*np.minimum(1,t/.003)
def pad(ms,d):
    t=np.arange(int((d+3)*SR))/SR;Q=np.zeros((len(t),2))
    for m in ms:
        for k,(dt,c) in enumerate([(-.07,0),(.06,1),(0,0),(.02,1)]):
            fr=f(m+dt);ph=rg.random()*6;Q[:,c]+=sum(np.sin(2*np.pi*fr*h*t+ph*h)/h**1.7 for h in range(1,7))*(1+.15*np.sin(2*np.pi*(.11+.03*k)*t+ph))
    return Q*(np.minimum(1,t/2.5)*np.clip((d+3-t)/3,0,1))[:,None]/len(ms)
C={'Am':[33,57,60,64,71],'F':[29,53,57,60,67],'C':[36,55,60,64,67],'G':[31,55,59,62,69],'Em':[28,52,55,59,66],'Dm':[38,53,57,62,64],'Fl':[29,57,60,64,71]}

EV=json.load(open('events.json'));K=EV['key'];SH=EV['shots'];title=T('h1',-1)+.05
c=lambda i,k=0,d=-.45:T(i,k)+d
P=[(0,title,['Am'],.6,0),(title,c('h2'),['C'],1.15,1),(c('h2'),c('h3'),['F','Am','G'],.7,1),(c('h3'),c('h4'),['Dm','Em'],.6,0),(c('h4'),c('a1'),['F','C'],.8,1),(c('a1'),K['G0'],['C','F','Am','G'],.7,1),(K['G0'],K['G1'],['C'],1.0,2),(K['G1'],K['G2'],['F'],.55,0),(K['G2'],K['G3'],['G'],1.25,2),(K['G3'],c('a5'),['C'],.6,0),(c('a5'),c('b1'),['F','C','Dm','G'],.8,1),(c('b1'),c('b2'),['Am','F','C'],.7,1),(c('b2'),c('c1'),['Dm','G'],.65,0),(c('c1'),c('c2'),['Am','Em','F'],.65,1),(c('c2'),c('c3'),['Dm'],.4,0),(c('c3'),c('d1'),['F','G','C'],.9,1),(c('d1'),K['D0'],['Am','G'],.65,0),(K['D0'],c('d2'),['C','G','Am','F'],1.1,2),(c('d2'),c('d2',3),['Dm','Em'],.5,0),(c('d2',3),c('e1'),['Am','F','C','G'],.75,1),(c('e1'),K['E0'],['F','C','Dm','G'],.65,1),(K['E0'],K['E1'],['Am','F','G'],1.2,2),(K['E1'],c('e3'),['C'],1.0,0),(c('e3'),c('e4'),['F','G','C'],.95,1),(c('e4'),c('f1'),['Am','Dm','G'],.7,1),(c('f1'),c('f1',3),['F','C'],.8,1),(c('f1',3),c('f2'),['G','C'],.9,1),(c('f2'),c('g1',0,-.6),['Am','F','C','G'],1.2,2),(c('g1',0,-.6),c('g1',2),['Dm','Am','F'],.8,1),(c('g1',2),c('g2'),['Am'],.35,0),(c('g2'),c('z1'),['F','G'],.9,1),(c('z1'),c('z1',2),['C','F','Am'],.8,1),(c('z1',2),c('z2'),['Dm','G'],1.0,2),(c('z2'),D,['F','C','C'],1.15,1)]
S=P
for a,b,ch,g,arp in S:
    d=(b-a)/len(ch)
    for i,c in enumerate(ch):
        t0=max(0,a+i*d);V=C[c];p=lp(pad(V[1:],d),700+900*g);j=int(t0*SR);n=min(len(p),N-j);wet[j:j+n]+=p[:n]*.05*g;dry[j:j+n]+=p[:n]*.04*g
        tt=np.arange(int((d+1)*SR))/SR;put((np.sin(2*np.pi*f(V[0]+12*(V[0]<32))*tt)+.35*np.sin(4*np.pi*f(V[0])*tt))*np.minimum(1,tt/1)*np.clip((d+1-tt)/1.5,0,1),t0,.075*g,0,.1)
        if arp:
            st=.75 if arp==1 else .5;pat=[1,3,2,4,3,2,4,3]
            for k in range(int(d/st)):
                if arp==1 and k%4==3:continue
                put(piano(V[pat[k%8]]+12*(k%8==5),3.2,.8),max(0,t0+k*st+rg.normal()*.006),(.052 if arp==1 else .034)*(1+.3*(k%4==0)),.5*np.sin(k*1.1),.6)
        else:put(piano(V[2]+12,5,.7),t0+.05,.07,-.2,.8);put(piano(V[3]+12,5,.7),t0+d*.5,.05,.25,.8)
def noise(d,lo,hi):return flt(rg.standard_normal(int(d*SR)),[lo,hi],'band')

def whoosh(t,g=1,d=1.8,lo=150,hi=1800):
    n=noise(d,lo,hi);q=np.linspace(0,1,len(n));put(n*np.sin(np.pi*q**.7)**2,t-d*.4,.12*g,0,.5)
def zap(t,g=1,pan=0):
    d=.9;tt=np.arange(int(d*SR))/SR;fr=1500*np.exp(-tt*5)+180;x=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*5);put(x+.35*noise(d,800,5000)*np.exp(-tt*9),t,.10*g,pan,.55)
def boom(t,g=1):
    d=2.2;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*(48*tt+14*(1-np.exp(-tt*9))))*np.exp(-tt*2.6)+.10*noise(d,900,7000)*np.exp(-tt*14),t,.30*g,0,.35)
def ph(t,m=84,g=1,pan=0):put(bell(m,2.2),t,.045*g,pan,.7)      # a photon
def load(t,g=1,pan=0):put(bell(57,1.6)*.8+bell(64,1.6)*.5,t,.05*g,pan,.6)  # an atom takes on energy
def swallow(t,g=1):
    d=.5;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*np.cumsum(420*np.exp(-tt*6)+90)/SR)*np.exp(-tt*8),t,.12*g,0,.4)
def step(t,g=1,pan=0):
    d=.16;n=int(d*SR);tt=np.arange(n)/SR;x=noise(d,120,rg.uniform(900,2200))*np.exp(-tt*rg.uniform(32,55))+.7*np.sin(2*np.pi*rg.uniform(70,95)*tt)*np.exp(-tt*40);put(x*np.minimum(1,tt/.002),t,.05*g,pan,.35)

def tick(t,g=1,pan=0,m=1900):
    d=.06;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*m*tt)*np.exp(-tt*160)+.5*noise(d,1500,7000)*np.exp(-tt*220),t,.05*g,pan,.35)
def thud(t,g=1,pan=0):
    d=.6;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*(70*tt+3*(1-np.exp(-tt*20))))*np.exp(-tt*11)+.25*noise(d,100,900)*np.exp(-tt*24),t,.22*g,pan,.3)
def creak(t,d=1.2,g=1,pan=0,f0=210):   # wood and rope under load
    n=int(d*SR);tt=np.arange(n)/SR;fr=f0*(1+.25*np.sin(2*np.pi*.7*tt+1)+.05*lp(rg.standard_normal(n),12)/.02);p=np.cumsum(28+22*np.sin(np.pi*tt/d))/SR;im=(np.diff(np.floor(p+.12*np.cumsum(rg.standard_normal(n))/n**.5),prepend=0)>0)*1.;k=np.arange(1500)/SR;y=fftconvolve(im,np.exp(-k*260)*np.sin(2*np.pi*f0*2.7*k)+.7*np.exp(-k*180)*np.sin(2*np.pi*f0*1.3*k))[:n];y/=abs(y).max()+1e-9;put(y*np.sin(np.pi*tt/d)**.5,t,.05*g,pan,.45)
def night(a,b,g=1):       # crickets and a breath of wind
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;e=np.minimum(1,np.minimum(tt/.6,(d-tt)/.6));x=.5*lp(rg.standard_normal(n),420)
    for fr,r,ph in((4300,.93,0),(4720,1.13,.4),(3900,.71,.2)):
        u=(tt*r+ph)%1;x+=.05*np.sin(2*np.pi*fr*tt)*(u<.42)*np.clip(np.sin(2*np.pi*34*tt),0,1)*np.sin(np.pi*np.clip(u/.42,0,1))
    put(x*e,a,.055*g,.2,.2)
def swish(t,g=1,pan=0,d=2.6):whoosh(t+d*.4-d*.35,g,d,90,620)
def rumble(a,b,g=1):   # a big building turning
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;x=lp(rg.standard_normal(n),75,3);x/=abs(x).max();x+=.35*np.sin(2*np.pi*41*tt)*(.7+.3*np.sin(2*np.pi*.23*tt));put(x*np.sin(np.pi*np.clip(tt/d,0,1))**.8,a,.16*g,0,.3)
def room(a,b,g=1):     # the hush of a large hall
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;put(lp(hp(rg.standard_normal(n),90),480)*np.minimum(1,np.minimum(tt/1,(d-tt)/1)),a,.035*g,0,.4)
def scrape(t,g=1):
    d=.5;tt=np.arange(int(d*SR))/SR;put(noise(d,1800,7500)*np.sin(np.pi*np.clip(tt/d,0,1))**2,t-d/2,.035*g,.1,.3)
def purr(a,b,g=1,f0=62): # little car
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;p=2*np.pi*f0*tt+1.2*np.sin(2*np.pi*.4*tt);put(lp(np.tanh(1.5*np.sin(p)+.8*np.sin(2*p)+.5*np.sin(3*p)),420)*np.minimum(1,np.minimum(tt/.5,(d-tt)/.5)),a,.020*g,-.3,.2)
def crunch(t,g=1,pan=0):   # a boot in cold snow: many small grains breaking
    d=.24;n=int(d*SR);tt=np.arange(n)/SR;gr=(rg.random(n)<.055*np.sin(np.pi*np.clip(tt/d,0,1))**.6)*rg.uniform(.3,1,n);x=fftconvolve(gr,np.exp(-np.arange(220)/38.)*rg.standard_normal(220))[:n];x=flt(x,[500,6500],'band');x/=abs(x).max()+1e-9;x=x*np.sin(np.pi*np.clip(tt/d,0,1))**.7+.35*np.sin(2*np.pi*72*tt)*np.exp(-tt*34);put(x,t-.03,.045*g,pan,.18)
def firebed(a,b,g=1):      # low roar and random snaps
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;e=np.minimum(1,np.minimum(tt/.7,(d-tt)/.7));x=lp(hp(rg.standard_normal(n),60),330)*(.8+.3*lp(rg.standard_normal(n),2.5)*30);put(x*e,a,.030*g,-.1,.2)
    for _ in range(int(d*4.2)):
        q=a+rg.random()*d;m=int(rg.uniform(.006,.03)*SR);y=hp(rg.standard_normal(m+400),900)[:m]*np.exp(-np.arange(m)/(m*.22));put(y,q,.050*g*rg.random()**2.2,rg.uniform(-.4,.3),.3)
def pluck(t,m=45,g=1):
    fr=f(m);n=int(3.6*SR);p=int(SR/fr);buf=lp(rg.uniform(-1,1,p),4200);y=np.zeros(n);y[:p]=buf
    for i in range(p,n,p):
        j=min(n,i+p);prev=y[i-p:i];z=.5*(prev+np.roll(prev,1))*.9965;y[i:j]=z[:j-i]
    y*=np.minimum(1,np.arange(n)/60)*np.clip((n-np.arange(n))/(.4*SR),0,1);put(y,t,.30*g,.05,.5)
for i,(a_,b_) in enumerate(SH):
    if i in(13,14,15):continue
    if i in(16,17):room(a_,min(b_,D),1.1);continue
    firebed(a_,b_+.3,.55 if i in(6,7,9,10,11) else 1)
for t_,p_,g_ in EV['steps']:crunch(t_,g_,p_)
def beats(t0,beat,n,g=1):
    for i in range(n+1):tick(t0+i*beat,1.3*g,.15,1500);ph(t0+i*beat,76+(0 if i%2 else 3),.55*g,.1)
beats(K['G0'],2.6,1);beats(K['G2'],2.6,1);beats(K['B0'],4.4,1,.7);beats(K['E0'],2.6,3)
boom(title,.8);whoosh(title-.2,.7);ph(title+.2,72,1)
for i,k in((T('h2')+.75,69),(T('h2',1)+1.05,72),(T('h2',1)+2,76),(T('h2',2)+.5,64)):ph(i,k,.7)
load(T('a1',1)+.3,.6);load(T('a1',2)+.2,.6);ph(K['G1'],79,.9);boom(K['G3'],.5);ph(K['G3'],84,.9)
for i,k in((T('b2')+.2,67),(T('b2')+1.3,64),(T('b2')+2.6,71)):ph(i,k,.6)
whoosh(T('b1',1),.5,1.2);whoosh(T('c1',3),.6,1.2);whoosh(T('c3')+.3,.6,1);ph(T('c3')+.7,72,.7);whoosh(T('c3',1)+.4,.6,1);ph(T('c3',1)+.8,76,.7);ph(T('c4')+.5,79,.8)
load(T('d2',1)+.8,.7);ph(T('d2',1)+2.2,63,.6);ph(T('d2',3)+3.2,63,.8);ph(T('d2',4)+1.9,67,.8);ph(T('d2',5)+1.7,72,.9)
boom(K['E1'],.9);ph(K['E1'],72,1);ph(K['E1']+.15,79,.8);ph(T('e3')+.1,76,.7)
load(T('e4',2)+.5,.8);load(T('e4',2)+1.4,.8,.2);ph(T('e4',2)+1.9,76,.8)
ph(T('f1',1)+.1,72,.7);ph(T('f1',1)+1.3,76,.7);ph(T('f1',3)+.2,79,.8);whoosh(T('f2',2)-.2,.9,3);whoosh(T('g1',1)-.3,.8,2.4)
pluck(T('g1',2)+.45,45,1);ph(T('g2')+2.6,81,.6)
te=K['Z0']+np.pi*1.9;boom(te,.7);ph(te,72,1);ph(te+.5,79,.8);ph(te+1.1,84,.7)
tt=np.arange(N)/SR
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);mus*=(1-.5*np.clip(e*1.6,0,1))[:,None]
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.043/np.sqrt((mus**2).mean());mus*=np.minimum(1,np.clip((D-.2-tt)/2.2,0,1))[:,None]
mix=mus+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
g=10**(3/20);mix*=g;lim=.74;mix=np.where(np.abs(mix)>.6,np.sign(mix)*(.6+(lim-.6)*np.tanh((np.abs(mix)-.6)/(lim-.6))),mix)
mix*=.88;sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
