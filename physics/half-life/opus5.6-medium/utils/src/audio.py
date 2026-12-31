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
import film_times as FT
Z=q('b1')
# cave
sub(0,20,26,.11,3);pad(0,9,[38,45,50,53],.045,600,3.);pad(8.3,7,[38,46,53,57],.042,800,2);pad(14,6,[41,48,53,57,60],.045,1100,1.5)
n=r.standard_normal((int(19*SR),2));cr=flt(n,[250,1400],'band',1)*(.4+.6*np.abs(flt(r.standard_normal((len(n),1)),7))*9).clip(0,2)*env(19,1,1.5)[:,None];add(fx,0,cr,.012,rv=.2)
for z in np.sort(r.uniform(.3,18,60)):
    x=tt(.03);add(fx,z,r.standard_normal(len(x))*np.exp(-x*300),r.uniform(.01,.05),r.uniform(-.6,.6),.2)
x=tt(1.3);sc=flt(r.standard_normal(len(x)),[1800,6000],'band')*(.5+.5*np.sin(2*np.pi*7*x))*env(1.3,.2,.4);add(fx,6.6,sc,.03,.2,.3)
clicks(FT.open_,.02,r.uniform(-.6,.6,len(FT.open_)))
a=q('a3',1,1)+.62;boom(a+.1,.5,90,34);pad(a-.1,6,[41,53,57,60,65,69],.065,2200,1.);bells(a+.3,a+3.6,.42,[77,81,84,88,84,81],.02,1.3);clicks(FT.title,.018,r.uniform(-.7,.7,len(FT.title)))
# one atom
pad(Z+.6,8,[50,57,62],.032,900,2);sub(Z,30,38,.045);clicks([q('b1',1)+2.95],.16);chime(q('b1',1)+2.95,.05,1174.7)
pad(q('b2')-.2,10,[46,53,58,62],.034,900);pad(q('b3')-.2,6,[43,55,58,62],.036,1000);pad(q('b3',2)-.3,7,[41,53,57,60,64],.042,1300);pad(q('b4')-.2,8.5,[45,52,57,60],.036,1100)
wind(q('b3')+.2,5.,.012,(300,1500),.8,1.);bells(q('b3',3)+.1,q('b3',3)+2.6,.22,[81,84,88,93],.010,.6)
for i in range(26):bell(q('b4',1)+.3+.2*i,int(r.choice([72,74,77,79,81,84])),.014,r.uniform(-.7,.7),.35,fx)
# crowd
a=q('c1');pad(a,7.5,[38,50,57,62],.04,1100);pad(a+6.6,6.5,[46,53,58,62,65],.045,1500,1.);pad(q('c2',1)-1,7,[43,55,58,62],.04,1200);pad(q('c3')-.3,7,[41,53,57,60,64],.045,1500);pad(q('c3',3)-.4,6,[48,55,60,64],.04,1200);sub(a,28,38,.05)
clicks(FT.crowd,.028,r.uniform(-.8,.3,len(FT.crowd)))
a=q('c4',2)-.3;pad(a,8,[45,52,57,60,64],.036,1200)
for t0 in(q('c4',2)+.3,q('c4',5)+.25):
    for i in range(8):
        if t0>q('c4',4) and FT.C1[i]=='T':continue
        for f,dd,g in((2793,9,.012),(4470,13,.008)):x=tt(.5);add(fx,t0+.04*i,np.sin(2*np.pi*f*(1+.01*i)*x)*np.exp(-x*dd)*np.clip(x/.001,0,1),g,-.7+.2*i,.4);add(fx,t0+.04*i+1.25,np.sin(2*np.pi*f*.8*x)*np.exp(-x*dd*1.6)*np.clip(x/.001,0,1),g*1.2,-.7+.2*i,.4)
