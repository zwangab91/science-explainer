import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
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

def lap(t,d,g):   # lake water on posts, crickets
    wind(t,d,g,(180,900),1.2,1.5)
    for z in np.arange(t+.4,t+d-.8,.62):
        if r.random()<.75:
            x=tt(.16);f=r.choice([4300,4550]);v=np.sin(2*np.pi*f*x)*(np.sin(2*np.pi*29*x)>0)*np.hanning(len(x));add(fx,z+r.uniform(0,.15),v,g*.22,r.uniform(-.8,.8),.3)
E1=q('a2',2)
sub(0,E1+4,33,.09,3);lap(0,q('a2',2)+.2,.05);pad(0,7,[45,52,57,60],.045,700,3);pad(5.8,5.5,[41,53,57,60,64],.05,1100);bells(6.5,10.3,.44,[76,79,83,84,88,83],.016,1.3)
a=q('a2',2)-.1;pad(a,5.6,[38,50,57,60,65,69],.055,1800,1.2);bells(a,a+5,.21,[81,84,88,91,93,88],.013,.7)
a=q('a2',3)-.2;riser(a,3.3,45,69,.09);pad(a,3.6,[43,55,59,62,67],.055,2200,1.,.8);whoosh(a+.6,2.9,300,5000,.16,.95)
a=q('a3')-.25;boom(a+.15,.6,92,33);pad(a,7.2,[45,52,57,60,64,69,72],.065,2300,.8,2.6);bells(a+.4,a+4.6,.35,[81,84,88,93,88,84],.02,1.4);sub(a,7,33,.10)
# forest: birds and leaves
a=q('b1')-.6;wind(a,13.,.03,(500,4200),1.,1.5);pad(a,8,[41,53,57,60,65],.042,1500);pad(q('b2',1)-.4,6.5,[43,55,58,62,67],.045,1300);sub(a,13,29,.06)
for z in np.sort(r.uniform(a+.4,q('b2',1),13)):
    f0=r.uniform(2600,4200);p=r.uniform(-.8,.8)
    for k in range(r.integers(2,5)):x=tt(.09);add(fx,z+k*.13,np.sin(2*np.pi*np.cumsum(f0*(1+.18*np.sin(2*np.pi*x/.09+k)))/SR)*np.hanning(len(x)),.018,p,.6)
