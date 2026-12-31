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


# ---- score. every rung passed rings one bell; the pitch goes down the ladder with us (and back up at the end)
SIL=[(200000,200001)]
import numpy as _n
from scipy.interpolate import PchipInterpolator
src=open('film.py').read();a_=src.index('KW=[');b_=src.index(']\n',a_);KW=eval(src[a_+3:b_+1]);W=lambda t:10**PchipInterpolator([k[0] for k in KW],[_n.log10(k[1]) for k in KW])(t)
penta=[0,3,5,7,10];note=lambda k:93-(12*(int(k)//5)+[0,2,5,7,9][int(k)%5])   # A minor pentatonic, falling
tt_=np.arange(0,T,.01);n_=-1-np.log10(W(tt_)/5)
def rung(t,k,g=.07):
    m=note(k);bell(t,max(m,33),g*(1.35 if m<50 else 1),.35*np.sin(k*2.1),2.2,fx,2.,1.1)
    if m<57: sub(t,2.6,max(m,33),.05,.02,2.4)
for a,b in zip(range(len(tt_)-1),range(1,len(tt_))):
    if np.floor(n_[a]+.5)!=np.floor(n_[b]+.5):
        t=tt_[b]
        if 5<t<11.8 or 30<t<193 or 241<t<247: rung(t,np.floor(max(n_[a],n_[b])+.5),.05 if t>241 else .075)
for i,k in enumerate(range(19,35)):
    # descent from 194.6 to 202, smoothstep
    u=(k-18)/16;x=np.linspace(0,1,999);t=194.6+7.4*np.interp(u,x*x*(3-2*x),x);rung(t,k,.06)
v_=np.abs(np.gradient(n_,.01))
# chords: warm above, thinner and colder further down
C=[(.0,6.4,[45,52,57,64],.05,900),(5.6,6.6,[41,53,57,60,64],.05,1500),(12.2,7.4,[38,50,57,62,65],.055,1400),(18.6,9,[45,52,57,60,64],.045,1000),(26.8,9.4,[41,48,57,60,64],.045,1100),(35.2,9.4,[43,50,55,59,62],.042,1100),(43.8,9.6,[38,50,53,57,62],.042,900),(52.6,6.4,[40,47,52,59,64],.055,1500),
 (58.2,9.4,[45,52,57,60,64,69],.055,1900),(66.8,10.8,[41,53,57,60,65],.045,1100),(77.0,10,[38,50,57,60,65],.04,800),(86.6,9,[43,55,59,62,67],.052,1900),(94.8,9.4,[45,57,60,64,69],.052,2000),(103.4,11.4,[41,53,60,64,67],.045,1300),(114,8.6,[45,52,64],.026,500),(121.8,7.4,[43,50,62],.022,420),(128.4,8.6,[41,48,60],.022,420),
 (135.4,13,[45,52,57,64,69],.055,1700),(147.8,9,[41,53,57,60,65],.052,1700),(156,9,[43,55,59,62,67],.050,1700),(164.2,8,[45,52,57],.035,700),(171,11.6,[38,50,57,64],.032,700),(181.6,12.2,[41,48,55,64],.030,650),(193.2,10,[33,45,52],.034,420),(202,9,[36,43,51],.032,420),(210,6.4,[35,41,50],.034,520),(219.6,9.2,[33,45,52,59],.032,520),(228.2,5,[33,46,51],.030,420),
 (232.4,9,[41,53,57,60],.045,1100),(240.8,6,[43,55,59,62,67],.055,2200),(245.8,6.9,[45,52,57,61,64,69],.062,1800)]
for t,d,n,g,b in C: pad(t,d,n,g,b,1.6,2.4)
for t,d,n,g in((0,12,33,.07),(12.2,7,26,.09),(18.6,34,33,.05),(52.4,7,28,.10),(58.2,28,33,.06),(86.6,28,31,.06),(114,22,33,.05),(135.4,30,33,.08),(164,30,33,.06),(193.2,26,28,.11),(219.6,13,33,.09),(232.4,9,29,.07),(245.8,6.6,33,.09)): sub(t,d,n,g)
for i,q in enumerate(np.arange(59,66,.52)): bell(q,[69,72,76,81,84,76][i%6],.014,np.sin(i*1.7)*.7,1.1)
for i,q in enumerate(np.arange(87,102.5,.62)): bell(q,[67,71,74,79,83,74][i%6]+(2 if q>95 else 0),.014,np.sin(i*2.)*.7,1.1)
for i,q in enumerate(np.arange(148.6,163,.55)): bell(q,[65,69,72,77,81,72][i%6]+(2 if q>156 else 0),.013,np.sin(i*2.)*.7,1.)
for i,q in enumerate(np.arange(246.2,250,.6)): bell(q,[69,73,76,81,85,88][i%6],.018,np.sin(i*2.)*.6,1.8)
# air rushing past on every fast stretch of zoom
for a,d,f0,f1,g in((5.5,1.6,500,2600,.10),(7.3,1.7,700,3200,.10),(9.3,1.3,800,4000,.11),(10.6,1.9,3000,120,.20),(32.5,3.4,300,1500,.09),(43.3,1.9,600,2600,.08),(53,5.6,2200,180,.17),(62.8,3.4,400,1400,.06),(86.4,2.8,900,3000,.07),(94,2.4,900,3600,.07),(102,2.8,1200,300,.08),(114.3,4,900,120,.12),(119.6,3,700,110,.10),(125.7,3,600,100,.10),(131.5,4,500,90,.12),(147.8,2.6,300,1500,.08),(164.5,6,1400,90,.13),(194.4,7.6,900,60,.14),(240.9,5.2,120,4200,.24)): whoosh(a,d,f0,f1,g,.62 if f1<f0 else .8)
boom(12.35,.42,85,30);boom(58.4,.22,90,38,2);boom(135.55,.30,95,40,2.2);boom(193.3,.30,70,28,3.2)
riser(210.9,5.05,40,64,.07);boom(216.05,.75,70,24,4.5);boom(219.9,.22,70,30,2.6);boom(246.0,.25,80,33,3)
# the hum of the full tank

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
