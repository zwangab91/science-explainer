import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=json.load(open('cues.json'))['dur'];N=int(T*SR);r=np.random.default_rng(8)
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



C_=json.load(open('cues.json'))['cues'];Cq={(c['id'],c['i']):(c['t0'],c['t1']) for c in C_}
def Q(i,k): return Cq[(i,k)][0]
def E(i,k): return Cq[(i,k)][1]
LAND=json.load(open('land.json'));SIL=[(1e6,1e6+1)]
# every piece has its own note; the heavier copies play the same note one and two octaves lower
NOTE=dict(up=74,down=69,e=78,nue=81,charm=62,strange=57,mu=66,num=69,top=50,bottom=45,tau=54,nut=57,g=71,ph=86,W=76,Z=79,H=90)
PAN={}
def glass(t,n,g=.16,pan=0,heavy=0.):
    x=tt(1.6)
    for m,a,d in((1,1.,7),(2.76,.55,11),(5.4,.30,17),(8.93,.14,26)): 
        f=hz(n+12)*m
        if f<15000: add(fx,t,a*np.sin(2*np.pi*f*x)*np.exp(-x*d)*np.clip(x/.0012,0,1),g*.55,pan,.35)
    th=tt(.35);add(fx,t,np.sin(2*np.pi*np.cumsum(70+90*np.exp(-th*40))/SR)*np.exp(-th*(16-7*heavy)),g*(1.1+3.2*heavy),pan,.12)
    k=tt(.03);add(fx,t,flt(r.standard_normal(len(k)),[1800,7000],'band')*np.exp(-k*220),g*.8,pan,.2)
    bell(t+.02,n,.055+.02*heavy,pan,2.4,mus,2.,.9)
for k,t in LAND.items(): glass(t,NOTE[k],.17,0 if k in('H','ph') else (-.3 if k in('up','down','e','nue') else .25),dict(top=1.,bottom=.7,tau=.6,charm=.5,mu=.4,strange=.35).get(k,0))
ch=dict(D=[50,57,62,66,69],Bm=[47,54,59,62,66],G=[43,55,59,62,67],A=[45,52,57,61,64],Em=[40,52,55,59,64],Fm=[42,54,57,61,66],Gm=[43,55,58,62,65],Dl=[38,45,50,57,62],Bb=[46,53,58,62,65])
def seg(t0,t1,names,g=.05,b=1000):
    d=(t1-t0)/len(names)
    for i,n in enumerate(names): pad(t0+i*d,d+1.6,ch[n],g,b,1.3,2.2);sub(t0+i*d,d+.8,ch[n][0]-(12 if ch[n][0]>42 else 0),.05)
seg(0,10.5,['Bm','G'],.046,800);seg(10.5,18.8,['A','D'],.062,1700);seg(18.8,28.4,['Bm','G','Em'],.046,1100);seg(28.4,40.6,['D','A','Bm'],.046,1000);seg(40.6,49.5,['G','D'],.05,1300);seg(49.5,60,['Bm','A','D'],.055,1500)
seg(60,75.2,['Em','G','A'],.048,1100);seg(75.2,88,['Bm','Fm','G'],.050,1000);seg(88,101.4,['Em','Bb','D'],.052,1200);seg(101.4,109.6,['G','A'],.05,1300);seg(110.4,113.3,['Gm'],.035,350);seg(113.3,118,['D'],.062,1900)
seg(118,125.5,['Bm','Em'],.042,800);seg(125.5,141,['G','A','Bm'],.045,1100);seg(141,148.9,['Em','Bm'],.050,900);seg(148.9,164.6,['Bm','G','Em'],.046,900)
seg(164.6,175.4,['G','D'],.050,1400);seg(175.4,183.4,['Em','Gm'],.044,600);seg(183.4,187.4,['A'],.050,1100);seg(187.4,196,['G','D'],.070,2200);seg(196,211.5,['Bm','G','D'],.050,1500)
seg(211.5,218.5,['Em'],.034,600);seg(218.5,225,['Bb','Gm'],.040,600);seg(225,229.9,['Em'],.036,420);seg(229.9,246.4,['Bm','G','D','A'],.056,1500);pad(245.8,4.1,ch['D']+[74,78],.075,2200,.9,2.6);sub(245.8,4,38,.1)
def arp(t0,t1,names,st=.42,g=.011):
    ts=np.arange(t0,t1,st);d=(t1-t0)/len(names)
    for i,q in enumerate(ts): c=ch[names[min(int((q-t0)/d),len(names)-1)]];bell(q,c[[2,3,4,3,1,4][i%6]]+12,g*(1+.25*np.sin(i)),np.sin(i*1.9)*.65,1.0)
