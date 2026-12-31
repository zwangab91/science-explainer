from paths import p as pp
import numpy as np, json, soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly,hilbert
from scipy.ndimage import uniform_filter1d as uf
SR=48000; TL={e['id']:(e['t0'],e['t1']) for e in json.load(open(pp('src/tl.json')))}
t0=lambda i:TL[i][0]; t1=lambda i:TL[i][1]
END=t1('g3')+4.4; N=int(END*SR); T=np.arange(N)/SR; rng=np.random.default_rng(1)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def flt(x,f,k,o=2): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
def env(P): return np.interp(T,[p[0] for p in P],[p[1] for p in P])
def put(bus,x,t,g=1,pan=0):
    i=int(t*SR); 
    if x.ndim==1: x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n>0: bus[i:i+n]+=x[:n]*g
def verb(x,sec=3.5,pre=.02,lp=5000,seed=0):
    r=np.random.default_rng(seed); n=int(sec*SR); e=np.exp(-np.arange(n)/SR*6.9/sec); ir=r.standard_normal((n,2))*e[:,None]; ir=flt(flt(ir,lp,'low',1),180,'high',1); ir/=np.sqrt((ir**2).sum(0)); 
    y=np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1); return np.roll(y,int(pre*SR),0)
hz=lambda m:440*2**((m-69)/12)
# ---- voice ----
vo=np.zeros((N,2))
for i in TL:
    a,sr=sf.read(pp('work/vo',f'{i}.wav')); a=resample_poly(a,2,1); a[-400:]*=np.linspace(1,0,400); put(vo,a,t0(i))
vo=flt(vo,75,'high'); vo+= .22*flt(vo,3200,'high',1) - .10*(flt(vo,420,'low',1)-flt(vo,220,'low',1))
e=np.sqrt(1e-12+uf((vo**2).mean(1),960)); g=np.minimum(1,(np.maximum(e,1e-5)/.10)**-.35); g=uf(g,1200); vo*=g[:,None]
vo/=np.sqrt((vo[np.abs(vo[:,0])>.01]**2).mean()); vo*=.125
vo+=verb(vo,1.3,.015,4500,3)*.055
act=uf((np.abs(vo[:,0])>.012).astype(float),int(.35*SR)); duck=1-.45*np.clip(act*2.5,0,1); duck=uf(duck,int(.25*SR))
# ---- pads ----
pad=np.zeros((N,2)); 
def padnote(m,t,d,g,br=1.0,at=1.8,rl=2.6):
    n=int((d+rl)*SR); q=np.arange(n)/SR; e=ss(0,at,q)*(1-ss(d,d+rl,q)); o=np.zeros((n,2)); f=hz(m)
    for k,dt in enumerate((-.0035,-.0012,.0015,.0038)):
        ph=2*np.pi*f*(1+dt)*q+rng.random()*6; w=sum(np.sin(h*ph)/h**(1.9/br) for h in range(1,7) if f*h<7000); p=(k-1.5)/2; o+=np.stack([w*(1-p)*.5,w*(1+p)*.5],1)
    put(pad,o*e[:,None]*(1+.12*np.sin(q*2*np.pi*.17+m))[:,None],t,g*.030)
C={'G':(31,43,50,59,62,66),'D':(38,50,57,62,66,69),'Em':(40,47,52,59,64,67),'Bm':(35,47,54,59,62,66),'C':(36,48,55,60,64,67),'A':(33,45,52,57,61,64),'Asus':(33,45,52,57,62,64),'F#m':(42,49,54,57,61,66)}
def chords(seq,t,d,g,br=1.0,up=0):
    for i,c in enumerate(seq):
        for j,m in enumerate(C[c]): padnote(m+(up if j>1 else 0),t+i*d,d,g*(1.25 if j==0 else .75),br)
    return t+len(seq)*d
def span(ids,a,b,g,br=1.0,up=0): chords(ids,a,(b-a)/len(ids),g,br,up)

