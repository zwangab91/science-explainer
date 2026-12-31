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

def chime(t,g=.05,f=1318.5,pan=0):
    x=tt(2.6);v=sum(a*np.sin(2*np.pi*f*h*x)*np.exp(-x*dd) for h,a,dd in((1,1,2.2),(2.76,.45,4.5),(5.4,.2,8)));add(fx,t,v*np.clip(x/.002,0,1),g,pan,.6)

def tick(t,g=.03,pan=0,f=2100):
    x=tt(.05);v=np.sin(2*np.pi*f*x)*np.exp(-x*170)+.5*r.standard_normal(len(x))*np.exp(-x*420);add(fx,t,v*np.clip(x/.0004,0,1),g,pan,.25)
# --- meadow at dusk: breeze, crickets, two throws
wind(0,13,.020,(200,1500),.8,4)
x=tt(11.5)
for f,rt,pn in((4300,.62,-.6),(4650,.71,.5),(3950,.83,.1)):
    ch=np.sin(2*np.pi*f*x)*np.clip(np.sin(2*np.pi*27*x),0,1)*np.clip(np.sin(2*np.pi*x/rt*.5+pn*9)*4-1.5,0,1)*env(11.5,1.,4.);add(fx,0,ch,.006,pn,.3)
whoosh(1.15,.9,500,1500,.13,.35);x=tt(.25);add(fx,6.0,np.sin(2*np.pi*85*x)*np.exp(-x*28)+.3*flt(r.standard_normal(len(x)),1500)*np.exp(-x*40),.28,0,.15)
whoosh(6.35,.9,500,1500,.13,.35)
pad(0,7.5,[50,57,62],.022,700,3.);pad(8.0,6.5,[46,53,58,62,65],.032,1000,2.5);sub(9.8,8,38,.08,3,2)
riser(10.4,4.9,38,62,.05);whoosh(10.8,4.6,200,2600,.11,.93);pad(12.4,5.2,[45,52,57,61,64],.045,1700,2.6,1.)
a=q('a3',0,1)+.2;boom(a,.55,90,32);pad(a-.1,6.2,[38,50,57,62,66,69],.062,2300,.8);bells(a+.2,a+3.6,.42,[74,78,81,86,85,81],.02,1.4);sub(a,8,26,.08,.5,3)
# --- stretching space, supernova
z=q('b1');pad(z-.4,6,[43,55,59,62],.034,1000);pad(z+5,6.5,[45,52,57,61],.036,1000)
z=q('b2');sub(z,20,33,.05);pad(z-.4,7,[47,54,59,62],.034,900);tb=q('b2',1)+.9;boom(tb,.32,80,30,3.5);chime(tb+.05,.05,1174.7);chime(tb+.3,.025,1760,.3);wind(tb,5,.012,(400,3000),.3,4)
pad(z+6,5.5,[43,50,55,59,62],.04,1400);z=q('b3');pad(z-.3,5,[40,52,55,59],.034,900);pad(q('b3',2)-.5,3.6,[45,52,57,61,64],.045,1700,1.);riser(q('b3',2)-.3,2.4,50,57,.03)
z=q('b4');pad(z-.3,6,[38,50,57,62,66],.05,1700,1.2);bell(q('b4',1)-.1,81,.04,0,1.6);bell(q('b4',1)+.25,86,.03,.3,1.6)
# --- box
z=q('c1');sub(z,27,38,.045);pad(z-.2,7.6,[50,57,62,64],.03,1100)
for i in range(14):bell(q('c1',2)-.2+.09*i,int(r.choice([74,78,81,86])),.012,-.5+.07*i,.35,fx)
pad(q('c1',3)-.2,6,[45,57,61,64,69],.038,1500,1.);whoosh(q('c1',3)+.1,2.2,250,1100,.05,.6)
z=q('c2');pad(z-.2,7.4,[43,55,59,62],.036,1100);wind(z+.2,q('c2',1,1)-z-.2,.016,(200,1300),1.2,1.2);z=q('c3');pad(z-.2,7,[47,54,59,62],.036,1200);pad(z+6,7.5,[45,52,57,61,64],.044,1700)
# --- Earth, sand, seventy
z=q('d1');pad(z-.3,8,[38,50,57,62,66],.044,1600);sub(z,16,26,.06);whoosh(q('d1',1)-.4,1.8,300,700,.05,.5,0,-.3);whoosh(q('d1',1)+3.2,1.8,1600,300,.08,.6,.4,.3)
for i in range(5):
    x=tt(.4);add(fx,q('d1',1)+4.85+.13*i,sum(np.sin(2*np.pi*f*(1+.05*i)*x)*np.exp(-x*d_) for f,d_ in((3100,22),(5200,40))),.022,-.5+.25*i,.35)