arp(13,18.8,['A','D']);arp(41,60,['G','D','Bm','A','D']);arp(61,75,['Em','G','A'],.46);arp(76.5,88,['Bm','Fm','G'],.5,.009);arp(102,109.4,['G','A']);arp(114,118,['D']);arp(126,141,['G','A','Bm'],.5,.009);arp(150,164,['Bm','G','Em'],.5,.009);arp(168,175,['G','D']);arp(190,211,['G','D','Bm','G','D']);arp(231,246,['Bm','G','D','A'],.42,.013)
# lid: wooden creak, then rest
def creak(t,d,g=.05,f0=180,f1=310):
    x=tt(d);f=f0+(f1-f0)*(x/d)+25*np.sin(x*9);ph=np.cumsum(f)/SR;v=np.where((ph*.22%1)<.10,1,0)*r.uniform(.3,1,len(x));v=flt(v-v.mean(),[300,2600],'band')*np.sin(np.pi*x/d)**.6;add(fx,t,v,g,-.1,.4)
creak(Q('a2',0)+.2,2.1,.10);boom(Q('a2',0)+2.55,.20,120,55,1.2)
whoosh(Q('b1',1)+.2,2.4,200,2600,.16,.85);whoosh(Q('b1',2)-.1,1.5,500,3600,.12,.7);whoosh(Q('b1',3),3.2,900,140,.14,.3)
whoosh(Q('b2',2)+.3,2.6,300,1800,.10,.6);boom(Q('b2',3)-.4,.22,90,38,2.);whoosh(Q('b2',3)+.1,1.8,500,2400,.08,.7)
for t in(Q('b3',0)+.7,Q('b3',1)+.9): 
    for k in range(3): glass(t+k*.13,74+k*2,.05)
    whoosh(t-.8,1.0,300,1800,.07,.85)
boom(Q('b3',2)+1.3,.25,100,40,1.8)
for k,n in((1,62),(2,57),(3,50)): boom(Q('b4',k),.20,110-10*k,40,1.4);bell(Q('b4',k),n+12,.05,0,1.6)
pluck(Q('c1',1)+1.72,92,.30,1.6);pluck(Q('c1',1)+1.98,138,.34,1.8)       # gluon cord stretched, then snapping back
riser(Q('c1',1)+.95,.95,40,52,.05)
for k in range(7): bell(Q('c1',4)+.4+k*.10,74+[0,4,7,12,16,19,24][k],.03,np.sin(k)*.6,2.2)
whoosh(Q('c1',5),1.6,2000,7000,.06,.4)
# Sun rumble and plasma
def rumble(t,d,g,f=120):
    n=flt(r.standard_normal((int(d*SR),2)),f);n/=n.std();add(fx,t,n*env(d,1.2,1.2)[:,None],g)