n_=lambda i:t0(i)
span(['D','G'],0.1,n_('a1')+.2,1.1,1.1); span(['D','Bm','G','D','Em','Asus'],n_('a1')+.2,n_('b1')-.4,.85,.9)
span(['G','D','A','Bm','G','D','A'],n_('b1')-.4,n_('c1')-.4,.8,1.0)
span(['D','G','Bm','A','G','D','Em','A','D'],n_('c1')-.4,n_('d1')-.4,.8,.95)
span(['Bm','Em','F#m','G'],n_('d1')-.4,n_('d3')-.1,.75,.8); span(['D','A'],n_('d3')-.1,n_('d4')-.1,1.1,1.1)
span(['G','D','Em','A'],n_('d4')-.1,n_('d6')-.2,.75,.95); span(['Bm','F#m','Em'],n_('d6')-.2,n_('d7')-.2,.8,.8)
span(['G','D','A','D'],n_('d7')-.2,n_('d8')-.2,1.0,1.1); span(['G','A','D'],n_('d8')-.2,n_('e1')-.3,1.0,1.1)
span(['Bm','G','Em','Bm','F#m','G'],n_('e1')-.3,n_('e4')-.1,.75,.85); span(['D','G'],n_('e4')-.1,n_('e5')-.3,1.05,1.1)
span(['G','D','A','Bm'],n_('e5')-.3,n_('e6')-.2,.85,1.05); span(['Em','G','A'],n_('e6')-.2,n_('f1')-.3,.8,.9)
span(['Bm','F#m','Em','G','D'],n_('f1')-.3,n_('f3')-.3,.85,.85); span(['Em','A','G'],n_('f3')-.3,n_('f4')-.2,.75,.9); span(['G','A','Bm'],n_('f4')-.2,n_('g1')-.2,1.0,1.05)
span(['G','D','Em','A'],n_('g1')-.2,n_('g3')-.1,.9,1.0); chords(['D'],n_('g3')-.1,3.4,1.3,1.15)
pad=flt(pad,3600,'low',1)
# ---- plucks (soft piano-ish) ----
pl=np.zeros((N,2))
def pluck(m,t,g=1,pan=0,dec=1.6):
    n=int(dec*2.2*SR); q=np.arange(n)/SR; f=hz(m); w=sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*q)*np.exp(-q*(1.6+.9*h)/dec)/h**1.5 for h in range(1,8) if f*h<12000); w*=np.minimum(1,q/.004); put(pl,w,t,g*.075,pan)
def arp(ids,a,b,step,g,pat=(1,3,4,5,4,3),up=12):
    d=(b-a)/len(ids); k=0; t=a
    while t<b-.05:
        c=C[ids[min(len(ids)-1,int((t-a)/d))]]; pluck(c[pat[k%len(pat)]]+up,t,g*(1 if k%len(pat)==0 else .65),.5*np.sin(k*1.3)); k+=1; t+=step

arp(['D','Bm','G','D','Em'],n_('a2')-.2,n_('a5')-.5,.62,.5,(2,4,3,5)); arp(['G','D','A','Bm','G','D'],n_('b1'),n_('b4')-.5,.40,.55,(1,3,4,5,4,3))
arp(['D','G','Bm','A','G','D','Em','A'],n_('c1'),n_('c5')-.4,.46,.5,(1,4,3,5,3,4)); arp(['G','D','Em','A'],n_('d4'),n_('d6')-.4,.5,.4,(2,4,5,4))
arp(['G','D','A','D'],n_('d7')+1.2,n_('d8')-.3,.42,.6,(1,3,4,5,4,3)); arp(['G','D','A','Bm'],n_('e5')-.2,n_('e6')-.3,.36,.45,(2,4,3,5,4,5)); arp(['G','A','Bm'],n_('f4')-.2,n_('g1')-.5,.42,.55); arp(['G','D','Em'],n_('g1')-.1,n_('g3')-1.2,.56,.6,(1,3,5,4))
for k,m in enumerate((62,66,69,74,78,81)): pluck(m,.45+k*.16,.9,(k-2.5)*.25,2.8); pluck(m+(0 if k else -12),n_('g3')+.15+k*.2,1.0,(k-2.5)*.25,3.0); pluck(m,n_('d3')+.15+k*.09,.7,(k-2.5)*.3,2.2)
# ---- fx ----
fx=np.zeros((N,2))
def boom(t,g=1,f0=62,d=3.2):
    n=int(d*1.6*SR); q=np.arange(n)/SR; w=np.sin(2*np.pi*(f0*.45*q+f0*.55*(1-np.exp(-q*7))/7))*np.exp(-q*2.6/d*1.6); w+=.25*flt(rng.standard_normal(n),260,'low')*np.exp(-q*5)*3; w*=np.minimum(1,q/.004); put(fx,np.tanh(w*1.3),t,g*.42)
