import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C_=json.load(open('cues.json'));c4=[c['t0'] for c in C_['cues'] if c['id']=='c4'][0];SH=round((c4-69.605)*30)/30;T=247.10+SH;OFF=1 # everything from 69 s on moves back by SH
N=int(T*SR);r=np.random.default_rng(8)
TONES=[];mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);send=np.zeros((N,2),np.float32)
def flt(x,f,k='low',o=2): return sosfilt(butter(o,np.asarray(f)/(SR/2),k,output='sos'),x,axis=0)
def add(b,t,x,g=1.,pan=0.,rv=0.):
    if OFF and t>=69: t+=SH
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

# ---- score (D minor, opening to D major at the sunrise). silence right after the "impact"
TH=61.963
def noise(t,d,f,g,a=1.,rl=1.,lfo=0.,pan=0.):
    n=r.standard_normal((int(d*SR),2));x=tt(d);v=flt(n,f,'band' if isinstance(f,list) else 'low')*env(d,a,rl)[:,None]
    if lfo: v=v*(.65+.35*np.sin(2*np.pi*lfo*x))[:,None]
    add(fx,t,v,g,pan,.2)
# tease
noise(0,3.9,[40,420],.30,.4,.5);pad(0,4.2,[38,50,57,62],.06,1500,.3,1.);sub(0,4,38,.12,.2,1)
pad(3.6,6,[50,57,60],.035,800,1.,1.4);whoosh(5.4,1.2,2400,500,.05,.4)
for q0 in(4.3,7.2): noise(q0,1.3,[300,1500],.035,.6,.6)
boom(9.75,.45,90,33,4);pad(9.8,6.2,[38,50,57,62,65,69],.062,2300,.8,2.2);sub(9.8,8,38,.10,.3,2)
for i,z in enumerate(np.arange(10.3,14,.46)): bell(z,[74,77,81,86,89,86,81,77][i%8],.022,np.sin(i*1.7)*.7,1.2)
pad(14.4,6.2,[46,53,58,62],.045,1200);pad(20.2,6,[41,53,57,60,65],.048,1600);sub(14.4,11,34,.07);riser(19.4,5.8,45,57,.05)
for i,z in enumerate(np.arange(15,25,.62)): bell(z,[69,74,77,72,81,77][i%6],.014,np.sin(i*2.)*.6,1.)
whoosh(24.0,1.6,400,2500,.10,.75);noise(25.1,10,[500,3800],.022,2,2,.23);pad(25.2,9.6,[43,50,58,62,69],.045,1900,1.5);pad(34.6,6.4,[45,52,57,64],.045,1500,1.,1.2);sub(25.2,15,31,.07)
whoosh(35.4,2.4,300,2200,.07,.5,-.6,.6)
# the simmer
noise(40.4,14.4,[30,260],.30,1.5,1.,.31);noise(40.4,14.4,[250,900],.045,1.5,1.,.8);pad(40.5,14,[38,50,57,60],.045,900,1.6)
for z in np.sort(r.uniform(41,54,46)):
    x=tt(.35);f=r.uniform(70,170);add(fx,z,np.sin(2*np.pi*(f*x+f*1.2*x**2))*np.exp(-x*11)*np.clip(x/.01,0,1),r.uniform(.05,.12),r.uniform(-.8,.8),.4)
# the dive
def cutat(t): 
    i=int(t*SR);k=int(.03*SR);w=np.ones(N);w[i:i+k]=np.linspace(1,0,k);w[i+k:i+int(1.15*SR)]=0;return w
whoosh(54.6,7.6,160,3400,.42,.985);noise(54.6,7.4,[40,220],.34,4,.1);riser(55.4,6.55,38,62,.10);pad(54.7,7.3,[38,45,50,53,57],.05,1900,1.,.1)
CUT=len(fx)
# inside: quiet, soft
pad(63.4,7,[62,69,74],.022,1500,2.);OFF=0
# the gas hits: roar while the drag is on, then it is switched off
_c3=[c for c in C_['cues'] if c['id']=='c3'];h0=_c3[3]['t0']+.9;h1=_c3[4]['t1']+.1
boom(h0,.42,80,28,3);noise(h0-.1,h1-h0+.2,[60,900],.30,.35,.8,7.);noise(h0-.1,h1-h0+.2,[1200,5200],.045,.4,.8,11.)
pad(69.3,6.6,[62,69,74],.022,1500,2.);bell(h1,86,.04,.2,2.);bell(h1+.12,93,.025,-.2,2.);OFF=1
pad(69.2,9.6,[46,53,58,62,65],.042,1300,1.5);sub(69.2,9,34,.06);bell(63.6,86,.03,.2,2.);bell(66.8,81,.022,-.3,2.)
pad(78.4,9.4,[43,50,55,58],.040,900,1.2);whoosh(80.7,2.9,2600,180,.13,.25);sub(78.4,9,31,.06)
pad(87.4,12.8,[50,57,62,64,69,74],.040,2600,3,1.5);riser(91,8.7,57,76,.045);noise(87.4,12.4,[1500,7000],.014,6,1.)
# floating: light and a little funny
pad(99.8,7,[41,53,57,60],.040,1200,1.);whoosh(100.2,5.6,1800,200,.09,.6)
pad(105.9,7,[46,53,58,62],.040,1300,1.);pad(112.2,9.2,[43,50,58,62],.040,1300,1.);sub(105.9,15,34,.05)
for i,z in enumerate(np.arange(106.4,120.8,.42)):
    n=[58,65,70,74,70,65,62,65][i%8] if z<112.2 else [55,62,67,70,74,70,67,62][i%8]
    pluck(z,hz(n),.045,1.1,np.sin(i*1.3)*.5,mus)
