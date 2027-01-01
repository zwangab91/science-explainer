import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=json.load(open('cues.json'))['dur']+.03;N=int(T*SR);r=np.random.default_rng(8)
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

from cueq import q
Q=q
def boomt(t,g): boom(t,g,95,34,3)
def tick(t,g=.03,p=0,f=2400): add(fx,t,np.sin(2*np.pi*f*tt(.05))*np.exp(-tt(.05)*130),g,p,.4)
def hiss(t,d,f0,f1,g,a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,[f0,f1],'band')*env(d,a,rl)[:,None],g,rv=.2)
def arp(a,b,st,notes,g,dec=1.): [bell(z,notes[i%len(notes)],g,np.sin(i*1.7)*.65,dec) for i,z in enumerate(np.arange(a,b,st))]
def flash(t0,t1,g=1.):
    d=t1-t0;hiss(t0-.1,d+.6,1400,9000,.085*g,.35,.5);hiss(t0+.3,d+.5,120,520,.16*g,.6,.6);riser(t0,d,40,58,.03*g)
    for z in t0+.5+(d-.6)*r.random(int(70*d)): tick(z,.013*g,r.uniform(-.8,.8),r.choice([1568,2093,2349,3136]))
    boom(t0+.55,.45*g,120,38,2.6)
chord=lambda t,ns,g,dec=1.6,sp=.06: [bell(t+sp*i,n,g,np.sin(i*2.)*.5,dec,fx) for i,n in enumerate(ns)]
# boxes
pad(.1,9,[50,57,62,65],.045,950,1.5);sub(.2,12,38,.07);arp(1.4,11,1.1,[74,77,81,84,81,77],.016,1.5);pad(8,6,[46,53,58,62],.045,1100)
T0=Q('a2',1,1)+.10;T1=Q('a3',0)-.45;flash(T0,T1)
bell(Q('a4',1)+.3,86,.05,0,2.4,fx);bell(Q('a4',1)+.75,90,.035,.3,2.4,fx)
z=Q('a5',0);pad(z-.6,9,[38,50,57,62,66],.06,1800,1.2,3);sub(z,8,38,.10);boomt(Q('a5',0,1)+.4,.45);arp(Q('a5',0,1)+.7,Q('b1',0),.6,[74,78,81,86,90,86],.02,1.8)
# twins, pair
pad(Q('b1',0)-.4,13,[50,57,60,64],.036,1000);bell(Q('b1',2)+.1,69,.045,.4,1.8,fx);bell(Q('b1',3)+.1,76,.03,-.4,1.6,fx);bell(Q('b1',3)+.25,76,.03,.4,1.6,fx)
tb=Q('b2',1)+1.55;td=Q('b2',3)+2.1;pad(Q('b2',0)-.3,14,[43,50,55,58],.04,1000);riser(tb-3,3.,40,57,.03);boom(tb,.3,150,60,1.4);chord(tb,[69,76],.04);whoosh(td-1.6,1.7,300,3500,.09,.94);boom(td,.55,130,40,2.4);chord(td,[81,88,93],.035)
# soup
c=Q('c1',0);cF=Q('c2',1)+.4;cE=Q('c2',2,1)+.7;whoosh(c-1.,2.2,300,2600,.09,.6);pad(c-.3,10,[38,45,53,57],.05,1300);pad(cF-1,10,[41,48,57,60],.045,900);sub(c,cE-c,26+12,.09);hiss(c-.4,cE-c+1,150,1000,.04,1.5,4)
n=np.r_[c-.3+(cF-c)*r.random(110),cF+(cE-cF)*r.random(60)**1.4]
for z in n: tick(z,.010,r.uniform(-.8,.8),r.choice([1175,1397,1760,2093,2637]))
pad(Q('c3',0)-.1,8.5,[45,52,57],.030,500,1.5,2.5)
# the count
k=Q('c4',1);tM=k+2.4;pad(Q('c4',0)-.2,9.5,[43,50,58,62],.042,1100)
for s_ in(k-.1,tM):
    for i in range(16): tick(s_+i*.09,.02,(.5 if s_<tM else -.5),1200+45*i)