def whoosh(t,d,g=1,f=(200,2200),up=True):
    n=int(d*SR); q=np.linspace(0,1,n); z=rng.standard_normal((n,2)); o=np.zeros((n,2)); K=10
    for k in range(K):
        fc=f[0]*(f[1]/f[0])**((k+.5)/K); w=np.exp(-((q if up else 1-q)*K-k-.5)**2/1.6); o+=flt(z,[fc*.75,fc*1.35],'band',1)*w[:,None]
    put(fx,o*(np.sin(np.pi*q)**1.2)[:,None],t,g*.12)

def bell(m,t,g,pan=0,d=1.6):
    n=int(d*1.6*SR); q=np.arange(n)/SR; put(fx,sum(np.sin(2*np.pi*hz(m)*r*q)*np.exp(-q*(2.4+r)/d*1.5)/r for r in(1,2.01,3.02))*np.minimum(1,q/.003),t,g,pan)
def tick(t,f=1500,g=.05,pan=0): n=int(.05*SR); q=np.arange(n)/SR; put(fx,np.sin(2*np.pi*f*q)*np.exp(-q*110),t,g,pan)
for t in(1.0,n_('a1')+.55,n_('a1')+2.9,END-.95-0): bell(93,t-.05,.035,-.5); bell(98,t+.03,.02,-.5)
def amb(a,b,lo,hi,g,wob):
    n=int((b-a)*SR); q=np.arange(n)/SR; z=flt(rng.standard_normal((n,2)),[lo,hi],'band',1); put(fx,z*((.6+.4*np.sin(2*np.pi*q*wob+1))*np.minimum(1,np.minimum(q,(b-a)-q)/1.2))[:,None],a,g)
amb(0,n_('b1'),120,480,.035,.13); amb(n_('b4')-.4,n_('c1'),120,480,.03,.13); amb(n_('d1')-.4,n_('d6'),120,480,.022,.11); amb(n_('g1')-.4,END,120,480,.03,.1)
amb(n_('b1')-.6,n_('b4')+.2,300,2600,.055,.135); amb(n_('c1')-.4,n_('d1'),2500,5200,.007,.2)
whoosh(n_('a2')+.1,2.6,.8,(300,2600)); bell(81,n_('a2')+1.7,.05); bell(74,n_('a2')+2.6,.06,.4)
import phys
rs=n_('a3')+.1; bell(86,rs+phys.T(phys.X0)/4.55*3.0,.07,.3)
for i in range(18): pluck(rng.choice([71,74,78,81,83,86]),n_('a4')+.3+i*.27,.18,rng.uniform(-.8,.8),1.0)
bell(86,n_('b3')+.25+phys.TL(phys.XL)/17.5*6,.08,.3)
for i in range(14): tick(n_('b3')+.25+i*phys.TL(phys.XL)/17.5*6/14,1100,.03)
whoosh(n_('c1')+1.3,1.3,.8,(250,1300)); boom(n_('c1')+2.55,.16,150,.4)
for k,a in enumerate((2.0,3.5,5.5)): whoosh(n_('c2')+a,1.,.55,(250,1400+400*k)); bell((69,76,74)[k],n_('c2')+a+.9,.05)
q=np.arange(int(4.3*SR))/SR; u=q/4.3; y_=phys.yb(u*phys.TB)/phys.HB; put(fx,np.sin(2*np.pi*np.cumsum(330+330*y_)/SR)*np.sin(np.pi*u)**.6,n_('c3')+2.7,.03)
for a,m in((.1,69),(2.9,76),(4.5,74)): whoosh(n_('c4')+a,1.2,.5,(250,1500)); bell(m,n_('c4')+a+1.2,.06)
boom(n_('c5')+.9,.5,55,3); boom(n_('d3')+.05,.6,50,4); whoosh(n_('d3')-.5,1.7,.8,(200,2600))
for i in range(int(phys.T(phys.X0-1.5+14*.06)/.24)): tick(n_('d4')+1.4+(i+.5)*.24/phys.T(phys.X0-1.5+14*.06)*3.1,1700,.05)
for i in range(26): tick(n_('d4')+4.7+i*.095,1500,.03,(i%5-2)*.3)
sc=[62,64,66,69,71,74,76,78,81,83,86]
for i in range(0,51,2): pluck(sc[int(i/51*11)],n_('d5')+.35+i*.034,.32,(i/25-1)*.6,1.0)
whoosh(n_('d6')-1.,1.6,.7,(150,1200)); 
for i in range(26): pluck(rng.choice([61,65,68,70,73,77,80]),n_('d6')+3.+i*.2,.16,rng.uniform(-.9,.9),.5)
for k,m in enumerate((62,66,69,74,78)): pluck(m,n_('d7')+7.0+k*.13,.9,(k-2)*.3,2.6)
boom(n_('d7')+7.6,.5,55,4); whoosh(n_('d8')-.6,1.8,.7,(200,2200))
bell(78,n_('e2')+1.2,.06); whoosh(n_('e2')+4.3,1.5,.6,(150,1500))
for i in range(5):
    n=int(.34*SR); z=flt(rng.standard_normal(n),[1800,5200],'band',1)*np.sin(np.pi*np.arange(n)/n)**.7; put(fx,z,n_('e3')+.55+i*.41,.06,.4)