rumble(Q('d1',0)-.4,Q('d3',0)-.4-Q('d1',0),.045,150);boom(Q('d1',0),.35,70,30,3.)
boom(Q('d1',2)+.1,.40,120,45,1.2);whoosh(Q('d1',2)+.15,1.1,1500,200,.10,.15)
T0=Q('d2',2)+1.05;riser(T0-2.2,2.15,45,69,.07);boom(T0,.75,95,28,3.5);whoosh(T0-.02,1.6,6000,300,.26,.05);bell(T0,81,.08,0,3.);boom(T0+.95,.35,140,50,1.4);whoosh(T0+.95,1.8,900,5000,.12,.15,0,.8);bell(T0+1.0,86,.04,.6,2.5)
boom(Q('d3',1)+3.2,.45,60,26,3.5);whoosh(Q('d4',0)-.9,1.4,200,3000,.10,.85);bell(Q('d4',0)+.05,74,.06,0,2.5);bell(Q('d4',0)+.15,81,.05,0,2.5)
g_=np.random.default_rng(5)
for q_ in np.sort(g_.uniform(Q('e1',1)+.8,Q('e1',2)-.2,22)): bell(q_,g_.choice([81,83,86,88,90,93]),.016,g_.uniform(-.8,.8),.5,fx,5.1,2.)
boom(Q('e1',2),.45,85,32,2.6);bell(Q('e1',2),66,.09,0,2.6)
a=Q('e1',3)-.1;b=E('e1',3)-.9
for i,q_ in enumerate(np.linspace(a+.25,b+.2,60)): glass(q_,78+g_.integers(-1,3),.012+.006*g_.uniform(),.45)
boom(b+.35,.30,90,38,1.5)
for q_ in(.62,1.70,2.55): t=Q('e2',0)-.2+q_;whoosh(t-.12,.5,5000,500,.16,.25);bell(t,78,.05,-.1,1.6,fx,3.1,2.5);boom(t,.10,120,60,.6)
for i,t in enumerate((Q('e4',0)+1.7+.9,)): boom(t,.55,75,30,2.5);creak(t+.1,1.4,.04,120,90)
for j,q_ in enumerate((1.35,2.25)):
    t=Q('e4',1)-.1+q_;boom(t,.50-.15*j,130,40,1.8);whoosh(t,1.2,5000,400,.16,.06)
    for k in range(5-2*j): glass(t+.06+k*.07,76+k*3,.05,(-.5,.5)[j])
whoosh(Q('f1',2)+.2,3.4,150,900,.10,.5);bell(Q('f1',2)+.9,78,.05,0,3.5);bell(Q('f1',2)+1.0,85,.03,.2,3.5)
whoosh(Q('f1',4)-.1,1.8,900,6500,.13,.45,-.9,.9)
boom(Q('f2',0)+.75,.60,80,24,4.);whoosh(Q('f2',0)+.75,4.6,1200,110,.14,.25);rumble(Q('f2',0)+1,6,.022,90)
whoosh(Q('f3',1)-.4,1.4,300,2600,.10,.8);bell(Q('f3',1)+.3,81,.07,0,3.);boom(LAND['H'],.55,90,32,3.5)
for k,n in enumerate((62,66,69,74,78,81,86)): bell(LAND['H']+.06*k,n+(0),.045,np.sin(k*2.)*.6,3.2)
for i,t0 in enumerate((Q('g1',3)+.3,Q('g1',4)+.35)):
    for j in range(14): bell(t0+j*.09,90+(j%3)*2+i*5,.018,-.4+.06*j,.25,fx,3.,1.)
bell(E('g1',4)+.75,78,.05,0,2.6);bell(E('g1',4)+.85,86,.05,0,2.6);whoosh(Q('g2',0)+.2,3.,300,1400,.07,.6,-.7,.7)
HIT=E('h1',0)+.35+np.sqrt(22/(980/9.));boom(HIT,1.0,150,48,1.6);k=tt(.12);add(fx,HIT,flt(r.standard_normal(len(k)),[200,1500],'band')*np.exp(-k*45),.9,-.4,.3)
v=13.;t=HIT
for i in range(3): t+=2*v/(980/9.);v*=.34;boom(t,.30*.45**i,140,60,.5)
for i in range(16): glass(HIT+.02+g_.uniform(0,.42),70+g_.integers(0,18),.018,g_.uniform(-.1,.7))
rumble(Q('h2',2),5.8,.03,80);boom(Q('h2',2)+2.8,.35,60,26,4.)
b=Q('h3',1)+.15;n_=flt(r.standard_normal(int(2.2*SR)),[250,1700],'band');x=tt(2.2);add(fx,b,n_*np.sin(np.pi*x/2.2)**.8*(.6+.4*np.sin(x*31)),.10,0,.3);boom(b+2.1,.30,70,30,2.5);boom(b+.05,.15,150,70,.5)
al=.25
for t0,ks in((Q('i1',1),['up','down','e']),(Q('i1',2)-.05,['g','ph','W','Z']),(Q('i1',3)-.05,['H']),(Q('i1',5)-.05,['nue']),(Q('i1',5)+1.0,['charm','strange','mu','num','top','bottom','tau','nut'])):
    for j,kk in enumerate(ks): bell(t0+j*.16,NOTE[kk],.075 if NOTE[kk]>60 else .10,-.4+.1*j,2.2)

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
