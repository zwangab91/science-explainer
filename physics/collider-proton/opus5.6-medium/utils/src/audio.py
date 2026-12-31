import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C=json.load(open('cues.json'));T=C['dur'];Q={(c['id'],c['i']):(c['t0'],c['t1']) for c in C['cues']};q=lambda a,i=0,e=0:Q[(a,i)][e];N=int(T*SR);r=np.random.default_rng(8)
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


def arp(t0,t1,st,ns,g,dec=1.):
    for i,z in enumerate(np.arange(t0,t1,st)): bell(z,ns[i%len(ns)],g,np.sin(i*1.7)*.7,dec)
HIT=q('f1')+1.75
# A hook
sub(0,20,33,.09,2.5,2);pad(.2,9,[45,52,57,60],.045,900,1.5);pad(8.8,8.4,[41,53,57,60],.045,1100);whoosh(1.5,7.5,120,900,.10,.95);whoosh(q('a3')+1.5,2.2,1800,250,.12,.6);riser(q('a4',1)-.8,3.2,45,57,.05)
ti=q('a4',1,1)+.35;boom(ti,.42,95,33);pad(ti-.1,6.6,[45,52,57,60,64,69],.055,2200,.4,2.2);arp(ti+.2,ti+4.6,.42,[69,76,81,84,88,84],.024,1.3);sub(ti,6,33,.10,.3)
# B home
b=q('b1')-.5;pad(b,10,[41,48,57,60,64],.048,1500);pad(b+9.4,8.4,[43,50,59,62],.045,1500);sub(b,18,29,.07);arp(b+.6,b+8.8,.31,[65,72,76,81,76,72],.013,.9)
s0=q('b2',1)+1.55;whoosh(s0-.15,1.5,500,6500,.22,.62,-.8,.6);boom(s0+1.0,.22,120,45,1.6);bell(q('b3')+1.0,88,.04,.3,1.6,fx)
h=q('b4',2);pad(q('b4')-.5,h-q('b4')+1,[38,50,57,60,65],.045,1500);whoosh(h-1.4,1.9,3000,350,.12,.72);boom(h-.05,.25,100,40,2);pad(h-.2,9.6,[45,52,57,61,64],.05,1900,.8);arp(h+.1,q('b5',1,1)+.3,.24,[69,73,76,81,76,73],.013,.7)
for i,z in enumerate(np.arange(q('b5')+.5,q('b5',1)+1.0,.055)): add(fx,z,np.sin(2*np.pi*2400*tt(.03))*np.exp(-tt(.03)*160),.03,np.sin(i),.3)
bell(q('b5',1)+1.05,81,.07,0,2,fx)
# C look
c=q('c1')-.5;s1=q('c3')+3.6;c2=q('c2',1)-.1;pad(c,c2-c+1,[33,45,52],.045,500,2,1.5);sub(c,c2-c,33,.08);riser(c2,s1-c2,38,74,.085);whoosh(c2,s1-c2+.6,140,7000,.20,.93);boom(s1-.05,.55,130,36,3.2);bell(s1,93,.07,0,2.4,fx);bell(s1+.02,100,.04,.2,2,fx)
pad(s1-.1,13,[45,57,64,71,76],.048,2600,.5,2.5);sub(s1,20,33,.07);e=q('c5')-.3;pad(e,5,[45,52],.035,450,1,1.5)
# D pancake?
d=q('d1')-.3;whoosh(d+.2,4.3,150,1300,.10,.9);pad(d,8,[41,53,57,60],.043,1100);pad(d+7.5,9,[43,50,55,59],.043,1100);sub(d,20,29,.05)
z=q('d2',1)+1.6;bell(z,81,.05,-.2,1.3,fx);bell(z+.12,84,.05,.2,1.3,fx);whoosh(q('d2',2)-.2,1.8,2400,300,.10,.5);whoosh(q('d3')+2.2,1.6,2400,200,.15,.75);boom(q('d3')+3.65,.3,95,38,2);pad(q('d3')-.4,6,[45,52,57,60,64],.05,1700)
d4=q('d4');pad(d4-.3,9.6,[38,50,57,60],.04,1000);pad(d4+8.9,8,[40,52,55,59,64],.042,1300)
te=q('d4',2)+1.2;tn=q('d5')-1.7;bell(te,88,.06,-.4,1.4,fx);bell(tn,84,.06,.4,1.4,fx);pluck(tn+1.6,440,.05);riser(q('d5'),1.4,57,69,.03)
d6=q('d6')-.35;D7=q('d7')-.35;P=(D7-d6)/3
for i in range(3): whoosh(d6+i*P,P,220,700+500*i,.09,.5,-.6,.6)
pad(d6,8.4,[41,53,57,60,65],.05,1700);pad(d6+8,8.6,[43,55,59,62,67],.05,1900);sub(d6,16,29,.07);arp(d6+.5,D7-.4,.41,[69,72,77,81,77,72],.014)
bell(q('d7',1)+.3,81,.05,0,1.8,fx);k=q('d7',2)+2.55;pad(D7,7.5,[45,52,57],.035,700);riser(k-1.8,2.1,45,64,.06);whoosh(k-.3,1.2,300,4500,.32,.5);boom(k+.3,.6,120,34,2.6)
# E inside
e1=q('e1')-.4;pad(e1+.4,8,[38,50,57,62,65],.05,1500);pad(e1+8,8,[41,53,57,60,65],.048,1500);sub(e1,22,26+12,.06);r_=np.random.default_rng(3);fz=q('e2')+1.0
for z in np.sort(np.r_[r_.uniform(e1+.6,fz,130)]): bell(z,r_.choice([81,84,86,89,93,96]),.008,r_.uniform(-.8,.8),.35,fx)
bell(fz+1.0,96,.05,0,2.6,fx);pad(fz,6,[45,57,64,71],.04,2400,.4,1.6);whoosh(q('e1',2)+.2,1.7,1500,260,.09,.6)
e3=q('e3')-.4;pad(e3,8,[43,50,55,59],.043,1100);pad(e3+7.6,6.4,[40,52,55,59],.045,1300);sub(e3,14,31,.07);t0=q('e3',2)+1.9;whoosh(t0-1.4,2.8,250,1800,.15,.5)
a=q('e4')
for n in range(1,60):
    tc=a-.2+np.log(1+(2*n-(a-.2-t0)*.52)/.55)/1.25
    if tc<q('e4',1)-.25: whoosh(tc-.12,.24,500,2600,min(.05+.012*n,.12),.5)