[bell(tM+1.75+.16*i,[78,81,86,90][i],.045,-.3,1.8,fx) for i in range(4)]
z=Q('c5',0);pad(z-.3,8.6,[38,50,57,62,66,69],.06,2300,.8,3);sub(z,8,38,.10);boomt(Q('c5',1)-.1,.4);arp(Q('c5',1),Q('d1',0),.42,[74,78,81,86,90,93],.018,1.6)
# light
pad(Q('d1',0)-.2,9.5,[47,54,59,62,66],.04,1400);hiss(Q('d1',1)-.3,6.5,3000,9000,.018,2,2.5);arp(Q('d1',1),Q('d2',0),.5,[83,86,90,93,90],.012,1.4)
pad(Q('d2',0)-.2,8,[43,50,55,62],.036,1000);bell(Q('d2',1)+1.,74,.05,.1,1.8,fx);u=Q('d2',2)
for z in u-.1+2.3*r.random(150): tick(z,.012,r.uniform(-.1,.9),r.choice([1568,2093,2349,3136]))
pad(u-.3,10,[45,52,57,61],.036,1400);pad(Q('d2',3),6,[38,50,57,62],.038,1300);chord(Q('d2',3,1)-.8,[78,81,86,90],.03)
# elsewhere
pad(Q('e1',0)-.2,12,[46,53,57,62],.040,1000);bell(Q('e1',2)+.1,65,.04,.5,2,fx);bell(Q('e1',3),65,.03,-.4,2,fx)
pad(Q('e2',0)-.2,11.5,[41,48,56,60],.040,1000);w=Q('e2',2)+2.2;hiss(w-.3,Q('e3',1)-w+.4,200,2400,.05,1.2,.5);boom(w,.35,100,36,2.6);riser(w-1.5,1.5,38,50,.03)
pad(Q('e3',0),4.4,[41,48,53],.03,700);pad(Q('e3',2)-.3,6.5,[45,52,57,60,64],.045,1400);bell(Q('e3',1)+.1,72,.035,0,2.2,fx)
# law
pad(Q('f1',0)-.2,9,[50,57,62,65],.04,1000);z=Q('f1',2)+2.2;pad(z-1.5,7.5,[43,50,58,62],.045,1300);whoosh(z,3.,180,700,.06,.6,0,-.5);bell(z+3.0,62,.05,-.4,2.4,fx);boom(z+3.,.16,150,60,.9)
pad(Q('f2',1)-.3,7,[46,53,58,62],.036,1000);bell(Q('f2',1)+.2,70,.035,0,1.8,fx);pad(Q('f2',2)-.3,8,[48,55,60,64],.036,1200);bell(Q('f2',2)+3.6,76,.045,0,2,fx)
a=Q('f3',0);tS=a+3.2;tE=Q('f3',2)+.2;pad(a-.2,8,[50,57,62],.030,900);pad(a+7,8,[48,55,60,64],.032,1100)
for i,z in enumerate(np.arange(tS,tE+.5,.31)): add(fx,z,np.sin(2*np.pi*(196 if i%2 else 247)*tt(.2))*np.exp(-tt(.2)*22),.09,-.6 if i%2==0 else .6,.3);tick(z,.012,-.6 if i%2==0 else .6,2600)
chord(Q('f3',2,1)-.6,[74,79,83],.03);z=Q('f4',0);pad(z-.4,5.2,[43,50,55,59,62],.05,1700);boomt(z,.3)
# field
g=Q('g1',0);pad(g-.2,14,[40,47,55,59],.045,900);sub(g,13,28,.08);p=Q('g1',1)+4.8;bell(p,88,.05,.4,2.6,fx);g2=Q('g1',2);chord(g2,[74,78,81,86,90],.035,1.6,.09);pad(g2-.2,4.6,[43,50,59,62,66],.055,2200,.5,2);whoosh(g2-.3,2.2,300,3000,.08,.4)
for z in g2+2.6*r.random(120)**.8: tick(z,.010,r.uniform(-.8,.8),r.choice([1568,1760,2093,2349]))
# suspects
pad(Q('g2',0)-.2,8.5,[45,52,57,60],.04,1000);hiss(Q('g2',0),7,700,3800,.022,1.5,2.5)
g=Q('g3',0);pad(g-.2,7,[41,48,56,60],.042,1000);sub(g,11,29,.07);pad(g+6,6.5,[43,50,58,62],.042,1200)
h=Q('g3',1)-.2
for z in h+np.sort(r.random(40))*3.4: bell(z,r.choice([57,60,65,69,72]),.02,r.uniform(-.7,.7),.7,fx);boom(z,.05,140,60,.6)
pad(Q('g4',0)-.2,10,[45,52,57,62],.038,1000);pad(Q('g4',2)+3,9.5,[46,53,57,62,65],.036,1200);bell(Q('g4',3)+.2,81,.035,-.4,2,fx);bell(Q('g4',3)+.5,74,.03,.4,2,fx)
# end
pad(Q('h1',0)-.2,6,[45,52,57],.034,700,1.5,2.5);z=Q('h1',2);pad(z-.4,5.2,[43,50,55,59,62],.052,1700,.8,1.5);arp(z,z+3,.4,[79,83,86,91],.014,1.6)
TE0=Q('h2',0)-.05;TE1=Q('h2',0,1)+.10;flash(TE0,TE1,.85)
z=Q('h2',1);pad(z-.2,(T-.05)-z+.1,[38,50,57,62,66,69],.075,2400,.5,3.5);sub(z,(T-.05)-z,38,.11,.6,3.5);boomt(Q('h2',1,1)-.35,.45);arp(z+1.6,(T-.05)-1.8,.44,[74,78,81,86,90,93],.02,1.9)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.80
tm=np.arange(N)/SR
for p,q_ in []: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