z=q('d2');pad(z-.4,8.5,[43,55,59,62,66],.042,1500);bells(z+.8,z+5.6,.4,[79,83,86,90],.010,.8)
# --- tug of war
z=q('e1');sub(z,17,33,.06);pad(z-.3,10,[47,54,59,62],.036,900);z=q('e2');pad(z-.4,4.2,[43,50,55,59],.036,1000);boom(z+2.7,.22,75,34,2.);pad(z+2.4,5.5,[45,52,57,61,64,69],.05,1900,1.)
# --- the map
z=q('f1');sub(z,38,38,.05);pad(z-.2,9.8,[50,57,62,64,69],.036,1500)
for z_ in np.sort(r.uniform(z,q('f3')+12,170)):tick(z_,r.uniform(.003,.011),r.uniform(-.9,.9),r.choice([2600,3400,4200]))
z=q('f2');pad(z-.4,8,[43,55,59,62],.034,1100);pad(z+7,8.5,[47,54,59,62,66],.036,1300);chime(q('f2',1),.03,1318.5);z=q('f3')
pad(z-.3,8,[45,52,57,61],.034,1200);pad(z+7.3,8.2,[43,50,55,59,62],.038,1300)
for i in range(7):bell(z+2.4+.55*i,[69,71,74,76,78,81,83][i],.024,-.6+.2*i,1.1)
# --- the hint
z=q('g1');sub(z,20,35,.06);pad(z-.2,7,[47,54,59,62],.034,900);z=q('g2');pad(z-.3,7.2,[43,50,55,58],.036,900);pad(z+6.4,8.2,[42,54,57,61],.036,1000,1.5)
# --- luck
z=q('h1');pad(z-.2,7.4,[40,52,55,59],.034,900);sub(z,31,28,.06)
for n_,z_ in enumerate((q('h2')+3.0,q('h2',1)+3.6,q('h3')+2.7,q('h4')+2.5)):bell(z_,(81,76,74,69)[n_],.045,0,1.6);bell(z_+.02,(69,64,62,57)[n_],.03,0,1.6)
for a_,b_ in((q('h2',1)+1.6,q('h2',1)+3.6),(q('h3')+1.,q('h3')+2.7),(q('h4')+.3,q('h4')+2.5)):
    for z_ in np.sort(r.uniform(a_,b_,34)):tick(z_,r.uniform(.008,.022),r.uniform(-.8,.8),r.choice([1900,2300,2750]))
z=q('h2');pad(z-.3,6.5,[45,52,57,60],.034,1000);pad(z+5.6,6,[43,55,58,62],.034,1000);pad(q('h3')-.4,6,[41,53,57,60],.034,1000);pad(q('h4')-.4,8.4,[40,52,55,59,62],.038,1200)
# --- two futures
z=q('i1');sub(z,41,26,.07,3,4);pad(z-.4,11.8,[38,50,57,62,66,69],.046,1700,1.8)
z=q('i2');pad(z-.4,8,[47,54,59,62],.036,900);pad(z+6.6,9.6,[43,50,55,58],.032,650,2.);wind(z,16,.012,(120,600),4,3)
for i,d_ in enumerate((1.2,2.3,3.2,4.0,4.7,5.3,6.2,7.4)):bell(z+d_,[86,83,81,78,74,71,69,62][i],.028-.0022*i,-.75+.08*i,1.3)
z=q('i3');pad(z-.4,7,[45,52,57,61,64],.044,1500);bells(z+.4,z+5.6,.6,[76,81,85,88],.012,1.2)
z=q('i4');e_=q('i4',0,1)+.45;pad(z-.3,e_-z+.6,[38,45,50,53,57],.05,1300,2.5,.3);riser(z+1.,e_-z-1.,38,74,.085);whoosh(z+1.4,e_-z-1.3,150,3500,.20,.97);boom(e_-.02,.7,95,28,3.6)
# --- in one breath, ending
z=q('j1');pad(z-.1,9.4,[43,55,59,62,66],.040,1300,1.2);z=q('j2');pad(z-.5,8.6,[45,52,57,61,64],.040,1400);wind(z-.4,17,.013,(200,1500),2,5)
z=q('j3');sub(z-1,T-z+1,26,.08,2,3);pad(z-.4,T-z+.4,[38,50,57,62,66,69],.052,1700,1.6,3.5);bells(q('j3',0,1)-.6,T-2.2,.55,[74,78,81,86],.016,1.6)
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
