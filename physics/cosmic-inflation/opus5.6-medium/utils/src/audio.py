import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C_=json.load(open('cues.json'));T=C_['dur'];N=int(T*SR);r=np.random.default_rng(8)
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


C={(c['id'],c['i']):(c['t0'],c['t1']) for c in C_['cues']}
def q(id,i=0,e=0): return C[(id,i)][e]
def bells(a,b,st,ns,g=.016,dec=1.): 
    for i,z in enumerate(np.arange(a,b,st)): bell(z,ns[i%len(ns)],g,np.sin(i*1.7)*.6,dec)
def wind(t,d,g,f=(300,1800),a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,f,'band',1)*env(d,a,rl)[:,None],g,rv=.3)

def clicks(ts,g=.03,pans=None,kind=0):
    """one Geiger-like tick per decay"""
    for k,z in enumerate(ts):
        d=.05;x=tt(d);f=r.choice([1900,2300,2750]);v=np.sin(2*np.pi*f*x)*np.exp(-x*170)+.6*r.standard_normal(len(x))*np.exp(-x*420);add(fx,z,v*np.clip(x/.0004,0,1),g*r.uniform(.6,1.1),0 if pans is None else pans[k],.25)
def chime(t,g=.05,f=1318.5,pan=0):
    x=tt(2.6);v=sum(a*np.sin(2*np.pi*f*h*x)*np.exp(-x*dd) for h,a,dd in((1,1,2.2),(2.76,.45,4.5),(5.4,.2,8)));add(fx,t,v*np.clip(x/.002,0,1),g,pan,.6)
T0_=5700.;LN=np.log(2)

def P(t,d,n,g=.045,b=1200,a=2.,r_=2.6):pad(t,d,n,g,b,a,r_)
def ting(t,g=.05,f=2350,pan=0):
    x=tt(1.6);v=sum(a*np.sin(2*np.pi*f*h*x)*np.exp(-x*dd) for h,a,dd in((1,1,5),(1.51,.5,7),(2.74,.3,11)));add(fx,t,v*np.clip(x/.0015,0,1),g,pan,.5)
z=lambda i,j=0,e=0:q(i,j,e)
# hall of cups
sub(0,20,33,.05,2,3);P(0,8,[57,60,64,69],.040,1300,1.6);P(6.4,8,[53,57,60,65,69],.046,1700,2.);P(13.8,7,[50,57,62,65,69],.044,1500,2.)
for m,p in((1,0),(2,.4),(3,-.6)):ting(z('a1',m)+.28,.055,[2350,2093,2637][m-1],p)
for i in range(46):ting(z('a2')+.35+2.4*i/46,.010,r.choice([1760,2093,2349,2637,3136]),r.uniform(-.8,.8))
ting(z('a3')+.1,.03,1568);wind(.2,14,.006,(200,900),2,3)
# sky
a=z('b1');sub(a,9,26,.10);P(a-.2,5,[45,52,57,62],.045,900);P(z('b1',1,1)-.2,6,[41,53,57,60,65,69,72],.066,2100,1.1);boom(z('b1',1,1)+.3,.34,80,30);bells(z('b1',1,1)+.5,z('b2')+1.,.4,[77,81,84,88,84,81],.018,1.3);wind(a,24,.008,(150,700),2,3)
P(z('b2')+.4,9,[50,57,62,66,69],.046,1300,3.);P(z('b3')-.2,8,[43,55,59,62,67],.042,1300);P(z('b3',3)-.6,6,[41,53,57,60,64],.042,1300);bell(z('b3',1)+.3,81,.035);bell(z('b3',3),81,.045);whoosh(z('b3',2)-.1,2.2,200,900,.05,.5,-.6,.6)
# milk, map
P(z('c1')-.1,7,[45,52,57,60,64],.038,1200);P(z('c2',1),8,[43,55,58,62],.040,1000);sub(z('c1'),22,33,.045)
a=z('c3');P(a-.2,9,[38,50,57,62],.044,900);riser(z('c3',0)+1.6,z('c3',2,1)-z('c3')-1.8,45,57,.030);bell(z('c3',2,1)-.2,69,.05)
a=z('c4');whoosh(a-.1,3.9,900,120,.10,.35);boom(z('c4',1)+.6,.42,75,28);sub(a+1,14,26,.10);P(a+.4,8,[38,45,53,57],.05,800);P(z('c5')-.2,8,[37,49,56,61],.042,700)
# thumbs
a=z('d1');P(a-.2,9,[45,52,57,60,64],.038,1300);P(z('d2')-.2,6,[41,53,57,60,65],.045,1600);riser(z('d2')+.1,3.2,57,69,.022)
for i in range(60):ting(z('d2')+.3+3.0*(i/60)**.7,.008,r.choice([1760,2093,2349,2637,3136,3520]),r.uniform(-.9,.9))
P(z('d3')-.2,3.6,[44,56,59,62,65],.05,1700,.6,1.6);boom(z('d3',1)+.05,.25,85,34);P(z('d3',1),4.,[45,57,60,64,69],.05,1500,.7,2.)
# rewind
a=z('e1');P(a-.1,6,[38,50,53,57],.042,900);whoosh(z('e1',1)+.2,3.,700,160,.07,.6);sub(a,20,26,.07)
for i in range(44):
    u=i/44;t_=z('e2',1)+.2+(z('e2',2)+.8-z('e2',1)-.2)*u;x=tt(.05);add(fx,t_,np.sin(2*np.pi*1500*x)*np.exp(-x*120),.035,.5*(-1)**i,.2)