a=q('b3')-.1;pad(a,6.2,[45,52,57,60,64,69],.055,2200,1.2,1.);riser(a+.3,5.2,48,72,.06);bells(a+.3,a+5.3,.19,[81,84,88,91,93,96],.013,.7);sub(a,6,33,.09)
# window
a=q('c1')-.3;lap(a,10.5,.02);pad(a,7,[50,57,60,64],.036,1000);pad(q('c1',3)-.3,5,[48,55,60,64],.036,1000);sub(a,29,38,.05);whoosh(q('c1',3),2.2,900,300,.05,.5)
bell(q('c1',2)+.15,76,.05);a=q('c2')-.2;pad(a,6.8,[46,53,58,62,65],.042,1400);bell(a+.25,76,.045,-.3)
for i in range(4):bell(q('c2',1)+.15+.16*i,[72,76,79,84][i],.04,.1+.15*i)
a=q('c2',2)-.2;pad(a,5,[45,52,57,60,64],.044,1500);bell(a+1.1,81,.05);bell(q('c2',3)+.1,84,.05);bell(q('c2',3)+.12,76,.05)
a=q('c3');pad(a-.2,4.8,[41,53,57,60,65],.046,1600);pad(q('c3',1)-.3,4.6,[43,55,59,62,67,71],.055,2300,1.,.8);riser(a+.8,6.,48,67,.055)
for i in range(18):bell(a+.3+i*.36,60+[0,4,7,12,16,19,24][i%7],.02+.0008*i,np.sin(i),.8)
# filling the sky
a=q('d1')-.4;lap(a,8.,.045);pad(a,7.6,[45,52,57,60],.042,900,2);sub(a,27,33,.09,2,1);pad(q('d2')-.9,5,[48,55,60,64,67],.05,1500);bells(q('d2')-.5,q('d2')+3.4,.31,[84,88,91,95,91,88],.013,1.1)
pad(q('d3')-.8,5.4,[41,53,57,60,64,69],.056,2200);pad(q('d4')-.6,4.6,[43,55,59,62,67,71],.06,2600);pad(q('d4',1)+2.6,7.4,[45,57,60,64,69,72,76],.066,3200,1.5,.5);riser(q('d4')-.2,q('d4',3,1)-q('d4')+.4,36,72,.14);wind(q('d4',1),q('d4',3,1)-q('d4',1)+.6,.10,(90,1400),5.,.25)
wind(q('d4',2)-.2,3.1,.10,(1500,8000),1.,.3)
# not our sky
a=q('e1')-.3;boom(a-.05,.35,70,30);lap(a,4.2,.045);pad(a+.2,4.6,[45,52,57],.03,700,1.5)
a=q('e2')-.2;pad(a,8,[38,50,53,57,60],.042,900);pad(q('e2',2)-.2,8.8,[41,53,56,60,65],.046,1300);sub(a,15.4,26,.10);wind(a,15.,.035,(70,500),2,2);riser(q('e2',3)+1.,4.,45,65,.055);pad(q('e2',3,1)-1.2,3.,[41,53,57,60,65,69],.05,2400,.8,1.2)
# Poe
a=q('f1')-.3
for z in np.sort(r.uniform(a,a+10.4,40)):x=tt(.03);add(fx,z,r.standard_normal(len(x))*np.exp(-x*300),r.uniform(.006,.022),r.uniform(.2,.6),.2)
for i,(tz,n) in enumerate(((0,57),(.6,64),(1.2,69),(1.8,72),(3,53),(3.6,60),(4.2,65),(4.8,69),(6,55),(6.6,62),(7.2,67),(7.8,71),(9.,57),(9.6,64))):pluck(a+.2+tz,hz(n),.055,2.6,-.2+.05*i,mus)
pad(a,11,[45,57,60,64],.028,800)
# bubble
a=q('f2')-.3;pad(a,6,[45,52,57],.034,800,2);t1=q('f2',2)+.9;t2=q('f3')-.3;boom(t1-.05,.4,85,34);pad(t1-.2,7,[41,53,57,60,64],.05,1700);bells(t1,t2+.3,.17,[76,79,81,84,88,91,93],.014,.8);riser(t1,t2-t1,45,64,.05);bell(t2,76,.06,0,2);bell(t2+.02,69,.05,0,2)
pad(q('f3')-.2,7.6,[43,55,59,62,67],.046,1500);sub(a,26,33,.07)
a=q('f4')+.2;b=q('f4',1,1)-.9;whoosh(a,b-a,1600,130,.17,.9);pad(a,6.4,[38,50,57,60,65],.05,1200);boom(b,.45,75,28,3.4);pad(b-.3,3,[45,57,64,69],.05,2400,.6,1.6)
a=q('f4',2);b=q('f4',2,1)-1.;bell(a+.4,72,.05);pad(a-.3,7,[41,53,57,60],.042,1100);whoosh(a+1.7,b-a-1.5,1900,120,.17,.93);boom(b,.4,70,28,3.);pad(b-.6,3,[43,55,62,67],.042,1600,.7,1.6);sub(a,8,29,.08)
a=q('f5')-.2;lap(a,3.,.025);pad(a,7.6,[45,52,57,60,64],.045,900,1.5,2.)
for i in range(12):bell(a+.6+i*.42,[93,91,88,84,83,81,79,76,72,71,69,64][i],.026*(1-.045*i),np.sin(i*2.),1.3)
# looking back
a=q('g1')-.3;pad(a,5,[45,52,57],.035,800);sub(a,17,33,.09);pad(q('g1',2)-.4,5.4,[41,53,57,60,65],.05,1500);whoosh(q('g1',1),5.8,200,900,.08,.6);bells(q('g1',2),q('g1',4),.33,[76,81,84,88,84,81],.012,1.2);pad(q('g1',4)-.3,3.4,[38,50,57],.035,700,1.,1.4)
for i in range(5):bell(q('g1',4)+.3*i,[93,96,100,98,103][i],.018,np.sin(i*2.4),1.6)
a=q('g1',5);riser(a,3.2,36,57,.09);wind(a,6.4,.06,(60,420),2.5,1.);pad(a+.8,6.2,[41,53,57,60,65,69,72],.066,2200,2.2,1.5);sub(a+.6,14,29,.12)
a=q('g2')-.2;pad(a,6.6,[43,55,59,62,67,71],.055,1900,1.);a=q('g3')-.2
# the wave sinks out of hearing as it stretches
b0=q('g3')+1.6;b1=q('g3',1)+2.6;d=b1-b0+1.2;x=tt(d);u=np.clip(x/(b1-b0),0,1);u=u*u*(3-2*u);f=760*28**(-u);v=np.sin(2*np.pi*np.cumsum(f)/SR)+.3*np.sin(4*np.pi*np.cumsum(f)/SR);add(fx,b0,v*np.clip(x/.5,0,1)*np.clip((d-x)/1.,0,1),.06,0,.4)
pad(a,6,[41,53,57,60],.042,1300);pad(q('g3',1)-.3,6.4,[38,50,53,57,60],.042,900)
a=q('g4')-.2;pad(a,6.4,[43,50,55,59,62,66,71],.058,2400,1.2);bells(a+1,a+5,.4,[79,83,86,90,86,83],.015,1.4);sub(a,5,31,.09)
# close
a=q('h1')-.3;lap(a,T-a-1.5,.04);pad(a,6,[45,52,57,60],.042,1000);pad(q('h1',2)-.3,4.4,[41,53,57,60,64],.046,1300);pad(q('h1',3)-.3,4.6,[43,55,59,62],.046,1300);pad(q('h2')-.3,5.,[48,55,60,64,67],.05,1700);pad(q('h2',1)-.3,5.4,[41,53,57,60,65,69],.056,2000);pad(q('h2',1,1)-.3,T-q('h2',1,1)+.2,[45,52,57,60,64,69],.055,1800,1.,2.8);sub(a,T-a,33,.08,2,3);bells(q('h2')+.4,T-2.6,.52,[76,81,84,88,91,88,84],.014,1.7)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read(_ROOT+'/vo/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
mix=bed+v[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write(_ROOT+'/vo/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
