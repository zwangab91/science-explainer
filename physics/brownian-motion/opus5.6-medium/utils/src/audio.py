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
def clink(t,g=.05,pan=0.,k=1.):
    d=.5;x=tt(d);b=r.uniform(.94,1.07)*k;v=sum(a*np.sin(2*np.pi*f*b*x+r.uniform(0,6))*np.exp(-x*dd) for f,a,dd in((3150,.6,16),(5230,1,13),(7420,.7,19),(9980,.45,26),(12350,.25,34)));v+=np.sin(2*np.pi*210*x)*np.exp(-x*60)*1.2;add(fx,t,v*np.clip(x/.0006,0,1),g,pan,.35)
def land(t,g=.05,pan=0.):
    clink(t,g,pan)
    s=0.
    for k in range(1,7): s=k*np.pi/22;clink(t+s,g*np.exp(-s*7)*.7,pan,1.02)
def tick(t,g,pan=0,f=2600):
    x=tt(.06);b=r.uniform(.8,1.3);add(fx,t,(np.sin(2*np.pi*f*b*x)*np.exp(-x*110)+.4*r.standard_normal(len(x))*np.exp(-x*260)),g,pan,.35)
def ticks(a,b,rate,g,f=2600):   # Poisson patter
    t=a
    while t<b-.1:
        t+=r.exponential(1/rate);u=(t-a)/(b-a);tick(t,g*r.uniform(.4,1)*min(1,(t-a)/.8+.1,(b-t)/.8+.1),r.uniform(-.8,.8),f)
def knock(t,g=.1,f=90):
    x=tt(.35);add(fx,t,np.sin(2*np.pi*f*x*(1-.25*x))*np.exp(-x*14)*np.clip(x/.004,0,1),g,r.uniform(-.4,.4),.3)
def paper(t,g=.05): 
    x=tt(.22);add(fx,t,flt(r.standard_normal(len(x)),[1800,7000],'band')*np.exp(-((x-.08)/.05)**2),g,.1,.2)
# opening: A minor, sparse and curious
sub(0,23,33,.08,3);pad(0,10,[45,52,57,60,64],.045,900,3.);pad(9,7.5,[41,53,57,60,64],.045,1000);pad(q('a2')-.3,9,[43,50,55,59,62,67],.05,1700,1.5)
add(fx,.7,np.sin(2*np.pi*np.cumsum(520+900*np.exp(-tt(.5)*16))/SR)*np.exp(-tt(.5)*9),.05,rv=.8)
for i in range(46): bell(3.6+i*.41+r.uniform(-.12,.12),r.choice([69,72,76,79,81,84,88]),.011,r.uniform(-.7,.7),.6)
boom(q('a2',1)+.3,.30,85,32)
# London: warm
a=q('b1');pad(a-.2,8,[48,55,60,64,67],.04,1200);pad(a+7.5,8,[45,52,57,60,64],.042,1300);sub(a,31,33,.05);wind(a-.2,7,.012,(200,1200),2,2)
z=q('b1',3);riser(z-.2,.9,57,69,.025);whoosh(z+.1,1.5,2600,500,.10,.12);ticks(z+.4,q('b2')-.3,16,.018,3000)
a=q('b2');pad(a-.2,8.6,[41,53,57,60,64],.042,1200)
for k in(1,2,3): knock(q('b2',k)-.05,.09,150);clink(q('b2',k)-.02,.02,(k-2)*.5)
pad(q('b3')-.2,7.5,[43,50,55,59,62],.045,1300);boom(q('b3',2)+.2,.22,80,34)
# the dive
a=q('c1');riser(a+.4,q('c1',4)-a-.6,45,64,.05);x=tt(q('c1',4)-a+.6);add(fx,a,np.sin(2*np.pi*np.cumsum(40+130*(x/x[-1])**2)/SR)*env(len(x)/SR,1.5,.6)[:len(x)],.10,rv=.4)
for k in(2,3): whoosh(q('c1',k)-.4,1.6,300,3000,.09,.6)
z=q('c1',4);boom(z+.1,.45,100,30);sub(z,q('d1')-z+2,29,.09,1,2);pad(z-.2,9.5,[41,48,56,60,63],.05,1100,1.);pad(z+9,9,[44,51,56,60,63],.045,1000);pad(q('c3')-.4,10,[46,53,58,61,65],.045,1100)
ticks(z,q('c3')-.2,26,.020,1500);ticks(q('c3')-.2,q('d1',1)-.4,18,.014,1700)
knock(q('c3',1)+1.0,.14,120);bell(q('c3',1)+1.0,82,.04,0,1.)
# crowd
a=q('d1',1);pad(a-.3,7,[45,52,57,61,64],.045,1300,1.);pad(a+6.5,9.5,[42,49,57,61,64],.042,1300);sub(a,22,33,.05);wind(a-.3,q('d3')-a,.030,(250,1500),1.5,1.2)
n=int((q('d3')-a-2)*SR);mur=np.zeros(n)  # murmur: many wandering formant bands
for j in range(9):
    c=r.uniform(260,1500);e=np.clip(np.interp(np.arange(n)/SR,np.arange(0,n/SR+1,.17),r.random(int(n/SR/.17)+8)[:len(np.arange(0,n/SR+1,.17))])*1.7-.6,0,1);mur+=flt(r.standard_normal(n),[c*.85,c*1.18],'band')*e
