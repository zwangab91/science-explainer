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


# ---- score: a mirrored theme. matter = rising motif, antimatter = the same motif upside down
S0=.18
SIL=[(200000,200001)]
MO=[0,3,7,10,12];
def motif(t,root,g=.05,inv=False,st=.42,b=mus):
    for i,k in enumerate(MO): bell(t+i*st,root-k if inv else root+k,g,(-1 if not inv else 1)*(.15+.12*i),1.8,b,2.,1.1)
def ping(t,g=.10,n=88): bell(t,n,g,-.5,1.4,fx,2.76,1.8);bell(t+.004,n,g,.5,1.4,fx,2.76,1.8);bell(t,n-12,g*.5,0,2.,fx,1.5,.8)
def scratch(t,d,g=.035):
    n=r.standard_normal(int(d*SR));x=tt(d)[:len(n)];n=n[:len(x)];m=np.clip(np.sin(2*np.pi*3.4*x+2*np.sin(x*5.1)),0,1)**.6*(.6+.4*np.sin(x*17));add(fx,t,flt(n,[2200,6800],'band')*m*np.clip(x/.03,0,1)*np.clip((d-x)/.05,0,1),g,.15,.08)
def tick(t,n,g=.09): bell(t,n,g,.2,.9,fx,2.4,1.2)
C=[(0,8.6,[45,52,57,64],.050,900),(8.,6,[41,53,57,60],.045,900),(13,5.4,[38,50,57,62,65],.045,1300),(17.6,6.8,[43,55,59,62,67],.045,1500),(23.6,5.6,[45,52,57,60,64],.045,1000),
 (28.4,8.4,[41,53,57,60,64],.045,1000),(36,9.6,[43,50,59,62,67],.045,1200),(45,7,[38,50,57,60,65],.045,800),(51,8.4,[45,52,57,60,64],.042,900),(59,9,[41,53,57,60],.036,800),(67,9,[43,50,55,59,62],.036,800),(75.4,7,[38,50,57,62],.040,850),(81.6,6.4,[40,47,52,56,64],.040,850),
 (87.6,6.4,[45,52,57,64],.045,1100),(93.2,7.6,[33,45,52,56,63],.040,700),(100.4,9.4,[41,53,57,60,64],.045,1100),(109.2,6.2,[38,50,57,60,65],.045,1300),(114.6,7.4,[43,55,59,62,67],.048,1500),(121.4,8,[45,52,57,60],.038,800),(128.6,8.4,[41,53,57,60,65],.046,1200),
 (136.2,6,[38,50,53,57,62],.050,900),(141.4,8.6,[45,52,57,60,64],.042,1300),(149.4,7.4,[41,53,57,60,64],.042,1200),(156.6,5.8,[38,50,57,62,65],.048,900),(161.6,5.6,[40,47,52,59],.036,600),(166.6,8.4,[38,50,53,57],.038,700),(174.4,8.8,[43,50,55,59,62],.045,1300),(182.6,9.6,[40,47,52,56,59],.038,700),(191.6,7.2,[45,57,61,64,69],.058,1900),
 (197.8,4,[41,53,57,60],.040,900),(201.1,7.6,[43,55,59,62,67],.050,2000),(208,7.6,[45,52,57,60,64],.042,1300),(215,8.8,[41,53,57,60,64],.045,1500),(223.4,9,[38,50,57,60,65],.045,1300),(231.8,4.2,[43,50,55,59],.042,900),(235.2,6.6,[45,52,57,60,64],.045,1100),(245.6,8,[41,48,53,57],.040,800),
 (253,10.6,[38,50,57,60,65],.048,1300),(263,7,[43,55,59,62,67],.050,1500),(269.3,6.6,[45,52,57,61,64,69],.060,1900)]
for t,d,n,g,b in C: pad(t,d,n,g,b,1.4,2.2)
for t,d,n,g in((0,12,33,.07),(12.2,10,33,.06),(28.4,17,29,.06),(45,14,33,.06),(75.4,12,31,.06),(93,7.4,28,.12),(100.4,20,33,.06),(121.4,15,33,.06),(136.2,13,26,.08),(156.6,10,26,.09),(166.6,16,31,.06),(182.6,9,28,.08),(191.6,6.4,33,.09),(208,15,33,.05),(223.4,12,26,.06),(235.2,6.6,33,.07),(245.6,8,29,.07),(253,10,26,.06),(263,12,33,.08)): sub(t,d,n,g)
motif(4.3,69,.06);motif(29.7,69,.045);motif(31.3+.4,69,.045,True);motif(39.6,72,.032);motif(39.6,72,.032,True)
def ev(t): return t+S0
# banana decay and flashes
whoosh(10.6,1.9,300,2400,.13);boom(ev(12.92),.28,90,40,1.8);ping(ev(17.74),.12,91);whoosh(ev(17.74),1.6,3000,900,.10,.12);ping(22.2,.12,91);boom(22.2,.22,80,36,1.8);whoosh(22.2,1.5,3200,900,.09,.1);ping(25.95,.10,86);boom(25.95,.16,80,40,1.4)
whoosh(ev(38.7),1.4,400,1400,.05)
# pen on paper
for a,d in((50.4,4.4),(57.3,1.2),(60.9,1.6),(62.2,1.1),(63.9,.3),(65.2,1.),(67.,2.6),(72.,.9),(76.2,2.4),(78.,.7),(79.6,1.),(80.6,1.),(82.3,1.),(83.6,.6),(122.4,1.6),(124.8,.7),(125.2,1.2),(130.,3.7),(134.2,1.1),(265.5,1.2),(267.6,1.2)): scratch(ev(a),d,.05)
# staircase: every step down is a lower note
T0=93.2
for n in range(11):
    t=ev(T0+.75+n*.62);tick(t,76-[0,2,4,5,7,9,11,12,14,16,17][n],.11*(1-.05*n));boom(t,.10,110,60,.5)
