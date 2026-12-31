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
B=np.load('cache/B.npz')
import sys

boomt=lambda t,g:boom(t,g,95,34,3)
def tick(t,g=.03,p=0,f=2400): add(fx,t,np.sin(2*np.pi*f*tt(.05))*np.exp(-tt(.05)*130),g,p,.4)
def hiss(t,d,f0,f1,g,a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,[f0,f1],'band')*env(d,a,rl)[:,None],g,rv=.2)
def arp(a,b,st,notes,g,dec=1.): [bell(z,notes[i%len(notes)],g,np.sin(i*1.7)*.65,dec) for i,z in enumerate(np.arange(a,b,st))]
Q=q
# glass
pad(.2,8,[50,57,62,66],.045,1100,1.5);sub(.2,14,38,.06);arp(1.8,10,.92,[74,78,81,86,85,81],.018,1.5);pad(7.4,8.2,[43,50,59,62],.045,1200)
e=Q('a2',0)+.1;whoosh(e-.1,2.3,400,3800,.13,.75)
# rewind to title
s0=Q('a3',1)+.3;f0=Q('b2',0)-.05;whoosh(s0,f0-s0,200,5200,.12,.96);riser(s0+1.4,f0-s0-1.4,38,62,.045);pad(s0,5.4,[38,50,57,62,65],.05,1500,.6,.5);boomt(s0+.7,.35)
# glare
boom(f0,.8,110,30,3.4);pad(f0,6.2,[50,57,62,66,69,74],.075,3600,.05,3);hiss(f0,6.4,900,7000,.035,.05,3)
# soup
b=Q('b3',0);whoosh(b,3.,3000,300,.10,.3);pad(b+2,15,[38,45,53,57],.05,900);pad(Q('b5',0)-.5,12,[41,48,57,60],.05,1200);sub(b+1,30,26+12,.09);hiss(b+1.5,29,150,900,.03,3,5)
for z in np.sort(r.uniform(b+2,Q('c1',0)+1,130)): tick(z,.008,r.uniform(-.8,.8),r.choice([1175,1397,1760,2093,2637]))
# lock in threes
for i,z in enumerate(np.sort(Q('c1',0)+1.5+r.random(34)**.8*3.4)): bell(z,r.choice([62,65,69,74,77,81]),.016,r.uniform(-.7,.7),.7,fx)
pad(Q('c1',0),10,[46,53,58,62,65],.05,1500);pad(Q('c2',0)-.4,6.4,[41,53,57,60,65],.05,1700);bell(Q('c2',0),77,.05,0,2)
# antimatter
pad(Q('d1',0)-.2,10,[38,50,56,62],.05,900);td=Q('d1',2)+2.7;boom(td,.55,140,40,2);bell(td,93,.05,0,1.5,fx)
import film_times as FT
for i,z in enumerate(FT.Td[1:]): boom(z,.13,160,60,.8);tick(z,.05,r.uniform(-.8,.8),r.choice([2093,2637,3136]))
a=Q('d2',0);hiss(a+.3,Q('d2',1)+2.3-a,500,6000,.05,.3,2.5);
for z in a+.7+(Q('d2',1)+1.6-a)*r.random(260)**1.15: tick(z,.010,r.uniform(-.9,.9),r.choice([1568,2093,2349,3136]))
pad(Q('d2',1)+1.4,9,[50,57,62],.032,700,2,2.5);bell(Q('d2',1)+2.5,86,.04,0,2.5);pad(Q('d3',0)-.2,5,[46,53,58,62,65,69],.05,1600)
# one second
boomt(Q('e1',0),.5);pad(Q('e1',0)-.1,11,[43,50,55,59,62,66],.055,1800,.4);sub(Q('e1',0),11,31,.10);whoosh(Q('e1',2),3,150,1400,.09,.7);arp(Q('e1',2)+.4,Q('e1',2,1),.5,[74,79,83,86,81,78],.018,1.3)
# race: pulse
g=Q('f1',0);G=Q('g5',0)
for i,z in enumerate(np.arange(g,Q('g4',0)+.1,.5)):
    k=.10+.10*min(1,max(0,(z-Q('g1',0))/12));x=tt(.32);add(mus,z,np.sin(2*np.pi*hz(38 if (i//8)%2==0 else 36)*x)*np.exp(-x*12)*np.clip(x/.004,0,1),k*(1 if i%4==0 else .6))
    if i%2: tick(z,.010,.3*(-1)**i,3200)
pad(g,7,[50,57,62,65],.036,1000);pad(g+6,8,[48,55,60,64],.036,1000);pad(Q('f2',0)-.3,10,[46,53,58,62],.038,1000);td=Q('f1',2)+2.6;boom(td,.2,140,60,1);[bell(td+.05*i,81-5*i,.03,.4,.8,fx) for i in range(3)]
for a_,b_ in((Q('f1',3)+2.35,Q('f2',0)+.35),(Q('f2',2),Q('f2',3)+1.0),(Q('f2',4)+.35,Q('f2',4)+1.05),(Q('f2',5)+.05,Q('f2',5)+.8)): bell(a_,69,.05,-.1,.6,fx);bell(a_,76,.04,.1,.6,fx);whoosh(b_-.55,.6,1200,5000,.10,.93,-.6,0);boom(b_,.35,170,55,1.1)
pad(Q('g1',0)-.2,7,[45,52,57,60],.04,1000);pad(Q('g3',0)-.3,7,[44,52,56,59],.042,1100);riser(Q('g3',1),Q('g4',0,1)-Q('g3',1),45,64,.035)
for f in B['fl']:
    if f[4]==0: tick(f[0],.04,np.clip(f[1]/8,-.8,.8),1400)
    if f[4]==2: bell(f[0],74,.022,np.clip(f[1]/8,-.8,.8),.6,fx)
    if f[4]==1: [bell(f[0]+.07*i,n,.030,np.clip(f[1]/8,-.8,.8),1.4,fx) for i,n in enumerate([74,78,81,86])];boom(f[0],.14,120,50,1.2)
boomt(Q('g4',1),.45);pad(Q('g4',1)-.1,10,[43,50,55,59,62,67],.055,2300,.5);pad(Q('g5',2)+2.5,10.5,[50,57,62,66,69,74],.058,2600,1,3);sub(Q('g4',1),17,38,.09)
arp(Q('g5',0),Q('g6',0,1),.34,[74,78,81,86,90,86,81,78],.018,1.)
# counting
pad(Q('h1',0)-.2,9.5,[43,50,59,62],.036,1100);pad(Q('h1',3)-.3,10.5,[45,52,57,61],.036,1200);bell(Q('h1',1)+.3,81,.04,-.3,1.2,fx);bell(Q('h1',1)+1.9,74,.04,.3,1.2,fx);[bell(Q('h1',2)+1.7+.07*i,n,.04,-.2,1.6,fx) for i,n in enumerate([74,78,81,86])]
for i in range(12): tick(Q('h1',3)+.3+i*.12,.03,-.4+.07*i,1500)
bell(Q('h2',1)+.2,86,.04,.2,2,fx)
pad(Q('h3',0)-.3,11,[42,50,57,62,66],.05,1700);sub(Q('h3',0),12,38,.06);arp(Q('h3',1)+1,Q('h3',2),.7,[78,81,86,85,90],.016,1.6);[bell(Q('h4',0)+.05*i,n,.05,0,2.4,fx) for i,n in enumerate([74,81,86])];boomt(Q('h4',0),.4);pad(Q('h4',0)-.1,3.4,[43,50,59,62,67],.06,2300,.2,1.8)
# cooking stops
pad(Q('i1',0)-.2,9,[45,52,60],.036,700,1.5,3);hiss(Q('i1',0),8,200,1200,.02,2,3);s_=Q('i1',4)+2.2;whoosh(s_-2,2.2,200,2500,.10,.95);boomt(s_,.55);pad(s_,3.6,[41,53,57,60,64,69],.07,2600,.15,2)
# glass again
pad(Q('j1',0)-.3,8,[50,57,62,66],.05,1300);arp(Q('j1',0),Q('j2',0),.92,[74,78,81,86,85,81],.018,1.5);pad(Q('j2',0)-.3,8.4,[47,54,59,62,66],.045,1400);pad(Q('j2',2)-.3,8,[43,50,59,62,66],.05,1700);bell(Q('j2',0)+2.5,88,.05,.3,2.2,fx);sub(Q('j1',0),21,38,.06)
# recap
pad(Q('k1',0)-.3,5,[40,47,55,59],.045,1000);pad(Q('k1',2)-.2,6,[43,50,55,59,62],.05,1600);[bell(Q('k1',3)+.3+.06*i,n,.035,0,1,fx) for i,n in enumerate([69,74,78])];[bell(Q('k1',4)+1.5+.07*i,n,.04,0,1.6,fx) for i,n in enumerate([74,78,81,86])]
z=Q('k2',0);pad(z-.8,9,[38,50,57,62,66,69],.06,2300,1.2,4);sub(z-.5,8.5,38,.09,1.5,3.5);arp(z+2,z+5.2,.46,[74,78,81,86,90,93],.022,1.8)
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