whoosh(n_('e4')-.6,1.5,.6,(1500,200)); 
for k,m in enumerate((74,78,81,86,90)): bell(m,n_('e4')+.8+k*.13,.045,.5)
for i in range(30): pluck(rng.choice([78,81,83,86,88,90,93]),n_('e5')+.2+i*.32,.17,rng.uniform(-.9,.9),1.2)
for st,D,f in((.2,3.6,2100),(2.75,3.0,1700),(4.35,3.2,1300)):
    for i in range(70): tick(n_('e6')+st+D*((i+1)/5200*1.0*(1+i)**1.0)**.3125,f*rng.uniform(.9,1.1),.035,{2100:-.6,1700:0,1300:.6}[f])
whoosh(n_('f1')+.9,4.9,1.3,(2600,90),False); boom(n_('f1')+5.6,.8,45,4); whoosh(n_('f2')+2.2,2.1,1.0,(90,2600)); whoosh(n_('f2')+3.7,1.2,.6,(250,1300)); boom(n_('f2')+4.95,.2,150,.4)
whoosh(n_('f3')+3.,1.7,.5,(150,900)); 
for k,a in enumerate((0,.55,1.0,1.75)): bell((74,78,81,86)[k],n_('f4')+a+.1,.055,(k-1.5)*.4)
whoosh(n_('g2'),1.8,.7,(200,2600)); whoosh(n_('g2')+1.6,2.4,.8,(2600,180),False); boom(n_('g3')+.1,.6,50,4)
# ---- mix ----
mus=pad+pl+verb(pl,3.2,.03,5200,5)*.5+verb(pad,4.5,.03,4200,6)*.35; mus*=duck[:,None]
fxw=fx+verb(fx,3.6,.02,4200,7)*.4; fxw*=(.6+.4*duck)[:,None]
mix=vo+mus*.8+fxw*1.2; mix*=(1-ss(END-1.6,END-.05,T))[:,None]; mix=np.tanh(mix*1.05); sf.write(pp('work/mix.wav'),mix,SR,subtype='PCM_24')
r=lambda x:[round(20*np.log10(np.sqrt((x[int(a*SR):int((a+12)*SR)]**2).mean())+1e-9)) for a in range(0,int(END)-11,12)]
for n,x in(('vo',vo),('mus',mus*.8),('fx',fxw*1.2)): print(n,r(x))
print('peak',np.abs(mix).max(),'END',END)