for z in(107.2,113.6,117.5): pluck(z,hz(50),.16,1.6);bell(z,86,.03,.2,1.2,fx)
whoosh(122.2,2.6,300,3200,.26,.93);riser(121.6,3.,45,62,.07);boom(124.55,.5,80,30,4)
# the core
noise(124.4,33,[25,140],.26,1.5,2.,.13);pad(124.4,13.4,[38,45,50,57,62],.055,1100,.6);pad(137.2,14.4,[46,53,57,62],.045,1200,1.6);sub(124.4,27,38,.09)
for z in np.sort(r.uniform(126,151,34)): bell(z,r.choice([81,84,86,89,93]),.012,r.uniform(-.8,.8),.8)
pad(151.2,6.2,[41,53,57,60,65,69],.058,2200,1.,1.2);boom(154.5,.45,85,33,3);whoosh(151.4,4.4,1800,250,.10,.4)
# the zigzag
pad(157,14.8,[43,50,55,58],.036,1000,1.2);sub(157,14,31,.05)
for z in(162.6,165.7,166.75,167.2,167.8,168.3,168.6,168.9,169.2,169.5,169.8,170.05,170.3,170.55,170.8,171.05): 
    bell(z,r.choice([74,77,79,82,86]),.055,r.uniform(-.7,.7),.7,fx)
whoosh(172.85,2.6,300,4200,.13,.9,0,-.8);pad(171.4,8.8,[46,53,58,62],.040,1300)
for z in np.arange(175.5,178.8,.075): add(fx,z,np.sin(2*np.pi*r.choice([1175,1397,1568,1865,2349])*tt(.05))*np.exp(-tt(.05)*110),.035,r.uniform(-.8,.8),.5)
bell(178.85,93,.06,.4,1.8,fx)
pad(179.8,13.4,[41,53,57,60,65],.045,1500,1.);sub(179.8,13,29,.06)
for z in np.sort(180.4+12*r.random(260)**.45): add(fx,z,np.sin(2*np.pi*r.choice([1047,1319,1397,1760,2093,2637])*tt(.05))*np.exp(-tt(.05)*110),.016,r.uniform(-.9,.9),.5)
whoosh(190.6,2.6,500,5000,.13,.5,0,.8)
pad(193,9,[43,50,58,62,65],.045,1100,1.5);sub(193,8.4,31,.09)
# neutrinos
pad(201.4,10.4,[45,52,57,60,64],.042,1900,1.);whoosh(207.2,3.2,900,6500,.11,.3);noise(207.4,10.2,[2500,8000],.016,.6,1.5,5.)
for i,z in enumerate(np.arange(207.6,217.6,.155)): bell(z,[81,88,93,84,96,91][i%6],.008,np.sin(i*2.7)*.9,.4)
pad(211.6,6.4,[41,53,57,64],.040,1700,1.)
pad(217.4,10.6,[38,50,57,62,64],.040,1300,1.2);sub(217.4,10,38,.06)
for z in(218.4,220.9,223.2,225.6): bell(z,r.choice([86,89,93]),.03,r.uniform(-.6,.6),1.6,fx,1.5,.5)
for z in(220.1,221.7,223.2,224.7,225.9): bell(z,74,.06,.0,2.,fx);bell(z+.03,81,.04,.2,2.,fx)
# sunrise
pad(227.4,7,[43,50,55,59,62],.046,1500,1.6);pad(233.6,6,[45,52,57,61,64],.046,1600,1.4);pad(238.8,8.4,[38,50,57,62,66,69],.062,2200,1.6,4);sub(227.4,19.6,38,.08,1.5,4)
for i,z in enumerate(np.arange(228.4,243.5,.58)): bell(z,([67,71,74,79,74,71] if z<233.6 else [69,73,76,81,76,73] if z<238.8 else [74,78,81,86,90,93])[i%6],.018,np.sin(i*1.6)*.6,1.4)
noise(227.4,19.6,[200,1100],.022,2.5,4,.11)
w=cutat(TH);mus*=w[:,None];fx*=w[:,None];send*=w[:,None]
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
w2=cutat(TH)
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
wet*=np.where(w2<1,np.maximum(w2,.12),1)[:,None]
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
for p,q_ in []: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