add(fx,a+2,mur*env(n/SR,2.5,1.2)[:n],.030,rv=.5)
for k in(2,3): knock(q('d2',k)+.35,.12,70)
z=q('d3');pad(z-.2,8,[41,53,57,60,64],.045,1200);sub(z,16,29,.06);ticks(z-.1,q('d4')-.3,22,.015,1700);knock(q('d3',3)+.1,.16,75);pad(q('d4')-.3,9,[43,50,55,59,62],.042,1200)
for k in range(3): bell(q('d4')+.4+.5*k,79-7*k,.03,(k-1)*.6,1.)
# Einstein: clockwork calm
a=q('e1');pad(a-.3,10.5,[45,52,57,60,64,71],.042,1400);sub(a,31,33,.05);pad(q('e2')-.4,9,[41,48,57,60,64],.042,1300);pad(q('e3')-.3,11,[43,50,59,62,64],.042,1200)
bells(q('e1',2)+.3,q('e2')-.4,.34,[69,76,72,79,76,81],.012,.8);bells(q('e2')+.2,q('e3')-.6,.68,[69,72,76,72],.012,1.)
bell(q('e3',2)+1.2,84,.035,.3,1.3)
a=q('e4');sub(a,20,26,.055,2,2);pad(a-.2,7,[50,57,62,65],.038,900);pad(a+6.6,6,[46,53,58,62,65],.042,1200);pad(a+12.2,8.3,[48,55,60,64,67],.046,1500)
ticks(q('e4',1)-.1,q('e4',2)-.2,14,.013,1700)
for k in range(3): bell(q('e4',3)+[0,1.8,3.7][k],[76,79,84][k],.04,(k-1)*.5,1.4)
# Paris: squared paper
a=q('f1');pad(a-.2,11,[45,52,57,60,64],.040,1200);sub(a,30,33,.045);pad(q('f2')-.2,8.2,[41,53,57,60,64],.042,1300)
z0=q('f1',1)+2.2
for i in range(42): 
    if z0+i*.105<q('f2')+1.5: tick(z0+i*.105,.022,.1*np.sin(i),900)
paper(a-.1,.05);z0=q('f2',1)+1.7
for i in range(30): tick(z0+i*2/30,.018,.1,1500)
a=q('f3');pad(a-.2,6.4,[43,50,55,59,62],.045,1300);pad(a+6,6.6,[45,52,57,60,64,67],.045,1500);bell(q('f3',1)+1.9,81,.045,0,1.6);bell(q('f3',2)+.9,84,.045,.2,1.6)
a=q('f4');pad(a-.3,12.4,[41,48,53,57,60,64],.050,1600);sub(a-.2,12.5,29,.06)
for k in range(7): bell(a+.5+.28*k,[69,72,74,76,79,81,84][k],.022,-.5+.15*k,.9)
# close: C major
a=q('g1');pad(a-.3,8,[48,55,60,64,67],.05,1500);sub(a,T-a,24,.10,2,3);ticks(a,q('g2')-.4,18,.010,1700);pad(q('g2')-.3,5.4,[41,53,57,60,64,69],.05,1700);pad(q('g2',1)-.3,T-q('g2',1)+.3,[36,48,55,60,64,67,72],.062,2100,1.5,3.5);boom(q('g2',1)+.2,.25,80,33)
whoosh(q('g2',1)-1.5,2.4,300,2200,.07,.6)
for i in range(int((T-2.2-q('g2',1))/.41)): bell(q('g2',1)+.5+i*.41+r.uniform(-.1,.1),r.choice([72,76,79,84,88]),.014,r.uniform(-.7,.7),.9)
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