riser(a,q('e4',1)-a-.1,45,69,.07)
# F
x=q('e4',1);SIL=[(x+.2,x+1.7)];pad(x+1.2,HIT-x-1.2,[33,45,52],.05,600,2,.25);riser(HIT-3.2,3.15,45,81,.11);whoosh(HIT-2.2,2.25,150,5000,.22,.96);bell(q('f1')+.2,76,.05,-.4,1,fx);bell(q('f1')+1.1,79,.05,.4,1,fx)
boom(HIT,1.05,150,30,4);whoosh(HIT-.02,3.6,7000,250,.42,.04);pad(HIT,10,[41,48,53,57,60,64,69],.062,2800,.15,2.5);sub(HIT,18,29,.10,.2);arp(HIT+.8,q('f3')-.3,.21,[69,76,81,84,88,93,88,84],.016,1.)
f3=q('f3')-.3;boom(f3,.45,130,36,2.6);pad(f3-.1,6,[43,50,55,59,62,67],.058,2600,.3);bell(f3+.8,91,.06,0,2.4,fx);bell(f3+1.0,95,.05,.3,2.4,fx);arp(f3+1.4,q('f4')-.4,.29,[67,74,79,83,86],.016)
pad(q('f4')-.3,6.6,[45,52,57,60],.04,800,1,2)
# G
g=q('g1')-.4;pad(g,8,[41,53,57,60,64],.046,1600);pad(g+7.4,6,[43,50,55,59,62],.048,1800);sub(g,14,29,.07);arp(g+.6,q('g3',1)-.3,.42,[72,76,81,84,81,76],.014)
g3=q('g3',1);boom(g3+.52,.6,130,33,3.4);whoosh(g3+.5,3,6000,250,.24,.05);pad(g3+.4,T-g3-.9,[45,52,57,61,64,69],.06,2500,.2,4);sub(g3+.4,T-g3-1,33,.10,.3,4);arp(g3+1.6,T-3.2,.5,[69,73,76,81,85,88],.022,1.8)
# ---- reverb, voice, mix ----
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