clicks(FT.coin,.07);pad(q('c5')-.3,6,[41,53,57,60,65,69],.052,2000,1.);bell(q('c5')+.4,81,.04);bell(q('c5')+.95,77,.04);bell(q('c5')+1.5,74,.04)
# runs
a=q('d1');sub(a,29,38,.05);pad(a-.2,8,[50,57,62],.034,1000);pad(q('d2')-.3,4,[46,53,58,62],.038,1300,1.);pad(q('d2',1)-.3,4.6,[48,55,60,64,67],.045,1700,1.);clicks(FT.run10,.07);clicks(FT.run100,.03,r.uniform(-.7,.7,len(FT.run100)));wind(FT.r3[0],FT.r3[1]-FT.r3[0]+.8,.022,(1500,7000),.05,1.2)
a=q('d3');pad(a-.2,6.5,[43,55,58,62,65],.042,1300);riser(a+1.2,4.6,50,62,.03);pad(q('d4')-.3,6,[45,52,57,61,64],.045,1700);pad(q('d4',1)-.4,5.6,[41,53,57,60,65,69],.058,2300,.6);boom(q('d4',1)-.4,.3,85,32)
# tree
a=q('e1');pad(a-.3,9,[41,53,60,64,69],.048,1900);sub(a,24,29,.06);bells(a+2.2,q('e1',2)+.4,.36,[77,81,84,89,86,84],.012,1.);wind(a,8,.012,(300,2500),2,2);pad(q('e1',2)-.1,7,[38,50,53,57],.044,900,1.5);pad(q('e2',2)-.6,5.5,[46,53,57,62],.042,900);wind(q('e1',2)+.4,8,.016,(150,900),1.5,3);clicks(FT.tree,.014,r.uniform(-.5,.5,len(FT.tree)))
a=q('e2',4);pad(a-.2,6,[43,55,58,62],.040,1100);wind(a-.1,5.2,.02,(120,700),.4,.8)
for z in np.sort(r.uniform(a,a+4.6,40)):x=tt(.03);add(fx,z,r.standard_normal(len(x))*np.exp(-x*300),r.uniform(.01,.035),.6,.2)
a=q('e3');pad(a-.2,7.5,[50,57,62,65],.038,1300);pad(a+7,6.5,[46,53,58,62,65],.044,1600);sub(a,22,38,.045)
for i in range(6):bell(a+5.05+.75*i,[74,77,79,81,84,86][i],.045,-.5+.2*i,1.)
pad(q('e4')-.2,8.6,[43,55,59,62,67],.042,1300);bells(q('e4')+.8,q('e4')+6.6,.3,[62,67,69,71],.008,.4)
a=q('e5');pad(a-.3,5,[38,50,57,60],.044,900);pad(a+4.3,6,[41,53,57,60,64],.048,1500);sub(a,11,26,.09);clicks(FT.cave,.045,r.uniform(-.5,.5,len(FT.cave)));chime(q('e5',3)+.6,.045,880)
# uranium
a=q('f1');pad(a-.1,8,[45,52,57,60],.036,1000);sub(a,20,33,.05);clicks(FT.uran,.055,r.uniform(-.3,.3,len(FT.uran)));pad(q('f2')-.3,8,[43,55,58,62],.036,1000);pad(q('f2',1)+4.,9,[46,53,58,62,65],.044,1500);bell(q('f2',2)+2.1,82,.05,0,1.5)
a=q('f3');sub(a-.2,9.5,26,.11);pad(a-.2,9.5,[41,53,57,60,65,69],.055,1900,1.5);boom(a-.1,.4,80,30)
# close
a=q('g1');pad(a-.3,5,[50,57,62],.034,1000);pad(q('g1',1)-.3,6,[46,53,58,62,65,69],.058,2200,1.4);pad(q('g2')-.3,6,[48,55,60,64,67],.05,2000,1.);pad(q('g2',1,1)-.6,T-q('g2',1,1)+.5,[41,53,57,60,65],.045,1200,1.5,3);sub(q('g1',1),T-q('g1',1),29,.08,2,3)
clicks(FT.end_,.012,r.uniform(-.9,.9,len(FT.end_)));clicks([FT.last],.2);chime(FT.last,.075,1174.7)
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