whoosh(ev(T0),.8,1800,300,.09,.8)
for i in range(15): tick(ev(102.9+i*.24),57+[0,3,7,10,12][i%5]+12*(i//5)*1,.028)
riser(ev(108.3),1.4,45,64,.05);boom(ev(109.75),.42,90,34,2.4);ping(ev(109.75),.09,88);whoosh(ev(109.75),1.2,500,2600,.08,.4)
for i in range(4): tick(ev(115.15+.26+.52*i),69+[0,3,7,12][i],.10)
bell(ev(118.0),84,.06,.2,2.,fx)
bell(ev(134.4),76,.06,0,2.4,fx);boom(ev(135.9),.25,70,30,2.6);whoosh(ev(139),2.2,200,1800,.10)
def hiss(t,g=.05,d=1.1,pan=0): x=tt(d);add(fx,t,flt(r.standard_normal(len(x)),[1800,7000],'band')*np.exp(-x*5)*np.clip(x/.01,0,1),g,pan,.4);bell(t,93,g*.25,pan,.6,fx)
for a,p in((141.6,-.3),(142.8,.2),(143.5,-.4),(144.7,.3),(145.6,.5),(146.5,0),(147.3,-.2),(148.,.3),(151.7,-.4),(152.4,-.5),(153.7,.4),(154.5,.5)): hiss(ev(a),.075,1.1,p)
riser(ev(155.0),1.5,45,57,.05);boom(ev(156.5),.60,95,32,3.2);hiss(ev(156.5),.16,1.8);bell(ev(156.5),81,.06,0,2.6,fx)
whoosh(ev(162.2),1.9,1600,500,.06,.5);whoosh(ev(164.1),2.0,500,1600,.06,.6);bell(ev(168.3),64,.06,0,1.8,fx);boom(ev(168.3),.16,80,40,1.4)
bell(ev(172.7),69,.04);bell(ev(174.5),76,.05);riser(ev(177.6),3.4,57,69,.04);bell(ev(181.0),81,.07,0,2.2,fx)
boom(ev(184.6),.22,70,36,1.6);bell(ev(185.4),58,.05,0,1.4,fx);whoosh(ev(189.8),1.,600,2400,.05,.8)
motif(ev(192.4),81,.05,True,.36);bell(ev(194.3),69,.07,0,2.8)
riser(ev(198.2),2.78,45,69,.06);boom(ev(200.95),.70,100,28,4.);ping(ev(200.95),.12,91);whoosh(ev(200.95),2.6,4000,500,.18,.05)
whoosh(ev(212.4),2.2,300,2000,.08)
for i,a in enumerate((217.3,217.75,218.15,218.45,218.7)): ping(ev(a),.045,86+[0,3,7,5,10][i])
u=218.9+3.6*np.linspace(0,1,1495)**.55
for i,a in enumerate(u[u<222.6][::17]): bell(ev(a),[81,84,88,91,93,96][i%6],.010,np.sin(i*2.3)*.8,.5,fx)
bell(ev(222.5),76,.07,.2,2.2,fx)
bell(ev(227.1),69,.05,-.4,2.,fx);x=tt(3.4);add(fx,ev(228.2),(np.sin(2*np.pi*440*x)+.4*np.sin(2*np.pi*660*x))*env(3.4,.5,.6),.022,0,.5);bell(ev(228.9),81,.05,-.5,2.2,fx);bell(ev(228.9),81,.05,.5,2.2,fx)
whoosh(ev(232.7),1.5,1600,180,.12,.6)
bell(ev(236.2),69,.05,-.6,2.,fx);bell(ev(237.),69,.05,.6,2.,fx);riser(ev(239.3),2.03,45,66,.08);boom(ev(241.35),1.0,90,22,5.);boom(ev(241.4),.5,60,26,5.)
x=tt(4.);add(fx,ev(241.35),flt(r.standard_normal((len(x),2)),420)*np.exp(-x*.9)[:,None]*np.clip(x/.02,0,1)[:,None],.55,0,.4)
bell(ev(249.62),57,.05,0,.6,fx);x=tt(2.5);add(fx,ev(249.62),sum(np.sin(2*np.pi*120*h*x)/h for h in(1,2,3,5))*env(2.5,.05,.3),.018);bell(ev(252.),45,.05,0,1.,fx)
whoosh(ev(254.6),1.8,1200,300,.07);motif(ev(256.),69,.045);motif(ev(256.),69,.045,True)
motif(ev(265.4),69,.045);motif(ev(267.5),69,.045,True)
ping(ev(272.3),.14,91);boom(ev(272.3),.45,85,33,3.5);whoosh(ev(272.3),2.,3200,800,.10,.1)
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
mix*=np.clip((T-.05-tm)/1.2,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