boom(z('e2',2)+.85,.35,70,27);P(z('e2',2)+.4,8,[37,49,53,56],.045,800);P(z('e3',1)-.4,5,[38,50,56,59],.045,900)
# a way out, the patch, the stretch
a=z('f1');P(a-.3,8,[43,55,59,62,67],.044,1400,1.5);P(z('f1',1)-.3,6,[46,53,58,62,65],.044,1300);wind(a,9,.012,(120,600),1,2);sub(a,24,31,.05)
P(z('f2')-.1,8,[45,57,60,64],.040,1300);P(z('f2',2)-.4,5,[41,53,57,60,65,69],.052,1800,1.);bells(z('f2',1)+.1,z('f3'),.36,[76,79,84,79],.012,.7)
D=[z('f3')+1.4,z('f3',1)+.6,z('f3',2)+.35]
for i,t_ in enumerate(D):boom(t_-.1,.36+.08*i,90+10*i,33+2*i,2.);bell(t_-.05,60+12*0+5*i,.05,0,1.4)
s0=z('f3',2)+.85;e0=z('f3',3,1)+1.6
import math
n=lambda t:87*(lambda u:u**2.2*(1-u)+u*(u*u*(3-2*u)))(min(max((t-s0)/(e0-s0),0),1))
k_=1;t_=s0
while t_<e0:
    t_+=1/240
    if n(t_)>=k_:
        k_=int(n(t_))+1;x=tt(.35);f=110*2**(k_/87*4);add(fx,t_,np.sin(2*np.pi*f*x)*np.exp(-x*14),.07,.4*math.sin(k_),.4)
riser(s0,e0-s0,38,74,.075);whoosh(s0,e0-s0+.8,150,5000,.17,.9);boom(e0,.8,95,29,3.6);P(e0-.05,7,[41,53,57,60,65,69,72],.07,2400,.15,2.5);sub(e0,6,29,.11,.1)
P(z('f4',1)+.6,6,[43,55,58,62,65],.044,1200);P(z('f5')-.1,5,[45,52,57,60],.036,1100);P(z('f5',2)-.1,7,[41,53,57,60,64],.044,1500);whoosh(z('f5',2)-.1,5.,150,700,.05,.6)
# orange, strangers, met
a=z('g1');P(a-.2,5,[46,53,58,62,65,69],.056,2000,1.);P(z('g1',1)-.2,6,[41,53,57,60,64],.046,1500);bell(z('g1',1)+3.6,81,.04);bell(z('g1',1)+3.8,77,.04)
P(z('g2')-.2,8,[38,50,57,62],.044,1000);whoosh(z('g2'),5.,250,1000,.06,.5);sub(z('g2'),8,26,.07);P(z('g3')-.2,6,[43,55,59,62,67],.050,1600,.8);riser(z('g3',1),1.6,55,67,.03);bell(z('g3',1,1)-.3,79,.07,0,2.);bell(z('g3',1,1)-.15,83,.05,0,2.)
# clue
a=z('h1');P(a-.1,6,[45,52,57,60,64],.040,1300);bells(z('h2')+.6,z('h3')-.2,.27,[69,72,76,79,84,79,76],.011,.6);P(z('h2',1)-.2,8,[41,53,57,60,64],.044,1500);P(z('h3')-.2,5,[43,55,59,62],.040,1300);sub(a,20,33,.05)
riser(z('h3')+1.5,z('h4',0,1)-z('h3')-1.6,50,69,.05);b=z('h4',0,1);boom(b-.05,.55,85,29);P(b-.15,5,[41,53,57,60,65,69,72],.074,2500,.3,2.);bells(b,b+2.4,.24,[77,81,84,89,86,84],.018,1.1)
# not proof
a=z('i1');sub(a,16,26,.08);P(a-.1,7,[38,50,53,57,60],.040,900);wind(a,16,.016,(150,900),1.5,2.);P(z('i1',2)+2,8,[46,53,58,62],.038,1000);P(z('i1',4)-.4,5,[43,55,58,62,65],.038,1100);P(z('i2')-.2,4,[45,57,60,64],.044,1400)
a=z('j1');P(a-.2,5,[41,53,57,60,65],.048,1600,1.);P(z('j2')-.2,5,[43,55,59,62,67],.052,1900,1.);b=z('j2',0,1);P(b-.5,T-b+.4,[41,53,57,60,65,69,72],.062,1900,.8,1.8);sub(a,T-a,29,.07,2,2);bell(b+.1,84,.06,0,2.4);boom(b,.3,70,29)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
mix=bed+v[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
